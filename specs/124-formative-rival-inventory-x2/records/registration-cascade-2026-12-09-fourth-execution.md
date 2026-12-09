# Registration cascade record — Spec 124 (2026-12-09, fourth execution)

The Spec 124 registration cascade, executed on branch
`spec-124-registration` in the worktree of record
(`/home/tpierson/.syncyard/worktrees/glossa/spec124-registration-2026-12-07/clone`).
This cascade was executed four times. This execution is the
documented preparation state for PR #905, not the landing: under
the owner's landing order of 2026-12-09 (landings under the
local-suite substitution, Actions re-runs owed), the sequence is
PR #913, then #909/#910 (Spec 127), then #908, and PR #905 last.
Spec 127's landing moves the ledger again and takes
`re_derivations[52]`; the landing hand will re-execute this
cascade over the final post-Spec-127 ledger (expected pin
`re_derivations[53]`, ledger grown by Spec 127's 7 lines) before
merging #905. This pass was prepared by a delegated worker; the
merge is the landing hand's.

- First execution (2026-12-07, over the Spec 123 registration
  landing `b1175625`; pin `re_derivations[48]`; ledger
  1,246 → 1,252; record: `registration-cascade-2026-12-07.md`):
  superseded before landing — a repo-wide GitHub Actions
  startup outage held PR #905's merge, and the Spec 127, 128
  and 129 cascades moved the ledger on main.
- Second execution (2026-12-09, over the Spec 129 execution
  landing `7a518933`; pin `re_derivations[50]`; ledger
  1,260 → 1,266; canonical `c117187e…`): superseded before
  landing when the Spec 126 registration landed on main
  (PR #914, `973d53a1`), taking `re_derivations[50]`.
- Third execution (2026-12-09, over the Spec 126 registration
  landing `973d53a1`; pin `re_derivations[51]`; ledger
  1,267 → 1,273; canonical `c48c69cf…`; record:
  `registration-cascade-2026-12-09.md`): superseded before
  landing when the Spec 125 registration landed on main
  (PR #915), taking `re_derivations[51]` and moving the ledger
  to 1,274 lines / 1,224 claims, canonical `ea3e5d9b…`.
- This execution (2026-12-09, over current main `2a78fa1b`,
  the Spec 125 T009 construction landing): the registration
  commit was cherry-picked over that build (as `8ced655a`
  from `f60e7e6e`, content unchanged) and every cascade step
  below was re-run against the current ledger.

Procedure of record: Spec 113's cascade record; the first
execution's record above. Every figure below is measured in
this tree.

## Intake and validation

- Claims intake (`tools/ledger/import_bundle.py --spec
  specs/124-formative-rival-inventory-x2 --date 2026-12-09`):
  **6 appended, 0 already canonical** — the ledger grew
  **1,274 → 1,280 lines** (1,224 → 1,230 claims: bundle
  1,201 → 1,207, extracted 23).
- `tools/ledger/validate_ledger.py`: **PASS** — 1,221 of 1,230
  claims carry a falsifier; the 9 gaps are the pre-existing
  extracted-population gaps; all six new claims carry
  falsifiers.
- Canonical hash of the grown ledger: `4d1e5b3a…` (full:
  `4d1e5b3af8daec6ef43c5fe1c2c5a758170c97d21516ffd30f0cdf19ce17ccb1`).

## Canonicals, T405 pair, Stage 4, materialization

- `run_settling.py verify-canonicals` over the grown build,
  before the pin moved: **6/6 PASS**.
- The T405 pair was re-executed with the canonical
  invocations taken verbatim from the incumbent records'
  `run.key.command`: incumbent
  `settling-20261209T112817Z-d4648c`, full-register
  `settling-20261209T112817Z-b568e3`. Both new records'
  result blocks are equal to the superseded generation's
  (`settling-20261209T104514Z-d3c270`,
  `settling-20261209T104514Z-565060`) in every block except
  `run` and `pins`, verified programmatically.
- Stage 4 dual-run comparison re-filed at
  `specs/086-winning-combination-adoption/records/stage-4-dual-run-comparison.json`;
  its diff is exactly the ledger pin (sha256 + lines
  1,274 → 1,280).
- Materialization re-run (`settling-20261209T112900Z-e81538`):
  the assignment sets are unchanged — incumbent 94
  assignments, full-register 286, H003 out of frame;
  `assignment-sets.json`'s diff is exactly the producing-run
  line.

## Pin refresh

- `glossa-indus/ledger/settling-canonical.json`: the
  re-derivation is recorded at **`re_derivations[52]`**;
  `provenance.ledger` moved in the same motion (sha256
  `ea3e5d9b…` → `4d1e5b3a…`, lines 1,274 → 1,280,
  `expectations_changed: false`).

## Departures

The superseded generation (the Spec 125 registration
cascade's trio) departed the store under run-defs v3 §7.1,
each with a departure act in
`glossa-indus/ledger/runs/run-index.jsonl` carrying its blob
hash and the full registration commit id as
`superseded_by_commit`:

| Run | Git blob | Blob SHA-256 |
|---|---|---|
| `settling-20261209T104514Z-d3c270` | `c8c9375bb64cc2202858abe43508319a03c51423` | `b5352d1eea6c7ba54deeb21b4a5cadf57e9f2910fc5102570dbebdbdc3db6424` |
| `settling-20261209T104514Z-565060` | `56619ea44f62f99c3709338226c88cc340f2d923` | `01ce4a8ba169b766655a3de02a2c5f8dc9c14cbbc7dcf84e4087663aa61f43aa` |
| `settling-20261209T104514Z-ac44af` | `0b215c20debf12e0715ebff463926be1870c3b7b` | `d607512df2018c117b5016c64d31e4cbd113cc583a51a6d1012be974167ed17e` |

The departures precede the evidence-map generation below
(the map refuses superseded generations until they have
departed). Run index: 456 → **465 acts** (3 entry acts and 2
supersede acts from the new runs, 1 legacy entry act, 3
departure acts).

## Legacy-index completion

- `tools/ledger/build_legacy_index.py`: **1 act appended**
  (the legacy entry act for re-derivation [52]); folded
  census **222 entries**.

## Taxonomy and regenerated layers

- Taxonomy (`glossa-indus/map/program-map-taxonomy.json`):
  Spec 124 placed under Program infrastructure / Governance,
  lifecycle & generated layers, appended after Spec 125's
  entry (the tail on this base) — the same placement Specs
  116–123 took; a clean 5-line diff.
- Program map regenerated (`tools/map/generate_program_map.py`):
  **1,230 claims · 129 studies** · 29 unjudged · 0 judgment
  calls.
- Matrix regenerated (`tools/ledger/generate_matrix.py`):
  1,753 cells (supports 1,746, opposes 7, constrains 0);
  matrix.json SHA-256
  `4eb7a015d7a6b6a009c0c5acdc16dc16abdb7c8be6f9c8d599a731f187c1d7d5`.
- Evidence map regenerated (`tools/ledger/generate_map.py`):
  1,879 elements / 1,753 edges; settling runs carried: 2;
  claims carrying sign_refs: 1; falsifier census 1,221 of
  1,230; map-data.json SHA-256
  `531c6e56caf1a0b6adb1437d36bb3ae615eff3e753b3ec2c622c24f9a35f71cb`.

## Census pins and test surface

- Census pins updated from the regenerated actuals in
  `backend/tests/test_program_map_conformance.py`,
  `test_spec086_map.py`, `test_spec086_ledger_gate.py`,
  `test_spec095_stage4_instantiation.py`,
  `test_spec095_t403_dashboard.py` (including the T405 run
  of record, now `settling-20261209T112817Z-d4648c`) and the
  frontend e2e census texts (`1,224` → `1,230` in
  `frontend/e2e/researcher-dashboard.spec.ts` and
  `frontend/e2e/system-graph.spec.ts`). The five census
  files iterate to **114 passed** (three rounds: the first
  two rounds surfaced secondary pins the earlier executions'
  figures had left unchanged — untouched-claims reach, the
  API-served header and matrix counts, the study-node counts
  — each re-pinned from the regenerated actuals).
- TC-124-01..04 executable checks (`records/tc124-checks.py`)
  re-run over the refreshed tree: **ALL PASS**.
- Full backend suite over the final tree: **3,101 passed, 0 failed, 23 skipped, 1 deselected** in 340.74s on the exact final tree. The Spec 095 T404 pair did not occur in this run; no rerun was needed. (The pair's suite-isolation fault is load-dependent and is addressed by PR #913's engine fix in the landing sequence; it is not this diff's.)
  (CI-shaped invocation: `PYTHONPATH=<clone>/backend`,
  `GLOSSA_DEV_MODE=1`, fresh `GLOSSA_DATA_DIR`, GPU test
  files ignored as in the CI Backend job).
- Closing ledger gate (`tools/ledger/check_ledger_gate.py`)
  over the final tree, re-run after the last census-pin
  edits: **32 PASS / 0 FAIL / 1 NOT-RUN — RESULT: PASS** (the NOT-RUN leg is the Indus ledger, "not this ledger"; re-run after this record's final edit with the same result).

## AEE incident disclosure

The AEE after-plan assessment belongs to the first execution
(2026-12-07) and is unchanged by this refresh: outcome
**iterate**, filed at `records/aee-assessment-2026-12-07.json`,
byte-identical to the generated assessment. The adapter
incident disclosed in the first execution's record (the
wrapper's exit 2 on the pre-existing epistemic-ledger
inconsistency, ledger unmodified) stands as recorded there;
no AEE step was re-run for this refresh and no package
content was altered to accommodate it.

## Landing

This pass does not land. PR #905 carries the refreshed
branch (registration commit `8ced655a`, this cascade as the
second commit) as the documented preparation state. Under
the owner's landing order of 2026-12-09, #905 merges last,
after #913, #909/#910 and #908, under the local-suite
substitution with the Actions re-run owed and tracked;
Spec 127's landing (#909) takes `re_derivations[52]` on its
own cascade, so the landing hand re-executes this cascade
over the final ledger (expected: ledger 1,287 lines / 1,237
claims, pin `re_derivations[53]`) before merging. On that
merge, the branch and the worker clone are deleted in the
same motion, the landed Spec 124 files are read back from
main, and PROGRAM-STATE is updated (Phase 1 item 4 complete
as registered; formative gap G-124-1 still gating the X2
execution under KC-1). The merge outcome will be appended
to this record by the completing hand.
