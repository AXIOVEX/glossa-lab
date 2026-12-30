# Adjudication cascade record — Spec 102, C102-7 and C102-9 (2026-12-29)

Branch `spec102-adjudications-c1027-c1029-2026-12-29`, base
main `7b23b81c` (PR #946 merge). Adjudication commit
`4b9c42dc` (the adjudication record, the claims.md standing
notes, and the history-ledger entry). Record of record:
`specs/102-meroitic-fresh-affiliation-test/records/adjudications-c1027-c1029-2026-12-29.md`.
Procedure of record: the C101-1 adjudication cascade
(2026-11-27) as most recently executed by the Spec 102
adjudication cascade (2026-12-29, PR #942). Every figure is
measured in this tree. Two standings moved (C102-7, draft
-> strongly_supported; C102-9, draft ->
partially_falsified); the C102-7 confidence review closed
without a gold change; anchors unchanged; no other
standing, reading, tier, or count moved.

Owner basis: the owner's remaining-items commission of
2026-12-29 22:19 EST ("Do all what remains"), under which
the two adjudications were named items; and the owner's
2026-12-28 processing approval covering this program's
repo and custody trees. Gold pins verified at adjudication
start and at close, unchanged: lexicon `783273c3…2835`,
morphology `a9759ef2…7af7`; operative corpus pin
`56a615e3…91` untouched by this act.

## The ledger act

- `glossa_lab.ledger_intake.append_entry`: **2 appended**
  (`102-meroitic-fresh-affiliation-test/C102-7/reclassification-2026-12-29`,
  status draft -> strongly_supported, superseding the
  C102-7 claim entry; and
  `102-meroitic-fresh-affiliation-test/C102-9/reclassification-2026-12-29`,
  status draft -> partially_falsified, superseding the
  C102-9 claim entry). Ledger **1,317 -> 1,319 lines**;
  claims **1,266** (unchanged); annotations 31;
  reclassifications **20 -> 22**.
- `tools/ledger/validate_ledger.py`: **PASS**, no errors.
  Falsifier coverage unchanged (1,257 of 1,266 claims).
- Canonical ledger SHA-256:
  `4e6acc445f795156db1455a525ff494b819c952b8a0324ea8b17cbe90804219a`
  (was `526a3e82b754f0a742135ae7a6ff438abdcba1b71bce28ca247bc7a9bee416d4`).
  Anchors raw SHA-256 unchanged:
  `58db9baf65cfd6ea076af862e70d5185e724283812874cd783212ddeb39abbd8`,
  586,289 bytes, 287 records.

## Canonicals, T405, materialization, Stage 4

- `verify-canonicals` BEFORE pin moves: **6/6 reproduce**,
  `expectations_changed: false`.
- T405 pair executed verbatim from the superseded records'
  `run.key.command`: incumbent
  `settling-20261230T032727Z-9ba0a0` (73 assigned / 73 strict
  / 73 consistent, claims touched 1) and full-register
  `settling-20261230T032727Z-4b16fe` (286 assigned, 73
  strict, 213 non-strict, claims touched 1). Their
  `code_version` names the adjudication head `4b9c42dc`.
  Programmatic diff: each equals its superseded
  adjudication generation in every block except run and
  pins.
- Materialization `settling-20261230T032732Z-061cb5`
  (73/286, H003 out of frame).
- Stage 4 comparison re-filed at
  `specs/086-winning-combination-adoption/records/stage-4-dual-run-comparison.json`
  (tool output verbatim); diff exactly the ledger pin
  (`4e6acc44...`, 1,319 lines).

## Pin refresh, legacy, departures

- `settling-canonical.json` round-trip-verified (indent 1,
  raw UTF-8, trailing newline) before editing.
  `re_derivations[60]` appended (61 total),
  `expectations_changed: false`; `provenance.ledger` moved
  to the new pin in the same motion; anchors pin unchanged.
  File SHA-256
  `59950e07f012b6790c00f6cc085ef46856d1ee670f6037b0b5910a78cbdaf6e0`.
  `verify-canonicals` after: **6/6 PASS**.
- Legacy index: dry run 1 act; real run **1 act appended**,
  folded census **254 entries**.
- The PR #942 generation's three run records departed
  under run-defs v3 section 7.1 via
  `glossa_lab.run_records.append_act`, then `git rm`;
  `superseded_by_commit` is the adjudication commit
  `4b9c42dce473d9a0df2ec436ac7d27020a985ce4`. Run index
  528 -> **537 acts** (2 entries + 2 supersessions from the
  T405 pair's own writer, 1 materialization entry, 1 legacy
  act, 3 departures).

## Regenerated layers and census pins

Generated, never hand-edited:

- Program map: **1,266 claims / 134 studies / 29 unjudged /
  1 judgment call**. The judgment call is this study
  itself, by program-map-defs v1 section 5 rule 2 (any
  positive and any negative in one study): Spec 102 now
  carries C102-7 positive alongside C102-6 and C102-9
  negative. Governing class census: open **1,246 ->
  1,244**, negative **8 -> 9**, positive **10 -> 11**,
  closed_other 2. C102-7's governing resolution carries
  status `strongly_supported`, class **positive**; C102-9's
  carries status `partially_falsified`, class **negative**.
- Matrix: 1,266 rows; columns 656; 1,791 cells (supports
  1,782, opposes 9, constrains 0) — byte-size unchanged
  (910,542 bytes), content re-derived over the grown
  ledger; `matrix.md` 39,219 bytes.
- Evidence map: 1,922 elements / 1,791 edges;
  `map-data.json` 6,317,979 bytes. The evidence map
  header's entry-level `claims_by_status["draft"]` is
  unchanged, as with the C102-6 cascade: the map builder
  counts claim entries' own status fields, and both claim
  entries still carry `draft`; the governing-status
  movement is carried by the program map census above.
- Census pins updated from actuals: ledger lines 1,319
  (test_spec086_map.py, test_spec095_t403_dashboard.py);
  len(rows) 1,319 and reclassifications 22 with its
  enumeration comment extended
  (test_spec095_stage4_instantiation.py); governing class
  census open 1,244, negative 9, positive 11 and
  judgment_call_studies ["102-meroitic-fresh-affiliation-test"]
  (test_program_map_conformance.py); the T405 incumbent of
  record in the dashboard tests is now
  `settling-20261230T032727Z-9ba0a0`. No freeze or
  historical pin touched.

## Closing gates (this tree)

- Ledger gate `--all` **32 PASS / 0 FAIL / 1 NOT-RUN** (the
  NOT-RUN is the Indus ledger, "not this ledger");
  `--regen` **35 PASS / 0 FAIL / 0 NOT-RUN**.
- Generators `--check`: matrix MATCH, map MATCH, program
  map MATCH.
- Targeted tests: the census files plus
  `test_settling_canonical.py` — **60 passed** on this tree.
- Change gate `--base origin/main --head HEAD`: run over
  the cascade head before merge as part of the landing
  check.
