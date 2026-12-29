# Adjudication cascade record — Spec 102 (2026-12-29)

Branch `spec102-adjudications-2026-12-29`, base main
`63af511e` (PR #939 merge). Adjudication commit `f8e71a94`
(the adjudication record and the claims.md standing note).
Record of record:
`specs/102-meroitic-fresh-affiliation-test/records/adjudications-2026-12-29.md`.
Procedure of record: the C101-1 adjudication cascade
(2026-11-27) as most recently executed by the Spec 102
Phase C2 registration cascade (2026-12-28). Every figure is
measured in this tree. One standing moved (C102-6, draft ->
contradicted); the yirege/yireqe candidate was closed with
the gold reading retained and no gold file touched; anchors
unchanged; no other standing, reading, tier, or count moved.

Owner basis: the owner's order of 2026-12-29 07:46 EST
("Yes do open items now, all of them"), the two adjudications
being named open follow-ons in the program status approved
that morning; and the owner's 2026-12-28 processing approval
covering this program's repo and custody trees.

## The ledger act

- `glossa_lab.ledger_intake.append_entry`: **1 appended**
  (`102-meroitic-fresh-affiliation-test/C102-6/reclassification-2026-12-29`;
  status draft -> contradicted; supersedes the C102-6 claim
  entry). Ledger **1,316 -> 1,317 lines**; claims **1,266**
  (unchanged); annotations 31; reclassifications **19 -> 20**.
- `tools/ledger/validate_ledger.py`: **PASS**, no errors.
  Falsifier coverage unchanged (1,257 of 1,266 claims).
- Canonical ledger SHA-256:
  `526a3e82b754f0a742135ae7a6ff438abdcba1b71bce28ca247bc7a9bee416d4`
  (was `b37ca937c750c02bc6e0a058d9894fbf698b228be7fa39e6f1eafd1a097f16aa`).
  Anchors raw SHA-256 unchanged:
  `58db9baf65cfd6ea076af862e70d5185e724283812874cd783212ddeb39abbd8`,
  586,289 bytes, 287 records.

## Canonicals, T405, materialization, Stage 4

- `verify-canonicals` BEFORE pin moves: **6/6 reproduce**,
  `expectations_changed: false`.
- T405 pair executed verbatim from the superseded records'
  `run.key.command`: incumbent
  `settling-20261229T125740Z-229644` (73 assigned / 73 strict
  / 73 consistent, claims touched 1) and full-register
  `settling-20261229T125741Z-e50fca` (286 assigned, 73
  strict, 213 non-strict, claims touched 1). Their
  `code_version` names the adjudication head `f8e71a94`.
  Programmatic diff: each equals its superseded Phase C2
  generation in every block except run and pins.
- Materialization `settling-20261229T125927Z-9e37d9`
  (73/286, H003 out of frame). `assignment-sets.json` diff
  against the superseded materialization is the producing
  run id.
- Stage 4 comparison re-filed at
  `specs/086-winning-combination-adoption/records/stage-4-dual-run-comparison.json`
  (tool output verbatim); diff exactly the ledger pin
  (`526a3e82...`, 1,317 lines).

## Pin refresh, legacy, departures

- `settling-canonical.json` round-trip-verified (indent 1,
  raw UTF-8, trailing newline) before editing.
  `re_derivations[59]` appended (60 total),
  `expectations_changed: false`; `provenance.ledger` moved
  to the new pin in the same motion; anchors pin unchanged.
  File SHA-256
  `35d5b6897c1a7729a973bc5baebf601aeac1fd0e4d90f1804a3a2c58ecbf756c`.
  `verify-canonicals` after: **6/6 PASS**.
- Legacy index: dry run 1 act; real run **1 act appended**,
  folded census **250 entries**.
- The Phase C2 generation's three run records departed
  under run-defs v3 section 7.1 via
  `glossa_lab.run_records.append_act`, then `git rm`;
  `superseded_by_commit` is the adjudication commit
  `f8e71a94f3831b327f64b9dd0dcd0f20c69fcb64`. Run index
  519 -> **528 acts** (2 entries + 2 supersessions from the
  T405 pair's own writer, 1 materialization entry, 1 legacy
  act, 3 departures).

## Regenerated layers and census pins

Generated, never hand-edited:

- Matrix: 1,266 rows; columns 656; 1,791 cells (supports
  1,782, opposes 9, constrains 0) — byte-size unchanged
  (910,542 bytes), content re-derived over the grown
  ledger; `matrix.md` 39,219 bytes.
- Evidence map: 1,922 elements / 1,791 edges;
  `map-data.json` 6,317,979 bytes.
- Program map: **1,266 claims / 134 studies / 29 unjudged /
  0 judgment calls**. C102-6's governing resolution now
  carries status `contradicted`, class **negative**
  (standing text: "status contradicted · stage none ·
  falsifier present").
- Census pins updated from actuals: ledger lines 1,317;
  governing class census open **1,247 -> 1,246**, negative
  **7 -> 8** (test_program_map_conformance.py);
  ledger_lines 1,317 (test_spec086_map.py,
  test_spec095_t403_dashboard.py); len(rows) 1,317 and
  reclassifications 20 with its enumeration comment
  extended (test_spec095_stage4_instantiation.py); the
  T405 incumbent of record in the dashboard tests is now
  `settling-20261229T125740Z-229644`. One pin examined and
  deliberately NOT moved: the evidence map header's
  entry-level `claims_by_status["draft"]` stays **1242** —
  the map builder counts claim entries' own status fields
  (map_generate.py), and C102-6's claim entry still carries
  `draft`; the governing-status movement is carried by the
  program map census above. No freeze or historical pin
  touched.

## Closing gates (this tree)

- Ledger gate `--all` **32 PASS / 0 FAIL / 1 NOT-RUN** (the
  NOT-RUN is the Indus ledger, "not this ledger");
  `--regen` **35 PASS / 0 FAIL / 0 NOT-RUN**.
- Targeted tests: the five census files plus
  `test_settling_canonical.py` — **127 passed** on this
  tree.
- Change gate `--base origin/main --head HEAD`: run over
  the cascade head before merge as part of the landing
  check.
