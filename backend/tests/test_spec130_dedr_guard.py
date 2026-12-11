import importlib.util
import json
import re
import collections
from pathlib import Path
ROOT=Path(__file__).resolve().parents[2]
REC=ROOT/"specs/130-dedr-citation-correction/records"
LIVE=json.loads((REC/"historical-exemptions.json").read_text())["live_surfaces"]
ALLOW={x["number"] for x in json.loads((REC/"verified-allowlist.json").read_text())}
PAT=re.compile(r"DEDR\s*(?:entry\s*)?:?\s*(\d+)|DEDR\s*\u2713|DEDR\s*:\s*\.")
def violations(text):
    return [m.group(0) for m in PAT.finditer(text)]  # delete-only: no live-number exception
def test_live_surfaces_have_no_unverified_dedr():
    bad={p:violations((ROOT/p).read_text(encoding="utf-8",errors="ignore")) for p in LIVE}
    assert not {k:v for k,v in bad.items() if v}
def test_guard_fails_planted_wrong_number_and_tick():
    assert violations("DEDR 5765") and violations("DEDR\u2713") and violations("DEDR : .")
def test_canonical_act_delete_only_counts():
    raw=(ROOT/"backend/reports/INDUS_FINAL_ANCHORS.json").read_text(encoding="utf-8")
    assert not PAT.search(raw) and '"dedr' not in raw
    a=json.loads(raw)["anchors"]; act=json.loads((REC/"canonical-act.json").read_text())
    assert collections.Counter(v["confidence"] for v in a.values())=={"HIGH":45,"MEDIUM":69,"LOW":60,"CANDIDATE":113}
    strict={s for s,v in a.items() if v["strict_set"]}; assert len(strict)==73
    rows={r["sign"]:r for r in act["rows"]}
    assert all(a[s]["reading"]==rows[s]["reading"] for s in a)
    r19="M007 M032 M049 M052 M053 M054 M055 M061 M067 M068 M074 M076 M082 M130 M145 M194 M220 M351 M374".split()
    assert all(rows[s]["class_after"]=="R" for s in r19)
    assert act["counts"]["strict_after"]==73 and act["counts"]["tier_changes"]==121
def test_audit_v2_recomputes_from_named_inputs():
    spec=importlib.util.spec_from_file_location("audit_v2",ROOT/"specs/130-dedr-citation-correction/tools/build_audit_v2.py")
    m=importlib.util.module_from_spec(spec); spec.loader.exec_module(m)
    assert m.build()==json.loads((REC/"anchor-support-audit-v2.json").read_text())


def test_signs_api_serves_no_dedr_citation(client):
    r = client.get("/api/v1/signs?limit=500")
    assert r.status_code == 200, r.text
    items = r.json()["items"]
    assert items
    for item in items:
        source = item.get("source") or {}
        assert not source.get("dedr_ref"), item["sign_id"]
        assert not source.get("dedr_source"), item["sign_id"]
        assert not PAT.search(item.get("basis") or ""), item["sign_id"]
