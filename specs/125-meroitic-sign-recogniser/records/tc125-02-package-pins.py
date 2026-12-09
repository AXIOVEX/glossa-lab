#!/usr/bin/env python3
"""TC-125-02 — object pin reproduction for Spec 125.

Re-hashes the pinned join artifacts and the corpus of record at their
custody paths and reproduces the filed figures from the pinned files.
Payload verdict = exit code."""
import csv, hashlib, json, sys

JOIN = "/home/tpierson/.syncyard/worktrees/glossa/corpus-join-2026-12-04/work/fulljoin"
CUSTODY = "/home/tpierson/.syncyard/worktrees/glossa/glossa-custody/spec097/meroitic-kovetsky-src/data"
fails = []

def sha(path):
    h = hashlib.sha256()
    with open(path, "rb") as f:
        for chunk in iter(lambda: f.read(1 << 20), b""):
            h.update(chunk)
    return h.hexdigest()

PINS = {
    f"{JOIN}/texts-full.csv": "b731c7dd4c50725a40f349f356c33505c318dd5dbca66d0f335018aa41577389",
    f"{JOIN}/objects-full.csv": "3a34bfb9124dfd6d41d14c5401b5985f9ae2d2ca82a52259503445b0bae23064",
    f"{JOIN}/join-summary.json": "e66da727a95f42fe5a54ebcf12e5ae3e14455b56f6ee85acb28a5e974fe385af",
    f"{JOIN}/page-accounting-full.csv": "4009b876778722813dac7529ad5b222fd8c6fd0c2b157a6a655011a4b3413150",
    f"{CUSTODY}/inscriptions.jsonl": "1e91e3a0c52626482bc4015b597df862e7818602dab48a7e870240ab2e567bc4",
    f"{CUSTODY}/gold_lexicon.json": "1215f194be37d3c03c22638a0710e55f4e5d80bc306b6fbd61b42ea7cc0c4055",
}
for path, want in PINS.items():
    got = sha(path)
    if got != want:
        fails.append(f"pin mismatch {path}: {got} != {want}")

rows = list(csv.DictReader(open(f"{JOIN}/texts-full.csv")))
if len(rows) != 651:
    fails.append(f"texts-full rows {len(rows)} != 651")
from collections import Counter
parts = Counter(r["partition_class"] for r in rows)
want_parts = {"CORPUS_DEVELOPMENT": 137, "HELDOUT": 13, "RESERVE": 67, "CANDIDATE_NEW_SEALED": 434}
if dict(parts) != want_parts:
    fails.append(f"partition counts {dict(parts)} != {want_parts}")

objs = list(csv.DictReader(open(f"{JOIN}/objects-full.csv")))
if len(objs) != 41:
    fails.append(f"objects-full rows {len(objs)} != 41")

pages = list(csv.DictReader(open(f"{JOIN}/page-accounting-full.csv")))
if len(pages) != 18612:
    fails.append(f"page-accounting rows {len(pages)} != 18612")

summary = json.load(open(f"{JOIN}/join-summary.json"))
CHECKS = {
    "distinct_rem_keys": 651,
    "keys_multi_witness": 344,
    "attestation_records": 1102,
    "corpus_distinct_texts": 368,
    "corpus_development_recomputed": 335,
    "corpus_heldout_recomputed": 33,
    "object_rows": 41,
}
for k, want in CHECKS.items():
    if summary.get(k) != want:
        fails.append(f"join-summary {k} = {summary.get(k)} != {want}")
if summary.get("keys_by_partition") != want_parts:
    fails.append(f"join-summary keys_by_partition {summary.get('keys_by_partition')} != {want_parts}")
disp = summary.get("pages_by_disposition", {})
want_disp = {"RESOLVED": 369, "PROTECTED_METADATA_ONLY": 91, "NOTICE_NO_REM": 1176, "NO_HIT": 16976}
if disp != want_disp:
    fails.append(f"pages_by_disposition {disp} != {want_disp}")
if sum(disp.values()) != 18612:
    fails.append(f"page dispositions sum {sum(disp.values())} != 18612")

if fails:
    print("TC-125-02 FAIL")
    for f in fails:
        print(" -", f)
    sys.exit(1)
print("TC-125-02 PASS")
