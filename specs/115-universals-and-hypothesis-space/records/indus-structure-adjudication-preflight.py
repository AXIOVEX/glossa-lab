#!/usr/bin/env python3
"""Spec 115 Part 3 — conformance preflight harness for the adjudication
design in design.md §4. REGISTERED RUN: execute once, on the seeds
below, before any adjudication scoring. Coordinator executes it
under the registration; this file's author has run only a reduced
smoke test (--replicates 3, output to a scratch path), which is not
the preflight.

Legs:
  PF-0 machinery identity: SHA-256 pins + recompute the filed Indus
       A3 from the derivation set to within 1e-12.
  PF-1 detection: 20 fresh-seed synthetic natural corpora at the
       Indus profile, T-SHUF transformed (seeds 31501+i); PASS iff
       >= 18/20 have A3 above the filed band maximum.
  PF-2 false-fire: the same 20 corpora untransformed; PASS iff
       <= 1/20 has A3 above the filed band maximum (<= 5%).

The frozen Spec 110 rev2 harness is imported unmodified after its
SHA-256 is verified. No new band is estimated; the filed band from
custody gate-output-rev2.json is the comparison. Exit code 0 iff
the preflight PASSes; the JSON verdict file is the record either
way (wrapper success is not the verdict — read the file).
"""
import argparse, hashlib, importlib.util, json, os, sys, time

CLONE = "/home/tpierson/.syncyard/worktrees/glossa/spec113-reg-20261128"
CUSTODY = "/home/tpierson/.syncyard/worktrees/glossa/glossa-custody"
HARNESS = os.path.join(CLONE, "specs/110-obfuscation-hypothesis/records/obfuscation-harness-rev2.py")
PINS = {
    HARNESS: "c5e319137111ca5fc166e8078352dac97251dcbf6b9c268b69a47ef4c85f911f",
    os.path.join(CUSTODY, "spec110-rev/raw-output-rev2.json"):
        "64e21aa9fee930d4b9fd351a5e1c997d8033d5e859afbfab37e7fb6da46a3e79",
    os.path.join(CUSTODY, "spec110-rev/gate-output-rev2.json"):
        "53c2af448245003e70f644abbaa949144c5feaa396f4845cc24dfc354d76540c",
    os.path.join(CUSTODY, "spec105/indus-derivation.json"):
        "84476daa3a1d9ded33ee7c3eeaffb29fac0290ecf3507873206d4d60ac8b948b",
}
FILED_INDUS_A3 = 0.5970562957575319
FILED_BAND_A3_MAX = 0.4540770886977486
TSHUF_SEED_BASE = 31501  # disjoint from rev2's 11501+i and probe 21501+i


def sha256_file(p):
    with open(p, "rb") as fh:
        return hashlib.sha256(fh.read()).hexdigest()


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--replicates", type=int, default=20,
                    help="registered value is 20; anything else is a smoke test")
    ap.add_argument("--out", default=os.path.join(os.path.dirname(os.path.abspath(__file__)),
                                                  "preflight-output.json"))
    a = ap.parse_args()
    n = a.replicates
    registered = (n == 20)
    verdict = {"spec": "115-part3-preflight", "registered_run": registered,
               "replicates": n, "t_start": time.time(), "legs": {}}

    # PF-0: pins + machinery identity
    pin_ok = all(sha256_file(p) == h for p, h in PINS.items())
    verdict["legs"]["PF-0_pins"] = {"pass": pin_ok}
    if not pin_ok:
        verdict["preflight"] = "FAIL (PF-0 pins)"
        return finish(verdict, a.out)
    spec = importlib.util.spec_from_file_location("rev2", HARNESS)
    m = importlib.util.module_from_spec(spec); spec.loader.exec_module(m)
    ind, _sites = m.load_indus()
    a3 = m.family_a_stats(ind)["A3"]
    pf0 = abs(a3 - FILED_INDUS_A3) <= 1e-12
    verdict["legs"]["PF-0"] = {"pass": pf0, "indus_A3_recomputed": a3}
    if not pf0:
        verdict["preflight"] = "FAIL (PF-0 machinery identity)"
        return finish(verdict, a.out)

    # PF-1 / PF-2
    prof = m.load_profiles()["ind"]
    nat, shuf = [], []
    for i in range(1, n + 1):
        seqs, _s = m.synth(prof, f"s115-adj-pf-nat-{i}", True)
        nat.append(m.family_a_stats(seqs)["A3"])
        shuf.append(m.family_a_stats(m.t_shuf(seqs, TSHUF_SEED_BASE + i))["A3"])
        print(f"[{i}/{n}] natural A3={nat[-1]:.4f} tshuf A3={shuf[-1]:.4f}", flush=True)
    det_need = 18 if registered else None
    ff_max = 1 if registered else None
    det = sum(1 for x in shuf if x > FILED_BAND_A3_MAX)
    ff = sum(1 for x in nat if x > FILED_BAND_A3_MAX)
    verdict["legs"]["PF-1"] = {"detections": det, "of": n, "A3_tshuf": shuf,
                               "pass": (det >= det_need) if registered else None}
    verdict["legs"]["PF-2"] = {"false_fires": ff, "of": n, "A3_natural": nat,
                               "pass": (ff <= ff_max) if registered else None}
    if registered:
        ok = verdict["legs"]["PF-1"]["pass"] and verdict["legs"]["PF-2"]["pass"]
        verdict["preflight"] = "PASS" if ok else "FAIL"
    else:
        verdict["preflight"] = "SMOKE TEST ONLY - not a registered verdict"
    return finish(verdict, a.out)


def finish(verdict, out):
    verdict["elapsed_s"] = round(time.time() - verdict["t_start"], 1)
    with open(out, "w") as fh:
        json.dump(verdict, fh, indent=1)
    print(json.dumps({k: verdict[k] for k in ("preflight", "elapsed_s")}))
    return 0 if verdict["preflight"] == "PASS" else 1


if __name__ == "__main__":
    sys.exit(main())
