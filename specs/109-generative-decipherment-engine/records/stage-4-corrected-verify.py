#!/usr/bin/env python3
"""Spec 109 Stage 4 — CORRECTED preflight verification.

Independent verification of the corrected preflight
registered at
records/stage-4-corrected-preflight-registration-2026-11-28.md,
implemented independently of both the original harness
and the corrected harness: the derivation tables are
re-entered from the freeze, the alignment is computed
by substring enumeration, the synthetic corpora are
rebuilt from their seeds by this script's own builder,
and the derangements are constructed by this script's
own rejection sampling under the registered rule. Every
figure of the corrected preflight is recomputed; the
harness's filed mappings are verified to be true
derangements; a disagreement is a STOP (exit nonzero).

What this script does NOT do: it does not re-run or
re-verify the ranking. The ranking is outside this
study's scope (registration section 3); RANKING NULL
stands on the original records and Round Q's
reproduction of its null.

Usage: stage-4-corrected-verify.py <spec109_dir>
       <corrected_custody_dir> <original_custody_dir>
Exit 0 iff every check passes. Prints one line per
check with a running count (timestamped progress).
"""
import hashlib
import json
import os
import random
import sys
import time
import unicodedata

CHECKS = []


def check(name, ok, detail=""):
    CHECKS.append((name, bool(ok)))
    print(f"[{time.strftime('%Y-%m-%dT%H:%M:%SZ', time.gmtime())}] "
          f"check {len(CHECKS)}: {name} -> "
          f"{'PASS' if ok else 'FAIL'} {detail}", flush=True)
    return ok


def sha(b):
    return hashlib.sha256(b).hexdigest()


# ---------- independent derivation (freeze tables) ----------

VOWEL = {"α": "a", "ε": "e", "η": "e", "ι": "i",
         "ο": "o", "υ": "u", "ω": "o"}
CONS = {"β": "p", "γ": "k", "δ": "t", "ζ": "s",
        "θ": "t", "κ": "k", "λ": "l", "μ": "m",
        "ν": "n", "π": "p", "ρ": "r", "σ": "s",
        "τ": "t", "φ": "p", "χ": "k"}


def derive(word):
    decomposed = unicodedata.normalize("NFD", word)
    base = "".join(c for c in decomposed
                   if not unicodedata.combining(c))
    base = base.lower().replace("ς", "σ")
    units = []
    for c in base:
        if c in VOWEL:
            units.append(("v", VOWEL[c]))
        elif c == "ξ":
            units.append(("c", "k"))
            units.append(("c", "s"))
        elif c in CONS:
            units.append(("c", CONS[c]))
        else:
            raise ValueError(f"unhandled letter {c!r}")
    out = []
    prev_vowel = "a"
    i = 0
    while i < len(units):
        kind, val = units[i]
        if kind == "v":
            out.append(val)
            prev_vowel = val
            i += 1
        elif i + 1 < len(units) and units[i + 1][0] == "v":
            out.append(val + units[i + 1][1])
            prev_vowel = units[i + 1][1]
            i += 2
        else:
            out.append(val + prev_vowel)
            i += 1
    return out


# ---------- independent alignment (substring scan) ----------

def align(a, b):
    for L in range(min(len(a), len(b)), 0, -1):
        for i in range(len(a) - L + 1):
            for j in range(len(b) - L + 1):
                if a[i:i + L] == b[j:j + L]:
                    return L, i, j
    return 0, 0, 0


def pairings(variant, ds, segs, positions):
    if variant == "A1":
        return {n: positions[n] for n in range(len(ds))}
    if variant == "A2":
        out = {}
        for n, d in enumerate(ds):
            best = max(range(len(segs)),
                       key=lambda s: (align(d, segs[s])[0], -s))
            out[n] = best
        return out
    if variant == "J":
        best_key, best = None, None
        for s1 in range(len(segs)):
            for s2 in range(len(segs)):
                if s1 == s2:
                    continue
                tot = align(ds[0], segs[s1])[0] + align(ds[1], segs[s2])[0]
                key = (tot, -s1, -s2)
                if best_key is None or key > best_key:
                    best_key, best = key, {0: s1, 1: s2}
        return best
    raise ValueError(variant)


def map_endings(prs, ds, segs):
    m, conf, ends = {}, set(), set()
    for n, s in prs.items():
        seg, d = segs[s], ds[n]
        L, i, j = align(d, seg)
        for k in range(L):
            sign, val = seg[j + k], d[i + k]
            if sign in m and m[sign] != val:
                conf.add(sign)
            else:
                m[sign] = val
        ends.add(tuple(seg[j + L:]) if j + L < len(seg)
                 else (seg[-1],))
    for c in conf:
        m.pop(c, None)
    return m, sorted(conf), sorted(ends)


def k1(ends, forms):
    return sum(1 for f in forms
               if any(tuple(f[-len(e):]) == tuple(e) for e in ends))


def k2(m, toks):
    return sum(1 for t in toks if t in m) / len(toks)


def generate(segs, ds, positions, forms, toks):
    vs = {}
    for v in ("A1", "A2", "J"):
        p = pairings(v, ds, segs, positions)
        m, conf, ends = map_endings(p, ds, segs)
        vs[v] = {"pairings": {str(n): s + 1 for n, s in p.items()},
                 "anchored_map": m, "conflicts_excluded": conf,
                 "implied_endings": [list(e) for e in ends],
                 "key1": k1(ends, forms), "key2": k2(m, toks)}
    order = sorted(vs, key=lambda v: (-vs[v]["key1"], -vs[v]["key2"],
                                      ("A1", "A2", "J").index(v)))
    return vs, order


# ---------- independent synthetic builder ----------

SYNTH_LABELS = [
    "a", "e", "i", "o", "u",
    "ka", "ke", "ki", "ko", "la", "le", "li", "lo", "lu",
    "ma", "me", "mi", "mo", "na", "ne", "ni", "no", "nu",
    "ra", "re", "ri", "ro", "sa", "se", "si", "so",
    "ta", "te", "ti", "to",
]
SEGMENT_SKELETON = [2, 3, 5, 4, 3, 6, 9, 7, 7, 2, 5]


def try_build(rng):
    labels = SYNTH_LABELS[:]
    rng.shuffle(labels)
    it = iter(labels)
    take = lambda n: [next(it) for _ in range(n)]
    A = take(4)
    d1x = take(1)[0]
    d2a, d2b, d2c = take(3)
    tail_a = take(2)
    tail_b = take(3)
    tail_c = take(2)
    prefix7 = take(4)
    F = take(8)
    d1 = A + [d1x]
    d2 = d1 + [d2a, d2b, d2c]
    s6 = A + tail_a
    s7 = prefix7 + [d1x, d2a] + tail_b
    segs = [None] * 11
    segs[0] = [F[0], A[1]]
    segs[1] = [A[2], F[1], A[3]]
    segs[2] = [A[0], F[2], A[1], F[3], A[2]]
    segs[3] = [tail_c[0], tail_c[1], A[0], A[3]]
    segs[4] = [A[2], F[4], A[0]]
    segs[5] = s6
    segs[6] = s7
    segs[7] = [A[1], F[5], A[2], F[6], A[3], F[7], A[0]]
    segs[8] = [d1x, d2a, F[0], F[1], d1x, d2a, F[2]]
    segs[9] = [A[1], A[3]]
    segs[10] = [d1x, d2a, F[3], d1x, d2a]
    if [len(s) for s in segs] != SEGMENT_SKELETON:
        return None
    if align(d1, s6)[0] != 4 or align(d2, s6)[0] != 4:
        return None
    if align(d2, s7)[0] != 2 or align(d1, s7)[0] > 2:
        return None
    tokens = [t for s in segs for t in s]
    planted_anchored = set(A) | {d1x, d2a}
    for s in planted_anchored:
        if tokens.count(s) < 5:
            return None
    for idx, seg in enumerate(segs):
        if idx in (5, 6):
            continue
        if align(d1, seg)[0] > 2 or align(d2, seg)[0] > 2:
            return None
    p_j = pairings("J", [d1, d2], segs, [4, 5])
    if (p_j[0], p_j[1]) != (5, 6):
        return None
    distinct = set(tokens)
    singletons = sum(1 for s in distinct if tokens.count(s) == 1)
    form_stems = [segs[0], segs[1][:2], segs[4], segs[9],
                  segs[2][:3], segs[3][:2], segs[7][:3], segs[10][:2]]
    form_finals = [tail_a, tail_a, tail_a, tail_b, tail_b,
                   tail_c, tail_c, []]
    forms = [list(st) + list(fin)
             for st, fin in zip(form_stems, form_finals)]
    return {
        "segments": segs,
        "D": [d1, d2],
        "name_positions": [4, 5],
        "heldout_forms": forms,
        "planted_anchored": sorted(planted_anchored),
        "planted_pairings": {"0": 6, "1": 7},
        "census": {
            "tokens": len(tokens),
            "distinct_marks": len(distinct),
            "singletons": singletons,
        },
    }


def build_synthetic(seed_string):
    attempt = 0
    while True:
        suffix = "" if attempt == 0 else f"-try{attempt}"
        seed_int = int(sha((seed_string + suffix).encode())[:16], 16)
        rng = random.Random(seed_int)
        built = try_build(rng)
        if built is not None:
            built["seed_string"] = seed_string + suffix
            built["attempts"] = attempt + 1
            return built
        attempt += 1
        if attempt > 40:
            raise RuntimeError("synthetic admission exhausted")


def independent_derangement(seed_string):
    """The registered rule, constructed independently:
    successive shuffles from the one seeded stream until
    zero fixed points. Returns (mapping, draws)."""
    rng = random.Random(int(sha(
        (seed_string + "-shuffle").encode())[:16], 16))
    draws = 0
    while True:
        perm = SYNTH_LABELS[:]
        rng.shuffle(perm)
        draws += 1
        mapping = dict(zip(SYNTH_LABELS, perm))
        if all(mapping[s] != s for s in SYNTH_LABELS):
            return mapping, draws
        if draws > 10000:
            raise RuntimeError("derangement sampling exhausted")


def recovery_of(candidate_map, planted):
    return sum(1 for s in planted
               if candidate_map.get(s) == s) / len(planted)


SCAN_PHRASES = [
    "all checks passed", "is licensed", "are licensed",
    "licensed for", "licence", "OD-O-2 is resolved",
    "OD-O-2 resolved", "resolves OD-O-2",
    "presumes OD-O-2", "presuming OD-O-2",
    "OD-O-2 is settled",
]


def main():
    spec_dir, custody, orig_custody = sys.argv[1], sys.argv[2], sys.argv[3]
    records = os.path.join(spec_dir, "records")
    corpus_path = os.path.join(
        spec_dir, "..", "096-eteocypriot-program", "corpus",
        "corpus.json")
    corpus_raw = open(corpus_path, "rb").read()
    check("corpus pin", sha(corpus_raw) ==
          "2954283d6250803d25c98679174e2e534cb7a2c11e57b10711f9873198d23597")
    check("freeze pin", sha(open(os.path.join(
        records, "stage-4-freeze-2026-11-27.md"), "rb").read()) ==
        "80ec9c9f5cdd0a3f362d1c2679277ec967f899d2fea541e3e5769d0c36d216dd")
    check("original harness pin", sha(open(os.path.join(
        records, "stage-4-harness.py"), "rb").read()) ==
        "c9776d3e88bf86a127b8f7b863086b9dbfd386575e6dc513ddb1508210d44a53")
    check("registration pin", sha(open(os.path.join(
        records,
        "stage-4-corrected-preflight-registration-2026-11-28.md"),
        "rb").read()) ==
        "9a583551ca0daad23bf7e25399938c4c438b5a5fced37c072b76349fb62f7dc9")

    raw = json.load(open(os.path.join(
        custody, "stage-4-corrected-raw-output-2026-11-28.json")))
    check("raw output corrected harness pin", sha(open(os.path.join(
        records, "stage-4-corrected-harness.py"), "rb").read()) ==
        raw["corrected_harness_sha256"])

    # ---- clause N, recomputed independently ----
    corpus = json.loads(corpus_raw.decode("utf-8"))
    ics = [x for x in corpus["inscriptions"] if x["id"] == "ICS196"][0]
    segs = [[t.strip("[]") for t in s]
            for line in ics["eteocypriot_lines"]
            for s in line["segments"]]
    words = []
    for line in ics["greek_side"]["lines"]:
        words += line.split()
    ds = [derive(words[4]), derive(words[5])]
    nchecks = {}
    nchecks["D_name1"] = ds[0] == ["a", "ri", "si", "to", "na"]
    nchecks["D_name2"] = ds[1] == ["a", "ri", "si", "to", "na",
                                   "ka", "to", "so"]
    nchecks["LCCS_name1_seg6"] = align(ds[0], segs[5])[0] == 4
    nchecks["LCCS_name2_seg6"] = align(ds[1], segs[5])[0] == 4
    nchecks["LCCS_name2_seg7"] = align(ds[1], segs[6])[0] == 2
    pa1 = pairings("A1", ds, segs, [4, 5])
    nchecks["A1_pairings"] = (pa1[0] + 1, pa1[1] + 1) == (5, 6)
    pa2 = pairings("A2", ds, segs, [4, 5])
    nchecks["A2_pairings"] = (pa2[0] + 1, pa2[1] + 1) == (6, 6)
    pj = pairings("J", ds, segs, [4, 5])
    joint = align(ds[0], segs[pj[0]])[0] + align(ds[1], segs[pj[1]])[0]
    nchecks["J_pairings"] = (pj[0] + 1, pj[1] + 1) == (6, 7)
    nchecks["joint_optimum_6"] = joint == 6
    check("clause N recomputes 9/9 exact",
          nchecks == raw["clause_N"]["checks"] and all(nchecks.values()),
          f"recomputed={sum(nchecks.values())}/9 "
          f"filed={sum(raw['clause_N']['checks'].values())}/9")

    # ---- clause S, recomputed independently ----
    recs, shufs = [], []
    for n in range(1, 6):
        seed_string = f"spec109-s4-synth-{n}"
        built = build_synthetic(seed_string)
        filed_rep = raw["clause_S"]["reps"][n - 1]
        custody_corpus = json.load(open(os.path.join(
            custody, f"synth-{n}.json")))
        check(f"rep {n} corpus rebuild equals custody corpus",
              built == custody_corpus)
        orig_corpus = json.load(open(os.path.join(
            orig_custody, f"synth-{n}.json")))
        check(f"rep {n} corpus equals the original preflight's corpus",
              built == orig_corpus)
        check(f"rep {n} corpus equals the harness's filed corpus",
              built == filed_rep["corpus"])
        stoks = [t for s in built["segments"] for t in s]
        svs, sorder = generate(built["segments"], built["D"],
                               built["name_positions"],
                               built["heldout_forms"], stoks)
        planted = built["planted_anchored"]
        rec = recovery_of(svs[sorder[0]]["anchored_map"], planted)
        recs.append(rec)
        check(f"rep {n} right recovery recomputes",
              rec == filed_rep["recovery"] and sorder[0] ==
              filed_rep["top_variant"],
              f"recomputed={rec} filed={filed_rep['recovery']}")
        # the corrected control, constructed independently
        mapping, draws = independent_derangement(seed_string)
        check(f"rep {n} independent derangement equals filed mapping",
              mapping == filed_rep["shuffle_mapping"],
              f"draws recomputed={draws} filed={filed_rep['shuffle_draws']}")
        check(f"rep {n} draw count recomputes",
              draws == filed_rep["shuffle_draws"])
        fps = [s for s in SYNTH_LABELS if mapping[s] == s]
        check(f"rep {n} filed mapping is a TRUE derangement "
              f"(zero fixed points, machine-checked)",
              fps == [] and filed_rep["shuffle_fixed_points"] == [],
              f"fixed_points={fps}")
        d_shuf = [[mapping[x] for x in d] for d in built["D"]]
        svs_s, sorder_s = generate(built["segments"], d_shuf,
                                   built["name_positions"],
                                   built["heldout_forms"], stoks)
        rec_s = recovery_of(svs_s[sorder_s[0]]["anchored_map"], planted)
        shufs.append(rec_s)
        check(f"rep {n} shuffle recovery recomputes",
              rec_s == filed_rep["shuffle_recovery"] and
              sorder_s[0] == filed_rep["shuffle_top_variant"],
              f"recomputed={rec_s} filed={filed_rep['shuffle_recovery']}")
    med_rec = sorted(recs)[2]
    med_shuf = sorted(shufs)[2]
    check("clause S medians recompute",
          med_rec == raw["clause_S"]["median_recovery"] and
          med_shuf == raw["clause_S"]["median_shuffle_recovery"],
          f"right={med_rec} shuffle={med_shuf}")
    check("clause S floors (registered, unmoved)",
          med_rec >= 0.80 and med_shuf < 0.5 * med_rec,
          f"floor 0.80; bound {0.5 * med_rec}")
    outcome = bool(all(nchecks.values()) and med_rec >= 0.80
                   and med_shuf < 0.5 * med_rec)
    check("outcome is the mechanical consequence of the "
          "recomputed figures",
          outcome == raw["preflight_passed"],
          f"recomputed outcome={outcome} filed={raw['preflight_passed']}")
    check("no ranking in the corrected raw output (scope limit)",
          "real" not in raw and "null" not in raw and
          "verdict" not in raw)

    # language scan over this study's own records
    hits = []
    for fn in sorted(os.listdir(records)):
        if fn.startswith("stage-4-corrected-") and fn.endswith(".md"):
            text = open(os.path.join(records, fn)).read()
            for phrase in SCAN_PHRASES:
                if phrase in text:
                    hits.append((fn, phrase))
    check("language scan zero hits", hits == [], f"hits={hits}")

    n_pass = sum(1 for _, ok in CHECKS if ok)
    print(f"verification: {n_pass}/{len(CHECKS)} checks PASS")
    return 0 if n_pass == len(CHECKS) else 1


if __name__ == "__main__":
    sys.exit(main())
