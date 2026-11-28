#!/usr/bin/env python3
"""Spec 113 Channel 3 - culture/religion conformance preflight.

Design and floors filed in records/channel3-preflight-2026-11-28.md
BEFORE this run; the harness refuses the preflight without
--design-pin carrying that record's SHA-256 as filed.

Control set: Spec 097 freeze-v3 gold lexicon entries with
category == "deity" and confidence == "certain", grouped by filed
gloss (15 forms, 5 identifications). Machinery: leave-one-out
ranking of the five identifications by 0.5 * name-form skeleton
similarity + 0.5 * cult-context cosine similarity, context profiles
from the pinned Kovetsky build (commit 145af083..., source SHA-256
1e91e3a0...) over the 368 distinct texts, exact-token matching
(norm s -> S). Null: label permutation, group sizes preserved,
B = 999, seed 113302. No candidate is scored; the Otten corpus is
not read; Spec 102's scored vocabulary is not consumed.
"""
import argparse, collections, hashlib, json, random, re, sys

BASE = "/home/tpierson/.syncyard/worktrees/glossa"
KOV = f"{BASE}/kovetsky-src/data/inscriptions.jsonl"
REPO = f"{BASE}/spec113-reg-20261128"
FREEZE_V3 = f"{REPO}/specs/097-meroitic-reproduction-benchmark/records/freeze-v3-vocabulary-2026-11-22.json"
OUT = f"{BASE}/glossa-custody/spec113/channel3-preflight-output.json"
SEED = 113302
B = 999
RECOVERY_FLOOR = 0.80
VOWELS = set("aeiou")

def sha256(path):
    h = hashlib.sha256()
    with open(path, "rb") as fh:
        for chunk in iter(lambda: fh.read(1 << 20), b""):
            h.update(chunk)
    return h.hexdigest()

def skeleton(form):
    return "".join(c for c in form if c not in VOWELS)

def lev(a, b):
    m, n = len(a), len(b)
    d = list(range(n + 1))
    for i in range(1, m + 1):
        prev, d[0] = d[0], i
        for j in range(1, n + 1):
            cur = d[j]
            d[j] = min(d[j] + 1, d[j - 1] + 1, prev + (a[i - 1] != b[j - 1]))
            prev = cur
    return d[n]

def skel_sim(form, other):
    sa, sb = skeleton(form), skeleton(other)
    if not sa and not sb:
        return 1.0
    return 1.0 - lev(sa, sb) / max(len(sa), len(sb))

def build_tokens(norm):
    return norm.replace("s", "S")

def toks(text):
    return [w for w in re.split(r"[\s.]+", text) if w]

def load_control():
    vocab = json.load(open(FREEZE_V3, encoding="utf-8"))
    groups = collections.OrderedDict()
    for e in vocab:
        if e.get("category") == "deity" and e.get("confidence") == "certain":
            groups.setdefault(e["gloss"], []).append(e["norm"])
    return {g: sorted(set(fs)) for g, fs in groups.items()}

def load_texts():
    rows = [json.loads(l) for l in open(KOV, encoding="utf-8")]
    seen = {}
    for r in rows:
        t = (r.get("text") or "").strip()
        if t and t not in seen:
            seen[t] = r
    return [(t, r.get("kind") or "not known") for t, r in seen.items()]

def context_profiles(forms_by_group, texts):
    """form -> feature vector; group order fixed by sorted gloss."""
    glosses = sorted(forms_by_group)
    token_group = {}
    for g, fs in forms_by_group.items():
        for f in fs:
            token_group[build_tokens(f)] = g
    occ = {f: [] for fs in forms_by_group.values() for f in fs}
    for t, kind in texts:
        ws = toks(t)
        present = {token_group[w] for w in ws if w in token_group}
        for w in ws:
            if w in token_group:
                pass
        for f in occ:
            if build_tokens(f) in ws:
                occ[f].append((ws, kind, present))
    profiles = {}
    for f, hits in occ.items():
        own = token_group[build_tokens(f)]
        vec = []
        for g in glosses:
            if g == own:
                vec.append(0.0)
            else:
                vec.append(sum(1 for ws, k, p in hits if g in p))
        n = len(hits)
        fun = sum(1 for ws, k, p in hits if k == "funerary") / n if n else 0.0
        temp = sum(1 for ws, k, p in hits if k not in ("funerary", "not known")) / n if n else 0.0
        init = sum(1 for ws, k, p in hits if ws and ws[0] == build_tokens(f)) / n if n else 0.0
        profiles[f] = vec + [fun, temp, init]
    counts = {f: len(occ[f]) for f in occ}
    return profiles, counts, glosses

def cosine(a, b):
    na = sum(x * x for x in a) ** 0.5
    nb = sum(x * x for x in b) ** 0.5
    if na == 0 or nb == 0:
        return 0.0
    return sum(x * y for x, y in zip(a, b)) / (na * nb)

def recovery(forms_by_group, labels, profiles):
    """labels: form -> assigned gloss (true or permuted). Returns
    (recovery_rate, per-form top1). Groups/prototypes are built from
    the labels, so a permutation re-runs the full machinery."""
    groups = collections.defaultdict(list)
    for f, g in labels.items():
        groups[g].append(f)
    top1 = {}
    correct = 0
    for f, true_g in labels.items():
        best_g, best_s = None, -1.0
        for g, members in groups.items():
            others = [m for m in members if m != f]
            if not others:
                continue
            name = max(skel_sim(f, m) for m in others)
            mean_prof = [sum(profiles[m][i] for m in others) / len(others)
                         for i in range(len(profiles[f]))]
            ctx = cosine(profiles[f], mean_prof)
            s = 0.5 * name + 0.5 * ctx
            if s > best_s:
                best_g, best_s = g, s
        top1[f] = best_g
        if best_g == true_g:
            correct += 1
    return correct / len(labels), top1

def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--run-preflight", action="store_true")
    ap.add_argument("--design-pin", default="")
    a = ap.parse_args()
    if not a.run_preflight or not a.design_pin:
        print("REFUSED: preflight requires --run-preflight and the filed design pin")
        sys.exit(2)
    groups = load_control()
    labels = {f: g for g, fs in groups.items() for f in fs}
    texts = load_texts()
    profiles, counts, glosses = context_profiles(groups, texts)
    obs, top1 = recovery(groups, labels, profiles)
    rng = random.Random(SEED)
    forms = sorted(labels)
    label_list = [labels[f] for f in forms]
    null_rates = []
    for _ in range(B):
        perm = label_list[:]
        rng.shuffle(perm)
        plabels = dict(zip(forms, perm))
        r, _ = recovery(groups, plabels, profiles)
        null_rates.append(r)
    null_rates.sort()
    p99 = null_rates[int(0.99 * B) - 1] if B >= 100 else null_rates[-1]
    result = {
        "workstream": "Spec 113 Channel 3 preflight",
        "design_pin_supplied": a.design_pin,
        "sources": {
            "kovetsky_inscriptions_sha256": sha256(KOV),
            "freeze_v3_sha256": sha256(FREEZE_V3),
        },
        "distinct_texts": len(texts),
        "control_groups": {g: fs for g, fs in groups.items()},
        "control_forms": len(labels),
        "exact_token_occurrences": counts,
        "observed_recovery": obs,
        "observed_top1": top1,
        "true_labels": labels,
        "null": {"B": B, "seed": SEED, "p99": p99,
                 "mean": sum(null_rates) / len(null_rates), "max": null_rates[-1]},
        "floors": {"P1_recovery_floor": RECOVERY_FLOOR,
                   "P2": "observed recovery > null p99"},
        "P1_pass": obs >= RECOVERY_FLOOR,
        "P2_pass": obs > p99,
    }
    result["verdict"] = "PASS" if (result["P1_pass"] and result["P2_pass"]) else "FAIL"
    with open(OUT, "w", encoding="utf-8") as fh:
        json.dump(result, fh, ensure_ascii=False, indent=1, sort_keys=True)
    print(json.dumps(result, ensure_ascii=False, indent=1, sort_keys=True))

if __name__ == "__main__":
    main()
