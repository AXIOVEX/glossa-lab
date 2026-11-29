#!/usr/bin/env python3
"""TC-115-03 (census form), TC-115-04 (adjudication design form),
TC-115-05 (preflight execution record), TC-115-06 (non-interference,
tree-diff leg executed by the coordinator over git; this script
checks the record-side conditions). Exit 0 = PASS for each."""
import json, os, re, sys

HERE = os.path.dirname(os.path.abspath(__file__))
fails = {3: [], 4: [], 5: [], 6: []}

# ---- TC-115-03 census form ----
census = open(os.path.join(HERE, "hypothesis-census-2026-11-28.md"), encoding="utf-8").read()
summary = open(os.path.join(HERE, "hypothesis-census-summary-2026-11-28.md"), encoding="utf-8").read()
for lang in ["Indus", "Eteocypriot", "Meroitic"]:
    if lang not in census:
        fails[3].append(f"census missing {lang}")
summary_flat = re.sub(r"\s+", " ", summary)
for marker in ["TESTABLE NOW", "NAMED NEW DATA", "NOT TESTABLE"]:
    if marker not in summary_flat:
        fails[3].append(f"summary missing verdict class {marker}")
if "21" not in summary:
    fails[3].append("summary does not state 21 cells")

# ---- TC-115-04 design form ----
design = open(os.path.join(HERE, "indus-structure-adjudication-design-2026-11-28.md"), encoding="utf-8").read()
if "A3" not in design:
    fails[4].append("design does not name A3")
# A4 must never be positively defined as mutual information:
for m in re.finditer(r"A4[^\n.]{0,80}mutual information", design):
    seg = m.group(0).lower()
    if not any(neg in seg for neg in ["not", "never", "no longer", "mislabel", "incorrect"]):
        fails[4].append(f"possible positive A4-as-MI statement: {m.group(0)!r}")
for row in ["EXPLAINED BY", "NOT ADJUDICABLE", "CANDIDATE NOT EXPLAINED"]:
    if row not in design:
        fails[4].append(f"decision rule missing row {row}")
if "encryption" in design and "intent" not in design:
    fails[4].append("design mentions encryption without the intent disclaimer context")

# ---- TC-115-05 preflight record ----
pf = json.load(open(os.path.join(HERE, "indus-structure-adjudication-preflight-output.json"), encoding="utf-8"))
if pf.get("preflight") != "PASS":
    fails[5].append("preflight output is not PASS")
legs = pf.get("legs", {})
if abs(legs.get("PF-0", {}).get("indus_A3_recomputed", 0) - 0.5970562957575319) > 1e-12:
    fails[5].append("PF-0 recomputed A3 differs from filed value")
if legs.get("PF-1", {}).get("detections") != 20:
    fails[5].append("PF-1 detections != 20")
if legs.get("PF-2", {}).get("false_fires") != 0:
    fails[5].append("PF-2 false_fires != 0")
rec = open(os.path.join(HERE, "indus-structure-adjudication-preflight-execution-2026-11-28.md"), encoding="utf-8").read()
for fig in ["20/20", "0/20", "0.5970562957575319"]:
    if fig not in rec:
        fails[5].append(f"execution record missing figure {fig}")

# ---- TC-115-06 record-side ----
spec = open(os.path.join(os.path.dirname(HERE), "spec.md"), encoding="utf-8").read()
if "## 6. Non-interference" not in spec:
    fails[6].append("spec.md lacks the non-interference section")

ok = True
for n in (3, 4, 5, 6):
    if fails[n]:
        ok = False
        print(f"TC-115-0{n} FAIL"); [print(" -", f) for f in fails[n]]
    else:
        print(f"TC-115-0{n} PASS")
sys.exit(0 if ok else 1)
