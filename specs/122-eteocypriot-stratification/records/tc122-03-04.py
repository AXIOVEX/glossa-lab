#!/usr/bin/env python3
"""TC-122-03/04 — form checks for Spec 122. Payload verdict = exit code.

03 fields and rule-table form; 04 consequence and non-interference form
(the spec states both, and this registration's own text performs no
classification: no per-row verdict and no stratum count stands anywhere
in the package).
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

# TC-122-03 — fields and rule table
need(3,
     "as INDEPENDENT fields",
     "Script and language are recorded independently",
     "Cypriot syllabic", "other syllabic", "alphabetic", "non-script",
     "UNDETERMINED",
     "a Cypriot-syllabic inscription is not Eteocypriot by default",
     "R1 (context class)", "R2 (institution-stated Eteocypriot)",
     "R3 (Phoenician)", "R4 (Cypro-Minoan)",
     "R5 (Greek name legends and name-bearing syllabic texts)",
     "R6 (unique-referent identities)", "R7 (bilinguals, other)",
     "R8 (signary reproductions)",
     "R9 (syllabic stated, language not stated)",
     "R10 (neither stated)", "Never guessed, in either direction (KC-1)",
     "Merely-uninterpreted syllabic texts are not Eteocypriot by default",
     "primary-stratum Eteocypriot witnesses", "other syllabic",
     "non-syllabic / context", "The unit of every count is the **record**")

# TC-122-04 — consequence and non-interference
need(4,
     "The honest count statement",
     "reported as an owner-gated dataset-correction proposal",
     "The dataset is not modified by this study",
     "No outcome of this pass moves Spec 096's frozen floors or verdicts",
     "does not execute Spec 101",
     "PROGRAM-STATE.md is not edited by this leg",
     "the sealed validation reserve (REM 1327–1379) is not touched",
     "dedication A intaken at 15 signs in 3 segments")

pkg_text = ""
for name in os.listdir(ROOT):
    if name.endswith((".md", ".json")):
        pkg_text += open(os.path.join(ROOT, name), encoding="utf-8").read()
for banned in ["stratum (a) count of record:", "STRATIFICATION RESULT:", "verdict of record for row"]:
    if banned in pkg_text:
        fails[4].append(f"package carries an executed result marker: {banned}")

rc = 0
for tc in (3, 4):
    if fails[tc]:
        rc = 1
        print(f"TC-122-0{tc} FAIL")
        for f in fails[tc]:
            print(" -", f)
    else:
        print(f"TC-122-0{tc} PASS")
sys.exit(rc)
