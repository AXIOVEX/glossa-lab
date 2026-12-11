"""Foundation check against the current canonical anchors (2026-12-11).

The deployed API foundation check gated on ``HIGH >= 50`` and
``H+M >= 100`` -- floors fitted to the pre-Spec-130 table -- so the
Spec 130 corrected canonical file (287 total, 45H/69M/60L/113C,
strict 73 = 43H/30M) failed its own foundation check the day it
deployed (16 pass / 1 fail), and no test had run the live check
against the live file. These tests do exactly that, pin the identity
check that replaced the floors, and guard the sibling live surfaces
(standalone foundation script, manual data-integrity audit) against
the stale thresholds returning. Historical/frozen scripts that assert
their freeze-time census (phase397/430, the phase113-118 batteries,
Phase-133/170 report checks) are deliberately not touched: they fail
closed or read filed reports, which is their job.
"""
from __future__ import annotations

import copy
import json
from pathlib import Path

from glossa_lab.api import foundation_check as fc
from glossa_lab.release_gate import (
    ANCHORS_CENSUS,
    ANCHORS_SHA256,
    ANCHORS_STRICT_CENSUS,
    ANCHORS_TOTAL,
    check_canonical_anchors,
)

REPO = Path(__file__).resolve().parents[2]
ANCHORS = REPO / "backend" / "reports" / "INDUS_FINAL_ANCHORS.json"


def test_pins_are_the_spec130_census():
    assert ANCHORS_TOTAL == 287
    assert ANCHORS_CENSUS == {"HIGH": 45, "MEDIUM": 69, "LOW": 60,
                              "CANDIDATE": 113}
    assert ANCHORS_STRICT_CENSUS == {"HIGH": 43, "MEDIUM": 30}
    assert ANCHORS_SHA256 == (
        "58db9baf65cfd6ea076af862e70d5185e724283812874cd783212ddeb39abbd8")


def test_live_foundation_anchors_check_passes_on_current_canonical():
    """The test that would have caught the deploy-day FAIL.

    Runs the real API checks; the anchors check must pass on the file
    in the tree. (Other checks may fail in a checkout without the
    gitignored corpora; only the anchors check is asserted.)
    """
    checks = [c for c in fc._run_checks()
              if c["label"].startswith("INDUS_FINAL_ANCHORS:")]
    assert len(checks) == 1
    assert checks[0]["status"] == "pass", checks[0]
    assert "H:45" in checks[0]["label"] and "M:69" in checks[0]["label"]
    assert "Spec 130" in checks[0]["detail"]


def test_identity_accepts_live_file_and_rejects_drift():
    raw = ANCHORS.read_bytes()
    data = json.loads(raw)
    ok, detail = check_canonical_anchors(data, raw)
    assert ok, detail
    # A tier drift a HIGH floor would have waved through (45 -> 46).
    drifted = copy.deepcopy(data)
    sign = next(s for s, v in drifted["anchors"].items()
                if v["confidence"] == "MEDIUM" and not v.get("strict_set"))
    drifted["anchors"][sign]["confidence"] = "HIGH"
    ok, detail = check_canonical_anchors(drifted, raw)
    assert not ok and "tiers" in detail
    # Strict-membership drift, tiers untouched.
    drifted = copy.deepcopy(data)
    sign = next(s for s, v in drifted["anchors"].items() if v.get("strict_set"))
    drifted["anchors"][sign]["strict_set"] = False
    ok, detail = check_canonical_anchors(drifted, raw)
    assert not ok and "strict_set" in detail
    # Any byte change breaks the pin.
    ok, detail = check_canonical_anchors(data, raw + b"\n")
    assert not ok and "sha256" in detail


def test_no_stale_count_floors_on_live_surfaces():
    live = {
        "backend/glossa_lab/api/foundation_check.py":
            ('"HIGH",0) >= 50', '"MEDIUM",0) >= 100'),
        "backend/scripts/foundation_check.py":
            ('"HIGH",0) >= 7', '"MEDIUM",0) >= 50', "410 total anchors"),
        "backend/scripts/audit_data_integrity.py":
            ('>= 76', '>= 88', 'len(anchors) >= 400', '"M427": "en"'),
    }
    for rel, stale in live.items():
        src = (REPO / rel).read_text("utf-8")
        assert "check_canonical_anchors" in src, rel
        for marker in stale:
            # Comments may name the retired floor; code may not use it.
            code = "\n".join(ln for ln in src.splitlines()
                             if not ln.lstrip().startswith("#"))
            assert marker not in code, (rel, marker)


def test_startup_auto_fetch_respects_discovery_opt_in(monkeypatch):
    """No unattended fetching (keyless OpenAlex included) without opt-in."""
    from glossa_lab.discovery import scheduler

    monkeypatch.setattr(scheduler, "get_key", lambda name: "")
    monkeypatch.delenv("GLOSSA_DISCOVERY_DAILY", raising=False)
    assert scheduler.discovery_auto_enabled() is False
    monkeypatch.setenv("GLOSSA_DISCOVERY_DAILY", "1")
    assert scheduler.discovery_auto_enabled() is True
    main_src = (REPO / "backend/glossa_lab/main.py").read_text("utf-8")
    startup = main_src.split("async def _auto_startup_fetch", 1)[1]
    assert "discovery_auto_enabled()" in startup.split("asyncio.sleep", 1)[0]
