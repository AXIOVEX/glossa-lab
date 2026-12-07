#!/usr/bin/env python3
"""TC-128-01 — package form check for Spec 128. Payload verdict = exit code."""
import json, re, sys, os

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))  # spec dir
fails = []

bundle = json.load(open(os.path.join(ROOT, "aee-claims.json")))
ids = [c["id"] for c in bundle["claims"]]
want = [f"C128-{i}" for i in range(1, 8)]
if ids != want:
    fails.append(f"bundle ids {ids} != {want}")

claims_md = open(os.path.join(ROOT, "claims.md")).read()
md_ids = re.findall(r"\*\*(C128-\d+) —", claims_md)
if md_ids != want:
    fails.append(f"claims.md ids {md_ids} != {want}")

for c in bundle["claims"]:
    if not c.get("falsification_tests"):
        fails.append(f"{c['id']}: no falsifier in bundle")
    if "Does not establish" not in c.get("text", ""):
        fails.append(f"{c['id']}: no does-not-establish in bundle text")
for cid in want:
    seg = claims_md.split(f"**{cid} —")[1].split("**C128-")[0] if f"**{cid} —" in claims_md else ""
    if "*Falsifier:*" not in seg:
        fails.append(f"{cid}: no falsifier in claims.md")
    if "*Does not establish" not in seg:
        fails.append(f"{cid}: no does-not-establish in claims.md")

spec = open(os.path.join(ROOT, "spec.md")).read()
flat = " ".join(spec.split())
for needle in [
    "Registration only",
    "corpus-level generation and ranking of candidate readings for the ICS texts",
    "Too Thin to Test",
    "130f5d3a7a3a0ca1b4f6e52be4730f1aee27f5b830b83e1461583e334a44aff8",
    "[2, 3, 12, 6, 10, 7, 7, 2, 5]",
    "NOT SCOREABLE AT THIS FREEZE",
    "RANKING NULL",
    "admission line",
    "G-1 (witness growth, our own route)",
    "G-2 (corpus growth, the owner's act)",
    "KC-1 (pin or derivation failure)",
    "KC-2 (preflight failure)",
    "KC-3 (seal)",
    "KC-4 (design change)",
    "KC-5 (presentation)",
]:
    if " ".join(needle.split()) not in flat:
        fails.append(f"spec.md missing: {needle}")

for name in ["spec.md", "claims.md", "plan.md", "tasks.md", "test-cases.md", "aee-claims.json"]:
    if not os.path.exists(os.path.join(ROOT, name)):
        fails.append(f"missing package file: {name}")

if fails:
    print("TC-128-01 FAIL")
    for f in fails:
        print(" -", f)
    sys.exit(1)
print("TC-128-01 PASS")
