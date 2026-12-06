#!/usr/bin/env python3
"""TC-122-01 — package form check for Spec 122. Payload verdict = exit code."""
import json, re, sys, os

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))  # spec dir
fails = []

bundle = json.load(open(os.path.join(ROOT, "aee-claims.json")))
ids = [c["id"] for c in bundle["claims"]]
want = [f"C122-{i}" for i in range(1, 8)]
if ids != want:
    fails.append(f"bundle ids {ids} != {want}")

claims_md = open(os.path.join(ROOT, "claims.md")).read()
md_ids = re.findall(r"\*\*(C122-\d+) —", claims_md)
if md_ids != want:
    fails.append(f"claims.md ids {md_ids} != {want}")

for c in bundle["claims"]:
    if not c.get("falsification_tests"):
        fails.append(f"{c['id']}: no falsifier in bundle")
    if "Does not establish" not in c.get("text", ""):
        fails.append(f"{c['id']}: no does-not-establish in bundle text")
for cid in want:
    seg = claims_md.split(f"**{cid} —")[1].split("**C122-")[0] if f"**{cid} —" in claims_md else ""
    if "*Falsifier:*" not in seg:
        fails.append(f"{cid}: no falsifier in claims.md")
    if "*Does not establish" not in seg:
        fails.append(f"{cid}: no does-not-establish in claims.md")

spec = open(os.path.join(ROOT, "spec.md")).read()
flat = " ".join(spec.split())
for needle in [
    "RT-E2", "owner-gated and is NOT part of this study",
    "224 rows in all", "Perna 2015",
    "KC-1 (undetermined discipline)", "KC-2 (package pin mismatch)",
    "KC-3 (rule-table breach)",
    "primary-stratum Eteocypriot witnesses", "other syllabic",
    "non-syllabic / context", "correction note",
    "does not modify the published Hugging Face dataset",
    "PROGRAM-STATE.md is not edited by this leg",
]:
    if " ".join(needle.split()) not in flat:
        fails.append(f"spec.md missing: {needle}")

for name in ["spec.md", "claims.md", "plan.md", "tasks.md", "test-cases.md", "aee-claims.json"]:
    if not os.path.exists(os.path.join(ROOT, name)):
        fails.append(f"missing package file: {name}")

if fails:
    print("TC-122-01 FAIL")
    for f in fails:
        print(" -", f)
    sys.exit(1)
print("TC-122-01 PASS")
