# Spec 125 registration cascade — 2026-12-07

Branch `spec-125-registration` in the worker clone at
`/home/tpierson/.syncyard/worktrees/glossa/spec125-recogniser-2026-12-07/clone`.
Registration commit `1f4e2435d781357e3632436e4c4ae0c102ade171`.
This record is filed with the cascade commit that follows it.
The package was authored and TC-verified on 2026-12-07 (WS-3
execution record); the cascade was interrupted that evening by a
platform execution-risk notice and completed on 2026-12-09 under
the owner's direction, in two passes.

## Pass 1 — over the Spec 129 execution landing (superseded)

Executed over origin/main at `7a518933` (ledger 1,260 lines /
1,210 claims, canonical `81b032c2…`, re_derivations[49] taken):
intake 7 appended (ledger 1,267 / claims 1,217, canonical
`71dbd1cd…`); pin at re_derivations[50]; T405 pair re-executed
(incumbent `settling-20261209T094300Z-1ed605`); the Spec 129
generation departed; census 114 passed / 0 failed; full backend
suite 3,101 passed / 0 failed on the exact tree; ledger gate
32 PASS / 0 FAIL / 1 NOT-RUN. PR #915 was opened. GitHub
Actions run 48282289750 returned no verdict: attempts 1 and 2
each failed all 10 jobs in 2–4 seconds with 0 steps executed
(verified per job through the API). Before the PR could land
under the local-CI substitution, the Spec 126 registration
(PR #914) merged, taking re_derivations[50] and moving the
ledger; under the ordering rule the cascade was re-executed
over the new head. Pass 1's branch state was discarded; its
figures stand in this record only.

## Pass 2 — over the Spec 126 registration landing (of record)

Base `973d53a1` (ledger 1,267 lines / 1,217 claims, canonical
`02fdb90a209f2694a31b6957a04832f28f1f8f788ca13cb957563e9109183d34`,
re_derivations[50] taken by Spec 126). The registration package
was cherry-picked onto the new base (registration commit
above); TC-125-01..04 re-executed at the new base, all PASS.

### Intake (T005)

- 7 appended, 0 already canonical. Ledger 1,267 → **1,274
  lines**; claims **1,217 → 1,224** (bundle 1,194 → 1,201;
  extracted 23).
- `validate_ledger.py` PASS over the grown ledger. Grown
  ledger canonical SHA-256:
  `ea3e5d9be45c547f4b523daa48860cc45527debc49ed1acb22a93b1819268f79`.

### T405 pair re-execution and pin refresh (T006)

- The pair was re-executed from the incumbents' filed
  `run.key.command` values verbatim (the Spec 123 lesson).
  New incumbent `settling-20261209T104514Z-d3c270`, new
  full-register `settling-20261209T104514Z-565060`; both
  result blocks equal the superseded Spec 126 generation
  (`settling-20261209T093809Z-13de17`,
  `settling-20261209T093810Z-4a7f5c`) in every block except
  `run` and `pins`, verified programmatically. New
  materialization `settling-20261209T104514Z-ac44af`.
- `run_settling.py verify-canonicals`: 6/6 PASS. Assignment
  sets unchanged: incumbent 94, full-register 286, H003 out
  of frame; `assignment-sets.json` diff is exactly the
  producing-run line.
- Stage 4 dual-run comparison re-filed; its diff is exactly
  the ledger pin (1,267 → 1,274 lines; `02fdb90a…` →
  `ea3e5d9b…`).
- Pin refreshed at `re_derivations[51]` of
  settling-canonical.json (now 52 entries);
  `provenance.ledger` moved in the same motion (1,274 lines,
  `ea3e5d9b…`, `expectations_changed: false`).

### Taxonomy, maps, matrix, legacy index (T004, T006)

- Spec 125 appended at the tail of
  `glossa-indus/map/program-map-taxonomy.json` (after
  Spec 126) under Program infrastructure / Governance,
  lifecycle & generated layers; clean 5-line diff.
- Program map regenerated: **1,224 claims · 128 studies ·
  29 unjudged · 0 judgment calls**. Matrix regenerated:
  **1,747 cells** (supports 1,740, opposes 7, constrains 0);
  matrix.json SHA-256
  `3618eed65884c0c5aac0f9670e57a60963fd743a6e6df7b62031864f165e4e68`.
- Legacy index: one act appended; folded census **218
  entries**.

### Departures (run-defs v3 §7.1)

- The Spec 126 trio (`settling-20261209T093809Z-13de17`,
  `settling-20261209T093810Z-4a7f5c`,
  `settling-20261209T093810Z-1d18e2`) departed: three
  departure acts appended to run-index.jsonl naming
  registration commit `1f4e2435d781357e3632436e4c4ae0c102ade171`
  as `superseded_by_commit`; the three run files removed by
  git rm. Run index: 447 → **456 acts** (3 entry acts and 2
  supersede acts from the new runs, 1 legacy entry act, 3
  departure acts).
- Evidence map regenerated after the departures: **1,873
  elements / 1,747 edges**; falsifier census **1,215 of
  1,224**; settling runs carried 2; map-data.json SHA-256
  `510ef07d36bba7b48be9d4386d8d861692daac3c204e283602bab5b66259820d`.

### Census pins and test runs

- Census pins updated from the regenerated actuals across
  five backend test files (`test_program_map_conformance.py`,
  `test_spec086_map.py`, `test_spec086_ledger_gate.py`,
  `test_spec095_stage4_instantiation.py`,
  `test_spec095_t403_dashboard.py`) and the two frontend e2e
  count texts (`researcher-dashboard.spec.ts`,
  `system-graph.spec.ts`: "1,217" → "1,224"). Final census
  run: **114 passed, 0 failed** in one round.
- Full backend suite (CI-shaped invocation: `backend/`,
  `PYTHONPATH=<clone>/backend`, `GLOSSA_DEV_MODE=1`, GPU test
  files ignored as in CI): **3,101 passed, 0 failed, 23
  skipped, 1 deselected** in 368.41s, run on the exact final
  tree. The Spec 095 T404 flake pair did not occur; no rerun
  was needed.
- Closing ledger gate after the last census edits:
  **32 PASS / 0 FAIL / 1 NOT-RUN, RESULT: PASS** (the NOT-RUN
  leg is the Indus ledger, "not this ledger"; re-run after
  this record's final edit with the same result, so the gated
  bytes are the published bytes).

## Landing

PR #915 lands under the local-CI substitution if Actions is
still returning no-verdict runs at landing time: the merge
record on the PR states the substitution and the exact-tree
suite result, and an Actions re-run of the merged head stays
owed and tracked until a genuine per-job read replaces the
no-verdict run. The macOS Shell wrappers job is read and
reported, not a gate (owner ruling, 2026-12-07).

## Disclosed incidents

- The AEE engine's epistemic-ledger append refused on a
  previous-hash mismatch at its line 17 (the pre-existing
  ledger inconsistency seen in Specs 120, 123, 124, 126, 128
  and 129). The engine's ledger is unmodified; the assessment
  JSON is filed byte-identical in the spec package.
- Tower CPU contention from the sibling Spec 124, 126 and
  127 landing cascades ran concurrently with this cascade;
  wall-clock figures are not performance evidence.

## Merge outcome (2026-12-09)

PR #915 merged at 
(2026-12-09T11:09:45Z), over the Spec 126 execution landing
(), which touched only Spec 126 spec files and did
not move the ledger or any generated layer. GitHub Actions
returned no verdict on either head: run 48282289750 (pass 1)
and run 48288140703 (pass 2) each failed all 10 jobs in 2–4
seconds with 0 steps executed, verified per job through the
API. The PR landed under the fleet local-CI substitution on
the exact-tree results recorded above (full backend suite
3,101 passed / 0 failed; census 114 passed / 0 failed; ledger
gate 32 PASS / 0 FAIL / 1 NOT-RUN), with the branch-policy
override the substitution requires; both substitution notes
are on the PR. **Owed and tracked:** an Actions re-run of the
merged head, to replace the no-verdict runs with a genuine
per-job read when Actions job startup recovers. The branch
and the worker clone were deleted in the same motion as the
merge. Benchmark construction (T009) follows under a
follow-up branch off this merged registration.

## Merge outcome (2026-12-09)

PR #915 merged at `421f55029b765527fa3a316a35b207706664505c`
(2026-12-09T11:09:45Z), over the Spec 126 execution landing
(`fb90959f`), which touched only Spec 126 spec files and did
not move the ledger or any generated layer. GitHub Actions
returned no verdict on either head: run 48282289750 (pass 1)
and run 48288140703 (pass 2) each failed all 10 jobs in 2–4
seconds with 0 steps executed, verified per job through the
API. The PR landed under the fleet local-CI substitution on
the exact-tree results recorded above (full backend suite
3,101 passed / 0 failed; census 114 passed / 0 failed; ledger
gate 32 PASS / 0 FAIL / 1 NOT-RUN), with the branch-policy
override the substitution requires; both substitution notes
are on the PR. **Owed and tracked:** an Actions re-run of the
merged head, to replace the no-verdict runs with a genuine
per-job read when Actions job startup recovers. The branch
and the worker clone were deleted in the same motion as the
merge. Benchmark construction (T009) follows under a
follow-up branch off this merged registration.
