# Registration cascade record — Spec 124 (2026-12-09, fifth execution)

The Spec 124 registration cascade, executed on branch
`spec-124-registration` in the worktree of record
(`/home/tpierson/.syncyard/worktrees/glossa/spec124-registration-2026-12-07/clone`).
This cascade was executed five times. This fifth execution is
the landing execution: it re-executes the cascade over the
final merged build (main `50d46ef4`, after PR #913, the
Spec 127 registration and execution landings #909/#918, and
the Spec 123 execution landing #908) and merges PR #905 under
the owner's landing order of 2026-12-09 (landings under the
local-suite substitution, Actions re-runs owed and tracked).
A first landing attempt on 2026-12-09 stopped before any
cascade work at an execution-risk check on the clone
operations; the owner explicitly approved the git and tooling
operations in this clone the same day, and this execution
proceeded under that approval.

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
- Fourth execution (2026-12-09, over main `2a78fa1b`, the
  Spec 125 T009 construction landing; pin
  `re_derivations[52]`; ledger 1,274 → 1,280; canonical
  `4d1e5b3a…`; record:
  `registration-cascade-2026-12-09-fourth-execution.md`): the
  documented preparation state under the owner's landing
  order, superseded before landing when the Spec 127
  registration landed on main (PR #909), taking
  `re_derivations[52]` and moving the ledger to 1,281 lines /
  1,231 claims, canonical `c213180c…`.
- This execution (2026-12-09, over current main `50d46ef4`):
  the registration commit was cherry-picked over that build
  (as `b0f071c2` from `8ced655a`, patch-id identical, content
  unchanged) and every cascade step below was re-run against
  the current ledger.

Procedure of record: Spec 113's cascade record; the first
execution's record above. Every figure below is measured in
this tree.

## Intake and validation

- Claims intake (`tools/ledger/import_bundle.py --spec
  specs/124-formative-rival-inventory-x2 --date 2026-12-09`):
  **6 appended, 0 already canonical** — the ledger grew
  **1,281 → 1,287 lines** (1,231 → 1,237 claims: bundle
  1,208 → 1,214, extracted 23). The six appended lines are
  byte-identical to the fourth execution's appended lines,
  verified by direct comparison.
- `tools/ledger/validate_ledger.py`: **PASS** — 1,228 of 1,237
  claims carry a falsifier; the 9 gaps are the pre-existing
  extracted-population gaps; all six new claims carry
  falsifiers.
- Canonical hash of the grown ledger: `fd2848d1…` (full:
  `fd2848d116fb553a4ed970518147a11284c73e33f02ecfc66a6da8716b53f3fa`).

## Canonicals, T405 pair, Stage 4, materialization

- `run_settling.py verify-canonicals` over the grown build,
  before the pin moved: **6/6 PASS**.
- The T405 pair was re-executed with the canonical
  invocations taken verbatim from the incumbent records'
  `run.key.command`: incumbent
  `settling-20261209T152153Z-c0dff8`, full-register
  `settling-20261209T152154Z-0d8dda`. Both new records'
  result blocks are equal to the superseded generation's
  (`settling-20261209T112759Z-010eae`,
  `settling-20261209T112759Z-f1db65`) in every block except
  `run` and `pins`, verified programmatically; within
  `pins`, only the ledger pin differs.
- Stage 4 dual-run comparison re-filed at
  `specs/086-winning-combination-adoption/records/stage-4-dual-run-comparison.json`;
  its diff is exactly the ledger pin (sha256 + lines
  1,281 → 1,287).
- Materialization re-run (`settling-20261209T152208Z-7e5182`):
  the assignment sets are unchanged — incumbent 94
  assignments, full-register 286, H003 out of frame;
  `assignment-sets.json`'s diff is exactly the producing-run
  line.

## Pin refresh

- `glossa-indus/ledger/settling-canonical.json`: the
  re-derivation is recorded at **`re_derivations[53]`**;
  `provenance.ledger` moved in the same motion (sha256
  `c213180c…` → `fd2848d1…`, lines 1,281 → 1,287,
  `expectations_changed: false`). The file's standing
  serialization (indent 1, raw UTF-8) was round-trip-verified
  before the append, so the committed diff is the append and
  the provenance move only.

## Departures

The superseded generation (the Spec 127 registration
cascade's trio) departed the store under run-defs v3 §7.1,
each with a departure act in
`glossa-indus/ledger/runs/run-index.jsonl` carrying its blob
hash and the full registration commit id as
`superseded_by_commit`:

| Run | Git blob | Blob SHA-256 |
|---|---|---|
| `settling-20261209T112759Z-010eae` | `99927b64c5823c6d5664ac7331580982f2d5b6ff` | `a7528755f819d490c3841f762b3d9eb9d1c49fc552081a7b3c24f06b5cdc4118` |
| `settling-20261209T112759Z-f1db65` | `4eea21e5e328e90e6b81d4137fe87fa4d4e91fb3` | `70fe573fba98d79eb8c9fb2fd160fb476b7ed7251eb885d11df21f085c9f2fc7` |
| `settling-20261209T112759Z-0d44b8` | `0aa78a330a2840aaa59c44a3ee503f6a451417c5` | `b29519192af7fd7a27a81168f3387aa5f406b24f2e8ac35425d680b4d1a6a353` |

The departures precede the evidence-map generation below
(the map refuses superseded generations until they have
departed). Run index: 465 → **474 acts** (3 entry acts and 2
supersede acts from the new runs, 1 legacy entry act, 3
departure acts).

## Legacy-index completion

- `tools/ledger/build_legacy_index.py`: **1 act appended**
  (the legacy entry act for re-derivation [53]); folded
  census **226 entries**.

## Taxonomy and regenerated layers

- Taxonomy (`glossa-indus/map/program-map-taxonomy.json`):
  Spec 124 placed under Program infrastructure / Governance,
  lifecycle & generated layers, appended after Spec 127's
  entry (the tail on this base) — the same placement Specs
  116–123 took; a clean 5-line diff.
- Program map regenerated (`tools/map/generate_program_map.py`):
  **1,237 claims · 130 studies** · 29 unjudged · 0 judgment
  calls.
- Matrix regenerated (`tools/ledger/generate_matrix.py`):
  1,760 cells (supports 1,753, opposes 7, constrains 0);
  matrix.json SHA-256
  `cc41e4cb4515bde9928262b95bbff6bcc8e5f8c299b219f08abfcd585686bbf7`.
- Evidence map regenerated (`tools/ledger/generate_map.py`):
  1,886 elements / 1,760 edges; settling runs carried: 2;
  claims carrying sign_refs: 1; falsifier census 1,228 of
  1,237; map-data.json SHA-256
  `f1738ca61aba45a663602c1f4f315e8f0faa9c2ec8f3fe61401e3eb9c5238f7a`.

## Census pins and test surface

- Census pins updated from the regenerated actuals in
  `backend/tests/test_program_map_conformance.py`,
  `test_spec086_map.py`, `test_spec086_ledger_gate.py`,
  `test_spec095_stage4_instantiation.py`,
  `test_spec095_t403_dashboard.py` (including the T405 run
  of record, now `settling-20261209T152153Z-c0dff8`) and the
  frontend e2e census texts (`1,231` → `1,237` in
  `frontend/e2e/researcher-dashboard.spec.ts` and
  `frontend/e2e/system-graph.spec.ts`). The five census
  files iterate to **114 passed** (two rounds: round 1 —
  19 failed / 95 passed, the stale-pin family; round 2 —
  114 passed / 0 failed).
- TC-124-01..04 executable checks (`records/tc124-checks.py`)
  re-run over the refreshed tree: **ALL PASS**. The
  inventory is unchanged: lexical 15, formative 8 counted
  with gap G-124-1 filed, name templates 13, formula
  templates 3.
- Full backend suite over the final tree: **3,102 passed,
  0 failed, 23 skipped, 1 deselected** in 234.56s on the
  exact final tree (which includes PR #913's engine fix via
  main). (CI-shaped invocation: `PYTHONPATH=<clone>/backend`,
  `GLOSSA_DEV_MODE=1`, fresh `GLOSSA_DATA_DIR`, GPU test
  files ignored as in the CI Backend job.)
- Closing ledger gate (`tools/ledger/check_ledger_gate.py`)
  over the final tree, re-run after this record's final
  edit: **32 PASS / 0 FAIL / 1 NOT-RUN — RESULT: PASS** (the
  NOT-RUN leg is the Indus ledger, "not this ledger").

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

PR #905 merges under the owner's landing order of 2026-12-09:
the fleet local-CI substitution (GitHub Actions is
billing-locked; its runs return zero steps, NO VERDICT), the
substitution and the local-suite verdict stated on the PR
before merging, and the Actions re-run owed and tracked
alongside the eight already owed (#913, #914, #915, #916,
#917, #909, #918, #908) — nine PRs in total including
this one). The branch and the worker clone are deleted in
the same motion as the merge; the landed Spec 124 files are
read back from main; PROGRAM-STATE is updated (Phase 1
item 4 complete as registered; ledger 1,287 lines / 1,237
claims; canonical `fd2848d1…`; pin `re_derivations[53]`;
formative gap G-124-1 still gating the X2 execution under
KC-1). The merge outcome is appended to this section by the
completing hand.

Merge outcome (appended by the completing hand): PR #905
merged 2026-12-09 at `9650251e01472b26b4e98279a56584ef3076de62`
(merge commit; the substitution comment was posted on the
PR before merging, and the branch-policy override the
substitution requires was used). The landed tree was read
back from main: the Spec 124 package and this record are
present, the ledger stands at 1,287 lines with canonical
`fd2848d1…`, and `settling-canonical.json` carries 54
re-derivations with [53] as recorded above; the closing
ledger gate re-run over the merged tree returned **32 PASS
/ 0 FAIL / 1 NOT-RUN — RESULT: PASS**. The five record
files of the earlier executions (`history-ledger.md`,
`registration-2026-12-07.md`, and the first, third and
fourth cascade records), which the fourth execution's
cascade commit carried and the fifth execution's branch
reset did not, were restored verbatim to main in the same
follow-up commit as this append, so the spec's record
chain is complete on main. The branch
`spec-124-registration` and the worker clone were deleted
in the landing motion, and PROGRAM-STATE was updated the
same day (Phase 1 item 4 complete as registered).
