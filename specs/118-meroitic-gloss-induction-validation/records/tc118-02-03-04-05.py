#!/usr/bin/env python3
"""TC-118-02/03/04/05 — form checks for Spec 118. Payload verdict = exit code.

02 channel separation; 03 preflight and bars; 04 validation designation and
closures; 05 non-interference (the spec states it, and this registration's
own text performs no execution: no candidate, no closure result, and no
reserve content stands anywhere in the package).
"""
import os, re, sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
spec = open(os.path.join(ROOT, "spec.md"), encoding="utf-8").read()
flat = " ".join(spec.split())
fails = {2: [], 3: [], 4: [], 5: []}

def need(tc, *needles):
    for n in needles:
        if " ".join(n.split()) not in flat:
            fails[tc].append(f"missing: {n}")

# TC-118-02 — channel separation
need(2,
     "All site strings pass through the registered normalisation tables before any join",
     "bb5a3be4be4c868cb554fb1c68ad4c9164c8f216cab2dbb8b035cd5c0eace650",
     "Standing moves only on M",
     "under each registered rival separately",
     "the isolate-null rival is **no pool**",
     "never merged, never averaged",
     "cultural-contact evidence only",
     "structurally incapable of counting as family evidence",
     "Egyptian is Afroasiatic",
     "smuggle rival R2's conclusion into the priors",
     "KC-3 (channel leakage)")

# TC-118-03 — preflight and bars
need(3,
     "leave-one-out over the 39 confirmed lexemes",
     "top 5 for at least 80% of the 39 rotations (at least 32 of 39)",
     "seed **11801**",
     "no scoreable output",
     "penalized margin **≥ 10 nats**",
     "seed 9801",
     "**≥ 5 tokens** per scored form",
     "**2 nats charged per free choice**",
     "wrong-family control",
     "full generation provenance",
     "Ranked candidate sets with margins, never proclaimed readings")

# TC-118-04 — validation designation and closures
need(4,
     "REM 1327–1342, REM 1343–1367, REM 0023F, and REM 1368–1379; 54 entries",
     "for this validation use only",
     "identity reconciliation",
     "excluded from generation in its entirety",
     "**FORWARD.**",
     "**BACKWARD.**",
     "**SHUFFLE.**",
     "seed **11802**",
     "seed **11803**",
     "the method fails, not the data",
     "All three closures are required",
     "revises the search design, never the bar")

# TC-118-05 — non-interference, and nothing executed at registration
need(5,
     "moves no standing, verdict, anchor, or tally anywhere in the program",
     "executes no part of the study",
     "the sealed reserve stays sealed")
pkg_text = ""
for name in os.listdir(ROOT):
    if name.endswith((".md", ".json")):
        pkg_text += open(os.path.join(ROOT, name), encoding="utf-8").read()
for banned in ["VALIDATED READING:", "closure result:", "candidate gloss of record:"]:
    if banned in pkg_text:
        fails[5].append(f"package carries an executed result marker: {banned}")

rc = 0
for tc in (2, 3, 4, 5):
    if fails[tc]:
        rc = 1
        print(f"TC-118-0{tc} FAIL")
        for f in fails[tc]:
            print(" -", f)
    else:
        print(f"TC-118-0{tc} PASS")
sys.exit(rc)
