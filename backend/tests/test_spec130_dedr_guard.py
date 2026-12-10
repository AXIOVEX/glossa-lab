import json
import re
from pathlib import Path
ROOT=Path(__file__).resolve().parents[2]
REC=ROOT/"specs/130-dedr-citation-correction/records"
LIVE=json.loads((REC/"historical-exemptions.json").read_text())["live_surfaces"]
ALLOW={x["number"] for x in json.loads((REC/"verified-allowlist.json").read_text())}
PAT=re.compile(r"DEDR\s*(?:entry\s*)?:?\s*(\d+)|DEDR\s*✓|DEDR\s*:\s*\.")
def violations(text):
    return [m.group(0) for m in PAT.finditer(text) if not (m.group(1) and int(m.group(1)) in ALLOW)]
def test_live_surfaces_have_no_unverified_dedr():
    bad={p:violations((ROOT/p).read_text(encoding="utf-8",errors="ignore")) for p in LIVE}
    assert not {k:v for k,v in bad.items() if v}
def test_guard_fails_planted_wrong_number_and_tick():
    assert violations("DEDR 5765") and violations("DEDR\u2713") and violations("DEDR : .")
def test_proposed_act_unruled_19():
    d=json.loads((REC/"proposed-19-row-re-adjudication.json").read_text())
    assert len(d["rows"])==19 and d["effect"]=="none" and d["authority"] is None
