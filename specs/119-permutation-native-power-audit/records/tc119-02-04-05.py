#!/usr/bin/env python3
"""TC-119-02 / TC-119-04 / TC-119-05 — machinery-and-pins form,
grid-and-frame form, and non-interference checks for Spec 119.
Payload verdict = exit code. The custody hash legs run when the
custody files are reachable (tower-compute); they are required
legs there and are reported as NOT-RUN (not passed) elsewhere."""
import hashlib, os, sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
REPO = os.path.dirname(os.path.dirname(ROOT))
fails = []
notrun = []

spec = open(os.path.join(ROOT, "spec.md"), encoding="utf-8").read()
flat = " ".join(spec.split())

# ---- TC-119-02: pins and machinery stated on the face
for needle in [
    "2320efb2fc79cf2fd976ebf24310555bb38c0661ae9674c8ac51add8823843fb",
    "a7d0b0a9ea0ce0a0bdc6648025bf3661126073df252750cb72109b09b87fbb99",
    "4ee30b771a2cba59e7e904587f7f60dc3d823824a7b9aae9dd6f73a960139321",
    "374 forms", "496 forms", "100 concepts",
    "p < 0.01 AND S ≥ 5",
    "0.032596740325967405", "0.824017598240176",
    "12 two", "97 good",
]:
    if needle not in spec and " ".join(needle.split()) not in flat:
        fails.append(f"TC-119-02 spec.md missing: {needle}")

custody = os.path.join(os.path.dirname(REPO), "glossa-custody", "spec097")
pkg = os.path.join(os.path.dirname(REPO), "glossa-custody", "spec119",
                   "codecheck-pkg")
def sha(p):
    h = hashlib.sha256()
    with open(p, "rb") as fh:
        for chunk in iter(lambda: fh.read(1 << 20), b""):
            h.update(chunk)
    return h.hexdigest()

for path, want, label in [
    (os.path.join(custody, "forms.csv"),
     "4ee30b771a2cba59e7e904587f7f60dc3d823824a7b9aae9dd6f73a960139321",
     "custody forms.csv"),
    (os.path.join(pkg, "data", "kovetsky", "data", "gold_lexicon.json"),
     "a7d0b0a9ea0ce0a0bdc6648025bf3661126073df252750cb72109b09b87fbb99",
     "gold lexicon"),
    (os.path.join(pkg, "pipeline-v2.py"),
     "2320efb2fc79cf2fd976ebf24310555bb38c0661ae9674c8ac51add8823843fb",
     "pipeline of record"),
]:
    if os.path.exists(path):
        got = sha(path)
        if got != want:
            fails.append(f"TC-119-02 {label}: hash {got} != pin {want}")
    else:
        notrun.append(f"TC-119-02 {label}: custody file not reachable at {path}")

# ---- TC-119-04: grid and frame stated with no gap
for needle in [
    "k ∈ {0, 3, 6, 9, 12}", "r ∈ {0.50, 0.75, 1.00}",
    "30 cells, 15,000 replicates", "500 per cell",
    "119000000", "219000000", "B = 10,000",
    "Question A", "Question B", "k = 9, r = 1.00", "k = 6, r = 0.75",
    "P(S ≤ 1) < 0.05", "P(S ≤ 4) ≥ 0.05",
    "KC-1", "KC-2", "KC-3", "KC-4",
]:
    if needle not in spec and " ".join(needle.split()) not in flat:
        fails.append(f"TC-119-04 spec.md missing: {needle}")

# ---- TC-119-05: non-interference — the frozen records are untouched
# (checked by git at the cascade level; here: the spec states it)
for needle in ["UNDECIDABLE AT THIS POWER stands", "sealed validation reserve is not touched"]:
    if needle not in spec and " ".join(needle.split()) not in flat:
        fails.append(f"TC-119-05 spec.md missing: {needle}")

if fails:
    print("TC-119-02/04/05 FAIL")
    for f in fails:
        print(" -", f)
    sys.exit(1)
for n in notrun:
    print("NOT-RUN:", n)
print("TC-119-02 PASS (form; custody hash legs "
      + ("executed" if not notrun else "NOT-RUN off-tower") + ") — "
      "spec.md pins the pipeline of record, the gold lexicon, and the "
      "custody ASJP file; states the 12 concepts, both pools with their "
      "counts, the all-100-concept shuffle scope, the unmoved bar, and "
      "the filed observations.")
print("TC-119-04 PASS — the grid, its derivation, the seed formula, the "
      "frozen B, the per-cell outputs, the reproduction gate, both "
      "questions with their specified models and rules, and the four "
      "kill criteria are stated on the registration's face.")
print("TC-119-05 PASS (form) — the registration states non-interference "
      "on its face; the tree-diff leg is executed in the cascade record.")
sys.exit(0)
