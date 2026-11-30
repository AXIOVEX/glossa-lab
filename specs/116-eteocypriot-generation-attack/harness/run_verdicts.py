#!/usr/bin/env python3
"""Spec 116 preflight verdicts (execution 2026-11-30).

Reads the raw per-cell outputs of run_preflight.py and applies the frozen
bars of spec.md 6.5 exactly as registered: per cell, identification
>= 18/20, median recovery >= 0.80, strict separation (minimum true-
replicate statistic strictly greater than the maximum false-positive
statistic), with the registered symmetric forms for cells 12 and 13; then
the cross-family hallucination guard of section 6.3 (a family fails the
guard if its search attributes more than 2 of the 20 planted isolate
controls at or above its own admission line). Writes verdicts.json.
Payload exit code 0 iff every input file is complete (13 cells x 40 rows,
guard x 20 rows); verdicts themselves are data, not exit status.
"""
import json
import os
import statistics
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(os.path.dirname(HERE), "records",
                   "execution-outputs-2026-11-30")

ID_BAR = 18
REC_BAR = 0.80


def load(name):
    with open(os.path.join(OUT, name)) as fh:
        return json.load(fh)


def fit_cell(rows):
    true = [r for r in rows if r["kind"] == "true"]
    fp = [r for r in rows if r["kind"] == "fp"]
    assert len(true) == 20 and len(fp) == 20, (len(true), len(fp))
    ident = sum(1 for r in true if r["top_scheme"] == r["true_scheme"])
    recs = [r["top_accuracy"] for r in true]
    min_true = min(r["top_fit"] for r in true)
    max_fp = max(r["top_fit"] for r in fp)
    v = {"identification": ident, "identification_pass": ident >= ID_BAR,
         "median_recovery": round(statistics.median(recs), 4),
         "recovery_pass": statistics.median(recs) >= REC_BAR,
         "min_true_fit": min_true, "max_fp_fit": max_fp,
         "separation_margin": round(min_true - max_fp, 4),
         "separation_pass": min_true > max_fp,
         "admission_line": min_true}
    v["cell_pass"] = (v["identification_pass"] and v["recovery_pass"]
                      and v["separation_pass"])
    return v


def cell1(rows):
    true = [r for r in rows if r["kind"] == "true"]
    fp = [r for r in rows if r["kind"] == "fp"]
    assert len(true) == 20 and len(fp) == 20
    ident = sum(1 for r in true if r["boundary_f1"] >= 0.5)
    recs = [r["boundary_f1"] for r in true]
    min_true = min(r["fit"] for r in true)
    max_fp = max(r["fit"] for r in fp)
    v = {"identification": ident, "identification_pass": ident >= ID_BAR,
         "identification_rule": "boundary F1 >= 0.5 (filed operationalization)",
         "median_recovery": round(statistics.median(recs), 4),
         "recovery_pass": statistics.median(recs) >= REC_BAR,
         "min_true_fit": min_true, "max_fp_fit": max_fp,
         "separation_margin": round(min_true - max_fp, 4),
         "separation_pass": min_true > max_fp,
         "admission_line": min_true}
    v["cell_pass"] = (v["identification_pass"] and v["recovery_pass"]
                      and v["separation_pass"])
    return v


def cell11(rows):
    true = [r for r in rows if r["kind"] == "true"]
    fp = [r for r in rows if r["kind"] == "fp"]
    assert len(true) == 20 and len(fp) == 20
    ident = sum(1 for r in true if r["slot_f1"] >= 0.5)
    recs = [r["slot_f1"] for r in true]
    min_true = min(r["statistic"] for r in true)
    max_fp = max(r["statistic"] for r in fp)
    v = {"identification": ident, "identification_pass": ident >= ID_BAR,
         "identification_rule": "slot-position F1 >= 0.5 (filed operationalization)",
         "median_recovery": round(statistics.median(recs), 4),
         "recovery_pass": statistics.median(recs) >= REC_BAR,
         "min_true_statistic": min_true, "max_fp_statistic": max_fp,
         "separation_margin": round(min_true - max_fp, 4),
         "separation_pass": min_true > max_fp,
         "admission_line": min_true}
    v["cell_pass"] = (v["identification_pass"] and v["recovery_pass"]
                      and v["separation_pass"])
    return v


def cell12(rows):
    true = [r for r in rows if r["kind"] == "true"]
    fp = [r for r in rows if r["kind"] == "fp"]
    assert len(true) == 20 and len(fp) == 20
    ident = sum(1 for r in true if r["accuracy"] >= 0.5)
    recs = [r["accuracy"] for r in true]
    sym = sum(1 for r in fp if r["share_greek"] >= 0.80)
    v = {"identification": ident, "identification_pass": ident >= ID_BAR,
         "identification_rule": "per-replicate attribution accuracy >= 0.5 (filed operationalization)",
         "median_recovery": round(statistics.median(recs), 4),
         "recovery_pass": statistics.median(recs) >= REC_BAR,
         "symmetric_separation_count": sym,
         "separation_pass": sym >= 18,
         "separation_rule": "pure-Greek controls attribute >= 0.80 of sequences to Greek in >= 18/20 (spec.md 6.5 symmetric form)",
         "min_true_accuracy": min(recs),
         "fp_share_greek_min": min(r["share_greek"] for r in fp),
         "admission_line_accuracy": min(recs)}
    v["cell_pass"] = (v["identification_pass"] and v["recovery_pass"]
                      and v["separation_pass"])
    return v


def cell13(rows):
    true = [r for r in rows if r["kind"] == "true"]
    fp = [r for r in rows if r["kind"] == "fp"]
    assert len(true) == 20 and len(fp) == 20
    ident = sum(1 for r in true if r["score"] == 1.0)
    mean_score = sum(r["score"] for r in true) / len(true)
    sym = sum(1 for r in fp if r["n_flagged"] == 0)
    v = {"identification": ident, "identification_pass": ident >= ID_BAR,
         "identification_rule": "both planted tally sequences flagged (score 1.0)",
         "mean_recovery": round(mean_score, 4),
         "recovery_pass": mean_score >= REC_BAR,
         "recovery_rule": "bar applied to the mean score (spec.md 6.5)",
         "symmetric_separation_count": sym,
         "separation_pass": sym >= 19,
         "separation_rule": "pure-Greek controls flag no sequence in >= 19/20 (spec.md 6.5 symmetric form)"}
    v["cell_pass"] = (v["identification_pass"] and v["recovery_pass"]
                      and v["separation_pass"])
    return v


def main():
    cells = {}
    for c in range(1, 14):
        rows = load(f"cell-{c:02d}.json")
        if c == 1:
            cells[c] = cell1(rows)
        elif c == 11:
            cells[c] = cell11(rows)
        elif c == 12:
            cells[c] = cell12(rows)
        elif c == 13:
            cells[c] = cell13(rows)
        else:
            cells[c] = fit_cell(rows)
    guard_rows = load("guard.json")
    assert len(guard_rows) == 20

    f2_line = min(cells[c]["admission_line"] for c in (2, 3, 4))
    f3_line = min(cells[c]["admission_line"] for c in (5, 6, 7, 8, 9, 10))
    frm_line = cells[11]["admission_line"]
    g_f2 = sum(1 for r in guard_rows if r["f2_top_fit"] >= f2_line)
    g_f3 = sum(1 for r in guard_rows if r["f3_top_fit"] >= f3_line)
    g_f4 = sum(1 for r in guard_rows
               if r["frm_statistic"] >= frm_line
               or r["mix_share_greek"] >= 0.5
               or r["not_flagged"] >= 1)
    guard = {"f2_attributed": g_f2, "f3_attributed": g_f3,
             "f4_attributed": g_f4,
             "f2_admission_line": f2_line, "f3_admission_line": f3_line,
             "frm_admission_line": frm_line,
             "f2_pass": g_f2 <= 2, "f3_pass": g_f3 <= 2, "f4_pass": g_f4 <= 2,
             "rule": "spec.md 6.3: attribution at or above the family admission line in more than 2 of 20 isolate controls fails the guard"}

    families = {
        "F1": {"cells": [1], "cell_pass": cells[1]["cell_pass"],
               "guard_applies": False,
               "family_pass": cells[1]["cell_pass"]},
        "F2": {"cells": [2, 3, 4],
               "cell_pass": any(cells[c]["cell_pass"] for c in (2, 3, 4)),
               "guard_pass": guard["f2_pass"]},
        "F3": {"cells": [5, 6, 7, 8, 9, 10],
               "cell_pass": any(cells[c]["cell_pass"]
                                for c in (5, 6, 7, 8, 9, 10)),
               "guard_pass": guard["f3_pass"]},
        "F4": {"cells": [11, 12, 13],
               "cell_pass": any(cells[c]["cell_pass"] for c in (11, 12, 13)),
               "guard_pass": guard["f4_pass"]},
    }
    for fam in ("F2", "F3", "F4"):
        families[fam]["family_pass"] = (families[fam]["cell_pass"]
                                        and families[fam]["guard_pass"])
    families["F5"] = {"cells": [], "family_pass": False,
                      "state": "NOT EXECUTED - NO PINNED PRIOR (registered)"}
    families["F3-3M"] = {"family_pass": False,
                         "state": "NOT EXECUTED - one stratum in the frozen corpus (registered)"}

    out = {"cells": {str(k): v for k, v in cells.items()},
           "guard": guard, "families": families,
           "licensed_families": [f for f in ("F1", "F2", "F3", "F4")
                                 if families[f]["family_pass"]]}
    with open(os.path.join(OUT, "verdicts.json"), "w") as fh:
        json.dump(out, fh, indent=1, sort_keys=True)
    for c in range(1, 14):
        v = cells[c]
        print(f"cell {c:2d}: ident {v['identification']}/20 "
              f"rec {v.get('median_recovery', v.get('mean_recovery'))} "
              f"sep_margin {v.get('separation_margin', v.get('symmetric_separation_count'))} "
              f"-> {'PASS' if v['cell_pass'] else 'FAIL'}")
    print(f"guard: F2 {g_f2}/20, F3 {g_f3}/20, F4 {g_f4}/20 attributed")
    print(f"licensed families: {out['licensed_families']}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
