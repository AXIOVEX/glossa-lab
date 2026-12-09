#!/usr/bin/env python3
"""TC-125-01 — package form check for Spec 125. Payload verdict = exit code."""
import json, re, sys, os

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))  # spec dir
fails = []

bundle = json.load(open(os.path.join(ROOT, "aee-claims.json")))
ids = [c["id"] for c in bundle["claims"]]
want = [f"C125-{i}" for i in range(1, 8)]
if ids != want:
    fails.append(f"bundle ids {ids} != {want}")

claims_md = open(os.path.join(ROOT, "claims.md")).read()
md_ids = re.findall(r"\*\*(C125-\d+) —", claims_md)
if md_ids != want:
    fails.append(f"claims.md ids {md_ids} != {want}")

for c in bundle["claims"]:
    if not c.get("falsification_tests"):
        fails.append(f"{c['id']}: no falsifier in bundle")
    if "Does not establish" not in c.get("text", ""):
        fails.append(f"{c['id']}: no does-not-establish in bundle text")
for cid in want:
    seg = claims_md.split(f"**{cid} —")[1].split("**C125-")[0] if f"**{cid} —" in claims_md else ""
    if "*Falsifier:*" not in seg:
        fails.append(f"{cid}: no falsifier in claims.md")
    if "*Does not establish" not in seg:
        fails.append(f"{cid}: no does-not-establish in claims.md")

spec = open(os.path.join(ROOT, "spec.md")).read()
flat = " ".join(spec.split())
for needle in [
    "Registration only",
    "Phase 3",
    "434 CANDIDATE_NEW_SEALED",
    "candidate-grade",
    "G-C1 (grouping integrity)", "G-C2 (tier integrity)",
    "G-C3 (protection)", "G-C4 (freeze)",
    "G-C5 (candidate-grade objects)",
    "T1 — verified sign-image alignments",
    "T5 — synthetic augmentation only",
    "Line-level CTC",
    "explicit reading order",
    "visually admissible set L(I)",
    "ŷ_visual", "ŷ_assisted",
    "SER (sign error rate)",
    "pre-annotation",
    "Dixit et al. 2025",
    "Meroitic-first and benchmark-first",
    "not adopted",
    "KC-1 (pin failure)", "KC-2 (protection breach)",
    "KC-3 (grouping breach)", "KC-4 (design change)",
    "KC-5 (presentation)",
]:
    if " ".join(needle.split()) not in flat:
        fails.append(f"spec.md missing: {needle}")

for name in ["spec.md", "claims.md", "plan.md", "tasks.md", "test-cases.md", "aee-claims.json"]:
    if not os.path.exists(os.path.join(ROOT, name)):
        fails.append(f"missing package file: {name}")

if fails:
    print("TC-125-01 FAIL")
    for f in fails:
        print(" -", f)
    sys.exit(1)
print("TC-125-01 PASS")
