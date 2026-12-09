# Registration cascade record — Spec 124 (2026-12-07)

The Spec 124 registration cascade, executed on branch `spec-124-registration`
in the worktree of record
(`/home/tpierson/.syncyard/worktrees/glossa/spec124-registration-2026-12-07/clone`)
over the build of record (`origin/main` at `b1175625`, the Spec 123
registration landing). Procedure of record: Spec 113's cascade record; most
recent execution: Spec 123's cascade record
(`specs/123-meroitic-gloss-induction-benchmark/records/registration-cascade-2026-12-06.md`).
Registration commit: `35e39b86` (full id in the landing merge record below).
Every figure below is measured in this tree.

## Intake and validation

- Claims intake (`tools/ledger/import_bundle.py --spec
  specs/124-formative-rival-inventory-x2 --date 2026-12-07`): **6 appended,
  0 already canonical** — the ledger grew **1,246 → 1,252 lines**
  (1,196 → 1,202 claims: bundle 1,173 → 1,179, extracted 23).
- `tools/ledger/validate_ledger.py`: **PASS** — 1,193 of 1,202 claims carry a
  falsifier; the 9 gaps are the pre-existing extracted-population gaps; all
  six new claims carry falsifiers.
- Canonical hash of the grown ledger: `cc7585d6…` (full:
  `cc7585d65e36d4bbe651d555dcff8cd79e5a21b388c5e5284feacc52e417c05f`).

## Canonicals, T405 pair, Stage 4, materialization

- `run_settling.py verify-canonicals` over the grown build, before the pin
  moved: **6/6 PASS**.
- The T405 pair was re-executed with the canonical invocations taken
  verbatim from the incumbent records' `run.key.command`: incumbent
  `settling-20261207T184228Z-f27496`, full-register
  `settling-20261207T184228Z-fd6713`. Both new records' result blocks are
  equal to the superseded generation's (`settling-20261206T120950Z-e3a3ba`,
  `settling-20261206T120950Z-994641`) in every block except `run` and `pins`.
- Stage 4 dual-run comparison re-filed at
  `specs/086-winning-combination-adoption/records/stage-4-dual-run-comparison.json`;
  its diff is exactly the ledger pin (sha256 + lines 1,246 → 1,252).
- Materialization re-run (`settling-20261207T184240Z-e362aa`): the
  assignment sets are unchanged — incumbent 94 assignments, full-register
  286, H003 out of frame.

## Pin refresh

- `glossa-indus/ledger/settling-canonical.json`: the re-derivation is
  recorded at **`re_derivations[48]`**; `provenance.ledger` moved in the
  same motion (sha256 `6ba09ea9…` → `cc7585d6…`, lines 1,246 → 1,252,
  `expectations_changed: false`).

## Departures

The superseded generation departed the store under run-defs v3 §7.1, each
with a departure act in `glossa-indus/ledger/runs/run-index.jsonl` carrying
its blob hash and the full registration commit id as `superseded_by_commit`:

| Run | Git blob | Blob SHA-256 |
|---|---|---|
| `settling-20261206T120950Z-e3a3ba` | `898576df…` | `dcbf994b…` |
| `settling-20261206T120950Z-994641` | `068e80c2…` | `bfdfb45e…` |
| `settling-20261206T121051Z-fcf398` | `9d49d522…` | `d6f3f15a…` |

The departures precede the evidence-map generation below (the map refuses
superseded generations until they have departed).

## Legacy-index completion

- `tools/ledger/build_legacy_index.py`: **1 act appended** (the legacy entry
  act for re-derivation [48]); folded census **206 entries**.

## Taxonomy and regenerated layers

- Taxonomy (`glossa-indus/map/program-map-taxonomy.json`): Spec 124 placed
  under Program infrastructure / Governance, lifecycle & generated layers,
  appended after Spec 123's entry — the placement Spec 120's successor takes
  under the taxonomy as it stands (the same placement Specs 116–123 took).
- Program map regenerated (`tools/map/generate_program_map.py`): **1,202
  claims · 125 studies** · 29 unjudged · 0 judgment calls.
- Matrix regenerated (`tools/ledger/generate_matrix.py`): 1,725 cells
  (supports 1,718, opposes 7, constrains 0); falsifier census 1,193 of
  1,202, 9 gaps named.
- Evidence map regenerated (`tools/ledger/generate_map.py`): 1,851 elements
  / 1,725 edges; settling runs carried: 2; claims carrying sign_refs: 1.

## Census pins and test surface

- Census pins updated from the regenerated actuals in
  `backend/tests/test_program_map_conformance.py`,
  `test_spec086_map.py`, `test_spec086_ledger_gate.py`,
  `test_spec095_stage4_instantiation.py`, `test_spec095_t403_dashboard.py`
  (including the T405 run of record, now `settling-20261207T184228Z-f27496`)
  and the frontend e2e census texts (`1,196` → `1,202` in
  `frontend/e2e/researcher-dashboard.spec.ts` and
  `frontend/e2e/system-graph.spec.ts`). The five census files iterate to
  **114 passed**.
- Full backend suite over the final tree: **3,114 passed, 30 skipped, 1 deselected, 0 failed** (CI-shaped invocation: `PYTHONPATH=<clone>/backend`, run from `backend/`; an earlier run without the CI `PYTHONPATH` failed exactly the 6 subprocess-dependent tests of `test_verified_write.py` — `ModuleNotFoundError: glossa_lab` in the spawned interpreter, the venv editable install pointing at a retired tree — and all 6 pass under the CI-shaped invocation; the corrected run is the figure of record).
- Closing ledger gate (`tools/ledger/check_ledger_gate.py`) over the final
  tree, re-run after the last census-pin edits: **32 PASS / 0 FAIL / 1 NOT-RUN — RESULT: PASS**.

## AEE incident disclosure

The AEE adapter completed the after-plan assessment (outcome **iterate**;
see the registration record) and filed it under the repository-root
`.specify/`; the filed copy at `records/aee-assessment-2026-12-07.json` is
byte-identical to the generated assessment. As in the Spec 120 and Spec 123
cascades, the adapter wrapper exited 2 because its append to the AEE
epistemic ledger was refused on a pre-existing inconsistency in that ledger
(line 17: expected sequence 17; previous_hash mismatch); the ledger file was
not modified and no package content was altered to accommodate it. The
tower's `aee` launcher carries a stale interpreter path from a retired venv;
the assessment ran through a shim invoking the same installed `aee` package
from the current `glossa-ci` venv, exactly as in the Spec 123 cascade. The
assessment's own outcome is unaffected: iterate is the recorded outcome of
record for draft-stage claims in this program.

## Landing

PR #905 opened against main (registration commit 35e39b86, cascade commit
113034a9, this landing note as the third commit). The merge is PENDING on CI:
GitHub Actions stopped starting jobs for this repository during the landing
window - the PR runs (47900260344 pull_request, 47900527924 push) and a
contemporaneous push-to-main run (47900981176, 19:31Z) all ended
startup_failure with zero jobs, rerun attempts sat queued with zero jobs,
and another workstream run (spec-128-registration, 47900923403) queued
identically, while the day's earlier runs completed success. The outage is
platform-side and repo-wide, not a verdict on this change: zero-step runs
are NO VERDICT under the program's landing discipline, and the local gates
of record for this tree are the full backend suite (3,114 passed) and the
ledger gate (32 PASS / 0 FAIL / 1 NOT-RUN) above. On Actions recovery the
queued attempts are expected to execute; the merge, branch and clone
deletion, and the PROGRAM-STATE update complete the landing at that point
and will be appended to this record by the completing hand.
