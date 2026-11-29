#!/usr/bin/env python3
"""TC-115-01 (package form). Bundle ids/order equal claims.md;
every claim carries a falsifier and a does-not-establish line in
both files; spec.md states the required elements. Exit 0 = PASS."""
import json, os, re, sys

HERE = os.path.dirname(os.path.abspath(__file__))
SPEC_DIR = os.path.dirname(HERE)

claims_md = open(os.path.join(SPEC_DIR, "claims.md"), encoding="utf-8").read()
bundle = json.load(open(os.path.join(SPEC_DIR, "aee-claims.json"), encoding="utf-8"))
spec = re.sub(r"\s+", " ", open(os.path.join(SPEC_DIR, "spec.md"), encoding="utf-8").read()).replace("*", "")

ids_md = re.findall(r"\*\*(C115-\d+) —", claims_md)
ids_bundle = [c["id"] for c in bundle["claims"]]
fails = []
if ids_md != [f"C115-{i}" for i in range(1, 11)]:
    fails.append(f"claims.md ids out of order/set: {ids_md}")
if ids_bundle != ids_md:
    fails.append(f"bundle ids {ids_bundle} != claims.md ids {ids_md}")
# falsifier + does-not-establish per claim in claims.md
for cid in ids_md:
    seg = claims_md.split(f"**{cid} —")[1].split("**C115-")[0]
    if "*Falsifier:*" not in seg:
        fails.append(f"{cid}: no falsifier in claims.md")
    if "*Does not establish:*" not in seg:
        fails.append(f"{cid}: no does-not-establish in claims.md")
for c in bundle["claims"]:
    if not c.get("falsification_tests"):
        fails.append(f"{c['id']}: no falsification_tests in bundle")
    if "Does not establish:" not in c["text"]:
        fails.append(f"{c['id']}: no does-not-establish in bundle text")
required = [
    "## 1. The objective", "## 2. Part 1", "## 3. Part 2",
    "## 4. Part 3", "## 5. Sequencing", "## 6. Non-interference",
    "## 7. Kill criteria", "widening rule W", "NOT TESTABLE",
    "8 TESTABLE NOW", "4 TESTABLE WITH NAMED NEW DATA", "9 NOT",
    "EXPLAINED BY", "NOT ADJUDICABLE", "CANDIDATE NOT EXPLAINED",
    "matched-multiset", "not bigram mutual information",
]
for r in required:
    if r not in spec:
        fails.append(f"spec.md missing element: {r!r}")
if fails:
    print("TC-115-01 FAIL"); [print(" -", f) for f in fails]; sys.exit(1)
print("TC-115-01 PASS")
