#!/usr/bin/env python3
"""TC-117-03 (witness pin form), TC-117-04 (protocol and consequence
form), TC-117-05 (non-interference, record side) for Spec 117.
Exit 0 = PASS for each. Payload verdict = exit code."""
import hashlib, os, sys

HERE = os.path.dirname(os.path.abspath(__file__))
SPEC_DIR = os.path.dirname(HERE)
ROOT = os.path.dirname(os.path.dirname(SPEC_DIR))  # repo root
fails = {3: [], 4: [], 5: []}

spec = open(os.path.join(SPEC_DIR, "spec.md"), encoding="utf-8").read()
flat = " ".join(spec.split())

def need(n, bucket):
    if " ".join(n.split()) not in flat:
        fails[bucket].append(f"spec.md missing: {n}")

# ---- TC-117-03 witness pin form ----
WITNESS_SHA = "629d6829234b6c3b2bc0ef28c30e63e0515147275f3e401866389cd24809d72f"
WITNESS_SIZE = 1547611
need("glossa-custody/spec096/ics196-masson-ill-2026-12-01/ masson-ics-pp206-209.pdf", 3)
need(WITNESS_SHA, 3)
need("never redistributed, and never committed to this repository", 3)
need("Pl. XXIX, 2", 3)
need("was **not** supplied", 3)
need("not** against the Sittig photograph itself", 3)
# no copy of the witness anywhere in the tree: a byte-identical copy has
# the witness's exact size; hash every tree file of that size.
suspects = []
for dirpath, dirnames, filenames in os.walk(ROOT):
    if ".git" in dirpath.split(os.sep):
        continue
    dirnames[:] = [d for d in dirnames if d != ".git"]
    for fn in filenames:
        p = os.path.join(dirpath, fn)
        try:
            if os.path.getsize(p) == WITNESS_SIZE:
                suspects.append(p)
        except OSError:
            pass
for p in suspects:
    h = hashlib.sha256(open(p, "rb").read()).hexdigest()
    if h == WITNESS_SHA:
        fails[3].append(f"witness copy found in tree: {p}")
for dirpath, dirnames, filenames in os.walk(SPEC_DIR):
    for fn in filenames:
        if fn.lower().endswith(".pdf"):
            fails[3].append(f"PDF under the spec directory: {os.path.join(dirpath, fn)}")

# ---- TC-117-04 protocol and consequence form ----
for n in [
    "Two independent passes",
    "without sight of the first pass's output",
    "finding aid only and is never the transcription of record",
    "Position by position over all 54 positions and all 10 boundaries",
    "**AGREE**",
    "**SIGN**",
    "**CERTAINTY**",
    "**SEGMENTATION**",
    "UNRESOLVED AT THIS WITNESS",
    "Outcome A",
    "Outcome B",
    "corpus-amendment proposal laid before the owner for adjudication",
    "not** executed by this study",
    "Mixed outcomes",
    "parallel input, not a dependency",
    "KC-1 (illegible witness)",
    "KC-2 (pass disagreement)",
    "KC-3 (witness pin mismatch)",
    "At registration, no pass has been made",
]:
    if n.startswith("At registration"):
        reg = open(os.path.join(HERE, "registration-2026-12-01.md"), encoding="utf-8").read()
        if "no pass has been made" not in " ".join(reg.split()):
            fails[4].append("registration record does not state that no pass has been made")
        continue
    need(n, 4)

# ---- TC-117-05 non-interference (record side) ----
need("## 7. Non-interference", 5)
for n in [
    "moves no standing, verdict, anchor, tally, frequency, denominator, or floor",
    "Spec 109 Stage 4's RANKING NULL stands",
    "the sealed validation reserve (REM 1327–1379) is not touched",
]:
    need(n, 5)
corpus = os.path.join(ROOT, "specs/096-eteocypriot-program/corpus/corpus.json")
h = hashlib.sha256(open(corpus, "rb").read()).hexdigest()
if h != "2954283d6250803d25c98679174e2e534cb7a2c11e57b10711f9873198d23597":
    fails[5].append(f"frozen corpus hash {h} != pin")

labels = {3: "TC-117-03", 4: "TC-117-04", 5: "TC-117-05"}
bad = False
for k in (3, 4, 5):
    if fails[k]:
        bad = True
        print(f"{labels[k]} FAIL")
        for f in fails[k]:
            print(" -", f)
    else:
        print(f"{labels[k]} PASS")
sys.exit(1 if bad else 0)
