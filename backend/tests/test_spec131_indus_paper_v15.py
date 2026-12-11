"""Spec 131: Indus paper v15 identity, guard, counts, honesty."""
import collections
import hashlib
import json
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
INDUS = ROOT / "glossa-corpus/indus"
SPEC = ROOT / "specs/131-indus-paper-v15"
PDF_SHA = "511ac65699def7d511c056a9eb199ea19b4ed18f7f6878f0033ea1bf745bf855"
TEX_SHA = "e5b9f619b68ae2a1d4d4cfc3b2e58d259a0dfd444183e24608f062095bff63d9"
NOTE_SHA = "c104508de4a78ea2d38126db9cad67ff83936f3675a92709b9b621f107989c5e"
ANCHORS_SHA = "58db9baf65cfd6ea076af862e70d5185e724283812874cd783212ddeb39abbd8"
# Same pattern as the Spec 130 guard test.
PAT = re.compile(r"DEDR\s*(?:entry\s*)?:?\s*(\d+)|DEDR\s*✓|DEDR\s*:\s*\.")


def sha(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def test_byte_identity():
    pdf = INDUS / "pierson_2026_indus_decipherment_preprint_v15.pdf"
    tex = INDUS / "pierson_2026_indus_decipherment.tex"
    note = INDUS / "v15_version_note.md"
    assert (sha(pdf), pdf.stat().st_size) == (PDF_SHA, 406656)
    assert (sha(tex), tex.stat().st_size) == (TEX_SHA, 253346)
    assert (sha(note), note.stat().st_size) == (NOTE_SHA, 5142)
    assert "Candidate text; not deposited." in tex.read_text(encoding="utf-8")


def test_no_dedr_numbers_or_ticks_and_guard_fires():
    tex = (INDUS / "pierson_2026_indus_decipherment.tex").read_text(encoding="utf-8")
    assert PAT.findall(tex) == [] and not PAT.search(tex)
    assert PAT.search("DEDR 5765") and PAT.search("DEDR✓") and PAT.search("DEDR : .")


def test_counts_join_corrected_register():
    raw = (ROOT / "backend/reports/INDUS_FINAL_ANCHORS.json").read_bytes()
    assert hashlib.sha256(raw).hexdigest() == ANCHORS_SHA
    anchors = json.loads(raw)["anchors"]
    assert len(anchors) == 287
    assert collections.Counter(v["confidence"] for v in anchors.values()) == {
        "HIGH": 45, "MEDIUM": 69, "LOW": 60, "CANDIDATE": 113}
    strict = [v for v in anchors.values() if v["strict_set"]]
    assert len(strict) == 73
    assert collections.Counter(v["confidence"] for v in strict) == {
        "HIGH": 43, "MEDIUM": 30}
    tex = (INDUS / "pierson_2026_indus_decipherment.tex").read_text(encoding="utf-8")
    assert "287 unchanged readings at 45 HIGH / 69 MEDIUM / 60 LOW / 113 CANDIDATE" in tex
    assert "strict core is 73 readings (43 HIGH, 30 MEDIUM)" in tex


def test_not_deposited_honesty():
    living = [
        SPEC / "spec.md", SPEC / "claims.md", SPEC / "tasks.md",
        INDUS / "CHANGELOG-v15.md",
        ROOT / "docs/research/PREPRINT_VERSIONING.md", ROOT / "AGENTS.md",
    ]
    for path in living:
        text = path.read_text(encoding="utf-8")
        assert "awaiting owner deposit approval" in text, path
        assert "NOT deposited" in text, path
        assert "10.5281/zenodo.24656611" in text, path
    # The packaged note is byte-identical deposit text, explicitly
    # governed as prospective by the living records above.
    assert "NOT a current status claim" in (SPEC / "spec.md").read_text(encoding="utf-8")


def test_clean_review_record_and_limits():
    text = (SPEC / "records/review-chain.md").read_text(encoding="utf-8")
    assert PDF_SHA in text and "62 pages" in text
    assert "Zero numbered findings" in text
    assert "not independent validation" in text


def test_aee_bundle_complete():
    claims = json.loads((SPEC / "aee-claims.json").read_text())["claims"]
    assert [c["id"] for c in claims] == [f"C131-{n}" for n in range(1, 7)]
    assert all(c["falsification_tests"] and "Does not establish:" in c["text"]
               for c in claims)
    assert all(c["evidence"][0]["ref"] == "records/registration-record.md"
               for c in claims)
