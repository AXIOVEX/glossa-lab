"""Spec 133: the five-row Kannada cognate CSV from PR #925.

The contributor's file (``research/indus/kannada_cognates_strict5.csv``)
records, for five strict-core signs, the Kittel headword, page, and
entry and the DEDR number and Kannada forms, checked against DSAL.
These tests pin the file to the two things it must not drift from:
``anchor_table.csv`` (the readings are the register's, unchanged) and
the DSAL-verified values in the Spec 133 maintainer audit
(``specs/133-kannada-cognate-strict5/records/audit-2026-12-18.md``,
from the 2026-12-14 primary audit with DEDR page 151 re-read
2026-12-18).

A checked cognate does not validate a sign reading: all five signs
stay class I, and the last test forbids validation wording in the CSV.
"""

from __future__ import annotations

import csv
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
CSV_PATH = ROOT / "research/indus/kannada_cognates_strict5.csv"
ANCHORS = ROOT / "research/indus/anchor_table.csv"
CITATIONS = ROOT / "CITATIONS.md"
DATA_LICENSES = ROOT / "research/indus/DATA_LICENSES.md"

EXPECTED_DEDR = {
    "M017": "2023",
    "M018": "3772",
    "M069": "3772",
    "M029": "5161",
    "M065": "1651",
}
EXPECTED_KITTEL_PAGE = {
    "M017": "511",
    "M018": "963",
    "M069": "963",
    "M029": "161",
    "M065": "515",
}


def _rows() -> dict[str, dict[str, str]]:
    with CSV_PATH.open(newline="", encoding="utf-8") as handle:
        return {row["Sign"]: row for row in csv.DictReader(handle)}


def _anchor_readings() -> dict[str, str]:
    with ANCHORS.open(newline="", encoding="utf-8") as handle:
        return {row["Sign"]: row["Reading"] for row in csv.DictReader(handle)}


def test_exactly_the_five_invited_rows():
    rows = _rows()
    assert sorted(rows) == sorted(EXPECTED_DEDR)
    assert len(rows) == 5


def test_readings_match_anchor_table():
    rows = _rows()
    anchors = _anchor_readings()
    for sign, row in rows.items():
        assert anchors[sign] == row["Reading"], sign


def test_dedr_numbers_and_kittel_pages_match_audit():
    rows = _rows()
    for sign, row in rows.items():
        assert row["DEDR"] == EXPECTED_DEDR[sign], sign
        assert row["Kittel_page"] == EXPECTED_KITTEL_PAGE[sign], sign
        assert row["Checked_on"] == "2026-12-18", sign


def test_m065_entry_is_unnumbered_and_gloss_is_kittel_only():
    row = _rows()["M065"]
    assert "unnumbered" in row["Kittel_entry"]
    assert "water" not in row["Kittel_gloss"].lower()
    notes = row["Notes"]
    # The two source notes stay separate claims, not one derivation.
    assert "Tbh. of" in notes
    assert "kūṭa-" in notes
    assert "not added to the Kannada gloss" in notes


def test_m017_source_forms_recorded_as_printed():
    row = _rows()["M017"]
    assert row["Kittel_translit"] == "kei"
    assert row["DEDR_Ka_forms"] == "kay, kayi, kayyi, key"
    assert "Sign reading stays kai" in row["Notes"]


def test_no_row_claims_reading_validation():
    text = CSV_PATH.read_text(encoding="utf-8").lower()
    for banned in ("validates the reading", "validated reading", "confirms the reading"):
        assert banned not in text, banned


def test_citation_and_license_entries_exist():
    citations = CITATIONS.read_text(encoding="utf-8")
    assert "### E.6 Kittel" in citations
    assert "1968" in citations and "1971" in citations
    licenses = DATA_LICENSES.read_text(encoding="utf-8")
    assert "DSAL Kittel digital edition" in licenses
    assert "kannada_cognates_strict5" in licenses
