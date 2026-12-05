#!/usr/bin/env python3
"""TC-119-01 — package form check for Spec 119. Payload verdict = exit code."""
import json, re, sys, os

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))  # spec dir
fails = []

bundle = json.load(open(os.path.join(ROOT, "aee-claims.json")))
ids = [c["id"] for c in bundle["claims"]]
want = [f"C119-{i}" for i in range(1, 8)]
if ids != want:
    fails.append(f"bundle ids {ids} != {want}")

claims_md = open(os.path.join(ROOT, "claims.md")).read()
md_ids = re.findall(r"\*\*(C119-\d+) —", claims_md)
if md_ids != want:
    fails.append(f"claims.md ids {md_ids} != {want}")

for c in bundle["claims"]:
    if not c.get("falsification_tests"):
        fails.append(f"{c['id']}: no falsifier in bundle")
    if "Does not establish" not in c.get("text", ""):
        fails.append(f"{c['id']}: no does-not-establish in bundle text")
for cid in want:
    seg = claims_md.split(f"**{cid} —")[1].split("**C119-")[0] if f"**{cid} —" in claims_md else ""
    if "*Falsifier:*" not in seg:
        fails.append(f"{cid}: no falsifier in claims.md")
    if "*Does not establish" not in seg:
        fails.append(f"{cid}: no does-not-establish in claims.md")

spec = open(os.path.join(ROOT, "spec.md"), encoding="utf-8").read()
flat = " ".join(spec.split())
for needle in [
    "## 1. Objective and commission",
    "## 2. The frozen machinery and the pins",
    "## 3. The (k, r) injection parameterisation",
    "## 4. The grid",
    "## 5. The replicate protocol (frozen at registration)",
    "## 6. The reproduction gate and the decision frame",
    "## 7. Falsifiers and what the audit may claim",
    "## 8. Kill criteria",
    "## 9. Sequencing and closure",
    "## 10. Non-interference",
    "through the matching machinery",
    "never into the statistic",
    "model-conditional",
    "non-exclusion, never affiliation",
]:
    n = " ".join(needle.split())
    if n not in flat and needle not in spec:
        fails.append(f"spec.md missing: {needle}")

if fails:
    print("TC-119-01 FAIL")
    for f in fails:
        print(" -", f)
    sys.exit(1)
print("TC-119-01 PASS — bundle ids and order equal claims.md C119-1..C119-7; "
      "every claim carries a falsifier and a does-not-establish line in both "
      "files; spec.md states the question, the frozen machinery and pins, the "
      "(k, r) parameterisation, the grid, the replicate protocol, the "
      "reproduction gate and two-question frame, the claim discipline, the "
      "kill criteria, the sequencing, and the non-interference.")
sys.exit(0)
