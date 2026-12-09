#!/usr/bin/env python3
"""Spec 123 Stage B execution (T010), 2026-12-07.

The blind recovery benchmark of spec.md s4 over the frozen eligible
set, and the Part V arms test of s6, read under the thresholds of s7.
This script consumes ONLY the filed Stage A results (the frozen
eligible set, the frozen exhibits, the KC-2 pin verdicts) from the
records directory; it reads no corpus, no pool, and no sealed,
held-out, or reserve text (KC-6).

Decision procedure, mechanical over the frozen inputs:

- A channel enters Stage B only if its detection-rate exhibit is
  TH-1 admissible (exhibit constituted, n >= 5 known correspondences,
  recovery rate >= 0.50) AND its frozen eligible set meets the TH-2
  floor (>= 5 anchors). A channel failing TH-1 is filed NOT
  ADMISSIBLE, a design finding under KC-5; a channel admissible
  under TH-1 but below the TH-2 floor is filed below-floor, also a
  design finding. Neither runs, and TH-3 is not reached for either:
  no recovery count, no null, no claim.
- The arms test population is the union of the eligible sets of the
  channels admissible to Stage B. If that population is empty, no
  arm can be generated or scored and no single-channel baseline
  exists, so both TH-4 adoption conditions are unmet and the arms
  outcome is filed as no-adoption.
- If any channel IS admissible and at floor, this script stops with
  exit 3 and a named message instead of improvising a generation
  run: the confirmatory generation build for an admissible channel
  is a separate execution step, commissioned on the Stage A record
  as filed. (On the Stage A record as executed, no channel is
  admissible, so this branch is not expected to trigger; it exists
  so the script can never silently substitute itself for the
  registered machinery.)

Deterministic throughout: no randomness, no timestamps in the
results file; re-running over the same Stage A results reproduces
the filed Stage B record byte-for-byte (TC-123-06, no-run path).
The bar is not moved under any outcome (KC-5).
"""
import json, os, sys

REPO = "/home/tpierson/.syncyard/worktrees/glossa/spec123-stage-a-2026-12-07"
REC = f"{REPO}/specs/123-meroitic-gloss-induction-benchmark/records"
STAGE_A_RESULTS = f"{REC}/stage-a-results-2026-12-07.json"
OUT = f"{REC}/stage-b-results-2026-12-07.json"

def log(m):
    print(m, flush=True)

sa = json.load(open(STAGE_A_RESULTS, encoding="utf-8"))
assert sa["spec"] == "123" and sa["stage"] == "A", "input is not the Spec 123 Stage A results"
pin_ok = all(v["match"] for v in sa["pins"].values())
assert pin_ok, "Stage A pin verdicts are not all match; Stage B does not open on an unpinned Stage A"
log(f"[input] Stage A results consumed: {os.path.basename(STAGE_A_RESULTS)} "
    f"(execution {sa['execution']}); all KC-2 pin verdicts match")

CHANNELS = ["CL", "CT", "PR", "AR", "ST"]
verdicts = {}
arms_population = set()
blocking = []
for ch in CHANNELS:
    ex = sa["exhibits"][ch]
    fr = sa["freeze"][ch]
    admissible = bool(ex.get("th1_admissible")) and bool(fr.get("exhibit_admissible"))
    floor_met = bool(fr.get("th2_floor_met"))
    if not ex.get("constituted", True) and ex.get("rate") is None:
        exhibit_summary = {"constituted": False, "reason": ex.get("reason")}
    else:
        exhibit_summary = {"constituted": True, "n": ex.get("n"),
                           "recovered": ex.get("recovered"), "rate": ex.get("rate")}
    if not admissible:
        verdict = "NOT ADMISSIBLE"
        disposition = ("design finding (KC-5): the channel's detection-rate exhibit does not meet TH-1, "
                       "so the channel does not enter Stage B; TH-3 is not reached; no recovery count, "
                       "no null, and no claim is filed for this channel")
    elif not floor_met:
        verdict = "BELOW FLOOR"
        disposition = ("design finding (KC-5): the channel is TH-1 admissible but its frozen eligible "
                       "set is below the TH-2 floor of 5 anchors; Stage B does not run in this channel "
                       "and TH-3 is not reached")
    else:
        blocking.append(ch)
        verdict = "ADMISSIBLE — GENERATION RUN NOT EXECUTED BY THIS SCRIPT"
        disposition = ("named stop: the confirmatory generation build for an admissible channel is a "
                       "separate execution step and is not improvised here")
    if admissible and floor_met:
        arms_population.update(fr["eligible"])
    verdicts[ch] = {"exhibit": exhibit_summary,
                    "th1_admissible": admissible,
                    "eligible_set": fr["eligible"], "eligible_n": fr["n"],
                    "th2_floor_met": floor_met,
                    "verdict": verdict, "disposition": disposition,
                    "recovery_count": None, "null_summary": None,
                    "claim_supported": None}
    log(f"[stage-b] {ch}: {verdict} (eligible {fr['n']}, exhibit rate {exhibit_summary.get('rate')})")

if blocking:
    log(f"STOP: channels {blocking} are admissible and at floor; the generation build for an "
        f"admissible channel is a separate commissioned step. No Stage B record is filed.")
    sys.exit(3)

if arms_population:
    log("STOP: arms population is non-empty over admissible channels; the arms generation build "
        "is a separate commissioned step. No Stage B record is filed.")
    sys.exit(3)

arms = {"population": [], "propagation_set": [], "held_out_set": [],
        "outcome": "NO ADOPTION",
        "th4_condition_1": ("unmet: no arm could be generated or scored, because no channel is "
                            "admissible to Stage B and the arms population over admissible channels "
                            "is empty"),
        "th4_condition_2": ("unmet: no single-channel baseline exists, because no channel ran "
                            "Stage B"),
        "disposition": ("the Part V constraint-based arms test is filed as no-adoption for want of "
                        "an admissible population and a single-channel baseline; the benchmark "
                        "reports the per-channel design findings above and no composite result "
                        "(rule A: no cross-channel pooling outside the arms test, TH-6)")}
log("[stage-b] arms test: NO ADOPTION (empty admissible population, no single-channel baseline)")

results = {
    "spec": "123", "stage": "B", "execution": "stage-b-execution-2026-12-07.py",
    "input": {"stage_a_results": "stage-a-results-2026-12-07.json",
              "stage_a_execution": sa["execution"],
              "kc2_pins_all_match": pin_ok},
    "channels": verdicts,
    "arms_test": arms,
    "kc5_statement": ("every channel's outcome is filed as a finding about the search and the "
                      "information available; no threshold in spec.md s7 was adjusted (TH-6); a "
                      "revised search design is a new registration, never a moved bar"),
    "kc6_statement": ("Stage B consumed only the filed Stage A results; no validation-reserve, "
                      "held-out, or newly acquired sealed text was read, profiled, or scored"),
    "closure": ("both execution landings filed; the study closes on this record under spec.md s8, "
                "with no standing, verdict, anchor, or tally moved anywhere in the program"),
}
with open(OUT, "w", encoding="utf-8") as fh:
    json.dump(results, fh, ensure_ascii=False, indent=1, sort_keys=True)
log(f"[out] {OUT} written")
print(json.dumps({"channels": {c: verdicts[c]["verdict"] for c in CHANNELS},
                  "arms": arms["outcome"]}, ensure_ascii=False))
