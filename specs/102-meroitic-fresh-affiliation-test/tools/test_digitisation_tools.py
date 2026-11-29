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

def row_b(eid, form, **kw):
    """A genuine second pass of the same entry: a different transcriber
    (with the first pass's transcriber as its checker). Since the
    2026-11-29 fix, two lists with identical contents or the same
    recorded transcriber are not an independent check, so the check-pass
    fixtures construct pass B as a real second pass."""
    kw.setdefault("first_pass_transcriber", "B")
    kw.setdefault("check_pass_checker", "A")
    kw.setdefault("first_pass_date", "2026-01-03")
    kw.setdefault("check_pass_date", "2026-01-04")
    return row(eid, form, **kw)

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
        rep = dt.check_pass([row("E1", a)], [row_b("E1", b)])
        assert rep["summary"]["form_disagreement_count"] == 1, (cls, a, b, rep)
        got = rep["form_disagreements"][0]["classes"]
        caught.setdefault(cls, []).append(got)
    # each planted class must be caught (form disagreement detected); class
    # labels recorded per class in the fixture record generated alongside
    for cls, _, _ in PLANTED:
        assert cls in caught

def test_check_pass_clean_pair_is_checked():
    rep = dt.check_pass([row("E1", "abr")], [row_b("E1", "abr")])
    assert rep["summary"]["form_disagreement_count"] == 0
    assert rep["checked_entry_ids"] == ["E1"]

def test_gloss_and_concept_disagreements_separate():
    rep = dt.check_pass([row("E1", "abr", gloss="man", concept=17)], [row_b("E1", "abr", gloss="woman", concept=16)])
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

# --- Regression tests for the 2026-11-29 fix (Round S S-RT-R18/R19, S-M-8).
# Each test names the defect it closes; every one fails on the pre-fix code.

def test_same_list_twice_refused():
    rows = [row("E1", "abr")]
    try:
        dt.check_pass(rows, rows); assert False, "same object not refused"
    except ValueError:
        pass
    try:
        dt.check_pass(rows, [dict(r) for r in rows]); assert False, "identical copy not refused"
    except ValueError:
        pass

def test_same_transcriber_pair_not_checked():
    # Both passes record the same transcriber (the lists differ in check
    # metadata, so they are not identical contents): agreement is an
    # independence failure, never a checked entry.
    rep = dt.check_pass([row("E1", "abr")], [row("E1", "abr", check_pass_date="2026-02-02")])
    assert rep["checked_entry_ids"] == []
    assert rep["summary"]["independence_failure_count"] == 1

def test_same_pass_flag_not_checked_unless_adjudicated():
    assert not dt.is_checked(row("E1", "abr", same_pass_flag=True))
    assert not dt.is_checked(row("E1", "abr", same_pass_flag="true"))
    assert dt.is_checked(row("E1", "abr", same_pass_flag=True, check_pass_state="discrepant",
                             adjudication_state="adjudicated", adjudicated_form="abr"))

def test_transcriber_must_differ_from_checker():
    assert not dt.is_checked(row("E1", "abr", check_pass_checker="A"))
    assert not dt.is_checked(row("E1", "abr", first_pass_transcriber=""))
    assert not dt.is_checked(row("E1", "abr", check_pass_checker=""))
    assert dt.is_checked(row("E1", "abr"))

def test_undocumented_first_pass_state_rejected():
    r = row("E1", "abr", first_pass_state="extracted_partial_checked")
    assert not dt.is_checked(r)
    assert dt.validate_workbook_row(r) != []
    v = dt.build_vocabulary([r])
    assert v["entry_count"] == 0 and v["excluded"][0]["reason"] == "invalid_workbook_row"

def test_builder_ignores_form_norm():
    # S-RT-R18 counterexample: raw form "aa bb" with a legacy form_norm
    # "aabb" was counted single-token. The count now derives from the
    # emitted form itself, and form_norm is not carried into the output.
    r = row("E1", "aa bb", gloss="phrase", concept=None); r["form_norm"] = "aabb"
    v = dt.build_vocabulary([r])
    assert v["single_token_entry_count"] == 0
    assert "form_norm" not in v["entries"][0]
    r2 = row("E2", "abr", gloss="man", concept=17); r2["form_norm"] = "a b r"
    v2 = dt.build_vocabulary([r2])
    assert v2["single_token_entry_count"] == 1

def test_builder_excludes_invalid_rows():
    bad = row("E1", "abr", page=200, section="lexique")  # page outside the section range
    good = row("E2", "kdi", gloss="woman", concept=16)
    v = dt.build_vocabulary([bad, good])
    assert v["entry_count"] == 1 and v["excluded_count"] == 1
    assert v["excluded"][0]["reason"] == "invalid_workbook_row"

def test_builder_adjudicated_form_only_on_adjudication():
    # S-M-8: a nonempty adjudicated_form with adjudication_state "none"
    # must not override the transcribed form.
    v = dt.build_vocabulary([row("E1", "abr", adjudicated_form="zzz")])
    assert v["entries"][0]["meroitic_forms"] == ["abr"]
    v2 = dt.build_vocabulary([row("E2", "abr", check_pass_state="discrepant",
                                  adjudication_state="adjudicated", adjudicated_form="abx")])
    assert v2["entries"][0]["meroitic_forms"] == ["abx"]

def test_duplicate_entry_ids_never_silent():
    v = dt.build_vocabulary([row("E1", "abr"), row("E1", "kdi", gloss="woman", concept=16)])
    assert v["entry_count"] == 1 and v["excluded_count"] == 1
    assert v["excluded"][0]["reason"] == "duplicate_entry_id"
    rep = dt.check_pass([row("E1", "abr"), row("E1", "abr")],
                        [row_b("E1", "abr"), row_b("E2", "kdi")])
    assert rep["duplicate_entry_ids"]["pass_a"] == ["E1"]
    assert "E1" not in rep["checked_entry_ids"]

def test_cli_check_pass_preserves_identity_and_refuses():
    import subprocess, tempfile
    tool = os.path.join(os.path.dirname(os.path.abspath(__file__)), "digitisation_tools.py")
    def run(pa, pb):
        with tempfile.TemporaryDirectory() as d:
            fa, fb = os.path.join(d, "a.json"), os.path.join(d, "b.json")
            json.dump(pa, open(fa, "w")); json.dump(pb, open(fb, "w"))
            return subprocess.run([sys.executable, tool, "check-pass", fa, fb],
                                  capture_output=True, text=True)
    out = run([row("E1", "abr")], [row_b("E1", "abr")])
    assert out.returncode == 0, out.stderr
    assert json.loads(out.stdout)["checked_entry_ids"] == ["E1"]
    # Identity fields survive the CLI: a same-transcriber second pass is
    # an independence failure, not a checked entry (pre-fix the CLI
    # stripped the fields before comparison).
    out = run([row("E1", "abr")], [row("E1", "abr", check_pass_date="2026-02-02")])
    assert out.returncode == 0, out.stderr
    rep = json.loads(out.stdout)
    assert rep["checked_entry_ids"] == [] and rep["summary"]["independence_failure_count"] == 1
    # The same file as both passes is refused.
    rows = [row("E1", "abr")]
    out = run(rows, rows)
    assert out.returncode == 1

if __name__ == "__main__":
    tests = [v for k, v in sorted(globals().items()) if k.startswith("test_")]
    for t in tests:
        t(); print(f"PASS {t.__name__}")
    print(f"{len(tests)}/{len(tests)} digitisation fixture tests PASS")
