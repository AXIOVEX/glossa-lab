#!/usr/bin/env python3
"""TC-116-03 (census form), TC-116-04 (assembly form), TC-116-05
(preflight design form), TC-116-06 (non-interference, record-side).
Exit 0 = PASS for each. Payload verdict = exit code."""
import os, sys

HERE = os.path.dirname(os.path.abspath(__file__))
SPEC_DIR = os.path.dirname(HERE)
fails = {3: [], 4: [], 5: [], 6: []}

spec = open(os.path.join(SPEC_DIR, "spec.md"), encoding="utf-8").read()
reg = open(os.path.join(HERE, "registration-2026-11-30.md"), encoding="utf-8").read()

# ---- TC-116-03 census form ----
census = open(os.path.join(HERE, "hypothesis-census-extension-2026-11-30.md"), encoding="utf-8").read()
for fam in ["## F1 PLAIN-UNKNOWN (Spec 115 Class 2)",
            "## F2 PLAIN-KNOWN (Spec 115 Class 1)",
            "## F3 CIPHER (Spec 115 Class 3)",
            "## F4 MIS-CATEGORIZATION (Spec 115 Classes 5 and 7)",
            "## F5 SUBSTRATE (Spec 115 Classes 2 and 7)"]:
    if fam not in census:
        fails[3].append(f"census missing family heading: {fam}")
if census.count("**(a)") < 5 and census.count("Predicts") < 5:
    fails[3].append("census families lack prediction blocks")
if census.count("What would kill it") < 5:
    fails[3].append(f"census kill-evidence blocks: {census.count('What would kill it')} < 5")
if census.count("Parameter space") < 5:
    fails[3].append(f"census parameter-space blocks: {census.count('Parameter space')} < 5")
if "is a prior, not a closure" not in census:
    fails[3].append("owner's 2026-11-30 precedent point not recorded in substance")
if "NOT EXECUTED — NO PINNED PRIOR" not in census and "NOT EXECUTED" not in census:
    fails[3].append("F5 inexecutability not carried")
if "3M" not in census or "not executable" not in census:
    fails[3].append("subtype 3M inexecutability not carried")
if "NOT TESTABLE AT THIS POWER" not in census:
    fails[3].append("Spec 110 verdict not cited")
if "does not re-run or appeal it" not in spec.replace("\n", " "):
    fails[3].append("spec.md does not carry Spec 110's verdict as standing")

# ---- TC-116-04 assembly form ----
asm = open(os.path.join(HERE, "context-assembly-2026-11-30.md"), encoding="utf-8").read()
for sec in ["## 1. Time period", "## 2. DNA and population history",
            "## 3. People movement", "## 4. Architecture", "## 5. Politics",
            "## 6. Culture", "## 7. Wars", "## 8. Government", "## 9. Laws",
            "## 10. Religion", "## 11. Agriculture", "## 12. Nomadic vs settled",
            "## 13. External domination sequence"]:
    if sec not in asm:
        fails[4].append(f"assembly missing section: {sec}")
if asm.count("Admissibility consequence:") < 13:
    fails[4].append(f"assembly admissibility consequences: {asm.count('Admissibility consequence:')} < 13")
if "## Admissibility determination table" not in asm:
    fails[4].append("assembly lacks the determination table")
for grade in ["Admissible and", "Admissible, not", "Not admissible"]:
    if grade not in asm:
        fails[4].append(f"determination table missing grade: {grade}")
if "ancestry is not language" not in asm:
    fails[4].append("ancestry-is-not-language caution missing")
if "constraint and priors only" not in asm:
    fails[4].append("constraint-only role not stated on the assembly's face")
if "unknown" not in asm.lower():
    fails[4].append("assembly states no unknowns")

# ---- TC-116-05 preflight design form (amended spec.md §6.2 is the design of record) ----
for needle in ["Pool: every IG XV 1 harvest entry",
               "at least 1,500 tokens",
               "at least 50 of the 55 syllabary values attested",
               "`pa-si-le-wo-se`",
               "20,000 proposals per restart, 8 restarts",
               "Base seed 116001",
               "116901 + j",
               "**Identification**", "**Recovery**", "**Separation**",
               "≥ 18 of 20", "≥ 0.80",
               "admission line",
               "## 6.3 Cross-family guard (the hallucination leg)"]:
    if needle not in spec:
        fails[5].append(f"spec.md missing preflight element: {needle}")
if "R = 20 true replicates per family cell" not in spec:
    fails[5].append("spec.md does not state R = 20 per cell")
if "No search has run" not in reg:
    fails[5].append("registration does not state that no search has run")
if "14cc915160ed765ddbc1c80252c011ea7894937a8246729b6537cb371263a4ee" not in reg:
    fails[5].append("registration spec.md pin is not the amended 14cc9151… pin")

# ---- TC-116-06 non-interference (record side) ----
if "## 9. Non-interference" not in spec:
    fails[6].append("spec.md lacks the non-interference section")
flat_spec = " ".join(spec.split())
for needle in ["moves no standing, verdict, anchor, or tally",
               "does not re-run Spec 110's battery",
               "is HELD by the owner"]:
    if " ".join(needle.split()) not in flat_spec:
        fails[6].append(f"spec.md non-interference missing: {needle[:50]}")
if "No standing, verdict, anchor, or" not in " ".join(reg.split()):
    fails[6].append("registration does not state non-interference")

ok = True
for n in (3, 4, 5, 6):
    if fails[n]:
        ok = False
        print(f"TC-116-0{n} FAIL")
        for f in fails[n]:
            print(" -", f)
    else:
        print(f"TC-116-0{n} PASS")
sys.exit(0 if ok else 1)
