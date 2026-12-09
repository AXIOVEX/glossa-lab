#!/usr/bin/env python3
"""TC-127-01 — package form check for Spec 127. Payload verdict = exit code."""
import json, re, sys, os

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))  # spec dir
fails = []

bundle = json.load(open(os.path.join(ROOT, "aee-claims.json")))
ids = [c["id"] for c in bundle["claims"]]
want = [f"C127-{i}" for i in range(1, 8)]
if ids != want:
    fails.append(f"bundle ids {ids} != {want}")

claims_md = open(os.path.join(ROOT, "claims.md")).read()
md_ids = re.findall(r"\*\*(C127-\d+) —", claims_md)
if md_ids != want:
    fails.append(f"claims.md ids {md_ids} != {want}")

for c in bundle["claims"]:
    if not c.get("falsification_tests"):
        fails.append(f"{c['id']}: no falsifier in bundle")
    if "Does not establish" not in c.get("text", ""):
        fails.append(f"{c['id']}: no does-not-establish in bundle text")
for cid in want:
    seg = claims_md.split(f"**{cid} —")[1].split("**C127-")[0] if f"**{cid} —" in claims_md else ""
    if "*Falsifier:*" not in seg:
        fails.append(f"{cid}: no falsifier in claims.md")
    if "*Does not establish" not in seg:
        fails.append(f"{cid}: no does-not-establish in claims.md")

spec = open(os.path.join(ROOT, "spec.md")).read()
flat = " ".join(spec.split())
for needle in [
    "Registration only",
    "CONTEXT CHANNEL",
    "1e91e3a0c52626482bc4015b597df862e7818602dab48a7e870240ab2e567bc4",
    "1215f194be37d3c03c22638a0710e55f4e5d80bc306b6fbd61b42ea7cc0c4055",
    "b731c7dd4c50725a40f349f356c33505c318dd5dbca66d0f335018aa41577389",
    "335 development / 33 held out",
    "funerary 223, royal/temple 41, document 42, graffito 22, other 7",
    "G-127-1",
    "KC-1 (pin mismatch)",
    "KC-2 (seal breach)",
    "KC-3 (circularity breach)",
    "KC-4 (preflight failure)",
    "KC-5 (bar discipline)",
    "KC-6 (boundary breach)",
]:
    if " ".join(needle.split()) not in flat:
        fails.append(f"spec.md missing: {needle}")

for name in ["spec.md", "claims.md", "plan.md", "tasks.md", "test-cases.md", "aee-claims.json"]:
    if not os.path.exists(os.path.join(ROOT, name)):
        fails.append(f"missing package file: {name}")

if fails:
    print("TC-127-01 FAIL")
    for f in fails:
        print(" -", f)
    sys.exit(1)
print("TC-127-01 PASS")
