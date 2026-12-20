#!/usr/bin/env python3
"""TC-097-DE-01..06 — checks for the Spec 097 development-only export.

Usage: tc097-dev-export-checks.py [tc01|tc02|tc03|tc04|tc05|tc06|all]
(default: all)

TC-097-DE-01..04 and TC-097-DE-06 run from the repository tree alone.
TC-097-DE-05 (rebuild determinism) needs the pinned custody inputs,
located through GLOSSA_CORPUS_PATH and GLOSSA_OCCURRENCES_PATH;
without them it reports NOT-RUN and does not fail the run.
Payload verdict = exit code (0 = every run check passed).
"""
import csv
import hashlib
import json
import os
import re
import subprocess
import sys
import tempfile
from collections import Counter

HERE = os.path.dirname(os.path.abspath(__file__))
SPEC_DIR = os.path.dirname(HERE)
CSV_PATH = os.path.join(HERE, "meroitic-dev-frame-occurrences-v1.csv")
COUNTS_PATH = os.path.join(HERE, "meroitic-dev-frame-occurrences-v1-counts.json")
README_PATH = os.path.join(HERE, "EXPORT-README-dev-export.md")
RECORD_PATH = os.path.join(HERE, "development-export-2026-12-20.md")
BUILDER_PATH = os.path.join(SPEC_DIR, "tools", "build_meroitic_dev_export.py")

CSV_SHA256 = "0366ec67070dc58d383dc4a4b7108b03919808759c51dcd45c2cc6978258860a"
CORPUS_SHA256 = "1e91e3a0c52626482bc4015b597df862e7818602dab48a7e870240ab2e567bc4"
OCC_SHA256 = "feb717870161b48423e65f290a32474334c57613c14cd5eaeb609a247e41a403"
CORPUS_GIT_PIN = "145af0836c071e7c9796d37d4b36add00d347c8a"


def sha256_file(p):
    h = hashlib.sha256()
    with open(p, "rb") as f:
        for chunk in iter(lambda: f.read(1 << 20), b""):
            h.update(chunk)
    return h.hexdigest()


def read_text(path):
    with open(path, encoding="utf-8") as f:
        return f.read()


def load_rows():
    with open(CSV_PATH, encoding="utf-8", newline="") as f:
        return list(csv.DictReader(f))


def tc01():
    rows = load_rows()
    fails = []
    if len(rows) != 271:
        fails.append(f"rows {len(rows)} != 271")
    if len({r["group_id"] for r in rows}) != 78:
        fails.append("distinct group_id != 78")
    if len({r["pattern"] for r in rows}) != 93:
        fails.append("distinct patterns != 93")
    if len({r["rem"] for r in rows}) != 54:
        fails.append("distinct REM != 54")
    g = Counter(r["genre"] for r in rows)
    if dict(g) != {"royal_temple": 98, "document": 96, "graffito": 62, "unknown": 15}:
        fails.append(f"genre split {dict(g)}")
    return fails


def tc02():
    fails = []
    for i, r in enumerate(load_rows()):
        h = hashlib.sha256(r["open_text"].encode("utf-8")).hexdigest()
        if r["text_sha256"] != h:
            fails.append(f"row {i}: text_sha256 mismatch")
        if int(h, 16) % 10 == 0:
            fails.append(f"row {i}: held-out hash in export")
        if r["partition"] != "development":
            fails.append(f"row {i}: partition != development")
        if r["genre"] == "funerary":
            fails.append(f"row {i}: funerary row in export")
        if len(fails) > 5:
            break
    return fails


def tc03():
    fails = []
    counts = json.loads(read_text(COUNTS_PATH))
    if counts["source_workbook_rows"] != 3443:
        fails.append("source rows != 3443")
    if counts["exported_rows"] != 271:
        fails.append("exported != 271")
    ex = counts["exclusions"]
    nf = ex["nonfunerary_held_out"] + ex["nonfunerary_outside_basis"] + ex["nonfunerary_no_corpus_row"]
    fun = sum(ex["funerary_scope"].values())
    if (ex["nonfunerary_held_out"], ex["nonfunerary_outside_basis"]) != (40, 106):
        fails.append("nonfunerary exclusions != 40/106")
    if fun != 3026:
        fails.append(f"funerary scope {fun} != 3026")
    if 271 + nf + fun != 3443:
        fails.append("census does not close")
    if sha256_file(CSV_PATH) != CSV_SHA256:
        fails.append("CSV hash differs from the filed hash")
    record = read_text(RECORD_PATH)
    readme = read_text(README_PATH)
    if CSV_SHA256 not in record or CSV_SHA256 not in readme:
        fails.append("CSV hash not filed in the export record and EXPORT-README")
    return fails


def tc04():
    fails = []
    readme = read_text(README_PATH)
    builder = read_text(BUILDER_PATH)
    for pin in (CORPUS_SHA256, OCC_SHA256, CORPUS_GIT_PIN):
        if pin not in readme:
            fails.append(f"pin {pin[:12]}… missing from EXPORT-README")
    for pin in (CORPUS_SHA256, OCC_SHA256):
        if pin not in builder:
            fails.append(f"pin {pin[:12]}… missing from builder")
    return fails


def tc05():
    corpus = os.environ.get("GLOSSA_CORPUS_PATH")
    occ = os.environ.get("GLOSSA_OCCURRENCES_PATH")
    if not corpus or not occ:
        return None  # NOT-RUN
    with tempfile.TemporaryDirectory() as td:
        out = os.path.join(td, "rebuilt.csv")
        counts = os.path.join(td, "counts.json")
        r = subprocess.run(
            [sys.executable, BUILDER_PATH, "--corpus", corpus,
             "--occurrences", occ, "--out", out, "--counts-out", counts],
            capture_output=True, text=True, check=False)
        if r.returncode != 0:
            return [f"builder failed: {r.stderr.strip()[:200]}"]
        if sha256_file(out) != CSV_SHA256:
            return ["rebuild differs from the committed export"]
    return []


def tc06():
    fails = []
    claims_md = read_text(os.path.join(SPEC_DIR, "claims.md"))
    record = read_text(RECORD_PATH)
    cases_md = read_text(os.path.join(SPEC_DIR, "test-cases.md"))
    want_claims = [f"C097-DE-{i}" for i in range(1, 6)]
    for cid in want_claims:
        m = re.search(rf"\*\*{re.escape(cid)}\.\*\*(.*?)(?=\n\*\*C097-DE-|\Z)",
                      claims_md, re.DOTALL)
        if not m:
            fails.append(f"{cid}: missing from claims.md")
        elif "*Falsifier:*" not in m.group(1):
            fails.append(f"{cid}: no falsifier in claims.md")
        if cid not in record:
            fails.append(f"{cid}: missing from the export record")
    want_cases = [f"TC-097-DE-0{i}" for i in range(1, 7)]
    found = sorted(set(re.findall(r"TC-097-DE-\d\d", cases_md)))
    if found != want_cases:
        fails.append(f"test-cases.md ids {found}")
    return fails


CHECKS = {"tc01": tc01, "tc02": tc02, "tc03": tc03,
          "tc04": tc04, "tc05": tc05, "tc06": tc06}


def main():
    which = sys.argv[1] if len(sys.argv) > 1 else "all"
    names = list(CHECKS) if which == "all" else [which]
    bad = 0
    for name in names:
        res = CHECKS[name]()
        if res is None:
            print(f"{name.upper()}: NOT-RUN (custody inputs not located)")
        elif res:
            bad += 1
            print(f"{name.upper()}: FAIL")
            for f in res:
                print(f"  - {f}")
        else:
            print(f"{name.upper()}: PASS")
    return 1 if bad else 0


if __name__ == "__main__":
    sys.exit(main())
