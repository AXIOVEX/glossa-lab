# Execution Freeze — The Corpus's Effective Evidential Units (Spec 097, C-M-21)

**Date: 2026-11-29. Kind:** EXECUTION FREEZE for the study
registered 2026-11-27 in
`records/effective-evidential-units-registration-2026-11-27.md`.
**Venue:** tower-compute. **Status at filing:** this freeze is
written and committed to the execution branch BEFORE any
cross-split pair is examined. The Leg 1 counting rules below
are the registration's own (§1) and the executed pipeline's;
the Leg 2 rules (b) and (c) are stated here, in full, before
they are applied, as the registration requires.

## 0. Build of record, verified before computation

- Acquired build: the program's clone of
  MikeKovetsky/meroitic on tower-compute
  (`kovetsky-src` in the glossa custody tree).
- Commit verified: `145af0836c071e7c9796d37d4b36add00d347c8a`
  (the pin in `records/corpus-completion-record-2026-11-20.md`
  §2) — matches.
- Source pin verified: SHA-256 of `data/inscriptions.jsonl`
  = `1e91e3a0c52626482bc4015b597df862e7818602dab48a7e870240ab2e567bc4`
  (the pin in `records/od20-soreyi-baseline-results-2026-11-22.json`)
  — matches.
- Custody terms (OD-14): work on the licensed acquired corpus
  only; all derived artifacts aggregate-only; no Otten-derived
  text is reproduced anywhere. No Otten material is used by
  this study at all.
- Note of record: the Stage 4 pipeline's historical custody
  path for this build (`~/glossa-work/meroitic-kovetsky-src`)
  no longer exists on this host; the custody-tree clone above
  is the build of record and is the one verified against both
  pins. The pipeline's partition rule is taken from the held
  `pipeline-v2.py` in the campaign scratch, verbatim (§2).

## 1. Leg 1 counting rules (as registered)

- **652** — rows of `data/inscriptions.jsonl` (one JSON object
  per line), keyed by REM number; the row identity is the
  row's `id` field.
- **396** — index rows carrying a reading under an open
  licence, the source's own census ("396 a reading under an
  open licence", the build's README census passage).
  Operational rule, stated here before counting: a row counts
  iff its `open_text` field is non-empty after stripping;
  the equivalent check (at least one entry of the row's
  `readings` list with `open` true) is computed as a
  cross-check and any disagreement is reported.
- **368** — distinct texts under exact-text deduplication,
  per the OD-17 audit and the executed pipeline's
  `inscriptions()` function: the value of the row's `text`
  field, stripped; empty values excluded; the first row
  carrying a given string is its representative; distinct
  strings are the units.
- Mapping losses are reported as row counts between the
  three levels, with the rule that produces each loss:
  rows with no open reading; rows with an open reading whose
  preferred reading is not the open one (the pipeline's
  `text` field is the preferred reading's text, and is empty
  on those rows); rows lost to exact-text duplication
  (duplicate groups and their sizes).

## 2. Leg 2 basis (Stage 4.4, as filed, not re-run)

The split is reproduced by the executed pipeline's own rule
(`pipeline-v2.py`, `partition()`): over the 368 distinct
texts of §1, a text is held out iff
`int(SHA-256(text), 16) mod 10 == 0`, else development.
Filed basis: 335 development / 33 held out; held-out strata
as filed in `records/stage-4-4-outcome-record-2026-11-20.md`
(funerary 16, royal/temple 10, document 5, graffito 2).
The reproduced basis must match the filed basis before any
dependency count is taken; a mismatch is reported under
falsifier F-1 and the leg stops. This study measures the
basis; it re-runs no Stage 4.4 scoring and changes no
Stage 4.4 result, verdict, standing, bar, floor, or claim.

## 3. Leg 2 dependency definitions, frozen before application

Tokenisation for (b) and (c) is the pipeline's own
(`tokens_of`): lower-case the text, split on runs of
whitespace and `.`, drop empty tokens and tokens beginning
with `#`.

- **(a) Inscription identity.** A distinct text's identity
  set is the union, over EVERY index row whose stripped
  `text` equals that distinct text (the representative row
  and every row collapsed into it by deduplication), of the
  row's `id` and every REM number in the row's `rem` list.
  A held-out unit has a development-side dependent iff its
  identity set intersects the identity set of any
  development distinct text. The representative-only
  intersection (representative rows' `id`/`rem` only) is
  computed as a cross-check.
- **(b) Near-duplicate text.** For a held-out distinct text
  H and a development distinct text D, let T(H), T(D) be
  their token SETS under the tokenisation above. H and D
  are near-duplicates iff the Jaccard similarity
  |T(H) ∩ T(D)| / |T(H) ∪ T(D)| is at least 0.80. A
  held-out unit has a development-side dependent iff at
  least one development text is a near-duplicate of it
  under this rule. No other similarity measure, threshold,
  or normalisation is applied.
- **(c) Formula family.** Family membership is assigned by
  the funerary formula's slot forms as frozen in the anchor
  inventory (`records/anchor-inventory-freeze-v1-2026-11-20.md`,
  Class B), with the closing-slot forms as registered at
  Stage 4.3 (`records/stage-4-3-outcome-record-2026-11-20.md`).
  A text belongs to a class iff at least one of its tokens
  is exactly one of the class's forms:
  - INV (invocation, slot B1): `wos`, `wosi`, `wise`,
    `wisi`, `sorey`, `soreyi`, `asoreyi`, `asiri`.
  - FIL (filiation, slots B3/B4): `terike`, `tedxe`,
    `tedge`.
  - OFF (offering, slot B5): `ato`.
  - CLOSE (closing, slot B6): `xolkete`, `pxolkete`,
    `xolkte`.
  A held-out unit has a development-side dependent iff it
  belongs to at least one of these four classes AND at
  least one development text also belongs to that class.
  Per-class held-out and development membership counts are
  reported alongside the total.

For each definition the leg reports: held-out units with a
development-side dependent, and the effective number of
independent held-out units remaining (33 minus that count,
on the filed basis).

## 4. Falsifiers (from the registration, §3, carried binding)

- **F-1:** any of the three counts, or the filed split
  basis, that cannot be reproduced from the held build's
  files by the rules above is reported NOT REPRODUCED with
  the measured figure beside the filed one. Counts are
  never adjusted to force agreement.
- **F-2:** the proposition that the Stage 4.4 held-out side
  is independent of its development side is falsified, at
  each level, by any crossing instance under the definition
  frozen for that level; crossing instances are counted and
  reported with the effective independent count they imply.
- **F-3:** a definition that cannot be applied as stated is
  reported NOT ADMINISTERED for that definition, not
  replaced by a weaker one after the fact.

## 5. Outputs and discipline

Aggregate counts only: no inscription text, in whole or in
part, appears in the execution record or any derived
artifact filed in this repository. The computation emits
timestamped progress indicators with a countable measure
(units processed of total) at each stage. The outcome is
filed as a dated execution record in this directory against
the registration of 2026-11-27.

**AI disclosure:** this freeze was compiled by an AI agent
(Muse, via Muse) at the direction of Tristen Pierson,
per constitution sec. VI. It freezes an execution on
registered terms; it adjudicates nothing and changes no
standing, class, verdict, or tally.
