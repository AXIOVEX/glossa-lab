#!/usr/bin/env python3
"""TC-125-03/04 — form checks for Spec 125. Payload verdict = exit code.

03 construction and design form; 04 consequence and non-interference
form (the spec states both, and this registration's own text performs
no construction, training, or recognition: no benchmark item, split,
or recogniser output stands anywhere in the package).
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

# TC-125-03 — construction and design form
need(3,
     "The construction universe is exactly",
     "CORPUS_DEVELOPMENT",
     "strongest tier",
     "demotion by default, never promotion",
     "closure of the item set under the two",
     "before any training run exists under this spec",
     "G-C1 (grouping integrity)", "G-C3 (protection)",
     "G-C4 (freeze)",
     "800 transliterated lines",
     "Line-level CTC recognition",
     "language-model stages off",
     "explicit reading order",
     "rescoring **restricted to the visually",
     "can never introduce a sign",
     "Abstention is a first-class output",
     "SER (sign error rate)",
     "expected calibration error",
     "evaluated separately before any unified recogniser",
     "Performance bars are set by the first evaluation registration",
     "expressly **not adopted**",
     "never the transcription of record")

# TC-125-04 — consequence and non-interference form
need(4,
     "Registration landing (this PR)",
     "Construction landing (a follow-up PR)",
     "The study closes when the construction",
     "Training is not part of this spec under any landing",
     "moves no standing, verdict, anchor, or",
     "does not promote any of the 41 Object",
     "KC-2 (protection breach)", "KC-5 (presentation)")

bad = False
for tc in (3, 4):
    if fails[tc]:
        bad = True
        print(f"TC-125-0{tc} FAIL")
        for f in fails[tc]:
            print(" -", f)
    else:
        print(f"TC-125-0{tc} PASS")
sys.exit(1 if bad else 0)
