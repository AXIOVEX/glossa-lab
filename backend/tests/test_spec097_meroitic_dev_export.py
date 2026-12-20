"""Spec 097 (2026-12-20 record): the Meroitic development-only export.

The export (``specs/097-meroitic-reproduction-benchmark/records/
meroitic-dev-frame-occurrences-v1.csv``) is the nonfunerary
pattern-occurrence census restricted to the Spec 097 freeze v2
development partition. These tests pin the artifact's census and
its leakage conditions from the tree alone: every row's
``text_sha256`` must be the SHA-256 of its own ``open_text``, no
row's hash may satisfy the freeze's held-out rule
(SHA-256(text) mod 10 == 0), no row may be funerary, and the
filed counts must close against the source workbook's 3,443
rows. The full check set, including the rebuild-determinism
case against the pinned custody inputs, is
``specs/097-meroitic-reproduction-benchmark/records/tc097-dev-export-checks.py``.
"""

from __future__ import annotations

import csv
import hashlib
import json
from collections import Counter
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
SPEC_DIR = ROOT / "specs/097-meroitic-reproduction-benchmark"
CSV_PATH = SPEC_DIR / "records/meroitic-dev-frame-occurrences-v1.csv"
COUNTS_PATH = SPEC_DIR / "records/meroitic-dev-frame-occurrences-v1-counts.json"
CSV_SHA256 = "0366ec67070dc58d383dc4a4b7108b03919808759c51dcd45c2cc6978258860a"


def _rows():
    with open(CSV_PATH, encoding="utf-8", newline="") as f:
        return list(csv.DictReader(f))


def test_export_file_hash_matches_filed_pin():
    assert hashlib.sha256(CSV_PATH.read_bytes()).hexdigest() == CSV_SHA256


def test_export_census():
    rows = _rows()
    assert len(rows) == 271
    assert len({r["group_id"] for r in rows}) == 78
    assert len({r["pattern"] for r in rows}) == 93
    assert len({r["rem"] for r in rows}) == 54
    assert Counter(r["genre"] for r in rows) == {
        "royal_temple": 98,
        "document": 96,
        "graffito": 62,
        "unknown": 15,
    }


def test_every_row_is_development_by_the_freeze_rule():
    for r in _rows():
        digest = hashlib.sha256(r["open_text"].encode("utf-8")).hexdigest()
        assert r["text_sha256"] == digest
        assert int(digest, 16) % 10 != 0  # the freeze's held-out rule
        assert r["partition"] == "development"
        assert r["genre"] != "funerary"


def test_counts_close_the_census():
    counts = json.loads(COUNTS_PATH.read_text(encoding="utf-8"))
    assert counts["source_workbook_rows"] == 3443
    assert counts["exported_rows"] == 271
    ex = counts["exclusions"]
    assert ex["nonfunerary_held_out"] == 40
    assert ex["nonfunerary_outside_basis"] == 106
    assert ex["nonfunerary_no_corpus_row"] == 0
    funerary = sum(ex["funerary_scope"].values())
    assert funerary == 3026
    assert 271 + 40 + 106 + funerary == 3443
    assert counts["freeze_census_reproduced"] == {
        "distinct": 368,
        "development": 335,
        "held_out": 33,
    }
