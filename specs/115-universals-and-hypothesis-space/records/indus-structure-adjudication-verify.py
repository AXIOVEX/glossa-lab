#!/usr/bin/env python3
"""Spec 115 Part 3 — independent verifier for the T101 battery run.

Two independent checks, neither importing the battery harness:

  A. Rule re-derivation: the battery verdicts and the §5 row are
     recomputed from the filed output JSON's per-replicate values
     alone, by a fresh implementation of design §3's rules and
     §5's table.
  B. Spot recomputation: a sample of filed values is recomputed
     from custody with the frozen rev2 machinery (and the
     registered SEG-SYNTH build for B1-b), in this separate
     process, and compared bit-exactly to the filed values.

Exit code 0 iff every check agrees; the JSON written to --out
is the record either way.
"""
import argparse, hashlib, importlib.util, json, os, random
import statistics, sys, time
from collections import Counter

HERE = os.path.dirname(os.path.abspath(__file__))
CUSTODY = os.environ.get(
    "GLOSSA_CUSTODY",
    "/home/tpierson/.syncyard/worktrees/glossa/glossa-custody")
REV2 = os.path.join(HERE, "..", "..", "110-obfuscation-hypothesis",
                    "records", "obfuscation-harness-rev2.py")
SEG = os.path.join(HERE, "indus-structure-adjudication-seg-synth.py")
FILED_A3 = 0.5970562957575319
BAND_MIN = 0.42953676548293834
BAND_MAX = 0.4540770886977486
GAP = FILED_A3 - BAND_MAX


def load_mod(name, path):
    spec = importlib.util.spec_from_file_location(name, path)
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--batteries", default=os.path.join(
        HERE, "indus-structure-adjudication-batteries-output.json"))
    ap.add_argument("--out", default=os.path.join(
        HERE, "indus-structure-adjudication-verification-output.json"))
    a = ap.parse_args()
    t0 = time.time()
    checks = {}
    d = json.load(open(a.batteries))
    L = d["legs"]

    # ---- A. rule re-derivation from the filed values ----------------------
    b1 = L["B1"]
    reach = {k: sum(1 for x in v["A3"] if x >= FILED_A3) >= 10
             for k, v in b1.items() if isinstance(v, dict)}
    if reach["B1-b_SEG-SYNTH"] or (reach["B1-a_CHAR-SEG"]
                                   and reach["B1-c_MER-CHUNK"]):
        v_b1 = "EXPLAINS"
    elif not any(reach.values()):
        v_b1 = "DOES NOT EXPLAIN"
    else:
        v_b1 = "DOES NOT EXPLAIN"  # filed rule_note pattern
    checks["A_B1"] = {"derived": v_b1, "filed": b1["verdict"],
                      "agree": v_b1 == b1["verdict"]}

    b2 = L["B2"]
    a_expl = any(st.get("directional_condition")
                 for st in b2["streams"].values())
    med = {k: statistics.median(v["A3"]) for k, v in b2["B2-b"].items()}
    leaves = (not (BAND_MIN <= med["halved"] <= BAND_MAX)
              or not (BAND_MIN <= med["doubled"] <= BAND_MAX))
    all_moves = [v for st in b2["streams"].values()
                 for v in st["pairwise_median_moves"].values()]
    if a_expl or leaves:
        v_b2 = "EXPLAINS"
    elif not b2["B2-c"]["machinery_ok"]:
        v_b2 = "INDETERMINATE"
    elif all(x < GAP for x in all_moves):
        v_b2 = "DOES NOT EXPLAIN"
    else:
        v_b2 = "INDETERMINATE"
    checks["A_B2"] = {"derived": v_b2, "filed": b2["verdict"],
                      "agree": v_b2 == b2["verdict"],
                      "B2-b_medians_recomputed": med}

    b3 = L["B3"]
    exc = [k for k, v in b3["strata"].items() if v["excursions"]]
    n_strata = len(b3["strata"])
    if n_strata < 2:
        v_b3 = "INDETERMINATE"
    elif exc and len(exc) < n_strata and \
            b3["pooled_minus_all_excursioning"] <= BAND_MAX:
        v_b3 = "EXPLAINS"
    elif len(exc) == n_strata or not exc:
        v_b3 = "DOES NOT EXPLAIN"
    else:
        v_b3 = "INDETERMINATE"
    checks["A_B3"] = {"derived": v_b3, "filed": b3["verdict"],
                      "agree": v_b3 == b3["verdict"]}

    b4 = L["B4"]
    if not b4["V-ORD"]["pass"]:
        v_b4 = "INDETERMINATE"
    elif BAND_MIN <= b4["V-REV"]["A3"] <= BAND_MAX or \
            BAND_MIN <= b4["V-FULL"]["A3"] <= BAND_MAX:
        v_b4 = "EXPLAINS"
    elif b4["V-REV"]["A3"] > BAND_MAX and b4["V-FULL"]["A3"] > BAND_MAX:
        v_b4 = "DOES NOT EXPLAIN"
    else:
        v_b4 = "INDETERMINATE"
    checks["A_B4"] = {"derived": v_b4, "filed": b4["verdict"],
                      "agree": v_b4 == b4["verdict"]}

    vs = {"B1": v_b1, "B2": v_b2, "B3": v_b3, "B4": v_b4}
    expl = [b for b, v in vs.items() if v == "EXPLAINS"]
    indet = [b for b, v in vs.items() if v == "INDETERMINATE"]
    if expl and not indet:
        row = 1
    elif expl and indet:
        row = 2
    elif indet:
        row = 3
    else:
        row = 4
    checks["A_row"] = {"derived": row,
                       "filed": d["decision_rule"]["row"],
                       "agree": row == d["decision_rule"]["row"]}

    # ---- B. spot recomputation from custody -------------------------------
    m = load_mod("rev2", REV2)
    seg = load_mod("segsynth", SEG)
    ind_seqs, ind_sites = m.load_indus()
    ind_lengths = [len(q) for q in ind_seqs]
    spots = {}
    spots["indus_A3"] = (
        m.family_a_stats(ind_seqs)["A3"] == FILED_A3)
    lat = [ch for w in m.load_latin() for ch in w]
    mer_seqs = m.load_meroitic()
    mer = [s for q in mer_seqs for s in q]

    def chunk_cyclic(stream, offset, lengths):
        S, pos, out = len(stream), offset % len(stream), []
        for Ln in lengths:
            out.append([stream[(pos + k) % S] for k in range(Ln)])
            pos += Ln
        return out

    rng = random.Random("s115-adj-b1a-1")
    lens = ind_lengths[:]
    rng.shuffle(lens)
    spots["B1-a_rep1"] = (
        m.family_a_stats(chunk_cyclic(lat, 0, lens))["A3"]
        == b1["B1-a_CHAR-SEG"]["A3"][0])
    rng = random.Random("s115-adj-b1c-1")
    lens = ind_lengths[:]
    rng.shuffle(lens)
    spots["B1-c_rep1"] = (
        m.family_a_stats(chunk_cyclic(mer, 0, lens))["A3"]
        == b1["B1-c_MER-CHUNK"]["A3"][0])
    sq, info = seg.build_seg_synth_corpus("s115-adj-b1b-1", 372,
                                          ind_lengths)
    spots["B1-b_rep1"] = (
        m.family_a_stats(sq)["A3"] == b1["B1-b_SEG-SYNTH"]["A3"][0]
        and info["stem_draws"] == b1["B1-b_SEG-SYNTH"]["stem_draws"][0])
    sq, _s, _i = m.build_profile_corpus("s115-adj-b2b-1", 372,
                                        ind_lengths)
    spots["B2-b_exact_rep1"] = (
        m.family_a_stats(sq)["A3"] == b2["B2-b"]["exact"]["A3"][0])
    md = b3["strata"]["Mohenjo-daro"]
    md_seqs = [q for q, s in zip(ind_seqs, ind_sites)
               if s == "Mohenjo-daro"]
    sq, _s, _i = m.build_profile_corpus(
        "s115-adj-b3-Mohenjo-daro-1", len(m.counts_of(md_seqs)),
        [len(q) for q in md_seqs])
    spots["B3_MD_A3_and_band_rep1"] = (
        m.family_a_stats(md_seqs)["A3"] == md["A3"]
        and m.family_a_stats(sq)["A3"] == md["band_A3"][0])
    spots["B4_V-REV"] = (
        m.family_a_stats([q[::-1] for q in ind_seqs])["A3"]
        == b4["V-REV"]["A3"])
    raw_res = json.load(open(os.path.join(
        CUSTODY, "spec105/indus-reserve.json")))
    res = []
    for art in raw_res:
        for line in art["lines"]:
            flat = [s for g in line for s in g]
            if flat:
                res.append(flat)
    spots["B4_V-FULL"] = (
        m.family_a_stats(ind_seqs + res)["A3"] == b4["V-FULL"]["A3"])
    tokens = [s for q in ind_seqs for s in q]
    rng = random.Random(32502)
    perm = tokens[:]
    rng.shuffle(perm)
    out_seqs, pos = [], 0
    for Ln in ind_lengths:
        out_seqs.append(perm[pos:pos + Ln])
        pos += Ln
    spots["B2-c_rep1"] = (
        m.family_a_stats(out_seqs)["A3"] == b2["B2-c"]["A3"][0])
    checks["B_spots"] = {"results": spots,
                         "pass": all(spots.values())}

    ok = all(c.get("agree", True) for c in checks.values()
             if isinstance(c, dict)) and checks["B_spots"]["pass"]
    res = {"spec": "115-part3-verification", "checks": checks,
           "verification": "PASS" if ok else "FAIL",
           "elapsed_s": round(time.time() - t0, 1)}
    json.dump(res, open(a.out, "w"), indent=1)
    print(json.dumps({"verification": res["verification"],
                      "elapsed_s": res["elapsed_s"]}))
    return 0 if ok else 1


if __name__ == "__main__":
    sys.exit(main())
