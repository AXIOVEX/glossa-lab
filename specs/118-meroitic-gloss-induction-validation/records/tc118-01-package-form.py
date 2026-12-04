#!/usr/bin/env python3
"""TC-118-01 — package form check for Spec 118. Payload verdict = exit code."""
import json, re, sys, os

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))  # spec dir
fails = []

bundle = json.load(open(os.path.join(ROOT, "aee-claims.json")))
ids = [c["id"] for c in bundle["claims"]]
want = [f"C118-{i}" for i in range(1, 9)]
if ids != want:
    fails.append(f"bundle ids {ids} != {want}")

claims_md = open(os.path.join(ROOT, "claims.md")).read()
md_ids = re.findall(r"\*\*(C118-\d+) —", claims_md)
if md_ids != want:
    fails.append(f"claims.md ids {md_ids} != {want}")

for c in bundle["claims"]:
    if not c.get("falsification_tests"):
        fails.append(f"{c['id']}: no falsifier in bundle")
    if "Does not establish" not in c.get("text", ""):
        fails.append(f"{c['id']}: no does-not-establish in bundle text")
for cid in want:
    seg = claims_md.split(f"**{cid} —")[1].split("**C118-")[0] if f"**{cid} —" in claims_md else ""
    if "*Falsifier:*" not in seg:
        fails.append(f"{cid}: no falsifier in claims.md")
    if "*Does not establish" not in seg:
        fails.append(f"{cid}: no does-not-establish in claims.md")

spec = open(os.path.join(ROOT, "spec.md"), encoding="utf-8").read()
flat = " ".join(spec.split())
for needle in [
    "## 1. Objective and commission",
    "## 2. Generation (fixed in advance)",
    "## 3. The three scoring channels, and their separation",
    "## 4. Scoring rule and the generator conformance preflight",
    "## 5. What the study may claim",
    "## 6. Validation — the sealed reserve, designated for this use",
    "## 7. Kill criteria",
    "## 8. Sequencing and closure",
    "## 9. Non-interference",
    "discovery part 4",
    "39 confirmed anchor lexemes",
]:
    n = " ".join(needle.split())
    if n not in flat and needle not in spec:
        fails.append(f"spec.md missing: {needle}")

if fails:
    print("TC-118-01 FAIL")
    for f in fails:
        print(" -", f)
    sys.exit(1)
print("TC-118-01 PASS — bundle ids and order equal claims.md C118-1..C118-8; "
      "every claim carries a falsifier and a does-not-establish line in both "
      "files; spec.md states the commission and discovery-part placement, the "
      "generation design, the channels and their separation, the scoring rule "
      "and preflight, the claim discipline, the validation, the kill criteria, "
      "the sequencing, and the non-interference.")
sys.exit(0)
