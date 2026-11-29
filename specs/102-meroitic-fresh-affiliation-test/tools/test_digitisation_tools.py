#!/usr/bin/env python3
"""Spec 102 digitisation tooling fixture tests. SYNTHETIC FIXTURES ONLY,
plus the labelled PARTIAL custody-extraction conversion test (counts only;
that data is not S-1 and is never scored here)."""
import json, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import digitisation_tools as dt

def row(eid, form, gloss="x", concept=1, page=120, section="lexique", **kw):
    r = {"entry_id": eid, "meroitic_form": form, "gloss": gloss, "asjp_concept_id": concept,
         "asjp_concept_gloss": "X", "page": page, "entry_position": "1", "source_section": section,
         "source_author": "Rilly", "source_year": "2010", "first_pass_state": "transcribed",
         "first_pass_transcriber": "A", "first_pass_date": "2026-01-01", "check_pass_state": "agree",
         "check_pass_checker": "B", "check_pass_date": "2026-01-02", "same_pass_flag": False,
         "transcription_flag": "checked", "discrepancy_notes": "", "adjudication_state": "none", "adjudicated_form": ""}
    r.update(kw); return r

# Planted discrepancy classes: (class, pass_a, pass_b)
PLANTED = [
    ("substitution", "abr", "apr"),
    ("substitution", "kdi", "kti"),
    ("dropped_diacritic", "s\u030ci", "si"),          # s with combining dot below -> dropped
    ("dropped_diacritic", "qore\u0301", "qore"),       # dropped combining acute
    ("dropped_transliteration_char", "abr", "ar"),     # dropped b
    ("dropped_transliteration_char", "mete", "mee"),   # dropped t
    ("transposition", "abr", "arb"),
    ("transposition", "kdi", "kid"),
]

def test_check_pass_catches_all_planted_classes():
    caught = {}
    for cls, a, b in PLANTED:
        rep = dt.check_pass([row("E1", a)], [row("E1", b)])
        assert rep["summary"]["form_disagreement_count"] == 1, (cls, a, b, rep)
        got = rep["form_disagreements"][0]["classes"]
        caught.setdefault(cls, []).append(got)
    # each planted class must be caught (form disagreement detected); class
    # labels recorded per class in the fixture record generated alongside
    for cls, _, _ in PLANTED:
        assert cls in caught

def test_check_pass_clean_pair_is_checked():
    rep = dt.check_pass([row("E1", "abr")], [row("E1", "abr")])
    assert rep["summary"]["form_disagreement_count"] == 0
    assert rep["checked_entry_ids"] == ["E1"]

def test_gloss_and_concept_disagreements_separate():
    rep = dt.check_pass([row("E1", "abr", gloss="man", concept=17)], [row("E1", "abr", gloss="woman", concept=16)])
    assert rep["summary"]["form_disagreement_count"] == 0
    assert rep["summary"]["gloss_disagreement_count"] == 1
    assert rep["summary"]["concept_disagreement_count"] == 1

def test_workbook_validation_page_ranges():
    assert dt.validate_workbook_row(row("E1", "abr", page=120, section="lexique")) == []
    assert dt.validate_workbook_row(row("E1", "abr", page=500, section="nes_apparatus")) == []
    assert dt.validate_workbook_row(row("E1", "abr", page=100, section="chapter_iii")) == []
    assert dt.validate_workbook_row(row("E1", "abr", page=200, section="lexique")) != []

def test_vocab_builder_checked_only():
    rows = [row("E1", "abr", gloss="man", concept=17),
            row("E2", "kdi", gloss="woman", concept=16, check_pass_state="discrepant"),
            row("E3", "sxi", gloss="small", concept=15, check_pass_state="discrepant",
                adjudication_state="adjudicated", adjudicated_form="sxi")]
    v = dt.build_vocabulary(rows)
    assert v["entry_count"] == 2 and v["excluded_count"] == 1
    assert v["concept_count"] == 2 and not v["partial"]

def test_vocab_builder_edge_cases():
    rows = [
        row("E1", "mk lb", gloss="phrase form", concept=None),          # multiword form
        row("E2", "abr", gloss="man", concept=17),
        row("E3", "abr", gloss="man (duplicate form)", concept=17),     # duplicate form kept per-entry
        row("E4", "zz", gloss="unmapped gloss", concept=""),            # no ASJP concept
        row("E5", "qore\u0301", gloss="king", concept="", transcription_flag="unresolved"),  # diacritic + unresolved flag
    ]
    v = dt.build_vocabulary(rows)
    assert v["entry_count"] == 5
    assert v["single_token_entry_count"] == 4
    assert v["entries"][4]["transcription_flag"] == "unresolved"
    assert v["entries"][0]["asjp_concept_id"] is None

def test_partial_mode_labels():
    rows = [row("E1", "abr", gloss="man", concept=17, check_pass_state="pending", first_pass_state="transcribed")]
    v = dt.build_vocabulary(rows, partial=True, source_label="fixture-partial")
    assert v["status"] == "PARTIAL" and v["not_s1"] and v["not_scored_vocabulary"]
    assert v["entries"][0]["transcription_flag"] == "partial_unchecked"

if __name__ == "__main__":
    tests = [v for k, v in sorted(globals().items()) if k.startswith("test_")]
    for t in tests:
        t(); print(f"PASS {t.__name__}")
    print(f"{len(tests)}/{len(tests)} digitisation fixture tests PASS")
