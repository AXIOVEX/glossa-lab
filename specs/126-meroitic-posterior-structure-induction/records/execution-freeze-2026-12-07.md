# Spec 126 execution freeze — 2026-12-07

Branch `spec-126-execution` in the retained worker clone at
`/home/tpierson/.syncyard/worktrees/glossa/spec126-structure-induction-2026-12-07/clone`,
off the merged registration (origin/main `973d53a1`, PR #914).
This freeze is committed before any computation under the frozen
harness (T009).

## Frozen artifacts

- `records/execution-harness.py` — SHA-256
  `b207e262cf50df9ac7598db1e540a4e4f21ab4a251cc9356ea16b3ef461fac68`.
- `records/execution-verify.py` — SHA-256
  `499d9e6a9cf71f90893283171655664ff0efbbe285bf5483f5621eb46611198d`.
- Both byte-identical to the development copies under which the
  §4 measurements of the WS-4 completion record were made
  (worktree `dev/`), verified by hash at this freeze.

## Pins carried from the registration

- inscriptions `1e91e3a0…`, gold_morphology `644a148d…`,
  gold_lexicon `1215f194…`, mero-corpus `b7f3350c…`, join
  texts-full.csv `b731c7dd…`, attestations-full.jsonl
  `3de92a48…` (all verified from custody at registration).
- Grown ledger of record: 1,267 lines, canonical
  `02fdb90a209f2694a31b6957a04832f28f1f8f788ca13cb957563e9109183d34`,
  pin `re_derivations[50]`.

## Ground-truth delta, restated

Re-extracting by Spec 112's filed construction over the
post-audit gold morphology pin (`644a148d…`) yields **1,917
forms, not the filed 1,719** (465 added, 267 removed, 141
changed; suffix union 20 strings against 24). Cause: the
2026-12-05 audit corrected the corpus_form values the
extraction consumes. The re-extracted set is the preflight
reference. Ground-truth file SHA-256 `62a7ec6f…` (envelope),
mapping canonical `1b4d453e…`; provenances: suffix-alone 1,901,
suffix+filiation 10, suffix+theonym 3, filiation-alone 2,
double-filiation 1. Floors unchanged.

## Development history (WS-4 record §4, restated)

Measured on the fixture proofs with this frozen harness, at
the registered constants, run twice with identical results:

- (a) one-part proof: PASS (easy 2/2,193; hard 10/2,485 filed
  one-part against the 5% cap).
- (b) median boundary F1: easy **2/3**, hard **2/5** — gate
  0.80, **FAIL**.
- (c) ambiguous suffixed median F1 **1/2** — gate 0.80,
  **FAIL**; bare-form isolation 384/448 filed.
- P-3 analogue (development statistic): 38 proposals at τ = 2,
  precision 8/19.

The result is insensitive to the registered constants (a
drafting grid over α and q returned identical medians). The
posterior concentrates: the gold boundary carries posterior
≥ 0.5 in 99.4% of easy-fixture forms (median 1.0), and
stem-internal boundaries also carry posterior ≈ 1.0. A
first-order (bigram) inventory-prior variant was built,
measured, and rejected during development; it is not in the
frozen harness. Spec 114's design scored median F1 1.0 on the
same fixtures: the gate is passable by the penalized
point-estimate family and is not passable by this posterior
family at any registered setting.

Registered consequence: at T010 the fixture proofs fail at (b)
and (c), the P-0 control and the preflight refuse to run, and
the study closes at the fixture gate under KC-1. The bar is
not moved and the design is not retrofitted toward the
excluded families. No Meroitic output of any kind is produced
by this execution: the induce path does not run and the seal
is never approached.
