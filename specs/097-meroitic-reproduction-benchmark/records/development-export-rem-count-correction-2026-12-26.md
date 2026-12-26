# Development-only export — REM inscription count correction (Spec 097)

**Date: 2026-12-26. This record corrects one empirical
statement in the development-only export record of
2026-12-20 (`records/development-export-2026-12-20.md`)
and in the claim, test case, and summary surfaces that
repeat it. The export record is NOT edited, and neither
are the claim or test-case texts; every statement they
make stands as filed except as corrected here. The
corrected count below governs citation from this record
onward. No claim's status is changed by this record:
C097-DE-1 and TC-097-DE-01 are named below as asserting
the corrected figure, and any consequence for their
standing is a separate adjudication, not made here.**

## The defect

The export was filed as containing "54 REM inscriptions".
The number stands in claim C097-DE-1 (`claims.md`), in
test case TC-097-DE-01 (`test-cases.md`), in the export
record's §7 summary of C097-DE-1, in the census paragraph
of `records/EXPORT-README-dev-export.md`, and in the
machine-readable field `exported_inscriptions_rem` of
`records/meroitic-dev-frame-occurrences-v1-counts.json`.

The export contains **53 REM inscriptions**. The filed
statement is wrong by one.

## The verified count

Verified 2026-12-26 by full enumeration of the committed
export (`records/meroitic-dev-frame-occurrences-v1.csv`,
SHA-256
0366ec67070dc58d383dc4a4b7108b03919808759c51dcd45c2cc6978258860a,
271 data rows), and reconciled against the export in the
program-side count reconciliation of the same date:

- Distinct non-empty values of the `rem` column: **53**.
- Distinct `inscription_id` values beginning "REM": **53**.
- The two are in exact 1:1 correspondence: 172 of the 271
  rows carry a REM `inscription_id`, and every one of them
  carries its own number in `rem`; the other 99 rows carry
  a non-REM `inscription_id` and a blank `rem`. No
  exceptions in either direction.

No inscription-counting definition internal to the file
yields 54. The export's other filed figures are unaffected
and were re-verified in the same enumeration: 271 rows,
78 text groups (78 distinct `group_id`, equal to the 78
distinct `text_sha256`), 93 patterns, the genre split
98/96/62/15, and the census closure
3,443 = 271 + 40 + 106 + 3,026. (The 83 distinct
inscription IDs counted on the same file in the
2026-12-26 Co-scientist iterations are also correct under
that definition — 78 texts bear 83 inscription
identifiers — and are not part of this correction.)

## Origin of the 54 — established

The builder computed the filed number as the count of
distinct raw values of the `rem` column:

- `tools/build_meroitic_dev_export.py`:
  `"exported_inscriptions_rem": len({o["rem"] for o in exported})`

That set includes the empty string carried by the 99
non-REM rows, so the count is 53 numbers + 1 blank = 54:
a count of distinct column values, not of inscriptions.
The same expression is what the filed checks assert:

- `records/tc097-dev-export-checks.py`, check TC01:
  `len({r["rem"] for r in rows}) != 54` fails the run;
- `backend/tests/test_spec097_meroitic_dev_export.py`,
  `test_export_census`:
  `assert len({r["rem"] for r in rows}) == 54`.

Those checks pass, and still pass after this correction:
the raw-distinct value of the column is 54. They verify
the filed derivation, not the number of REM inscriptions;
the prose and summary statements mislabelled what was
counted.

## Where the 54 stands

Named here and left as filed, except where noted:

- `claims.md` — claim C097-DE-1: "over 78 text groups,
  93 patterns, and 54 REM inscriptions".
- `test-cases.md` — TC-097-DE-01: "54 distinct REM
  inscriptions".
- `records/development-export-2026-12-20.md` — §7, the
  C097-DE-1 summary: "(78 groups, 93 patterns, 54 REM;
  98/96/62/15 by genre)".
- `records/EXPORT-README-dev-export.md` — census
  paragraph; a correction note dated 2026-12-26 is added
  at that paragraph by the same landing as this record.
- `records/meroitic-dev-frame-occurrences-v1-counts.json`
  — `exported_inscriptions_rem: 54` retained as filed; a
  correction field,
  `exported_inscriptions_rem_correction_2026_12_26`, is
  added beside it by the same landing.

Derivation sites (not statements; listed so the count's
mechanism is on the record): the builder, the check
script, and the backend test named in the origin section
above.

## The statement, re-issued

The export at `records/meroitic-dev-frame-occurrences-v1.csv`
contains exactly 271 data rows over 78 text groups, 93
patterns, and **53 REM inscriptions** (royal-temple 98,
document 96, graffito 62, other 15).

## Scope

The export CSV itself is unchanged and its filed hash
pin stands. No standing, verdict, anchor, tally, or
paper text is changed by this record, and no claim's
status is adjudicated here.
