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

A form is CHECKED only when the two passes agree exactly on the Meroitic
form under a genuinely independent check, or a discrepancy is adjudicated
in the workbook (adjudication_state == "adjudicated" with an
adjudicated_form). Independence is ENFORCED, not merely recorded
(Round S findings S-RT-R18/R19 and S-M-8, repaired 2026-11-29; see
records/digitisation-tooling-fix-2026-11-29.md): the agree path requires
same_pass_flag not set and a recorded transcriber different from the
recorded checker; check_pass refuses the same list submitted as both
passes; states outside the schema enums are rejected; the vocabulary
builder validates every row, never lets an unadjudicated form override
the transcribed form, never collapses duplicate entry IDs silently, and
derives token counts from the checked forms themselves (an input row's
form_norm is extraction-side diagnostic metadata: it is neither carried
into the vocabulary file nor used for any count). Nothing here runs
G-1 or G-2, freezes anything, or scores any form.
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

FIRST_PASS_STATES = {"pending", "transcribed", "complete"}
CHECK_PASS_STATES = {"pending", "agree", "discrepant", "checked_agree"}
ADJUDICATION_STATES = {"none", "adjudicated"}

def _truthy(v):
    if isinstance(v, bool):
        return v
    return str(v).strip().lower() in ("true", "1", "yes")

def _person(v):
    return norm(v).casefold()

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
    # States outside the schema enums are rejected, not accepted: the
    # undocumented first_pass_state "extracted_partial_checked" was
    # previously accepted by is_checked; it is not in the schema
    # (S-RT-R19 item 3).
    fps = row.get("first_pass_state")
    if fps is not None and str(fps).strip() != "" and fps not in FIRST_PASS_STATES:
        errs.append(f"bad first_pass_state {fps}")
    cps = row.get("check_pass_state")
    if cps is not None and str(cps).strip() != "" and cps not in CHECK_PASS_STATES:
        errs.append(f"bad check_pass_state {cps}")
    ads = row.get("adjudication_state")
    if ads is not None and str(ads).strip() != "" and ads not in ADJUDICATION_STATES:
        errs.append(f"bad adjudication_state {ads}")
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

def _pass_transcribers(rows):
    return {_person(r.get("first_pass_transcriber")) for r in rows if _person(r.get("first_pass_transcriber"))}

def check_pass(pass_a, pass_b):
    """pass_a/pass_b: lists of workbook-like dicts keyed by entry_id.
    Returns disagreement report dict.

    Independence is enforced (S-RT-R19 / S-M-8): submitting the same
    list as both passes is refused (the same object, or two lists with
    identical contents); duplicate entry IDs inside one pass are
    reported and never checked; an entry whose two passes record the
    same transcriber is reported as an independence failure and never
    enters the checked set."""
    if pass_a is pass_b:
        raise ValueError("check_pass refused: the same list was submitted as both passes")
    if list(pass_a) == list(pass_b):
        raise ValueError("check_pass refused: the two passes have identical contents; "
                         "the same pass submitted twice is not an independent check")
    def _index(rows, label):
        idx, dups = {}, []
        for r in rows:
            eid = r["entry_id"]
            if eid in idx:
                dups.append(eid)
            else:
                idx[eid] = r
        return idx, sorted(set(dups))
    A, dup_a = _index(pass_a, "pass_a"); B, dup_b = _index(pass_b, "pass_b")
    report = {"entries_compared": 0, "form_disagreements": [], "gloss_disagreements": [],
              "concept_disagreements": [], "missing_in_b": [], "missing_in_a": [], "checked_entry_ids": [],
              "duplicate_entry_ids": {"pass_a": dup_a, "pass_b": dup_b},
              "independence_failures": []}
    dup_ids = set(dup_a) | set(dup_b)
    for eid in sorted(set(A) | set(B)):
        if eid in dup_ids:
            continue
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
            ta, tb = _person(A[eid].get("first_pass_transcriber")), _person(B[eid].get("first_pass_transcriber"))
            if ta and tb and ta == tb:
                report["independence_failures"].append({"entry_id": eid,
                    "reason": "both passes record the same transcriber", "transcriber": A[eid].get("first_pass_transcriber")})
            else:
                report["checked_entry_ids"].append(eid)
    report["summary"] = {"form_disagreement_count": len(report["form_disagreements"]),
        "gloss_disagreement_count": len(report["gloss_disagreements"]),
        "concept_disagreement_count": len(report["concept_disagreements"]),
        "checked_count": len(report["checked_entry_ids"]),
        "independence_failure_count": len(report["independence_failures"]),
        "duplicate_entry_id_count": len(dup_a) + len(dup_b)}
    return report

def is_checked(row):
    """A form is CHECKED only on workbook adjudication, or on exact
    two-pass agreement under a genuinely independent check: the schema
    enums hold, same_pass_flag is not set, and the recorded transcriber
    differs from the recorded checker (S-RT-R19). A same-pass row is
    checked only when an adjudication is recorded."""
    if row.get("adjudication_state") == "adjudicated" and norm(row.get("adjudicated_form", "")):
        return True
    if row.get("check_pass_state") not in ("agree", "checked_agree"):
        return False
    if row.get("first_pass_state") not in ("transcribed", "complete"):
        return False
    if _truthy(row.get("same_pass_flag")):
        return False
    transcriber, checker = _person(row.get("first_pass_transcriber")), _person(row.get("check_pass_checker"))
    if not transcriber or not checker or transcriber == checker:
        return False
    return True

def build_vocabulary(rows, partial=False, source_label=""):
    """Checked rows -> gold-lexicon-form vocabulary dict.
    In partial mode, unchecked rows are included but the whole file is
    labelled PARTIAL and not_s1/not_scored; in normal mode unchecked or
    unadjudicated-discrepant rows are excluded and listed.

    Repairs of 2026-11-29 (S-RT-R18/R19, S-M-8): every row is run
    through validate_workbook_row and invalid rows are excluded with
    their errors in BOTH modes (partial mode is labelled and unscored,
    but it is not a validation bypass); duplicate entry IDs are
    excluded with a stated reason, never silently collapsed; the
    emitted form is the adjudicated form ONLY when an adjudication is
    recorded (adjudication_state == "adjudicated"), otherwise the
    transcribed form; an input row's form_norm is NOT carried into the
    output and NOT used for any count — single-token eligibility is
    computed from the emitted form itself, by whitespace split (the
    builder's stated tokenisation rule; see the schema's
    form_norm_provenance entry)."""
    entries, excluded = [], []
    seen_ids = set()
    for r in rows:
        eid = r.get("entry_id")
        if eid is not None and str(eid).strip() != "":
            if eid in seen_ids:
                excluded.append({"entry_id": eid, "reason": "duplicate_entry_id"})
                continue
            seen_ids.add(eid)
        errs = validate_workbook_row(r)
        if errs:
            excluded.append({"entry_id": eid, "reason": "invalid_workbook_row", "errors": errs})
            continue
        checked = is_checked(r)
        if not checked and not partial:
            excluded.append({"entry_id": eid, "reason": "not_checked"})
            continue
        if r.get("adjudication_state") == "adjudicated" and norm(r.get("adjudicated_form", "")):
            form = norm(r.get("adjudicated_form"))
        else:
            form = norm(r.get("meroitic_form", ""))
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
            "entry_id": r.get("entry_id"),
        })
    concepts = sorted({e["asjp_concept_id"] for e in entries if e["asjp_concept_id"] is not None})
    return {"format": "spec102-gold-lexicon-form-v1",
        "status": "PARTIAL" if partial else "CHECKED_TRANSCRIPTION",
        "partial": partial, "not_s1": partial, "not_scored_vocabulary": partial,
        "source_label": source_label,
        "entry_count": len(entries), "excluded_count": len(excluded), "excluded": excluded,
        "concepts_covered": concepts, "concept_count": len(concepts),
        "single_token_entry_count": sum(1 for e in entries if len(e["meroitic_forms"][0].split()) == 1),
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
        # Normalise custody-style rows WITHOUT stripping the identity and
        # check metadata: the comparator can only enforce independence if
        # transcriber/checker/same-pass fields survive to it (S-M-8).
        def norm_rows(rows):
            out = []
            for i, r in enumerate(rows):
                nr = dict(r)
                nr.setdefault("entry_id", f"E{i+1:04d}")
                if not nr.get("meroitic_form"):
                    nr["meroitic_form"] = r.get("form", "")
                if "asjp_concept_id" not in nr and "concept" in r:
                    nr["asjp_concept_id"] = r.get("concept", "")
                out.append(nr)
            return out
        try:
            rep = check_pass(norm_rows(rows_a), norm_rows(rows_b))
        except ValueError as e:
            print(json.dumps({"error": str(e)}, indent=1, ensure_ascii=False)); sys.exit(1)
        print(json.dumps(rep, indent=1, ensure_ascii=False))
    elif cmd == "build-vocab":
        rows = read_workbook_csv(sys.argv[2]) if sys.argv[2].endswith(".csv") else json.load(open(sys.argv[2], encoding="utf-8"))
        if isinstance(rows, dict): rows = rows.get("rows", [])
        print(json.dumps(build_vocabulary(rows, partial="--partial" in sys.argv), indent=1, ensure_ascii=False))
    else:
        print(__doc__); sys.exit(2)
