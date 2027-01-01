#!/usr/bin/env python3
"""Spec 135 Battery A (SELF) + Battery B (CROSS) execution.

Single code path for every corpus (claim C135-1 uniformity): each corpus
loader returns a list of texts, each text a list of sign tokens in the
corpus's own held sign representation; every measure below is computed
by the same functions for every corpus.

Governing document: specs/135-comparative-battery-projected-constraints/
records/battery-freeze-2027-01-01.md (on main, PR #960, merge e5bc0b06).
Master seed 1352027; permutation reps 1000; bar p < 0.01 two-sided with
Bonferroni correction within each battery family across the tests
actually administered in that family.

Execution definitions (the freeze names the measures; where it does
not state a formula, the formula used is stated here and in the results
record, fixed before any number was seen):
- Indus token: canonical_sign_id of a sign instance; instances whose
  canonical_sign_id is null carry no canonical token and are excluded
  (765 of 13,642); texts = objects with >=1 remaining instance, ordered
  by reading_order_index. This reproduces the atlas sequenced subset
  (3,033 texts / 12,877 tokens).
- Eteocypriot token: one syllabogram string in the segment surface of a
  development-labelled inscription; '?' unreadable-sign placeholders
  are excluded and counted. Texts = lines of ICS 196 (the only
  development-labelled inscription carrying a segment surface).
  Heldout-labelled records (ICS 194-195, ICS 193) are never read as
  battery input.
- Meroitic token: one character of the open_text of a distinct text
  group in the Spec 097 development-only frame-occurrence export
  (PR #929); '.' unreadable placeholders are excluded and counted;
  whitespace separates words and is not a token. Texts = the 78
  distinct group_id texts (first row per group). Scope on its face:
  nonfunerary frame-occurrence export, not the full 335-text
  development corpus.
- A2: start_share = (distinct types attested in initial position)/V;
  end_share likewise for final position; asymmetry =
  (end_share-start_share)/(end_share+start_share). Null: tokens
  shuffled within each text, 1000 reps; two-sided p on |asymmetry|
  vs the null |asymmetry| distribution.
- A3: bigram type ratio = distinct within-text bigram types / bigram
  tokens. Null: within-text shuffle, 1000 reps; two-sided p on the
  absolute deviation from the null mean.
- A4: pooled tokens shuffled once with the master seed; types counted
  at the first floor(q*N) tokens for q in {0.25,0.50,0.75,1.00}.
  Top-k coverage: token share of the k most frequent types, ties
  broken by token string.
- A5 quartiles: statistics.quantiles(n=4, method='inclusive').
- A6 duplicate share: (texts - distinct exact sequences)/texts.
- B1/B3 profile vector: the 19 components in VECTOR_KEYS below.
  Components are
  z-standardised across the three observed corpus vectors (a component
  with zero cross-corpus SD is dropped and named); distance is
  Euclidean over the retained z components. B3 uses only the A2
  sub-vector (start_share, end_share, asymmetry), z-standardised the
  same way. Significance: text-label permutation over the pooled texts
  of the pair (group sizes preserved), 1000 reps, distance recomputed
  per rep with the observed standardisation held fixed.
- B4: rarefaction without replacement from the pooled token multiset
  to the smallest corpus's token count, 1000 reps; interval = 2.5th /
  97.5th percentiles of the rarefied type counts.
- p-values: (1 + exceedances) / (1 + reps).
- RNG: random.Random("1352027-<test>-<corpus-or-pair>") per procedure,
  deterministic across runs.
"""
import csv, hashlib, json, math, random, statistics, sys
from collections import Counter, defaultdict
from pathlib import Path

MASTER_SEED = 1352027
REPS = 1000
try:
    ROOT = Path(__file__).resolve().parents[4]  # repo root (records/execution-ab/../../..)
except IndexError:
    ROOT = Path.cwd()
if not (ROOT / "glossa-corpus").exists():
    ROOT = Path.cwd()

def sha256(path):
    h = hashlib.sha256()
    with open(path, "rb") as f:
        for chunk in iter(lambda: f.read(1 << 20), b""):
            h.update(chunk)
    return h.hexdigest()

# ---------------- loaders (each returns (texts, meta)) ----------------

def load_indus():
    p_inst = ROOT / "glossa-corpus/indus/canonical/sign_instances.jsonl"
    p_obj = ROOT / "glossa-corpus/indus/canonical/objects.jsonl"
    by_obj = defaultdict(list)
    n_inst = n_excl = 0
    with open(p_inst) as f:
        for line in f:
            r = json.loads(line)
            n_inst += 1
            tok = r.get("canonical_sign_id")
            if tok is None:
                n_excl += 1
                continue
            by_obj[r["object_id"]].append((r["reading_order_index"], str(tok)))
    texts = [[t for _, t in sorted(v)] for _, v in sorted(by_obj.items())]
    meta = {"files": {str(p_obj.relative_to(ROOT)): sha256(p_obj),
                      str(p_inst.relative_to(ROOT)): sha256(p_inst)},
            "objects_in_objects_file": sum(1 for _ in open(p_obj)),
            "sign_instances": n_inst, "excluded_null_canonical": n_excl,
            "token_rule": "canonical_sign_id, ordered by reading_order_index, grouped by object_id"}
    return texts, meta

def load_eteocypriot():
    p = ROOT / "specs/096-eteocypriot-program/corpus/corpus.json"
    d = json.load(open(p))
    texts, excl, used = [], 0, []
    for ins in d["inscriptions"]:
        if ins.get("split") != "development":
            continue
        for line in ins.get("eteocypriot_lines", []):
            seq = []
            for seg in line["segments"]:
                for tok in seg:
                    if tok == "?":
                        excl += 1
                    else:
                        seq.append(tok)
            if seq:
                texts.append(seq)
                used.append(f"{ins['id']}:line{line['line']}")
    meta = {"files": {str(p.relative_to(ROOT)): sha256(p)},
            "texts_used": used, "excluded_unreadable_placeholders": excl,
            "heldout_records_not_read": ["ICS 194-195 (split=heldout)", "ICS 193 (split=heldout)"],
            "token_rule": "syllabogram strings flattened from segments, per line; '?' excluded"}
    return texts, meta

def load_meroitic():
    p = ROOT / "specs/097-meroitic-reproduction-benchmark/records/meroitic-dev-frame-occurrences-v1.csv"
    rows = list(csv.DictReader(open(p)))
    seen, texts, excl = {}, [], 0
    for r in rows:
        assert r["partition"] == "development", "non-development row in dev export"
        g = r["group_id"]
        if g in seen:
            continue
        seen[g] = r["open_text"]
    for g in sorted(seen):
        seq = []
        for ch in seen[g].replace(" ", ""):
            if ch == ".":
                excl += 1
            else:
                seq.append(ch)
        if seq:
            texts.append(seq)
    meta = {"files": {str(p.relative_to(ROOT)): sha256(p)},
            "export_rows": len(rows), "distinct_text_groups": len(seen),
            "excluded_unreadable_placeholders": excl,
            "custody_index_pin": "56a615e32eaa312f90752ca50e3fedab011c5a362c5c97aa5a2838d24fa2be91 (index defines the split; content not opened)",
            "token_rule": "characters of open_text per distinct group_id text, whitespace removed, '.' excluded",
            "scope_limit": "nonfunerary frame-occurrence export (PR #929); 78 of 335 development texts carry an open_text surface here"}
    return texts, meta

# ---------------- measures (one code path) ----------------

def pooled(texts):
    return [t for text in texts for t in text]

def entropy(counter, total):
    return -sum((c / total) * math.log2(c / total) for c in counter.values() if c)

def a_measures(texts, rng):
    toks = pooled(texts)
    N = len(toks); V = len(set(toks))
    uni = Counter(toks)
    H1 = entropy(uni, N)
    big_tokens = [(a, b) for text in texts for a, b in zip(text, text[1:])]
    big = Counter(big_tokens); nb = len(big_tokens)
    # conditional entropy H(next|prev)
    prev_tot = Counter(a for a, _ in big_tokens)
    H2 = 0.0
    for (a, b), c in big.items():
        H2 -= (c / nb) * math.log2(c / prev_tot[a]) if nb else 0.0
    # A2
    start_types = {t[0] for t in texts if t}
    end_types = {t[-1] for t in texts if t}
    ss, es = len(start_types) / V, len(end_types) / V
    asym = (es - ss) / (es + ss) if (es + ss) else 0.0
    # A3
    btr = len(big) / nb if nb else 0.0
    # A4
    order = toks[:]; rng.shuffle(order)
    types_at = {}
    for q in (0.25, 0.50, 0.75, 1.00):
        k = int(q * N)
        types_at[str(q)] = len(set(order[:k]))
    freq = sorted(uni.items(), key=lambda kv: (-kv[1], kv[0]))
    cov = {f"top{k}": sum(c for _, c in freq[:k]) / N for k in (10, 20)}
    # A5
    lens = [len(t) for t in texts]
    if len(lens) >= 2:
        q1, _, q3 = statistics.quantiles(lens, n=4, method="inclusive")
        iqr = q3 - q1
    else:
        iqr = 0.0
    # A6
    rep_text = sum(1 for t in texts if len(set(t)) < len(t)) / len(texts)
    adj_tot = sum(len(t) - 1 for t in texts if len(t) > 1)
    adj_rep = (sum(1 for t in texts for a, b in zip(t, t[1:]) if a == b) / adj_tot) if adj_tot else 0.0
    dup = (len(texts) - len({tuple(t) for t in texts})) / len(texts)
    return {
        "n_texts": len(texts), "n_tokens": N, "n_types": V,
        "A1": {"H1_bits": H1, "H2_bits": H2, "H2_over_H1": (H2 / H1) if H1 else None},
        "A2": {"start_share": ss, "end_share": es, "asymmetry": asym,
               "start_types": len(start_types), "end_types": len(end_types)},
        "A3": {"bigram_type_ratio": btr, "bigram_types": len(big), "bigram_tokens": nb},
        "A4": {"types_at_fraction": types_at, "coverage": cov},
        "A5": {"mean": statistics.mean(lens), "median": statistics.median(lens),
               "IQR": iqr, "length1_share": sum(1 for x in lens if x == 1) / len(lens)},
        "A6": {"repeated_sign_text_share": rep_text, "adjacent_repeat_share": adj_rep,
               "exact_duplicate_text_share": dup},
    }

def shuffled_within(texts, rng):
    out = []
    for t in texts:
        s = t[:]; rng.shuffle(s); out.append(s)
    return out

def perm_p(obs, null, mode):
    if mode == "abs":
        ex = sum(1 for x in null if abs(x) >= abs(obs))
    else:  # deviation from null mean
        m = statistics.mean(null)
        ex = sum(1 for x in null if abs(x - m) >= abs(obs - m))
    return (1 + ex) / (1 + len(null))

VECTOR_KEYS = ["H1", "H2", "H2_over_H1", "start_share", "end_share", "asymmetry",
               "bigram_type_ratio", "types25_over_V", "types50_over_V", "types75_over_V",
               "top10_coverage", "top20_coverage", "mean_len", "median_len", "IQR",
               "len1_share", "repeated_text_share", "adjacent_repeat_share", "duplicate_text_share"]

def vector(m):
    return [m["A1"]["H1_bits"], m["A1"]["H2_bits"], m["A1"]["H2_over_H1"],
            m["A2"]["start_share"], m["A2"]["end_share"], m["A2"]["asymmetry"],
            m["A3"]["bigram_type_ratio"],
            m["A4"]["types_at_fraction"]["0.25"] / m["n_types"],
            m["A4"]["types_at_fraction"]["0.5"] / m["n_types"],
            m["A4"]["types_at_fraction"]["0.75"] / m["n_types"],
            m["A4"]["coverage"]["top10"], m["A4"]["coverage"]["top20"],
            m["A5"]["mean"], m["A5"]["median"], m["A5"]["IQR"], m["A5"]["length1_share"],
            m["A6"]["repeated_sign_text_share"], m["A6"]["adjacent_repeat_share"],
            m["A6"]["exact_duplicate_text_share"]]

def main():
    loaders = [("indus", load_indus), ("eteocypriot_dev", load_eteocypriot), ("meroitic_dev", load_meroitic)]
    corpora, metas, A = {}, {}, {}
    for name, fn in loaders:
        texts, meta = fn()
        corpora[name] = texts; metas[name] = meta
        A[name] = a_measures(texts, random.Random(f"{MASTER_SEED}-A4-{name}"))
    results = {"master_seed": MASTER_SEED, "reps": REPS,
               "bar": "p < 0.01 two-sided, Bonferroni within family across administered tests",
               "surfaces": metas, "battery_A": A, "tests": {}}
    # A2 / A3 permutation tests
    for name, texts in corpora.items():
        for test, key, mode in (("A2", "asymmetry", "abs"), ("A3", "bigram_ratio", "dev")):
            rng = random.Random(f"{MASTER_SEED}-{test}-{name}")
            null = []
            for _ in range(REPS):
                st = shuffled_within(texts, rng)
                mm = a_measures(st, random.Random(f"{MASTER_SEED}-A4-{name}"))
                null.append(mm["A2"]["asymmetry"] if test == "A2" else mm["A3"]["bigram_type_ratio"])
            obs = A[name]["A2"]["asymmetry"] if test == "A2" else A[name]["A3"]["bigram_type_ratio"]
            results["tests"][f"{test}:{name}"] = {
                "observed": obs, "null_mean": statistics.mean(null),
                "null_sd": statistics.pstdev(null), "p_two_sided": perm_p(obs, null, mode)}
    # Bonferroni bars
    nA = 6  # A2 x3 + A3 x3 administered in Battery A
    barA = 0.01 / nA
    for k, v in results["tests"].items():
        v["bonferroni_bar"] = barA
        v["verdict"] = "SUPPORTED" if v["p_two_sided"] < barA else "NOT SUPPORTED"
    # Battery B vectors / standardisation
    vecs = {n: vector(A[n]) for n in corpora}
    means, sds, dropped = [], [], []
    for i, k in enumerate(VECTOR_KEYS):
        col = [vecs[n][i] for n in corpora]
        mu, sd = statistics.mean(col), statistics.pstdev(col)
        means.append(mu); sds.append(sd)
        if sd == 0:
            dropped.append(k)
    keep = [i for i in range(len(VECTOR_KEYS)) if sds[i] > 0]
    def dist(v1, v2, idxs):
        return math.sqrt(sum(((v1[i] - v2[i]) / sds[i]) ** 2 for i in idxs))
    names = list(corpora)
    pairs = [(names[i], names[j]) for i in range(3) for j in range(i + 1, 3)]
    b_tests = {}
    for x, y in pairs:
        for test, idxs in (("B1", keep), ("B3", [VECTOR_KEYS.index(k) for k in ("start_share", "end_share", "asymmetry")])):
            obs = dist(vecs[x], vecs[y], idxs)
            rng = random.Random(f"{MASTER_SEED}-{test}-{x}-{y}")
            pool_texts = corpora[x] + corpora[y]
            nx = len(corpora[x])
            null = []
            for _ in range(REPS):
                idx = list(range(len(pool_texts))); rng.shuffle(idx)
                gx = [pool_texts[i] for i in idx[:nx]]; gy = [pool_texts[i] for i in idx[nx:]]
                vx = vector(a_measures(gx, random.Random(f"{MASTER_SEED}-A4-{x}")))
                vy = vector(a_measures(gy, random.Random(f"{MASTER_SEED}-A4-{y}")))
                null.append(dist(vx, vy, idxs))
            p = perm_p(obs, null, "abs")
            b_tests[f"{test}:{x}__{y}"] = {"distance": obs, "null_mean": statistics.mean(null),
                                           "p_two_sided": p}
    barB = 0.01 / 6  # B1 x3 + B3 x3
    for v in b_tests.values():
        v["bonferroni_bar"] = barB
        v["verdict"] = "SUPPORTED" if v["p_two_sided"] < barB else "NOT SUPPORTED"
    results["battery_B"] = {"vector_keys": VECTOR_KEYS, "dropped_zero_sd_components": dropped,
                            "vectors": vecs, "tests": b_tests,
                            "B2": {f"{x}__{y}": {"verdict": "NOT ADMINISTERED",
                                                "gate": "no held geometric/vector shape representation with a stated metric exists for either inventory (census item 15 / crosswalks carry IDs + iconic glosses only); freeze B2 data gate"}
                                   for x, y in pairs}}
    # B4 rarefaction
    n_small = min(A[n]["n_tokens"] for n in corpora)
    b4 = {"rarefy_to_tokens": n_small, "smallest_corpus": min(corpora, key=lambda n: A[n]["n_tokens"]), "per_corpus": {}}
    for name, texts in corpora.items():
        toks = pooled(texts)
        rng = random.Random(f"{MASTER_SEED}-B4-{name}")
        counts = [len(set(rng.sample(toks, n_small))) for _ in range(REPS)]
        counts.sort()
        b4["per_corpus"][name] = {"mean_rarefied_types": statistics.mean(counts),
                                  "interval_2.5_97.5": [counts[int(0.025 * REPS)], counts[int(0.975 * REPS) - 1]],
                                  "observed_types_at_full_corpus": A[name]["n_types"]}
    results["battery_B"]["B4"] = b4
    out = Path(__file__).with_name("battery-ab-results.json")
    out.write_text(json.dumps(results, indent=1, sort_keys=True))
    print(json.dumps({"surfaces": {n: {"texts": A[n]["n_texts"], "tokens": A[n]["n_tokens"], "types": A[n]["n_types"]} for n in A},
                      "A_tests": results["tests"], "B_tests": b_tests, "B4": b4}, indent=1))

if __name__ == "__main__":
    main()
