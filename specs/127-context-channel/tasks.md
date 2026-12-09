# Spec 127 — Tasks

- **T001** — Author the package (spec.md, claims.md,
  plan.md, tasks.md, test-cases.md, aee-claims.json):
  the objects and pins, the context vectors, the
  conformance preflight, the scoring run, the
  circularity guard and governing rules, the
  thresholds, the kill criteria.
- **T002** — Run the AEE assessment; file it at
  records/aee-assessment-2026-12-07.json.
- **T003** — Execute TC-127-01 (package form),
  TC-127-02 (object pin and population reproduction),
  TC-127-03 (design form), TC-127-04 (consequence and
  non-interference form) over the package and the
  pins.
- **T004** — Place Spec 127 in the program-map
  taxonomy (the placement the taxonomy's structure
  dictates for a registered Meroitic study; record
  the choice in the cascade record).
- **T005** — Intake C127-1..C127-7 through the
  sanctioned importer (tools/ledger/import_bundle.py
  over aee-claims.json); validate_ledger PASS.
- **T006** — Execute the full registration cascade
  (verify-canonicals before the pin moves; the T405
  pair re-executed with the canonical invocations;
  pin refreshed at the next re_derivations index;
  matrix, evidence map, and program map regenerated;
  superseded settling generation departed under
  run-defs v3 §7.1 with its departure acts;
  legacy-index completion pass; census pins updated
  from the regenerated actuals, including the
  frontend e2e census texts; ledger gate over the
  final tree), following the Spec 113 registration
  cascade record
  (specs/113-meroitic-reading-program/records/registration-cascade-2026-11-28.md)
  as the procedure of record.
- **T007** — File records/registration-2026-12-07.md
  and records/registration-cascade-2026-12-07.md
  (the cascade record carries the figures measured
  at execution and the serialization disclosure),
  and the Spec 127 history-ledger entry.
- **T008** — Land the registration by pull request:
  CI genuine per job (the Shell wrappers (macOS) job
  read and reported, not a merge gate, per the owner's
  ruling of 2026-12-07; the known Spec 095 T404 flake
  pair may be rerun once, disclosed; zero-step CI is
  NO VERDICT), merge, branch and leg clone deleted in
  the merge motion, git read-back of the landed files.
  PROGRAM-STATE is not updated by this leg.
- **T009** — Execution landing, in a follow-up
  worktree off the merged registration: the population
  re-derived (KC-1 pin check first), the context
  vectors built under spec.md §3, the fit/score split
  computed, the conformance preflight of §4 fitted on
  the fit subset, frozen, and read at TH-1; only past
  the preflight, the scoring run of §5 (attestation
  under the corrected probe, expected field profiles
  fitted on the fit subset and frozen before any
  score-subset profile is computed, ranked candidate
  sets with margins, the TH-4 verdict), filed as
  records of this spec; execute TC-127-05 (execution
  reproduction). If the preflight fails, the landing
  files the preflight outcome and the study closes at
  the preflight. No threshold is adjusted, no
  held-out, reserve, or sealed text is consumed, and
  no candidate-grade row is promoted, under any
  outcome.
- **T010** — Land the execution by pull request under
  the same CI discipline; the study's history-ledger
  entry completed; branch and worker clone deleted in
  the merge motion; git read-back of the landed files.
