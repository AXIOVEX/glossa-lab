#!/usr/bin/env python3
"""TC-113-01 — package form check for Spec 113. Payload verdict = exit code."""
import json, re, sys, os

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))  # spec dir
fails = []

bundle = json.load(open(os.path.join(ROOT, "aee-claims.json")))
ids = [c["id"] for c in bundle["claims"]]
want = [f"C113-{i}" for i in range(1, 13)]
if ids != want:
    fails.append(f"bundle ids {ids} != {want}")

claims_md = open(os.path.join(ROOT, "claims.md")).read()
md_ids = re.findall(r"\*\*(C113-\d+) —", claims_md)
if md_ids != want:
    fails.append(f"claims.md ids {md_ids} != {want}")

for c in bundle["claims"]:
    if not c.get("falsification_tests"):
        fails.append(f"{c['id']}: no falsifier in bundle")
    if "Does not establish" not in c.get("text", ""):
        fails.append(f"{c['id']}: no does-not-establish in bundle text")
for cid in want:
    seg = claims_md.split(f"**{cid} —")[1].split("**C113-")[0] if f"**{cid} —" in claims_md else ""
    if "*Falsifier:*" not in seg:
        fails.append(f"{cid}: no falsifier in claims.md")
    if "*Does not establish" not in seg:
        fails.append(f"{cid}: no does-not-establish in claims.md")

spec = open(os.path.join(ROOT, "spec.md")).read()
for needle in ["## 1. The objective",
               "## 2. The control set (known ground truth)",
               "## 3. Relation types under search",
               "**Direct descent**", "**Contact and borrowing**",
               "**Substrate effects**", "**Areal convergence**",
               "**Shared conceptual and cultural inheritance**",
               "## 4. The six evidence channels",
               "Channel 1 — Linguistic comparanda (scoring)",
               "Channel 2 — Geography and find context (scoring)",
               "Channel 3 — Culture and religion (scoring, bounded)",
               "Channel 4 — Population history (constraint)",
               "Channel 5 — Chronology and environment (constraint)",
               "Channel 6 — Celestial records (context)",
               "Channels 4–6 are context and\nconstraint channels",
               "## 5. Generation and adjudication",
               "ranked candidate sets with margins",
               "## 6. Relation to Spec 102 and Spec 109 Stage 5",
               "## 7. Sequencing and first workstreams",
               "**W1 — Comparanda assembly (Channel 1).**",
               "**W3 — Gloss-induction design, ready to fire.**",
               "**W4 — Constraint assemblies (Channels 4–6).**",
               "## 8. Kill criteria",
               "**KC-1.**", "**KC-2.**", "**KC-3.**", "**KC-4.**"]:
    if needle not in spec:
        fails.append(f"spec.md missing: {needle}")
if spec.count("**Preflight:**") < 6:
    fails.append(f"spec.md preflights: {spec.count('**Preflight:**')} < 6")

if fails:
    print("TC-113-01 FAIL")
    for f in fails:
        print(" -", f)
    sys.exit(1)
print("TC-113-01 PASS — ids/order equal C113-1..C113-12; falsifiers and "
      "does-not-establish lines present in both files; spec.md states the objective, "
      "the control set, the five relation types, the six channels each with its "
      "preflight and its scoring/constraint character, the generation discipline, "
      "the Spec 102/109 relation, the sequencing with W1–W4, and the kill criteria.")
sys.exit(0)
