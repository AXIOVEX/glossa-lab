# Execution Record — The Corpus's Effective Evidential Units (Spec 097, C-M-21)

**Date: 2026-11-29. Kind:** EXECUTION RECORD for the study
registered 2026-11-27 in
`records/effective-evidential-units-registration-2026-11-27.md`,
executed under the execution freeze of 2026-11-29
(`records/effective-evidential-units-execution-freeze-2026-11-29.md`,
committed on the execution branch before any cross-split pair
was examined). **Venue:** tower-compute. **Ledger row:**
C-M-21 in
`specs/091-anchor-comparison-integrity/records/coscientist-recommendations-ledger.md`.
**Companion aggregate results:**
`records/effective-evidential-units-results-2026-11-29.json`.
All figures below are aggregates over the licensed acquired
corpus; no inscription text, in whole or in part, appears in
this record or its companion. No Otten material was used.

## 0. Build and basis, verified

- Acquired build commit
  `145af0836c071e7c9796d37d4b36add00d347c8a` — matches the
  Spec 097 pin.
- `data/inscriptions.jsonl` SHA-256
  `1e91e3a0c52626482bc4015b597df862e7818602dab48a7e870240ab2e567bc4`
  — matches the pin in the OD-20 results record.
- The Stage 4.4 basis was reproduced by the executed
  pipeline's own partition rule (SHA-256 of the distinct
  text, mod 10 == 0 held out): **335 development / 33 held
  out**, held-out strata funerary 16, royal/temple 10,
  document 5, graffito 2 — identical to the basis as filed
  in the Stage 4.4 outcome record. The reproduction gate
  passed, so Leg 2 was administered on the filed basis.
  No Stage 4.4 scoring was re-run and no Stage 4.4 result
  is changed by this study.

## 1. Leg 1 — the unit table (all three counts REPRODUCED)

| Unit | Count | File and rule |
|---|---|---|
| Index rows | **652** | Rows of `data/inscriptions.jsonl`; 652 distinct row `id`s, keyed by REM number, with site, genre, and source-page provenance |
| Inscriptions machine-readable under the open licence | **396** | Index rows whose `open_text` is non-empty; cross-check by readings list (at least one reading with `open` true): also 396; the two rules disagree on 0 rows. The build's own data index states the same rule in words: the index carries "the text of the readings that are open (396)" |
| Rows carrying the pipeline's preferred-reading text | **376** | Index rows whose `text` field is non-empty; on all 376, `text` equals `open_text` exactly |
| Distinct texts | **368** | Distinct stripped non-empty `text` values, exact-text deduplication, first row as representative (the executed pipeline's `inscriptions()` rule; the OD-17 audit's basis) |

Mapping losses between the levels, each tied to its rule:

| Step | Loss | Rule |
|---|---|---|
| 652 index rows → 396 open inscriptions | **256 rows carry no acquired inscription under the open licence** (no open reading on the row) | `open_text` empty and no open reading |
| 396 open inscriptions → 376 preferred-text rows | **20 inscriptions are open-readable but do not enter the distinct-text basis**: on all 20, an open reading exists but the row's preferred reading is not the open one (`preferred_is_open` false), so the pipeline's `text` field is empty | The pipeline builds its basis from the preferred reading's text only |
| 376 preferred-text rows → 368 distinct texts | **8 rows lost to exact-text duplication**: 7 duplicate groups (6 groups of 2 rows, 1 group of 3 rows; 15 rows in groups) collapse to 7 distinct texts | Exact string equality of the stripped `text` field |

Cross-checks that close the reconciliation: the 396 open
rows carry 388 distinct open strings (396 − 8 duplicate
loss = 388), and 388 = 368 distinct preferred texts + the
20 open-only inscriptions above. In the other direction,
no acquired inscription exists in the held build outside
the index: the build's `data/expansion/` files are the
transcription sources for these same index rows (per the
build's `data/INDEX.md`), not a separate inscription set.
**Falsifier F-1: not triggered. All three filed counts —
652, 396, 368 — are reproduced exactly from the held
build's files by the registered rules, and the three
counts are now reconciled on one record: the corpus's
evidential chain is 652 indexed inscriptions, of which 396
are machine-readable under the open licence, of which 376
carry a preferred-reading text, of which 368 are distinct
texts and form the Stage 4.4 split basis.**

## 2. Leg 2 — cross-split dependencies on the Stage 4.4 basis

Held-out units: 33 distinct texts, as filed. Each
definition below is the one frozen on 2026-11-29 before
any pair was examined.

| Definition | Held-out units with a development-side dependent | Effective independent held-out units |
|---|---|---|
| (a) Inscription identity | **0** | **33** |
| (b) Near-duplicate text (token-set Jaccard ≥ 0.80) | **0** | **33** |
| (c) Formula family (frozen Class B slot classes) | **15** | **18** |

**(a) Inscription identity — no crossing.** Identity sets
were built over every index row sharing a distinct text
(the representative row and every row collapsed into it),
from row `id`s and all REM numbers in each row's `rem`
list. No held-out unit's identity set intersects any
development unit's. The representative-only cross-check
also gives 0. At inscription level the split is disjoint,
extending OD-17's Stage 4.2 finding to the Stage 4.4 basis
at this level.

**(b) Near-duplicate text — no crossing.** All 33 × 335
held-out/development pairs were scored under the frozen
rule (token-set Jaccard at least 0.80, pipeline
tokenisation). Crossing pairs: **0**. The highest
similarity attained by any held-out unit against the whole
development side is 0.5714, well below the frozen
threshold; the full per-unit maximum-similarity
distribution is in the companion JSON. At near-duplicate
level the split is disjoint, and not marginally so.

**(c) Formula family — crossing, counted.** Under the
frozen classes (INV invocation, FIL filiation, OFF
offering, CLOSE closing; membership by exact token match
to the Class B slot forms), development membership is
INV 177, OFF 152, CLOSE 54, FIL 3 of 335 texts. Held-out
membership is INV 13, OFF 11, CLOSE 2, FIL 0. **15 of the
33 held-out units belong to at least one formula class
that the development side also carries, and 18 belong to
no frozen formula class at all** — so under this
definition every dependent held-out unit is dependent
through the shared funerary formula, and the effective
number of formula-independent held-out units is **18**.

**Falsifier F-2, disposition by level:** the proposition
that the Stage 4.4 held-out side is independent of its
development side is **not falsified at inscription level
(a) and not falsified at near-duplicate level (b)**; it
**is falsified at formula-family level (c)**, by 15
crossing units, and is therefore overstated at that level
by that counted amount: of the nominal 33 held-out texts,
18 are independent of the development side at every level
this study administered. This is a measurement of the
Stage 4.4 basis, stated against it as registered: it
re-runs no Stage 4.4 scoring, and it changes no Stage 4.4
result, verdict, standing, bar, floor, or claim text.
That the held-out funerary material shares the funerary
formula with the development side is the same structure
the OD-20 reassessment measured from the genre/formula
baseline side; this study counts it on the split itself.

**Falsifier F-3: not triggered.** All three definitions
were statable in the freeze and were administered exactly
as frozen; none was replaced or weakened after the fact.

## 3. Payload verdict

**C-M-21 EXECUTED on its registered terms. Leg 1: 652 /
396 / 368 all reproduced and reconciled in a single unit
table (losses 256, 20, and 8 rows, each under its stated
rule). Leg 2, on the reproduced Stage 4.4 basis (335 / 33):
inscription identity 0 dependent, 33 effective;
near-duplicate 0 dependent, 33 effective (maximum observed
similarity 0.5714 against the frozen 0.80 bar); formula
family 15 dependent, 18 effective. The corpus's effective
evidential units are therefore: 368 distinct texts in the
split basis, and 18 held-out texts independent of the
development side at all three registered levels.**

**AI disclosure:** this execution record was compiled by an
AI agent (Muse, via Muse) at the direction of
Tristen Pierson, per constitution sec. VI. It reports a
registered study's measurements; it adjudicates nothing
and changes no standing, class, verdict, or tally.
