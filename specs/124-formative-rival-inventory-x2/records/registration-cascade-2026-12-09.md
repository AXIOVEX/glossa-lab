# Registration cascade record — Spec 124 (2026-12-09, third execution)

The Spec 124 registration cascade, executed on branch
`spec-124-registration` in the worktree of record
(`/home/tpierson/.syncyard/worktrees/glossa/spec124-registration-2026-12-07/clone`).
This cascade was executed three times; only this execution lands.

- First execution (2026-12-07, over the Spec 123 registration landing
  `b1175625`; pin `re_derivations[48]`; ledger 1,246 → 1,252; record:
  `registration-cascade-2026-12-07.md`): superseded before landing —
  a repo-wide GitHub Actions startup outage held PR #905's merge, and
  the Spec 127, 128 and 129 cascades moved the ledger on main.
- Second execution (2026-12-09, over the Spec 129 execution landing
  `7a518933`; pin `re_derivations[50]`; ledger 1,260 → 1,266;
  canonical `c117187e…`): its push drew two GitHub Actions attempts
  (run 48282001722) in which every job failed at startup with zero
  steps — NO VERDICT under the landing discipline — and before CI
  produced a verdict the Spec 126 registration landed on main
  (PR #914, `973d53a1`), taking `re_derivations[50]` and moving the
  ledger again.
- This execution (2026-12-09, over the Spec 126 registration landing
  `973d53a1`): the registration commit was re-based over that build
  (cherry-picked as `f60e7e6e` from `35e39b86`, content unchanged) and
  every cascade step below was re-run against the current ledger.

Procedure of record: Spec 113's cascade record; the first execution's
record above. Every figure below is measured in this tree.

## Intake and validation

- Claims intake (`tools/ledger/import_bundle.py --spec
  specs/124-formative-rival-inventory-x2 --date 2026-12-09`): **6 appended,
  0 already canonical** — the ledger grew **1,267 → 1,273 lines**
  (1,217 → 1,223 claims: bundle 1,194 → 1,200, extracted 23).
- `tools/ledger/validate_ledger.py`: **PASS** — 1,214 of 1,223 claims carry a
  falsifier; the 9 gaps are the pre-existing extracted-population gaps; all
  six new claims carry falsifiers.
- Canonical hash of the grown ledger: `c48c69cf…` (full:
  `c48c69cf142b28512eac08e3f515546521eafe63e88a8acd5bb8da8d712f3551`).

## Canonicals, T405 pair, Stage 4, materialization

- `run_settling.py verify-canonicals` over the grown build, before the pin
  moved: **6/6 PASS**.
- The T405 pair was re-executed with the canonical invocations taken
  verbatim from the incumbent records' `run.key.command`: incumbent
  `settling-20261209T104007Z-560486`, full-register
  `settling-20261209T104007Z-0e36e7`. Both new records' result blocks are
  equal to the superseded generation's (`settling-20261209T093809Z-13de17`,
  `settling-20261209T093810Z-4a7f5c`) in every block except `run` and `pins`.
- Stage 4 dual-run comparison re-filed at
  `specs/086-winning-combination-adoption/records/stage-4-dual-run-comparison.json`;
  its diff is exactly the ledger pin (sha256 + lines 1,267 → 1,273).
- Materialization re-run (`settling-20261209T104007Z-ceb38f`): the
  assignment sets are unchanged — incumbent 94 assignments, full-register
  286, H003 out of frame.

## Pin refresh

- `glossa-indus/ledger/settling-canonical.json`: the re-derivation is
  recorded at **`re_derivations[51]`**; `provenance.ledger` moved in the
  same motion (sha256 `02fdb90a…` → `c48c69cf…`, lines 1,267 → 1,273,
  `expectations_changed: false`).

## Departures

The superseded generation departed the store under run-defs v3 §7.1, each
with a departure act in `glossa-indus/ledger/runs/run-index.jsonl` carrying
its blob hash and the full registration commit id as `superseded_by_commit`:

| Run | Git blob | Blob SHA-256 |
|---|---|---|
| `settling-20261209T093809Z-13de17` | `084c702811fa75eb0697984825baea2edc4fd07d` | `9f8acf96326825eff81fedab81c92201191afe8039821d349404d0a3699cca63` |
| `settling-20261209T093810Z-4a7f5c` | `ee76f89188af28436b876dee9b58064643bc9ebe` | `cb2d7728459f73adfa9c58e595361f14ba0d69a0b74f73fcb936ed3712441190` |
| `settling-20261209T093810Z-1d18e2` | `856772bb2ff364fe06903eb590f3ca9f13ba0759` | `4b530a98775a49293d4e3690850a6239d1709e66424aa92c4b426dcc9652b530` |

The departures precede the evidence-map generation below (the map refuses
superseded generations until they have departed).

## Legacy-index completion

- `tools/ledger/build_legacy_index.py`: **1 act appended** (the legacy entry
  act for re-derivation [51]); folded census **218 entries**.

## Taxonomy and regenerated layers

- Taxonomy (`glossa-indus/map/program-map-taxonomy.json`): Spec 124 placed
  under Program infrastructure / Governance, lifecycle & generated layers,
  appended after Spec 126's entry — the placement Spec 120's successor takes
  under the taxonomy as it stands (the same placement Specs 116–123 took).
- Program map regenerated (`tools/map/generate_program_map.py`): **1,223
  claims · 128 studies** · 29 unjudged · 0 judgment calls.
- Matrix regenerated (`tools/ledger/generate_matrix.py`): 1,746 cells
  (supports 1,739, opposes 7, constrains 0); falsifier census 1,214 of
  1,223, 9 gaps named.
- Evidence map regenerated (`tools/ledger/generate_map.py`): 1,872 elements
  / 1,746 edges; settling runs carried: 2; claims carrying sign_refs: 1.

## Census pins and test surface

- Census pins updated from the regenerated actuals in
  `backend/tests/test_program_map_conformance.py`,
  `test_spec086_map.py`, `test_spec086_ledger_gate.py`,
  `test_spec095_stage4_instantiation.py`, `test_spec095_t403_dashboard.py`
  (including the T405 run of record, now `settling-20261209T104007Z-560486`)
  and the frontend e2e census texts (`1,217` → `1,223` in
  `frontend/e2e/researcher-dashboard.spec.ts` and
  `frontend/e2e/system-graph.spec.ts`). The five census files iterate to
  **114 passed**.
- TC-124-01..04 executable checks (`records/tc124-checks.py`) re-run over
  the refreshed tree: **ALL PASS**.
- Full backend suite over the final tree: 3,099 passed, 23 skipped, 1 deselected; the known Spec 095 T404 flake pair (test_unregistered_pipeline_job_stays_pending_and_pausable, test_undispatchable_head_does_not_starve_queue) failed in-suite and passes in isolation on this tree (15/15), with one collateral TestClient teardown error in test_workspace_scope_check.py — the pair's suite-isolation fault is pre-existing, reproduced identically on the Spec 123 execution tree (PR #908), and is tracked independently of this change; the landing verdict rests on per-job CI (CI-shaped
  invocation: `PYTHONPATH=<clone>/backend`, `GLOSSA_DEV_MODE=1`, fresh
  `GLOSSA_DATA_DIR`, GPU test files ignored as in the CI Backend job).
- Closing ledger gate (`tools/ledger/check_ledger_gate.py`) over the final
  tree, re-run after the last census-pin edits: **32 PASS / 0 FAIL / 1
  NOT-RUN — RESULT: PASS**.

## AEE incident disclosure

The AEE after-plan assessment belongs to the first execution (2026-12-07)
and is unchanged by this refresh: outcome **iterate**, filed at
`records/aee-assessment-2026-12-07.json`, byte-identical to the generated
assessment. The adapter incident disclosed in the first execution's record
(the wrapper's exit 2 on the pre-existing epistemic-ledger inconsistency,
ledger unmodified) stands as recorded there; no AEE step was re-run for
this refresh and no package content was altered to accommodate it.

## Landing

PR #905 carries the refreshed branch (registration commit `f60e7e6e`,
this cascade as the second commit). The merge waits on per-job CI green
on the refreshed tree (the macOS shell-wrappers job is read and reported
but is not a merge gate, per the owner's ruling of 2026-12-07); zero-step
jobs are NO VERDICT. On merge, the branch and the worker clone are
deleted in the same motion, the landed Spec 124 files are read back from
main, and PROGRAM-STATE is updated (Phase 1 item 4 complete as
registered; ledger 1,273 lines / 1,223 claims; canonical `c48c69cf…`;
pin [51]; formative gap G-124-1 still gating the X2 execution under
KC-1). The merge outcome will be appended to this record by the
completing hand.
