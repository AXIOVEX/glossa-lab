#!/usr/bin/env python3
"""R-1: REM 1003 edition-disagreement benchmark (Griffith JEA 4, 1917 vs Sayce, 1914).

Implements the execution design filed as
specs/097-meroitic-reproduction-benchmark/records/r1-rem1003-benchmark-design-2026-12-30.md
exactly. Standard library only. Deterministic.

Usage:
    python3 r1_rem1003_analysis.py CUSTODY_ROOT OUT_DIR

CUSTODY_ROOT is the meroitic-kovetsky-src tree; OUT_DIR receives
r1-rem1003-alignment-2026-12-30.csv and r1-stats.json.
"""
import csv
import json
import math
import re
import sys
from collections import Counter, defaultdict
from difflib import SequenceMatcher
from pathlib import Path

MARKER = re.compile(r"\((\d+)\)")
NUMERAL = re.compile(r"^[0-9·]+$")


def label_of(printed: str) -> str:
    """Design section 1.5: lowercase; drop (?), ?, (, ), [, ], - ; keep dots/letters/digits."""
    s = printed.replace("(?)", "")
    for ch in "?()[]-":
        s = s.replace(ch, "")
    return s.lower()


def griffith_tokens(rec: dict) -> list[dict]:
    """Tokenize text_std per design section 1."""
    text = rec["text_std"]
    doubts_by_line: dict[int, set[str]] = defaultdict(set)
    for d in rec.get("doubts", []):
        doubts_by_line[int(d["line"])].add(label_of(str(d["word"])))

    raw: list[dict] = []  # {line, printed}
    cur_line = None
    buf: list[str] = []
    buf_line = None

    def flush():
        nonlocal buf, buf_line
        if buf:
            raw.append({"line": buf_line, "printed": "".join(buf)})
            buf = []
            buf_line = None

    i = 0
    while i < len(text):
        m = MARKER.match(text, i)
        if m:
            cur_line = int(m.group(1))
            if not buf:
                buf_line = cur_line
            i = m.end()
            continue
        ch = text[i]
        if ch.isspace() or ch == ":":
            flush()
            i += 1
            continue
        if not buf:
            buf_line = cur_line
        buf.append(ch)
        i += 1
    flush()

    tokens: list[dict] = []
    pending_doubt = False  # a (?)/? chunk attaches doubt to the preceding token
    for chunk in raw:
        lab = label_of(chunk["printed"])
        if lab == "":
            # Editorial-only chunk: carries no reading. A '?' in it doubts the previous token.
            if "?" in chunk["printed"] and tokens:
                tokens[-1]["doubt"] = True
            continue
        doubt = ("?" in chunk["printed"]) or (lab in doubts_by_line.get(chunk["line"], set()))
        if NUMERAL.match(lab):
            kind = "numeral"
        elif set(lab) == {"."}:
            kind = "gap"
        else:
            kind = "word"
        tokens.append(
            {"line": chunk["line"], "printed": chunk["printed"], "label": lab,
             "doubt": doubt, "kind": kind}
        )
    return tokens


def sayce_tokens(records: list[dict]) -> list[dict]:
    tokens = []
    for r in records:
        if r["kind"] == "lost":
            tokens.append({"line": int(r["line"]), "printed": r["printed"], "label": ".",
                           "doubt": bool(r.get("doubt")), "kind": "gap"})
        else:
            tokens.append({"line": int(r["line"]), "printed": r["printed"],
                           "label": label_of(r["griffith"]),
                           "doubt": bool(r.get("doubt")), "kind": r["kind"]})
    return tokens


def align_line(g: list[dict], s: list[dict]) -> list[dict]:
    """Design section 4: SequenceMatcher over labels; opcodes -> classified loci."""
    sm = SequenceMatcher(None, [t["label"] for t in g], [t["label"] for t in s], autojunk=False)
    loci: list[dict] = []
    for tag, i1, i2, j1, j2 in sm.get_opcodes():
        if tag == "equal":
            for k in range(i2 - i1):
                loci.append({"g": g[i1 + k], "s": s[j1 + k], "class": "label match"})
        elif tag == "replace":
            gconcat = "".join(t["label"] for t in g[i1:i2])
            sconcat = "".join(t["label"] for t in s[j1:j2])
            npair = min(i2 - i1, j2 - j1)
            for k in range(npair):
                gt, st = g[i1 + k], s[j1 + k]
                if gt["kind"] == "gap" or st["kind"] == "gap" or "." in gt["label"] or "." in st["label"]:
                    cls = "gap extent or representation"
                elif gconcat == sconcat:
                    cls = "boundary only"
                elif (i2 - i1) != (j2 - j1):
                    cls = "boundary + label difference"
                else:
                    cls = "label difference"
                loci.append({"g": gt, "s": st, "class": cls})
            for k in range(npair, i2 - i1):
                loci.append({"g": g[i1 + k], "s": None, "class": "Griffith-only slot"})
            for k in range(npair, j2 - j1):
                loci.append({"g": None, "s": s[j1 + k], "class": "Sayce-only slot"})
        elif tag == "delete":
            for k in range(i1, i2):
                loci.append({"g": g[k], "s": None, "class": "Griffith-only slot"})
        elif tag == "insert":
            for k in range(j1, j2):
                loci.append({"g": None, "s": s[k], "class": "Sayce-only slot"})
    return loci


def chi2_uniformity(loci: list[dict], key) -> dict:
    """Chi-square GoF: disagreement counts vs class share of all loci. Design section 5."""
    totals = Counter(key(l) for l in loci)
    disag = Counter(key(l) for l in loci if l["class"] != "label match")
    n_all = sum(totals.values())
    n_dis = sum(disag.values())
    classes = sorted(totals)
    chi2 = 0.0
    rows = []
    for c in classes:
        exp = n_dis * totals[c] / n_all
        obs = disag.get(c, 0)
        if exp > 0:
            chi2 += (obs - exp) ** 2 / exp
        rows.append({"class": str(c), "loci": totals[c], "disagreements": obs,
                     "disagreement_rate": (obs / totals[c]) if totals[c] else None,
                     "expected_disagreements": exp})
    df = len(classes) - 1
    if df == 1:
        p = math.erfc(math.sqrt(chi2 / 2))
    elif df == 2:
        p = math.exp(-chi2 / 2)
    else:
        p = None
    return {"chi2": chi2, "df": df, "p_value": p, "reject_uniformity_at_0.05": (p is not None and p < 0.05),
            "rows": rows}


def main() -> None:
    custody = Path(sys.argv[1])
    outdir = Path(sys.argv[2])
    outdir.mkdir(parents=True, exist_ok=True)
    jea = custody / "data" / "expansion" / "jea"

    grec = [json.loads(l) for l in (jea / "griffith_jea4.jsonl").read_text(encoding="utf-8").splitlines() if l.strip()][0]
    srecs = json.loads((jea / "sayce_rem1003.json").read_text(encoding="utf-8"))

    g_tokens = griffith_tokens(grec)
    s_tokens = sayce_tokens(srecs)

    g_by_line: dict[int, list[dict]] = defaultdict(list)
    s_by_line: dict[int, list[dict]] = defaultdict(list)
    for t in g_tokens:
        g_by_line[t["line"]].append(t)
    for t in s_tokens:
        s_by_line[t["line"]].append(t)

    all_lines = sorted(set(g_by_line) | set(s_by_line))
    aligned_lines = [L for L in all_lines if g_by_line.get(L) and s_by_line.get(L)]
    coverage = len(aligned_lines) / len(all_lines)

    # ---- alignment table ----
    rows: list[dict] = []
    loci_by_line: dict[int, list[dict]] = {}
    for L in aligned_lines:
        loci = align_line(g_by_line[L], s_by_line[L])
        loci_by_line[L] = loci
        for idx, loc in enumerate(loci):
            g, s = loc["g"], loc["s"]
            kinds = {t["kind"] for t in (g, s) if t}
            if "numeral" in kinds:
                ctx_kind = "numeral-involved"
            elif "gap" in kinds:
                ctx_kind = "gap-involved"
            else:
                ctx_kind = "word-only"
            loc["ctx_kind"] = ctx_kind
            loc["gap_involved"] = "gap" in kinds
        for idx, loc in enumerate(loci):
            g, s = loc["g"], loc["s"]
            adj = loc["gap_involved"] or (idx > 0 and loci[idx - 1]["gap_involved"]) or \
                  (idx < len(loci) - 1 and loci[idx + 1]["gap_involved"])
            doubt = bool((g and g["doubt"]) or (s and s["doubt"]))
            rows.append({
                "locus_id": f"{L}.{idx + 1}",
                "line": L,
                "position_in_line": idx + 1,
                "griffith_printed": g["printed"] if g else "",
                "griffith_label": g["label"] if g else "",
                "sayce_printed": s["printed"] if s else "",
                "sayce_label": s["label"] if s else "",
                "locus_class": loc["class"],
                "griffith_doubt": ("yes" if g["doubt"] else "no") if g else "",
                "sayce_doubt": ("yes" if s["doubt"] else "no") if s else "",
                "griffith_kind": g["kind"] if g else "",
                "sayce_kind": s["kind"] if s else "",
                "ctx_line_third": "lines 1-14" if L <= 14 else ("lines 15-28" if L <= 28 else "lines 29-42"),
                "ctx_doubt": "doubt-marked" if doubt else "unmarked",
                "ctx_kind": loc["ctx_kind"],
                "ctx_gap_adjacent": "gap-adjacent" if adj else "not gap-adjacent",
            })
            loc["doubt_any"] = doubt

    flat_loci = [loc for L in aligned_lines for loc in loci_by_line[L]]
    class_counts = Counter(l["class"] for l in flat_loci)
    n_loci = len(flat_loci)
    n_dis = n_loci - class_counts["label match"]

    # Uniformity per dimension, computed on row dicts (they carry class + ctx fields).
    def dim_test(field):
        return chi2_uniformity(
            [{"class": r["locus_class"], "k": r[field]} for r in rows],
            lambda l: l["k"])
    uniformity = {
        "D1_line_third": dim_test("ctx_line_third"),
        "D2_doubt": dim_test("ctx_doubt"),
        "D3_kind": dim_test("ctx_kind"),
        "D4_gap_adjacency": dim_test("ctx_gap_adjacent"),
    }

    # ---- R1-2 windows (design section 6) ----
    windows = {}
    for d in (2, 3, 4):
        eligible = stable = stable_unmarked = 0
        set_all: set[tuple] = set()
        set_unmarked: set[tuple] = set()
        for L in aligned_lines:
            loci = loci_by_line[L]
            # segments of consecutive paired loci
            seg: list[dict] = []
            segments = []
            for loc in loci:
                if loc["g"] is not None and loc["s"] is not None:
                    seg.append(loc)
                else:
                    if seg:
                        segments.append(seg)
                    seg = []
            if seg:
                segments.append(seg)
            for seg in segments:
                for start in range(0, len(seg) - d + 1):
                    w = seg[start:start + d]
                    eligible += 1
                    if all(x["class"] == "label match" for x in w):
                        stable += 1
                        seq = tuple(x["g"]["label"] for x in w)
                        set_all.add(seq)
                        if not any(x["doubt_any"] for x in w):
                            stable_unmarked += 1
                            set_unmarked.add(seq)
        windows[str(d)] = {
            "eligible_windows": eligible,
            "label_stable_windows": stable,
            "distinct_persistent_contexts_all_forms": len(set_all),
            "label_stable_windows_both_sides_unmarked": stable_unmarked,
            "distinct_persistent_contexts_both_sides_unmarked": len(set_unmarked),
            "persistent_set_all_forms": sorted(" ".join(x) for x in set_all),
            "persistent_set_both_sides_unmarked": sorted(" ".join(x) for x in set_unmarked),
        }

    # ---- tokenizer reconciliation ----
    lines_dict = grec["lines"]
    dict_counts = {int(k): len(v.split()) for k, v in lines_dict.items()}
    g_counts = {L: len(g_by_line.get(L, [])) for L in all_lines}
    recon = {
        "griffith_tokens_total": len(g_tokens),
        "griffith_tokens_by_kind": dict(Counter(t["kind"] for t in g_tokens)),
        "griffith_doubt_flagged_tokens": sum(1 for t in g_tokens if t["doubt"]),
        "record_words_field": grec.get("words"),
        "record_uncertain_field": grec.get("uncertain"),
        "record_doubts_list_entries": len(grec.get("doubts", [])),
        "lines_dict_tokens_total": sum(dict_counts.values()),
        "per_line_token_counts": {
            str(L): {"text_std_tokens": g_counts[L], "lines_dict_tokens": dict_counts.get(L),
                     "sayce_records": len(s_by_line.get(L, []))}
            for L in all_lines
        },
        "sayce_records_total": len(s_tokens),
        "sayce_by_kind": dict(Counter(t["kind"] for t in s_tokens)),
        "sayce_doubt_flagged": sum(1 for t in s_tokens if t["doubt"]),
    }

    # ---- normalization audit (design section 7) ----
    audit_pairs = audit_diff = 0
    for L in aligned_lines:
        dict_tokens = lines_dict[str(L)].split()
        sm = SequenceMatcher(None, [t["label"] for t in g_by_line[L]], dict_tokens, autojunk=False)
        for tag, i1, i2, j1, j2 in sm.get_opcodes():
            if tag == "equal":
                audit_pairs += (i2 - i1)
            elif tag == "replace":
                n = min(i2 - i1, j2 - j1)
                audit_pairs += n
                audit_diff += n  # paired but in a replace block: strings differ
    audit = {
        "griffith_std_vs_lines_dict_aligned_pairs": audit_pairs,
        "griffith_std_vs_lines_dict_differing_pairs": audit_diff,
        "sayce_corpus_ne_griffith_records": sum(1 for r in srecs if r["corpus"] != r["griffith"]),
        "sayce_records_total": len(srecs),
    }

    # ---- cross-checks ----
    comp = json.loads((jea / "rem1003_comparison.json").read_text(encoding="utf-8"))
    scomp = json.loads((jea / "sayce_comparison.json").read_text(encoding="utf-8"))
    cross = {
        "rem1003_comparison_griffith_header": comp["griffith"],
        "sayce_comparison_sayce_header": scomp["sayce"],
        "sayce_comparison_folded_griffith_words_agree": scomp["against_griffith"]["folded"]["griffith_words_agree"],
        "sayce_comparison_folded_griffith_words": scomp["against_griffith"]["folded"]["griffith_words"],
        "this_study_label_match_loci": class_counts["label match"],
        "this_study_paired_loci": sum(1 for l in flat_loci if l["g"] is not None and l["s"] is not None),
    }

    stats = {
        "coverage": {"lines_in_either_file": len(all_lines), "aligned_lines": len(aligned_lines),
                     "coverage_fraction": coverage},
        "loci_total": n_loci,
        "locus_class_counts": dict(class_counts),
        "disagreement_loci": n_dis,
        "disagreement_rate": (n_dis / n_loci) if n_loci else None,
        "uniformity": uniformity,
        "windows": windows,
        "reconciliation": recon,
        "normalization_audit": audit,
        "cross_checks": cross,
    }

    with (outdir / "r1-rem1003-alignment-2026-12-30.csv").open("w", newline="", encoding="utf-8") as fh:
        w = csv.DictWriter(fh, fieldnames=list(rows[0].keys()), lineterminator="\n")
        w.writeheader()
        w.writerows(rows)
    (outdir / "r1-stats.json").write_text(json.dumps(stats, indent=1, ensure_ascii=False), encoding="utf-8")
    print(json.dumps({k: stats[k] for k in ("coverage", "loci_total", "locus_class_counts",
                                            "disagreement_loci", "disagreement_rate")}, indent=1))
    print("uniformity reject:", {k: v["reject_uniformity_at_0.05"] for k, v in uniformity.items()})
    print("windows:", {d: (w["eligible_windows"], w["label_stable_windows"]) for d, w in windows.items()})


if __name__ == "__main__":
    main()
