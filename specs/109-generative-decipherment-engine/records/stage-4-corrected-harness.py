#!/usr/bin/env python3
"""Spec 109 — Stage 4 CORRECTED preflight harness.

Re-executes the Stage 4 preflight (freeze §6: clause N,
the name-anchor control; clause S, synthetic
syllabary-profile corpora) under
records/stage-4-corrected-preflight-registration-2026-11-28.md,
which registers exactly one design correction to the
original execution: the clause S shuffle control's
per-corpus mapping is a TRUE derangement of the
35-label synthetic pool, constructed by rejection
sampling from the same seeded PRNG stream the original
used (seed = sha256(seed_string + "-shuffle"), same
seed strings spec109-s4-synth-1..5, successive shuffles
drawn until one has zero fixed points), and
mechanically verified to have zero fixed points BEFORE
any scoring.

Everything else is the filed original: this harness
imports records/stage-4-harness.py at its pin
(c9776d3e...) and runs its corpus builder, its
generator, its clause N, and its recovery computation
unchanged. The ranking is NOT re-run (registration §3);
this harness produces no ranking and no output on any
undeciphered material beyond clause N's reproduction
of the filed anchor facts.

Discipline: fail-closed on the corpus pin and on the
original harness pin; stdlib only; deterministic;
timestamped countable progress lines on stdout; the
payload exit code is 0 on completion and nonzero only
on an integrity/assertion failure (including any
mapping that is not a true derangement).

Usage: stage-4-corrected-harness.py <corpus.json>
       <raw_out_path> <custody_dir>
Custody outputs (synthetic corpora, raw output) are
written under the custody dir given as argv[3] and
never committed.
"""
import hashlib
import importlib.util
import json
import os
import random
import sys
import time

HERE = os.path.dirname(os.path.abspath(__file__))
ORIGINAL_HARNESS = os.path.join(HERE, "stage-4-harness.py")
ORIGINAL_HARNESS_SHA256 = \
    "c9776d3e88bf86a127b8f7b863086b9dbfd386575e6dc513ddb1508210d44a53"
REGISTRATION_SHA256 = \
    "9a583551ca0daad23bf7e25399938c4c438b5a5fced37c072b76349fb62f7dc9"
CORPUS_SHA256 = \
    "2954283d6250803d25c98679174e2e534cb7a2c11e57b10711f9873198d23597"
RECOVERY_FLOOR = 0.80


def log(msg):
    print(f"[{time.strftime('%Y-%m-%dT%H:%M:%SZ', time.gmtime())}] {msg}",
          flush=True)


def sha256_bytes(b):
    return hashlib.sha256(b).hexdigest()


def load_original():
    raw = open(ORIGINAL_HARNESS, "rb").read()
    if sha256_bytes(raw) != ORIGINAL_HARNESS_SHA256:
        print("REFUSED: original harness sha256 != filed pin",
              file=sys.stderr)
        sys.exit(3)
    spec = importlib.util.spec_from_file_location(
        "stage4_harness_original", ORIGINAL_HARNESS)
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


def true_derangement(h, seed_string):
    """The registered correction: rejection sampling from
    the same seeded PRNG stream the original construction
    used. Draws successive shuffles of the 35-label pool
    until one has zero fixed points. Returns
    (mapping, draws). The caller verifies the mapping
    mechanically before any scoring."""
    rng = random.Random(int(h.sha256_bytes(
        (seed_string + "-shuffle").encode())[:16], 16))
    draws = 0
    while True:
        perm = h.SYNTH_LABELS[:]
        rng.shuffle(perm)
        draws += 1
        mapping = dict(zip(h.SYNTH_LABELS, perm))
        if all(mapping[s] != s for s in h.SYNTH_LABELS):
            return mapping, draws
        if draws > 10000:
            raise RuntimeError(
                f"derangement rejection sampling exhausted for "
                f"{seed_string}")


def fixed_points(mapping, labels):
    return [s for s in labels if mapping[s] == s]


def main():
    corpus_path, raw_out_path, custody_dir = \
        sys.argv[1], sys.argv[2], sys.argv[3]
    h = load_original()
    log("corrected harness: original harness pin verified "
        f"({ORIGINAL_HARNESS_SHA256[:8]}...)")
    reg_path = os.path.join(
        HERE, "stage-4-corrected-preflight-registration-2026-11-28.md")
    if sha256_bytes(open(reg_path, "rb").read()) != REGISTRATION_SHA256:
        print("REFUSED: registration sha256 != filed pin", file=sys.stderr)
        return 3
    log("corrected harness: registration pin verified "
        f"({REGISTRATION_SHA256[:8]}...)")
    raw = open(corpus_path, "rb").read()
    if sha256_bytes(raw) != CORPUS_SHA256:
        print("REFUSED: corpus sha256 != freeze pin", file=sys.stderr)
        return 3
    corpus = json.loads(raw.decode("utf-8"))
    log("corrected harness: corpus pin verified; starting "
        "corrected preflight (clause N, then clause S)")

    out = {
        "study": "stage-4-corrected-preflight-2026-11-28",
        "registration_sha256": REGISTRATION_SHA256,
        "original_harness_sha256": ORIGINAL_HARNESS_SHA256,
        "corpus_sha256": CORPUS_SHA256,
    }

    # ---- clause N: the filed harness's own code, unchanged ----
    out["clause_N"] = h.clause_n(corpus)
    log(f"clause N: passed={out['clause_N']['passed']} "
        f"checks={sum(out['clause_N']['checks'].values())}/"
        f"{len(out['clause_N']['checks'])} (1/2 clauses)")

    # ---- clause S: same corpora, same generator; corrected control ----
    reps = []
    for seed_string in h.SYNTH_SEED_STRINGS:
        built = h.build_synthetic(seed_string)
        segs = built["segments"]
        tokens = [t for s in segs for t in s]
        variants, order = h.run_generator(
            segs, built["D"], built["name_positions"],
            built["heldout_forms"], tokens)
        top = order[0]
        rec = h.recovery_of(variants[top]["anchored_map"],
                            built["planted_anchored"])
        # The corrected shuffle control. The mapping is
        # constructed and MECHANICALLY VERIFIED to be a
        # true derangement BEFORE any scoring under it.
        mapping, draws = true_derangement(h, seed_string)
        fps = fixed_points(mapping, h.SYNTH_LABELS)
        if fps:
            print(f"STOP: mapping for {seed_string} is not a true "
                  f"derangement; fixed points {fps}", file=sys.stderr)
            return 4
        log(f"clause S rep {seed_string}: derangement verified "
            f"zero fixed points BEFORE scoring (draws={draws})")
        d_shuf = [[mapping[x] for x in d] for d in built["D"]]
        variants_s, order_s = h.run_generator(
            segs, d_shuf, built["name_positions"],
            built["heldout_forms"], tokens)
        top_s = order_s[0]
        rec_s = h.recovery_of(variants_s[top_s]["anchored_map"],
                              built["planted_anchored"])
        reps.append({
            "seed_string": built["seed_string"],
            "attempts": built["attempts"],
            "census": built["census"],
            "planted_anchored": built["planted_anchored"],
            "ranking": order,
            "top_variant": top,
            "recovery": rec,
            "shuffle_mapping": mapping,
            "shuffle_draws": draws,
            "shuffle_fixed_points": fps,
            "shuffle_top_variant": top_s,
            "shuffle_recovery": rec_s,
            "variants": variants,
            "corpus": built,
        })
        log(f"clause S rep {built['seed_string']}: top={top} "
            f"recovery={rec:.3f} shuffle_top={top_s} "
            f"shuffle_recovery={rec_s:.3f} ({len(reps)}/5)")
    recs = sorted(r["recovery"] for r in reps)
    shufs = sorted(r["shuffle_recovery"] for r in reps)
    median_rec = recs[len(recs) // 2]
    median_shuf = shufs[len(shufs) // 2]
    out["clause_S"] = {
        "reps": reps,
        "median_recovery": median_rec,
        "median_shuffle_recovery": median_shuf,
        "floor": RECOVERY_FLOOR,
        "recovery_pass": median_rec >= RECOVERY_FLOOR,
        "shuffle_pass": median_shuf < 0.5 * median_rec,
        "all_mappings_true_derangements":
            all(r["shuffle_fixed_points"] == [] for r in reps),
    }
    cs = out["clause_S"]
    log(f"clause S: median_recovery={cs['median_recovery']:.3f} "
        f"recovery_pass={cs['recovery_pass']} "
        f"median_shuffle={cs['median_shuffle_recovery']:.3f} "
        f"shuffle_pass={cs['shuffle_pass']} (2/2 clauses)")
    out["preflight_passed"] = bool(
        out["clause_N"]["passed"] and cs["recovery_pass"]
        and cs["shuffle_pass"] and cs["all_mappings_true_derangements"])
    out["corrected_harness_sha256"] = sha256_bytes(
        open(__file__, "rb").read())
    log(f"corrected preflight passed={out['preflight_passed']}; "
        "the ranking is NOT re-run (registration section 3)")

    os.makedirs(custody_dir, exist_ok=True)
    for rep in cs["reps"]:
        with open(os.path.join(
                custody_dir,
                f"synth-{rep['seed_string'].split('-')[-1]}.json"),
                "w") as fh:
            json.dump(rep["corpus"], fh, indent=1, sort_keys=True)
    with open(raw_out_path, "w") as fh:
        json.dump(out, fh, indent=1, sort_keys=True)
    log(f"raw output written: {raw_out_path}; custody corpora "
        f"written: {custody_dir} (5 files)")
    return 0


if __name__ == "__main__":
    sys.exit(main())
