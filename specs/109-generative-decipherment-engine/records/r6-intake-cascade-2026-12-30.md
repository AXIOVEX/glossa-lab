# Intake cascade record — Spec 109 study R-6 completion (2026-12-30)

Branch `r6-indus-priority-completion-2026-12-30`, base
main `4c3ba26b` (PR #953 merge). Registration commit
`f3505b53` (bundle, claims.md, test case); the cascade's
runs name the tree they executed on. Procedure of
record: the Spec 133 ledger-growth cascade (2026-12-18)
as instanced by Spec 102 Phase C2 (PR #939) and Spec
097 studies R-1 and R-2 (PRs #952, #953), adapted to an
existing spec's further-bundle registration. Every
figure is measured in this tree. Ledger-growth cascade
only; anchors unchanged, no reading, tier, or standing
moved.

Owner basis: the R-6 execution commission of 2026-12-30
(the owner's "Do all the items we can do now",
2026-12-30 07:45 EST), and the owner's plain-words
approval to process the cloned glossa-lab repo content
on tower (Glossa-Lab chat, 2026-12-30 09:09 EST:
"Approve processing the cloned glossa-lab repo content
on tower").

## Intake and validation

- `tools/ledger/import_bundle.py --spec
  specs/109-generative-decipherment-engine --date
  2026-12-30`: **2 appended (C109-10, C109-11), 9
  already canonical**, 11 propositions. Ledger **1,323
  -> 1,325 lines**; claims **1,270 -> 1,272** (bundle
  1,249, extracted 23); annotation 31; reclassification
  22.
- `tools/ledger/validate_ledger.py`: **PASS**, no
  errors. Falsifiers **1,263/1,272** (bundle 1,249/1,249,
  extracted 14/23; the 9 gaps are the pre-existing
  extracted ones). Does-not-establish 765/1,272.
- Canonical ledger SHA-256:
  `8971f358396200626d7aadeb73d1ec4c18a8f355528718f9881ecd633280ea65`
  (was `b2514fa1d3e77d583b0938f4e4d10e153f4127cf5609d6a9a60a72713b9e287a`).
  Anchors raw SHA-256 unchanged:
  `58db9baf65cfd6ea076af862e70d5185e724283812874cd783212ddeb39abbd8`,
  586,289 bytes, 287 records.

## Canonicals, T405, materialization, Stage 4

- `verify-canonicals` BEFORE pin moves: **6/6
  reproduce**, `expectations_changed: false`.
- T405 pair executed verbatim from the superseded
  records' `run.key.command`: incumbent
  `settling-20261230T145917Z-83a5a3` (73 assigned,
  claims touched 1) and full-register
  `settling-20261230T145918Z-b16ea0` (286 assigned,
  claims touched 1). Programmatic diff: each equals
  its superseded generation
  (`settling-20261230T140143Z-a06be9` /
  `settling-20261230T140144Z-296dd6`) in every block
  except run and pins.
- Materialization `settling-20261230T145918Z-fa9f11`
  (73/286, H003 out of frame). `assignment-sets.json`
  25,111 bytes, SHA-256
  `07761dc32c1628a6934d1675cd662f4d799131ec7e3adc7e8ad1c89c7c2d85e0`;
  the diff against the superseded materialization is
  exactly the producing run id.
- Stage 4 comparison re-filed at
  `specs/086-winning-combination-adoption/records/stage-4-dual-run-comparison.json`
  (tool output verbatim); diff exactly the ledger pin
  (`8971f358...`, 1,325 lines).

## Pin refresh, legacy, departures

- `settling-canonical.json` round-trip-verified
  (indent 1, raw UTF-8, trailing newline) before
  editing. `re_derivations[63]` appended (64 total),
  `expectations_changed: false`; `provenance.ledger`
  moved to the new pin in the same motion; anchors pin
  unchanged. File SHA-256
  `8cc2c281062ab47663b51fb68d550f43973c833ac81939424c2db2ba1da205c0`.
  `verify-canonicals` after: **6/6 PASS**.
- Legacy index: dry run 1 act; real run **1 act
  appended**, folded census **266 entries**.
- The prior cascade's trio departed under run-defs v3
  section 7.1 via `glossa_lab.run_records.append_act`,
  then `git rm`; `superseded_by_commit` is the
  registration commit `f3505b53`. Run index 555 (main)
  -> **564 acts** (5 writer acts from the new runs, 1
  legacy, 3 departures). Each departure's blob SHA-256
  was verified against its git blob after appending.

| Run | Git blob | Blob SHA-256 |
|---|---|---|
| `settling-20261230T140143Z-a06be9` | `c0b127d4de97` | `2ea6b79d5bfa1af6...` |
| `settling-20261230T140144Z-296dd6` | `74992084887f` | `d0a3027af02e8bb7...` |
| `settling-20261230T140209Z-48cc2b` | `d844db3c34eb` | `594a80bf1057a7f9...` |

## Regenerated layers and census pins

No taxonomy change (Spec 109 already stands in the
taxonomy). Generated in order, never hand-edited:

- Program map: **1,272 claims / 134 studies / 29
  unjudged / 1 judgment call** (the judgment call
  predates this cascade; it entered with the Spec 102
  adjudications). `program-map.json` SHA-256
  `0c5f4e4804cd4818e90188ddc8e4fea108f56c0248549b0f9b0022bb9cfd6840`;
  finds `88b330871ae1e2feb76ae9bafd1bd7b436569e52bb6aad134f201d979231b097`;
  HTML `68f431658db63a571640f60c6f1428e775c3c7e734cd37f034d48add593685a5`.
- Matrix: 1,272 rows; columns **661** (documents 333,
  anchors 287, research checks 31, studies 10 — the one
  new document column is this study's re-execution
  results record); **1,801 cells** (supports 1,792,
  opposes 9, constrains 0). `matrix.json` 915,197
  bytes, `6ea130cd37d985adcbc51b5f1aae65921ef7a5b5b8b9b84e149d61ddb8736bf2`;
  `matrix.md` 39,573 bytes,
  `19aabc397da7d9486219705e468b6db13301e3aaa81efa6c75c3f320ec931831`.
- Evidence map: **1,933 elements / 1,801 edges**.
  `map-data.json` 6,349,414 bytes,
  `fd5d20ee341a7b801069d66ee57e008975f8caf9e74d1c76c786033c0c2a3534`.
- Census pins updated from actuals in the five census
  test files (40 pin edits): claims 1,272; ledger
  lines 1,325; falsifiers 1,263; bundle population
  1,249; open class 1,250; draft status 1,248;
  no-stage-recorded 54; claims untouched by any run
  1,271; elements 1,933; edges/cells 1,801; supports
  1,792; columns 661; documents 333; T405 incumbent of
  record `settling-20261230T145917Z-83a5a3` (two pins
  in `test_spec095_t403_dashboard.py`). The two e2e
  texts' comma-formatted census pins (`1,270` in
  `researcher-dashboard.spec.ts` and
  `system-graph.spec.ts`) were updated to `1,272` in
  this cascade commit itself. No freeze or historical
  pin touched.

## Closing gates (this tree)

- Ledger gate `--all` **32 PASS / 0 FAIL / 1 NOT-RUN**
  (the NOT-RUN is the Indus ledger, "not this
  ledger"); `--regen` **35 PASS / 0 FAIL / 0 NOT-RUN**.
- Generators `--check`: matrix MATCH, map MATCH,
  program map MATCH.
- Targeted tests: the five census files plus
  `test_settling_canonical.py` — **127 passed** on
  this tree.
- TC-109-R6-01 reproduction: re-running the filed
  scripts (`records/stage1_gate.py`,
  `records/stage2_join.py`) against the four custody
  workbooks at their pinned SHA-256 reproduces the
  filed gate and join JSONs byte-for-byte (SHA-256 in
  `test-cases.md`); the re-run's printed verdicts match
  the filed record (witnesses 61, forced 10, at-risk
  51, no unattributed residue; R6-1 union share 1.000;
  queue 7 objects, 12/12 contexts, 13 token requests;
  R6-2 all ok), and the filed CSVs are the renderings
  of the reproduced ranking and token-request tables.

No AEE engine assessment was run in this leg; the two
claims stand at draft / stage created, and no claim
stage was advanced.
