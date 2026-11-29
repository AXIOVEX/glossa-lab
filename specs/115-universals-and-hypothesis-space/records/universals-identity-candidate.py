#!/usr/bin/env python3
"""
Spec 115 Part 1 — Round S item U6: the identity-candidate computation.

Scores ONE candidate object under the cognitive-universals constraint
layer, using the layer's registered harness (universals-harness.py,
imported unmodified) and the layer's filed sign-stratum bounds
(universals-validation-output.json, read, never re-derived):

  candidate  = the IDENTITY reading of the Indus corpus: signs taken at
               face value, corpus as segmented in the derivation build
               of record (custody spec105/indus-derivation.json,
               SHA-256 84476daa3a1d9ded33ee7c3eeaffb29fac0290ecf3507873206d4d60ac8b948b).
  stratum    = sign (top-K = 50, as registered).
  extraction = the same traversal the harness itself uses for the Indus
               length profile (entry -> lines -> sequences), keeping the
               sign tokens instead of only their lengths.

Deterministic: compute_stats uses no randomness. Emits timestamped
progress lines. Writes universals-identity-candidate-output.json beside
this script.
"""
import hashlib
import importlib.util
import json
import os
import sys
import time

HERE = os.path.dirname(os.path.abspath(__file__))
CUSTODY_INDUS = os.path.expanduser(
    "~/.syncyard/worktrees/glossa/glossa-custody/spec105/indus-derivation.json")
EXPECTED_SHA256 = "84476daa3a1d9ded33ee7c3eeaffb29fac0290ecf3507873206d4d60ac8b948b"
TOPK_SIGN = 50
STAT_KEYS = ["V", "top1_share", "tail50_mass", "hapax_share", "ttr",
             "zipf_alpha", "H1_bits", "cond_ratio", "MI_bits", "heaps_beta",
             "pos_confined_share", "dup_rate"]


def log(step, msg):
    print(f"[{time.strftime('%Y-%m-%dT%H:%M:%S%z')}] step {step}: {msg}",
          flush=True)


def sha256_of(path):
    h = hashlib.sha256()
    with open(path, "rb") as f:
        for chunk in iter(lambda: f.read(1 << 20), b""):
            h.update(chunk)
    return h.hexdigest()


def main():
    log(1, "loading registered harness unmodified")
    spec = importlib.util.spec_from_file_location(
        "universals_harness", os.path.join(HERE, "universals-harness.py"))
    harness = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(harness)
    harness_sha = sha256_of(os.path.join(HERE, "universals-harness.py"))
    log(1, f"harness sha256 {harness_sha}")

    log(2, "verifying custody input pin")
    got = sha256_of(CUSTODY_INDUS)
    if got != EXPECTED_SHA256:
        print(f"FATAL: custody pin mismatch: {got} != {EXPECTED_SHA256}")
        return 2
    log(2, f"custody indus-derivation.json sha256 {got} (matches pin)")

    log(3, "extracting identity-reading sequences (entry -> lines -> sequences)")
    d = json.load(open(CUSTODY_INDUS, encoding="utf-8"))
    seqs = []
    for entry in d:
        for line in entry["lines"]:
            for seq in line:
                if seq:
                    seqs.append(list(seq))
    n_tokens = sum(len(s) for s in seqs)
    log(3, f"extracted {len(seqs)} sequences, {n_tokens} tokens")

    floors = {"tokens_min": 1000, "sequences_min": 50}
    scoreable = n_tokens >= floors["tokens_min"] and len(seqs) >= floors["sequences_min"]
    log(4, f"applicability floors {floors}: scoreable={scoreable}")

    log(5, "computing the 12 layer statistics at the sign stratum (top-K 50)")
    stats = harness.compute_stats(seqs, TOPK_SIGN)
    log(5, f"computed: N={stats['N']} V={stats['V']} n_seq={stats['n_seq']}")

    log(6, "loading filed sign bounds (read-only; never re-derived)")
    with open(os.path.join(HERE, "universals-validation-output.json"),
              encoding="utf-8") as f:
        validation = json.load(f)
    bounds = validation["bounds"]["sign"]
    bounds_sha = sha256_of(os.path.join(HERE, "universals-validation-output.json"))
    log(6, f"validation output sha256 {bounds_sha}; panel seed {validation['seed']}")

    log(7, "scoring each statistic against its filed bound")
    checks = harness.check(stats, bounds)
    detail = {}
    for k in STAT_KEYS:
        lo, hi = bounds[k]
        detail[k] = {"value": stats[k], "bound": [lo, hi],
                     "inside": bool(lo <= stats[k] <= hi)}
    n_inside = sum(1 for k in STAT_KEYS if detail[k]["inside"])
    log(7, f"{n_inside} of {len(STAT_KEYS)} statistics inside their bounds")

    out = {
        "act": "Spec 115 Part 1, Round S item U6: identity-candidate computation",
        "date": "2026-11-29",
        "candidate": {
            "identity": "identity reading of the Indus corpus (signs at face "
                        "value, corpus as segmented in the derivation build)",
            "kind": "candidate object under the layer record, section 2 (a candidate "
                    "reading scored on the statistics of the corpus as read "
                    "under that candidate)",
            "stratum": "sign",
            "topk": TOPK_SIGN,
        },
        "inputs": {
            "corpus": "glossa-custody/spec105/indus-derivation.json",
            "corpus_sha256": got,
            "harness": "universals-harness.py (imported unmodified)",
            "harness_sha256": harness_sha,
            "bounds_source": "universals-validation-output.json bounds.sign "
                             "(filed 2026-11-28; read, not re-derived)",
            "bounds_source_sha256": bounds_sha,
            "panel_seed": validation["seed"],
        },
        "extraction": {"n_sequences": len(seqs), "n_tokens": n_tokens},
        "floors": floors,
        "scoreable": scoreable,
        "statistics": {k: stats[k] for k in
                       ["n_seq", "N", "V", "mean_len"] + STAT_KEYS[1:] +
                       ["H1_reduced_bits", "Hcond_bits"]},
        "bounds": {k: bounds[k] for k in STAT_KEYS},
        "check": {k: checks[k] for k in STAT_KEYS},
        "detail": detail,
        "n_inside": n_inside,
        "n_statistics": len(STAT_KEYS),
        "meaning": "Inside the envelope is non-exclusion on cognitive "
                   "grounds only (a panel-derived filter, per the owner's "
                   "ruling of 2026-11-29); it is not evidence that the "
                   "corpus is writing or language, not a decipherment "
                   "result, and not corroboration of any other instrument "
                   "(the layer's sequential statistics and Spec 110/115 "
                   "Part 3's A3 are a single evidence family).",
    }
    out_path = os.path.join(HERE, "universals-identity-candidate-output.json")
    with open(out_path, "w") as f:
        json.dump(out, f, indent=1, ensure_ascii=False)
    log(8, f"WROTE {out_path}")
    print(json.dumps(detail, indent=1))
    return 0


if __name__ == "__main__":
    sys.exit(main())
