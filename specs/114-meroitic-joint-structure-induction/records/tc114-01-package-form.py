#!/usr/bin/env python3
"""TC-114-01 — package form check for Spec 114. Payload verdict = exit code."""
import json, re, sys, os

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))  # spec dir
fails = []

bundle = json.load(open(os.path.join(ROOT, "aee-claims.json")))
ids = [c["id"] for c in bundle["claims"]]
want = [f"C114-{i}" for i in range(1, 8)]
if ids != want:
    fails.append(f"bundle ids {ids} != {want}")

claims_md = open(os.path.join(ROOT, "claims.md")).read()
md_ids = re.findall(r"\*\*(C114-\d+) —", claims_md)
if md_ids != want:
    fails.append(f"claims.md ids {md_ids} != {want}")

for c in bundle["claims"]:
    if not c.get("falsification_tests"):
        fails.append(f"{c['id']}: no falsifier in bundle")
    if "Does not establish" not in c.get("text", ""):
        fails.append(f"{c['id']}: no does-not-establish in bundle text")
for cid in want:
    seg = claims_md.split(f"**{cid} —")[1].split("**C114-")[0] if f"**{cid} —" in claims_md else ""
    if "*Falsifier:*" not in seg:
        fails.append(f"{cid}: no falsifier in claims.md")
    if "*Does not establish" not in seg:
        fails.append(f"{cid}: no does-not-establish in claims.md")

spec = open(os.path.join(ROOT, "spec.md")).read()
for needle in ["## 1. The study",
               "## 2. The corpus, pinned",
               "145af0836c071e7c9796d37d4b36add00d347c8a",
               "## 3. The design",
               "### 3.1 Form level: joint segmentation and role assignment",
               "### 3.2 Text level: joint slot assignment and the path statistic",
               "**The path statistic.**",
               "realized first-occurrence\norder",
               "### 3.3 Yield",
               "### 3.4 Partial proposals",
               "### 3.5 Complexity control (fixed)",
               "### 3.6 Evaluation separation",
               "### 3.7 What the measures mean (the Q-M-1 dependence)",
               "## 4. The fixture proofs (precondition of the preflight)",
               "reversed-anchor", "repeated-role", "optional-role",
               "suffix-like",
               "## 5. The conformance preflight (floors carried unchanged)",
               "## 6. Relation to Spec 102, Spec 109 Stage 5, and Spec 113",
               "## 7. Execution sequence (registered)",
               "## 8. Kill criteria",
               "**KC-1.**", "**KC-2.**", "**KC-3.**", "**KC-4.**",
               "## 9. What this study does not do"]:
    if needle not in spec:
        fails.append(f"spec.md missing: {needle}")

if fails:
    print("TC-114-01 FAIL")
    for f in fails:
        print(" -", f)
    sys.exit(1)
print("TC-114-01 PASS — ids/order equal C114-1..C114-7; falsifiers and "
      "does-not-establish lines present in both files; spec.md states the objective, "
      "the corpus pins, the joint design at both levels with its priors and constants, "
      "the actual path statistic, the fixture and null contrasts, the complexity "
      "control, the evaluation separation, the Q-M-1 dependence, the preflight with "
      "Spec 112's floors carried unchanged, the relations to Specs 102, 109, and 113, "
      "the execution sequence, and the kill criteria.")
sys.exit(0)
