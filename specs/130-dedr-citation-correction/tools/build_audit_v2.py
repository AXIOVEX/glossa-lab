"""Build anchor-support audit v2 (Spec 091 C091-13 / Spec 130).

Inputs are named in the output with SHA-256 pins. This is arithmetic
over filed records: WP5 audit v1, T302/T303 acts, the 2026-11-21
standings acts as amended in the canonical act, and the Spec 130
canonical act. Spec 091 T401-T403/T501 (engaged human legs and their
recomputations) were left uncommissioned 2026-11-26 and are NOT
represented as done; no disposition here rests on them.
"""
import collections
import hashlib
import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
REC = ROOT / "specs/130-dedr-citation-correction/records"
INPUTS = {
    "wp5_audit_v1": "docs/repair-2026-10-26/anchor-support-audit.json",
    "t302_acts": "specs/091-anchor-comparison-integrity/records/t302-reclassification-acts.json",
    "t303_acts": "specs/091-anchor-comparison-integrity/records/t303-reclassification-acts.json",
    "standings_acts": "specs/091-anchor-comparison-integrity/records/standings-relabel-acts-2026-11-21.json",
    "canonical_act": "specs/130-dedr-citation-correction/records/canonical-act.json",
    "canonical_anchors": "backend/reports/INDUS_FINAL_ANCHORS.json",
    "provenance_register": "reports/phase108_provenance_register.json",
}
CLASS_DISPOSITION = {
    "E": "external_support_claim_on_file",
    "I": "supported_internal_only",
    "R": "requires_revalidation",
    "P": "expert_adjudication_pending",
    "U": "insufficient_evidence",
}


def load(rel):
    return json.loads((ROOT / rel).read_text(encoding="utf-8"))


def build():
    wp5 = load(INPUTS["wp5_audit_v1"])
    act = load(INPUTS["canonical_act"])
    anchors = load(INPUTS["canonical_anchors"])["anchors"]
    rows = {r["sign"]: r for r in act["rows"]}
    chain = {}
    for key in ("t302_acts", "t303_acts"):
        doc = load(INPUTS[key])
        for a in doc["acts"]:
            chain.setdefault(a["sign"], []).append({
                "act_record": doc["record_id"], "run_id": doc["run_id"],
                "from": a["from_disposition"], "to": a["to_disposition"]})
    records = []
    for w in wp5["records"]:
        s = w["sign"]
        r = rows[s]
        assert anchors[s]["reading"] == r["reading"]
        assert anchors[s]["confidence"] == r["tier_after"]
        assert anchors[s]["strict_set"] == r["strict_after"]
        records.append({
            "sign": s, "reading": r["reading"],
            "wp5_v1_status": w["current_evidential_status"],
            "wp5_rule": w["disposition_rule"],
            "spec091_acts": chain.get(s, []),
            "class_before_spec130": r["class_before"],
            "class": r["class_after"],
            "current_disposition": CLASS_DISPOSITION[r["class_after"]],
            "q4_source_flag_before": r["q4_before"],
            "q4_source_flag": r["q4_after"],
            "tier_before": r["tier_before"], "tier": r["tier_after"],
            "strict_member": r["strict_after"],
            "defective_gates": r["defective_gates"],
            "determination": r["determination"],
            "act_ref": "spec130-canonical-act-2026-12-10",
            "producing_run_id": "spec130-phase1-2026-12-10",
        })
    strict = [r for r in records if r["strict_member"]]
    return {
        "audit_id": "anchor-support-audit-v2-2026-12-10",
        "claims": ["C091-13", "C130-3", "C130-4", "C130-5"],
        "generated_by": "specs/130-dedr-citation-correction/tools/build_audit_v2.py",
        "producing_run_id": "spec130-phase1-2026-12-10",
        "inputs": {k: {"path": v, "sha256": hashlib.sha256((ROOT / v).read_bytes()).hexdigest()}
                   for k, v in INPUTS.items()},
        "scope": ("Complete census of the former 94 with every disposition change "
                  "produced so far (WP5, T302, T303, 2026-11-21/22 standings, "
                  "Spec 130) carrying its act. T401-T403/T501 uncommissioned "
                  "2026-11-26, not done and not represented. Frozen WP5/WP4/"
                  "Phase-48/crosswalk/Spec 091/Spec 098 records byte-untouched. "
                  "E is a register of external-support claims on file, not "
                  "supported_independent. Audit v2 is the current word, not "
                  "the final word."),
        "credit": act["credit"],
        "summary_counts": {
            "former_94": len(records),
            "former_94_classes": dict(collections.Counter(r["class"] for r in records)),
            "former_94_q4": dict(collections.Counter(r["q4_source_flag"] for r in records)),
            "current_strict": len(strict),
            "current_strict_classes": dict(collections.Counter(r["class"] for r in strict)),
            "current_strict_tiers": dict(collections.Counter(r["tier"] for r in strict)),
            "canonical_counts": act["counts"],
        },
        "records": records,
    }


if __name__ == "__main__":
    out = Path(sys.argv[1]) if len(sys.argv) > 1 else REC / "anchor-support-audit-v2.json"
    out.write_text(json.dumps(build(), indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
    print(out)
