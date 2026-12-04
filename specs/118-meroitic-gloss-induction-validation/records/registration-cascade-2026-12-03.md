# Spec 118 registration cascade — record

Date: 2026-12-03 (execution 2026-12-03 23:17 ET – 2026-12-03 23:50 ET, tower-compute)
Branch: `spec-118-registration`, off main at `a3edb515` (the Spec 117 registration merge, PR #887)
Registration commit: `0cb1e69106ebd04d86abc169fe36b8974473a75c`

## Summary

Spec 118, the Meroitic Gloss Induction study, is registered. The
registration fixes whole-corpus generation by constraint propagation
from the 39 confirmed anchor lexemes and the funerary formula skeleton;
the three scoring channels and their separation (the context channel
under the registered normalisation tables and the Spec 113 W3 §10
integration rule; family-prior lexicon pools per rival, separately —
NES pool under R1, Afroasiatic pool under R2, no pool under the
isolate-null R3; the Egyptian genre-convention channel as
cultural-contact evidence only, structurally incapable of counting as
family evidence, because Egyptian is Afroasiatic and contact resemblance
scored as family evidence would smuggle rival R2's conclusion into the
priors); the generator conformance preflight (leave-one-out over the 39
anchors at its frozen bar: top 5 in at least 32 of 39 rotations, and the
aggregate margin above the label-permutation null's 99th percentile,
B = 999, seed 11801) before any scoreable output; ranked candidate sets
with margins under the frozen decide(), generation and adjudication
separate; the sealed validation reserve (REM 1327–1342, 1343–1367,
0023F, 1368–1379; 54 entries) designated for this validation use only,
with all three closures (Forward, Backward, Shuffle) required at their
frozen bars; and the kill discipline that a failure revises the search
design, never the bar. Registration only: no gloss was induced, no
candidate was generated, no preflight was run, and no reserve text was
touched. Execution is tasks T009–T011, separate later steps.

## Ground truth

- Commission: the owner (Tristen Pierson) directed this registration in
  the Glossa-Lab chat on 2026-12-03 (Phase C of the major commission of
  that day: register, do not execute, the Meroitic context-channel
  gloss-induction study, through the standing spec-kit + AEE flow, the
  Spec 117 registration as the template for form).
- Governance: the owner's discovery governance of 2026-11-27 — this
  study is discovery part 4 (Meroitic gloss induction), scored by
  discovery part 3 (the context channel).
- Anchors and rivals: the anchor inventory of record (Spec 097, freeze
  v1 as re-sourced by freeze v2; 39 confirmed lexemes, five evidence
  classes A–E); the affiliation rivals as registered with falsifiers
  (R1 Northern East Sudanic, R2 Afroasiatic, R3 isolate/null).
- Context channel: Spec 113 Channel 2 re-registration of 2026-11-28
  (frozen site-normalisation table, custody SHA-256
  `bb5a3be4be4c868cb554fb1c68ad4c9164c8f216cab2dbb8b035cd5c0eace650`)
  and the W3 §10 I-4 integration rule (standing moves only on M).
- Reserve: the designation act of 2026-11-29
  (`specs/113-meroitic-reading-program/records/validation-reserve-designation-2026-11-29.md`);
  this registration is the advance designation of its use that act and
  the R-M-13 boundary require, for this validation use only.

## Verification at registration

- TC-118-01 package form: PASS (payload exit 0).
- TC-118-02 channel separation form: PASS (payload exit 0).
- TC-118-03 preflight and bars form: PASS (payload exit 0).
- TC-118-04 validation designation and closures form: PASS (payload
  exit 0).
- TC-118-05 non-interference: PASS (payload exit 0).
- AEE assessment (engine `aee` 1.5.3, adapter
  `.specify/extensions/aee/scripts/python/run_aee.py`, phase
  after_plan, input the spec's own `aee-claims.json`): outcome
  **iterate** — 8 claims assessed, 36 failure modes, 16 residual
  unknowns, all eight claims draft-capped below the 0.70 confidence
  threshold; schema 1.0, methodology 2.0. Filed at
  `records/aee-assessment-2026-12-03.json`, byte-identical to the
  generated assessment. The adapter wrapper exited 1 on its evaluator
  step while the engine's own assessment completed and filed; both
  numbers are the record (the wrapper's exit is not the assessment's
  verdict). The `aee` command was reached through a shim
  (`python -m aee`) because the glossa-ci venv's `aee` script carries a
  stale shebang naming the retired `~/glossa-work` venv path; the
  engine, its version, and its outputs are the venv's own.

## Cascade figures (measured at execution)

- Intake (`tools/ledger/import_bundle.py --spec
  specs/118-meroitic-gloss-induction-validation --date 2026-12-03`):
  8 appended, 0 already canonical, 8 propositions.
- `validate_ledger.py`: PASS — 1,219 lines; 1,169 claims (bundle
  1,146, extracted 23); falsifier coverage 1,160 of 1,169 (the 9 gaps
  are the pre-existing extracted-population gaps; all eight new claims
  carry falsifiers).
- Canonical hash of the grown ledger (SHA-256 of the file):
  `fe44e4c1fd3e7c1fc99917bec369ae540f8f8b6bffb7fb798f39ad0e140b2338`.
- `run_settling.py verify-canonicals` over the grown build, before
  the pin moved: 6/6 registered canonicals reproduce.
- T405 pair re-executed with the canonical invocations taken verbatim
  from the incumbent records' `run.key.command` (including their
  `--scenario` legs): incumbent
  `settling-20261204T042728Z-8c2ef2`, full-register
  `settling-20261204T042728Z-f5b599` (286 Mahadevan signs). Both
  result blocks byte-equal to the superseded generation's
  (`settling-20261202T002950Z-a50263`,
  `settling-20261202T002950Z-ac78e3`); the records are equal in every
  block except `run` and `pins`, and the pins differ only in the
  ledger pin.
- Stage 4 dual-run comparison re-filed at
  `specs/086-winning-combination-adoption/records/stage-4-dual-run-comparison.json`;
  its diff is exactly the ledger pin (sha256 + lines).
- Materialization re-run `settling-20261204T042813Z-8aa930`: the
  assignment sets are unchanged (incumbent 94 assignments,
  full-register 286, H003 out of frame).
- Canonical pin refreshed at `re_derivations[43]` of
  `glossa-indus/ledger/settling-canonical.json`;
  `provenance.ledger` moved in the same motion (1,211 → 1,219 lines;
  expectations_changed false). The refresh's diff is a single hunk:
  the appended entry and the two provenance lines.
- Matrix regenerated: 1,692 cells (`matrix.json` SHA-256
  `0ff8d373f6166eb5402d99d7d5f26dc2c4023d6be5be5403a4868392c550ed7a`).
- Evidence map regenerated: 1,818 elements, 1,692 edges, falsifier
  census 1,160 of 1,169, settling runs carried 2 (`map-data.json`
  SHA-256 `faad0c79bbce83ad7af848565d1ae473754d898055a694fc06d4e30e4775964a`).
- Program map regenerated: 1,169 claims · 119 studies · 28 unjudged ·
  0 judgment calls.
- Legacy-index completion pass: 1 act appended (the legacy entry act
  for re-derivation [43]); folded census 180 entries.
- Census pins updated from the regenerated actuals in
  `backend/tests/test_program_map_conformance.py`,
  `backend/tests/test_spec086_map.py`,
  `backend/tests/test_spec086_ledger_gate.py`,
  `backend/tests/test_spec095_stage4_instantiation.py`,
  `backend/tests/test_spec095_t403_dashboard.py` (including the T405
  run of record) and the frontend e2e census texts
  (`researcher-dashboard.spec.ts`, `system-graph.spec.ts`). The five backend
  files under the tower venv: first run 95 passed / 19 failed, every
  failure a census literal (claim, line, falsifier, cell, and study
  counts) or the T405 run-of-record name, each corrected from the
  regenerated actuals; second run 110 passed / 4 failed, the four
  being second-order census literals (the open-class count, the
  element total, the study-node count in two files), each corrected
  from the regenerated actuals; third run **114 passed**.
- Closing ledger gate over the final tree (`check_ledger_gate.py`):
  **32 PASS / 0 FAIL / 1 NOT-RUN — RESULT: PASS**.

## Finalization

- Registration commit `0cb1e69106ebd04d86abc169fe36b8974473a75c`:
  the Spec 118 package, the AEE assessment and its spec-local ledger
  files, the taxonomy placement, the grown ledger, the refreshed
  canonical, the re-filed comparison, the new run records, the
  assignment sets, and the matrix.
- Departures (this completion commit): the superseded generation's
  three run records depart the store (files removed in this
  completion commit; their departure acts in
  `glossa-indus/ledger/runs/run-index.jsonl`, with blob hashes and
  the registration commit named as `superseded_by_commit`):
  `settling-20261202T002950Z-a50263`,
  `settling-20261202T002950Z-ac78e3`,
  `settling-20261202T003125Z-907f24`, under run-defs v3 §7.1.
- Serialization: this cascade executed once; no competing
  registration landed during execution (main stood at `a3edb515`
  throughout). Two internal defects were caught and corrected inside
  the execution, neither touching the landed record: the first T405
  driver parsed the run command incompletely and dropped its
  `--scenario` leg, producing one scenario-less run record
  (`settling-20261204T042528Z-acf429`) in the working tree; that
  record and its run-index entry act were removed from the working
  tree before any commit (the store never carried it in a committed
  state), and the pair was then executed once, cleanly, with the
  canonical invocations verbatim; and the system Python on
  tower-compute lacks the repo's dependencies, so every cascade tool
  ran under the program's glossa-ci venv, as in prior cascades.
