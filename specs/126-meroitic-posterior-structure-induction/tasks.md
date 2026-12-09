# Spec 126 — Tasks

- **T001** — Author the package (spec.md, claims.md,
  plan.md, tasks.md, test-cases.md, aee-claims.json):
  the joined corpus and its pins, the posterior
  design at both levels, the numerical target, the
  fixture proofs, the P-0 control, the carried
  floors, the kill criteria.
- **T002** — Run the AEE assessment; file it at
  records/aee-assessment-2026-12-07.json.
- **T003** — Execute TC-126-01 (package form) and
  TC-126-03 (design and gate form) over the package;
  TC-126-02's pin half over the custody objects (the
  ground-truth re-extraction half executes at the
  execution freeze).
- **T004** — Place Spec 126 in the program-map
  taxonomy (the placement the taxonomy's structure
  dictates for a registered Meroitic study; record
  the choice in the cascade record).
- **T005** — Intake C126-1..C126-7 through the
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
  and the Spec 126 history-ledger entry.
- **T008** — Land the registration by pull request:
  CI genuine per job, read individually (the Shell
  wrappers (macOS) job read and reported, not
  gating, under the owner's ruling of 2026-12-07;
  the known Spec 095 T404 flake pair may be rerun
  once, disclosed; zero-step CI is NO VERDICT),
  merge, git read-back of the landed files,
  PROGRAM-STATE updated. The worker clone is
  retained for the execution landing and deleted
  with its branch in that motion.
- **T009** — Execution freeze, in the retained
  worktree off the merged registration: the harness
  and the verifier committed and hash-frozen in
  records/execution-freeze-2026-12-07.md before any
  computation under them; the ground-truth sets
  re-extracted and re-pinned in the same record
  (TC-126-02 completed); the corpus and control
  pins verified from the custody objects
  themselves.
- **T010** — Fixture proofs (spec.md §4) run and
  filed; on any gated failure the study closes at
  the fixture gate (KC-1) and T011–T012 do not run.
- **T011** — P-0 deciphered-control run filed
  (spec.md §5); on any gated failure the study
  closes at the control gate (KC-2) and T012 does
  not run. Then the preflight run once, judged by
  the independent recomputation (TC-126-05), the
  verdict filed verbatim against the floors.
- **T012** — Only on PASS IN FULL: the induction as
  registered (ranked segmentations with posterior
  margins and full generation provenance, the
  partial proposals and the full partial set, the
  positional-class slot assignments, the numerical
  candidate class), gated by the harness's own
  refusal without a filed full-pass verdict
  (TC-126-06). The close record files the outcome
  either way; the execution landing goes by pull
  request under the same CI discipline; branch and
  worker clone deleted in the merge motion;
  PROGRAM-STATE updated with the figures.
