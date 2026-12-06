#!/usr/bin/env python3
"""TC-123-01 — package form check for Spec 123. Payload verdict = exit code."""
import json, re, sys, os

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))  # spec dir
fails = []

bundle = json.load(open(os.path.join(ROOT, "aee-claims.json")))
ids = [c["id"] for c in bundle["claims"]]
want = [f"C123-{i}" for i in range(1, 8)]
if ids != want:
    fails.append(f"bundle ids {ids} != {want}")

claims_md = open(os.path.join(ROOT, "claims.md")).read()
md_ids = re.findall(r"\*\*(C123-\d+) —", claims_md)
if md_ids != want:
    fails.append(f"claims.md ids {md_ids} != {want}")

for c in bundle["claims"]:
    if not c.get("falsification_tests"):
        fails.append(f"{c['id']}: no falsifier in bundle")
    if "Does not establish" not in c.get("text", ""):
        fails.append(f"{c['id']}: no does-not-establish in bundle text")
for cid in want:
    seg = claims_md.split(f"**{cid} —")[1].split("**C123-")[0] if f"**{cid} —" in claims_md else ""
    if "*Falsifier:*" not in seg:
        fails.append(f"{cid}: no falsifier in claims.md")
    if "*Does not establish" not in seg:
        fails.append(f"{cid}: no does-not-establish in claims.md")

spec = open(os.path.join(ROOT, "spec.md")).read()
flat = " ".join(spec.split())
for needle in [
    "RT-M3", "Registration only",
    "434 candidate-new", "CT-uncovered-by-form",
    "Rule Q (source quarantine)", "Rule A (channel attribution)",
    "Rule L (LLM contamination)", "Rule D (direct-lookup exclusion)",
    "TH-1 (detection-rate admissibility)", "TH-3 (Stage B verdict bar)",
    "KC-1 (quarantine breach)", "KC-6 (seal breach)",
    "Part V constraint-based arms test",
    "PROGRAM-STATE.md is not edited by this leg",
]:
    if " ".join(needle.split()) not in flat:
        fails.append(f"spec.md missing: {needle}")

for name in ["spec.md", "claims.md", "plan.md", "tasks.md", "test-cases.md", "aee-claims.json"]:
    if not os.path.exists(os.path.join(ROOT, name)):
        fails.append(f"missing package file: {name}")

if fails:
    print("TC-123-01 FAIL")
    for f in fails:
        print(" -", f)
    sys.exit(1)
print("TC-123-01 PASS")
