#!/usr/bin/env python3
"""TC-117-01 — package form check for Spec 117. Payload verdict = exit code."""
import json, re, sys, os

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))  # spec dir
fails = []

bundle = json.load(open(os.path.join(ROOT, "aee-claims.json")))
ids = [c["id"] for c in bundle["claims"]]
want = [f"C117-{i}" for i in range(1, 7)]
if ids != want:
    fails.append(f"bundle ids {ids} != {want}")

claims_md = open(os.path.join(ROOT, "claims.md")).read()
md_ids = re.findall(r"\*\*(C117-\d+) —", claims_md)
if md_ids != want:
    fails.append(f"claims.md ids {md_ids} != {want}")

for c in bundle["claims"]:
    if not c.get("falsification_tests"):
        fails.append(f"{c['id']}: no falsifier in bundle")
    if "Does not establish" not in c.get("text", ""):
        fails.append(f"{c['id']}: no does-not-establish in bundle text")
for cid in want:
    seg = claims_md.split(f"**{cid} —")[1].split("**C117-")[0] if f"**{cid} —" in claims_md else ""
    if "*Falsifier:*" not in seg:
        fails.append(f"{cid}: no falsifier in claims.md")
    if "*Does not establish" not in seg:
        fails.append(f"{cid}: no does-not-establish in claims.md")

spec = open(os.path.join(ROOT, "spec.md"), encoding="utf-8").read()
flat = " ".join(spec.split())
for needle in [
    "## 1. Objective and commission",
    "## 2. The objects and the pins",
    "## 3. The named positions of interest (fixed in advance)",
    "## 4. The comparison protocol (frozen at registration)",
    "## 5. The consequence map (fixed in advance)",
    "## 6. Sequencing and closure",
    "## 7. Non-interference",
    "## 8. Kill criteria",
    "C-4",
    "fresh registration",
]:
    n = " ".join(needle.split())
    if n not in flat and needle not in spec:
        fails.append(f"spec.md missing: {needle}")

if fails:
    print("TC-117-01 FAIL")
    for f in fails:
        print(" -", f)
    sys.exit(1)
print("TC-117-01 PASS — bundle ids and order equal claims.md C117-1..C117-6; "
      "every claim carries a falsifier and a does-not-establish line in both "
      "files; spec.md states the objective and C-4 route, the objects and "
      "pins, the named positions, the protocol, the consequence map, the "
      "sequencing and closure, the non-interference, and the kill criteria.")
sys.exit(0)
