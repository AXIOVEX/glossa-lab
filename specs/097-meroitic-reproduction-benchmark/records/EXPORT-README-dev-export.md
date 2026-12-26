# Meroitic development-only frame-occurrence export, v1

`meroitic-dev-frame-occurrences-v1.csv` — 271 occurrence
rows, SHA-256
`0366ec67070dc58d383dc4a4b7108b03919808759c51dcd45c2cc6978258860a`.

Filed with the Spec 097 record
`records/development-export-2026-12-20.md`, which carries
the full account, the claims (C097-DE-1..5), and the test
cases (TC-097-DE-01..06).

## What this is

The nonfunerary pattern-occurrence census of the Meroitic
corpus, restricted to the development partition, with the
partition field the Co-scientist workspace workbooks
lacked. Built to unblock the two Meroitic Co-scientist
iterations held on 2026-12-19 (frame source stability;
frame out-of-unit prediction). Descriptive material only:
no meanings, no affiliation content, no standings.

## Provenance

- Corpus of record: the acquired inscription corpus
  (Kovetsky build, CC BY 4.0 data), git pin
  `145af0836c071e7c9796d37d4b36add00d347c8a`;
  `data/inscriptions.jsonl` SHA-256
  `1e91e3a0c52626482bc4015b597df862e7818602dab48a7e870240ab2e567bc4`
  (the pin Spec 129 files as CORPUS_PIN).
- Source workbook: `pattern_occurrences.csv` (3,443 rows),
  SHA-256
  `feb717870161b48423e65f290a32474334c57613c14cd5eaeb609a247e41a403`,
  produced by the 2026-11-29 Co-scientist task 38 run over
  that corpus. Not committed here: it carries held-out and
  funerary rows.
- Partition: Spec 097 campaign freeze v2 §1, carried
  unchanged by freeze v3 — 368 distinct texts (the corpus
  `text` field, exact dedup); held out iff SHA-256(text)
  mod 10 == 0; 335 development / 33 held out. The builder
  re-derives the split and the strata table and refuses to
  proceed on any mismatch.
- Builder: `tools/build_meroitic_dev_export.py` in this
  spec. Counts:
  `records/meroitic-dev-frame-occurrences-v1-counts.json`.

## Census

Exported 271 rows over 78 text groups, 93 patterns, 54
REM inscriptions (royal-temple 98, document 96, graffito
62, other 15). Excluded: 40 nonfunerary held-out rows, 106
nonfunerary outside-basis rows (reading texts the freeze
basis does not contain, so the freeze assigns them no
partition), and 3,026 funerary rows as a scope exclusion
(2,788 development / 188 held out / 50 outside basis).
3,443 = 271 + 40 + 106 + 3,026.

**Correction (2026-12-26):** the export contains 53 REM
inscriptions, not 54. The 54 above counts the distinct
raw values of the `rem` column, which include the blank
carried by the 99 non-REM rows. See
`records/development-export-rem-count-correction-2026-12-26.md`.

## Reading the rows

Each row is one pattern occurrence in one development
text: the pattern, its text group and inscription, genre
and stratum, site, the edition source with its page
reference and scan link, the reading key, the full text
(the context), the within-text count, the template
cluster, and the licence. Two fields are added over the
workbook: `partition` (development on every row) and
`text_sha256`, the SHA-256 of the row's text, so any
reader can verify the partition against the freeze rule
without trusting this file.
