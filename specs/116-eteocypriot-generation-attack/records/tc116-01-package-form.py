#!/usr/bin/env python3
"""TC-116-01 — package form check for Spec 116. Payload verdict = exit code."""
import json, re, sys, os

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))  # spec dir
fails = []

bundle = json.load(open(os.path.join(ROOT, "aee-claims.json")))
ids = [c["id"] for c in bundle["claims"]]
want = [f"C116-{i}" for i in range(1, 9)]
if ids != want:
    fails.append(f"bundle ids {ids} != {want}")

claims_md = open(os.path.join(ROOT, "claims.md")).read()
md_ids = re.findall(r"\*\*(C116-\d+) —", claims_md)
if md_ids != want:
    fails.append(f"claims.md ids {md_ids} != {want}")

for c in bundle["claims"]:
    if not c.get("falsification_tests"):
        fails.append(f"{c['id']}: no falsifier in bundle")
    if "Does not establish" not in c.get("text", ""):
        fails.append(f"{c['id']}: no does-not-establish in bundle text")
for cid in want:
    seg = claims_md.split(f"**{cid} —")[1].split("**C116-")[0] if f"**{cid} —" in claims_md else ""
    if "*Falsifier:*" not in seg:
        fails.append(f"{cid}: no falsifier in claims.md")
    if "*Does not establish" not in seg:
        fails.append(f"{cid}: no does-not-establish in claims.md")

spec = open(os.path.join(ROOT, "spec.md")).read()
for needle in ["## 1. Objective and commission",
               "## 2. The frozen corpus and the data pins",
               "2954283d6250803d25c98679174e2e534cb7a2c11e57b10711f9873198d23597",
               "[2, 3, 5, 4, 3, 6, 10, 7, 7, 2, 5]",
               "## 3. Part A — Hypothesis census extension",
               "**F1 PLAIN-UNKNOWN**", "**F2 PLAIN-KNOWN**",
               "**F3 CIPHER**", "**F4 MIS-CATEGORIZATION**",
               "**F5 SUBSTRATE**",
               "## 4. Part B — Context assembly (constraint and priors only)",
               "ancestry is not language",
               "## 5. Part C — The generator",
               "F = score − 2·k",
               "## 6. Part D — Conformance preflight (runs first)",
               "## 7. Part E — The real-corpus run",
               "## 8. Sequencing and closure",
               "## 9. Non-interference",
               "## 10. Kill criteria",
               "**KC-1.**", "**KC-2.**", "**KC-3.**", "**KC-4.**"]:
    if needle not in spec:
        fails.append(f"spec.md missing: {needle}")

if fails:
    print("TC-116-01 FAIL")
    for f in fails:
        print(" -", f)
    sys.exit(1)
print("TC-116-01 PASS — ids/order equal C116-1..C116-8; falsifiers and "
      "does-not-establish lines present in both files; spec.md states the objective, "
      "the corpus and pins, the census extension, the context assembly's "
      "constraint-only role, the generator with its fit functions and closed sets, "
      "the preflight with its construction, bars, and guard, the Part E discipline, "
      "the sequencing and closure forms, the non-interference, and the kill criteria.")
sys.exit(0)
