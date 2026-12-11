"""TC-130 executable checks (counts, act joins, schema).

The guard/planted-violation/audit-v2 recomputation checks live in
backend/tests/test_spec130_dedr_guard.py; this script checks the
canonical act joins and the amended anchors schema standalone.
"""
import collections
import hashlib
import importlib.util
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
REC = ROOT / "specs/130-dedr-citation-correction/records"
anchors_raw = (ROOT / "backend/reports/INDUS_FINAL_ANCHORS.json").read_bytes()
doc = json.loads(anchors_raw)
a = doc["anchors"]
act = json.loads((REC / "canonical-act.json").read_text())
rows = {r["sign"]: r for r in act["rows"]}

assert hashlib.sha256(anchors_raw).hexdigest() == act["anchors_sha256_after"]
assert len(a) == 287 and set(a) == set(rows)
assert collections.Counter(v["confidence"] for v in a.values()) == {
    "HIGH": 45, "MEDIUM": 69, "LOW": 60, "CANDIDATE": 113}
assert sum(v["strict_set"] for v in a.values()) == 73
assert doc["metadata"]["spec029_phase_h_annotation"]["strict_set_rule"][
    "strict_count"] == 73
assert all(a[s]["reading"] == rows[s]["reading"] for s in a)
changed = [s for s in a if rows[s].get("tier_before") != rows[s].get("tier_after")]
print(f"tier-changed rows in act: {len(changed)}")
assert act["counts"]["tier_changes"] == 121
assert len(act["nineteen_to_R"]) == 19
for entry in act["nineteen_to_R"]:
    sign = entry["sign"] if isinstance(entry, dict) else entry
    assert rows[sign]["class_after"] == "R", sign
assert '"dedr' not in anchors_raw.decode("utf-8")

spec = importlib.util.spec_from_file_location(
    "ann", ROOT / "specs/029-tao-claim-lifecycle/annotate_phase_h_anchors.py")
ann = importlib.util.module_from_spec(spec)
spec.loader.exec_module(ann)
result = ann.verify()
assert result["valid"], result["problems"]
print("TC-130-01..04 standalone joins + schema: ALL PASS")
