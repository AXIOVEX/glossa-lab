#!/usr/bin/env python3
"""TC-123-03/04 — form checks for Spec 123. Payload verdict = exit code.

03 stage and rule form; 04 consequence and non-interference form
(the spec states both, and this registration's own text performs no
adjudication, generation, or scoring: no Stage A or Stage B result
stands anywhere in the package).
"""
import os, sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
spec = open(os.path.join(ROOT, "spec.md"), encoding="utf-8").read()
flat = " ".join(spec.split())
fails = {3: [], 4: []}

def need(tc, *needles):
    for n in needles:
        if " ".join(n.split()) not in flat:
            fails[tc].append(f"missing: {n}")

# TC-123-03 — stage and rule form
need(3,
     "independent adjudicator",
     "Coverage C", "Pool ambiguity", "Direct-lookup flags",
     "freezes the eligible set",
     "The 434-text adjudication",
     "remain NEWLY ACQUIRED SEALED",
     "Stage B runs over the frozen eligible set only",
     "deterministic extraction and ranking over whitelisted records only",
     "Rule Q (source quarantine)", "Rule A (channel attribution)",
     "Rule L (LLM contamination)", "Rule D (direct-lookup exclusion)",
     "55 of 141 entries are already flagged",
     "detection-rate exhibit",
     "apedemk and qore are carried in the CT exhibit as CT-uncovered-by-form",
     "TH-1 (detection-rate admissibility)", "TH-2 (minimum eligible set)",
     "TH-3 (Stage B verdict bar)", "TH-4 (arms adoption)",
     "TH-5 (Stage A completeness)", "TH-6 (reading discipline)",
     "KC-1 (quarantine breach)", "KC-2 (pin mismatch)",
     "KC-3 (channel-attribution breach)", "KC-4 (contamination)",
     "KC-5 (bar discipline)", "KC-6 (seal breach)")

# TC-123-04 — consequence and non-interference form
need(4,
     "the search design is revised under a later registration, never the bar",
     "Spec 118's filed outcome stands",
     "the sealed validation reserve (REM 1327–1379) is not touched",
     "PROGRAM-STATE.md is not edited by this leg",
     "no paper is changed and nothing is deposited",
     "consumed at their pins, not modified")

pkg_text = ""
for name in os.listdir(ROOT):
    if name.endswith((".md", ".json")):
        pkg_text += open(os.path.join(ROOT, name), encoding="utf-8").read()
for banned in ["STAGE A RESULT:", "STAGE B RESULT:", "RECOVERY VERDICT:", "eligible set of record:"]:
    if banned in pkg_text:
        fails[4].append(f"package carries an executed result marker: {banned}")

rc = 0
for tc in (3, 4):
    if fails[tc]:
        rc = 1
        print(f"TC-123-0{tc} FAIL")
        for f in fails[tc]:
            print(" -", f)
    else:
        print(f"TC-123-0{tc} PASS")
sys.exit(rc)
