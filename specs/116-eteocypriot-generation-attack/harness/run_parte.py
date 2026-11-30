#!/usr/bin/env python3
"""Spec 116 Part E (execution 2026-11-30): the real-corpus search for the
families the preflight licensed. Only F1 is licensed (verdicts.json), so
this runs the F1 segmentation search over the frozen corpus with the
registered Part E seeds 116901 + j, j = 0..9 (spec.md 6.4/7). Every run's
candidate is filed with full generation provenance and its penalized fit
against the F1 admission line (the minimum true-replicate fit of cell 1,
filed by run_verdicts.py). Candidates are a ranked candidate set; no
candidate is a reading and no standing moves on this study's say-so.

The Spec 115 Part 1 envelope status is filed on the face of the output:
the envelope's own floors (>= 1,000 tokens, >= 50 sequences) make it
NOT TESTABLE on the frozen corpus (54 tokens, 11 sequences), the same
status Spec 115 itself returns below its floors; candidates are therefore
neither passed nor discarded by the envelope, and the status is stated,
not resolved.

Payload exit code 0 iff all 10 seeded runs complete.
"""
import json
import os
import sys
import time

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import s116
from s116 import Pool as CorpusPool

OUT = os.path.join(os.path.dirname(HERE), "records",
                   "execution-outputs-2026-11-30")
ENVELOPE_STATUS = ("NOT TESTABLE - below the Spec 115 Part 1 floors "
                   "(>= 1,000 tokens, >= 50 sequences); the frozen corpus "
                   "is 54 tokens in 11 sequences")


def main():
    words, report = s116.build_pool()
    checks, ok = s116.verify_pool(report)
    assert ok, checks
    pool = CorpusPool(words)
    with open(os.path.join(OUT, "verdicts.json")) as fh:
        verdicts = json.load(fh)
    assert verdicts["licensed_families"] == ["F1"], verdicts["licensed_families"]
    line = verdicts["cells"]["1"]["admission_line"]

    corpus_strs = s116.frozen_corpus()
    segments = [[pool.index[s] for s in seq] for seq in corpus_strs]
    print(f"{time.strftime('%Y-%m-%dT%H:%M:%S%z')} parte start: F1 on the "
          f"frozen corpus, 10 seeded runs, admission line {line}", flush=True)
    cands = []
    for j in range(10):
        seed = 116901 + j
        rng = s116.random.Random(seed)
        best = s116.search_f1(segments, rng)
        cand = {"family": "F1", "scheme": "SEG", "seed": seed,
                "fit": round(best["fit"], 4),
                "at_or_above_admission_line": best["fit"] >= line,
                "admission_line": line,
                "boundaries": best["boundaries"],
                "segmentation": [[[pool.sign(t) for t in m] for m in seg]
                                 for seg in best["segmentation"]],
                "ending_inventory": [[pool.sign(t) for t in e]
                                     for e in best["ending_inventory"]],
                "proposals": best["proposals"],
                "envelope_status": ENVELOPE_STATUS,
                "data_pins": {"corpus_sha256": s116.CORPUS_SHA256,
                              "pool_sha256": report["pool_sha256"]}}
        cands.append(cand)
        print(f"{time.strftime('%Y-%m-%dT%H:%M:%S%z')} run {j + 1}/10 "
              f"seed {seed}: fit {cand['fit']}, "
              f"{'at/above' if cand['at_or_above_admission_line'] else 'below'} "
              f"the line", flush=True)
    cands.sort(key=lambda c: -c["fit"])
    distinct = {json.dumps(c["segmentation"], sort_keys=True) for c in cands}
    out = {"family": "F1", "admission_line": line,
           "runs": len(cands), "distinct_segmentations": len(distinct),
           "candidates_at_or_above_line":
               sum(1 for c in cands if c["at_or_above_admission_line"]),
           "best_below_line_fit":
               max([c["fit"] for c in cands
                     if not c["at_or_above_admission_line"]], default=None),
           "envelope_status": ENVELOPE_STATUS,
           "candidates": cands}
    with open(os.path.join(OUT, "parte-f1.json"), "w") as fh:
        json.dump(out, fh, indent=1, sort_keys=True)
    print(f"{time.strftime('%Y-%m-%dT%H:%M:%S%z')} parte done: "
          f"{out['candidates_at_or_above_line']}/10 at or above the line, "
          f"{len(distinct)} distinct segmentations", flush=True)
    return 0


if __name__ == "__main__":
    sys.exit(main())
