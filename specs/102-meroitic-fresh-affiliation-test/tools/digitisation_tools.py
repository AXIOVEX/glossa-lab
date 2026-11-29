#!/usr/bin/env python3
"""Spec 102 digitisation tooling (built ahead of Rilly 2010 arrival, 2026-11-28).

Implements, from execution-registration-2026-11-27.md section 5:
- the transcription workbook schema (see transcription_workbook_schema.json);
- the check-pass harness: character-by-character diff of two independent
  transcription passes over every Meroitic form, with gloss/concept
  disagreements reported separately;
- the vocabulary-file builder: checked transcription -> gold-lexicon-form
  vocabulary file (per-entry Meroitic form(s), gloss, source apparatus,
  transcription flag).

A form is CHECKED only when both passes agree exactly on the Meroitic form
or a discrepancy is adjudicated in the workbook (adjudication_state ==
"adjudicated" with an adjudicated_form). Nothing here runs G-1 or G-2,
freezes anything, or scores any form.
"""
import csv, json, sys, unicodedata
from difflib import SequenceMatcher

SECTIONS = {"lexique", "nes_apparatus", "chapter_iii"}
SECTION_PAGES = {"lexique": (114, 147), "nes_apparatus": (420, 529), "chapter_iii": (59, 156)}
WORKBOOK_FIELDS = [
    "entry_id", "meroitic_form", "gloss", "asjp_concept_id", "asjp_concept_gloss",
    "page", "entry_position", "source_section", "source_author", "source_year",
    "first_pass_state", "first_pass_transcriber", "first_pass_date",
    "check_pass_state", "check_pass_checker", "check_pass_date", "same_pass_flag",
    "transcription_flag", "discrepancy_notes", "adjudication_state", "adjudicated_form",
]

def norm(s):
    return unicodedata.normalize("NFC", (s or "").strip())

def validate_workbook_row(row):
    errs = []
    for f in ("entry_id", "meroitic_form", "gloss", "page", "source_section"):
        if not str(row.get(f, "")).strip():
            errs.append(f"missing {f}")
    sec = row.get("source_section", "")
    if sec and sec not in SECTIONS:
        errs.append(f"bad source_section {sec}")
    if sec in SECTION_PAGES:
        try:
            p = int(row["page"]); lo, hi = SECTION_PAGES[sec]
            if not (lo <= p <= hi):
                errs.append(f"page {p} outside {sec} range {lo}-{hi}")
        except (ValueError, KeyError):
            errs.append("page not an integer")
    return errs

def _strip_diac(s):
    return "".join(c for c in unicodedata.normalize("NFD", s) if unicodedata.category(c) != "Mn")

def char_diff(a, b):
    """Character-by-character diff; returns list of discrepancy dicts."""
    a, b = norm(a), norm(b)
    if a == b:
        return []
    # dropped diacritic: one side is exactly the diacritic-stripped other
    if _strip_diac(a) == b or _strip_diac(b) == a:
        return [{"kind": "dropped_diacritic", "pass_a_span": a, "pass_b_span": b, "pass_a_pos": 0, "pass_b_pos": 0}]
    # adjacent transposition
    if len(a) == len(b):
        for i in range(len(a) - 1):
            if a[:i] + a[i+1] + a[i] + a[i+2:] == b:
                return [{"kind": "transposition", "pass_a_span": a[i:i+2], "pass_b_span": b[i:i+2], "pass_a_pos": i, "pass_b_pos": i}]
    out = []
    sm = SequenceMatcher(a=a, b=b, autojunk=False)
    for tag, i1, i2, j1, j2 in sm.get_opcodes():
        if tag == "equal":
            continue
        kind = {"replace": "substitution", "delete": "deletion", "insert": "insertion"}.get(tag, tag)
        out.append({"kind": kind, "pass_a_span": a[i1:i2], "pass_b_span": b[j1:j2],
                    "pass_a_pos": i1, "pass_b_pos": j1})
    return out

def classify(diff, a, b):
    """Refine classes: dropped diacritic / dropped transliteration char."""
    classes = []
    for d in diff:
        if d["kind"] in ("transposition", "dropped_diacritic"):
            classes.append(d["kind"])
        elif d["kind"] == "transposition":
            classes.append("transposition")
        elif d["kind"] == "deletion":
            span = d["pass_a_span"]
            base = "".join(c for c in unicodedata.normalize("NFD", span) if unicodedata.category(c) != "Mn")
            if base and unicodedata.normalize("NFC", base) != span:
                classes.append("dropped_diacritic")
            else:
                classes.append("dropped_transliteration_char")
        elif d["kind"] == "substitution":
            sa, sb = d["pass_a_span"], d["pass_b_span"]
            da = "".join(c for c in unicodedata.normalize("NFD", sa) if unicodedata.category(c) != "Mn")
            db = "".join(c for c in unicodedata.normalize("NFD", sb) if unicodedata.category(c) != "Mn")
            classes.append("diacritic_substitution" if da == db else "substitution")
        else:
            classes.append(d["kind"])
    return classes

def check_pass(pass_a, pass_b):
    """pass_a/pass_b: lists of workbook-like dicts keyed by entry_id.
    Returns disagreement report dict."""
    A = {r["entry_id"]: r for r in pass_a}; B = {r["entry_id"]: r for r in pass_b}
    report = {"entries_compared": 0, "form_disagreements": [], "gloss_disagreements": [],
              "concept_disagreements": [], "missing_in_b": [], "missing_in_a": [], "checked_entry_ids": []}
    for eid in sorted(set(A) | set(B)):
        if eid not in B: report["missing_in_b"].append(eid); continue
        if eid not in A: report["missing_in_a"].append(eid); continue
        report["entries_compared"] += 1
        fa, fb = norm(A[eid].get("meroitic_form", "")), norm(B[eid].get("meroitic_form", ""))
        diffs = char_diff(fa, fb)
        if diffs:
            report["form_disagreements"].append({"entry_id": eid, "pass_a_form": fa, "pass_b_form": fb,
                "diffs": diffs, "classes": classify(diffs, fa, fb)})
        if norm(A[eid].get("gloss", "")) != norm(B[eid].get("gloss", "")):
            report["gloss_disagreements"].append({"entry_id": eid, "pass_a_gloss": A[eid].get("gloss"), "pass_b_gloss": B[eid].get("gloss")})
        if str(A[eid].get("asjp_concept_id", "")) != str(B[eid].get("asjp_concept_id", "")):
            report["concept_disagreements"].append({"entry_id": eid, "pass_a_concept": A[eid].get("asjp_concept_id"), "pass_b_concept": B[eid].get("asjp_concept_id")})
        if not diffs:
            report["checked_entry_ids"].append(eid)
    report["summary"] = {"form_disagreement_count": len(report["form_disagreements"]),
        "gloss_disagreement_count": len(report["gloss_disagreements"]),
        "concept_disagreement_count": len(report["concept_disagreements"]),
        "checked_count": len(report["checked_entry_ids"])}
    return report

def is_checked(row):
    if row.get("adjudication_state") == "adjudicated" and norm(row.get("adjudicated_form", "")):
        return True
    return row.get("check_pass_state") in ("agree", "checked_agree") and row.get("first_pass_state") in ("transcribed", "complete", "extracted_partial_checked")

def build_vocabulary(rows, partial=False, source_label=""):
    """Checked rows -> gold-lexicon-form vocabulary dict.
    In partial mode, unchecked rows are included but the whole file is
    labelled PARTIAL and not_s1/not_scored; in normal mode unchecked or
    unadjudicated-discrepant rows are excluded and listed."""
    entries, excluded = [], []
    for r in rows:
        checked = is_checked(r)
        if not checked and not partial:
            excluded.append({"entry_id": r.get("entry_id"), "reason": "not_checked"})
            continue
        form = norm(r.get("adjudicated_form") or r.get("meroitic_form", ""))
        cid = r.get("asjp_concept_id")
        try: cid = int(cid) if cid is not None and str(cid).strip() != "" else None
        except ValueError: cid = None
        entries.append({
            "meroitic_forms": [form],
            "gloss": norm(r.get("gloss", "")),
            "asjp_concept_id": cid,
            "asjp_concept_gloss": norm(r.get("asjp_concept_gloss", "")) or None,
            "source_apparatus": {"author": r.get("source_author", ""), "year": r.get("source_year", ""),
                "page": int(r["page"]) if str(r.get("page", "")).strip().isdigit() else r.get("page"),
                "entry_position": r.get("entry_position", ""), "section": r.get("source_section", ""),
                "detail": r.get("source_detail", "")},
            "transcription_flag": ("partial_unchecked" if partial and not checked else
                (r.get("transcription_flag") or "checked")),
            "entry_id": r.get("entry_id"), "form_norm": r.get("form_norm"),
        })
    concepts = sorted({e["asjp_concept_id"] for e in entries if e["asjp_concept_id"] is not None})
    return {"format": "spec102-gold-lexicon-form-v1",
        "status": "PARTIAL" if partial else "CHECKED_TRANSCRIPTION",
        "partial": partial, "not_s1": partial, "not_scored_vocabulary": partial,
        "source_label": source_label,
        "entry_count": len(entries), "excluded_count": len(excluded), "excluded": excluded,
        "concepts_covered": concepts, "concept_count": len(concepts),
        "single_token_entry_count": sum(1 for e in entries if len((e.get("form_norm") or e["meroitic_forms"][0]).split()) == 1),
        "entries": entries}

def read_workbook_csv(path):
    with open(path, newline="", encoding="utf-8") as f:
        return list(csv.DictReader(f))

if __name__ == "__main__":
    cmd = sys.argv[1] if len(sys.argv) > 1 else ""
    if cmd == "check-pass":
        a = json.load(open(sys.argv[2], encoding="utf-8")); b = json.load(open(sys.argv[3], encoding="utf-8"))
        rows_a = a if isinstance(a, list) else a.get("rows", a.get("entries", []))
        rows_b = b if isinstance(b, list) else b.get("rows", b.get("entries", []))
        # normalise custody-style rows
        def norm_rows(rows):
            out = []
            for i, r in enumerate(rows):
                out.append({"entry_id": r.get("entry_id", f"E{i+1:04d}"), "meroitic_form": r.get("meroitic_form", r.get("form", "")),
                    "gloss": r.get("gloss", ""), "asjp_concept_id": r.get("asjp_concept_id", r.get("concept", ""))})
            return out
        print(json.dumps(check_pass(norm_rows(rows_a), norm_rows(rows_b)), indent=1, ensure_ascii=False))
    elif cmd == "build-vocab":
        rows = read_workbook_csv(sys.argv[2]) if sys.argv[2].endswith(".csv") else json.load(open(sys.argv[2], encoding="utf-8"))
        if isinstance(rows, dict): rows = rows.get("rows", [])
        print(json.dumps(build_vocabulary(rows, partial="--partial" in sys.argv), indent=1, ensure_ascii=False))
    else:
        print(__doc__); sys.exit(2)
