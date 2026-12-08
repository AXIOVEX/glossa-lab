# Spec 129 registration cascade — 2026-12-07

Branch `spec-129-registration` in the worker clone at
`/home/tpierson/.syncyard/worktrees/glossa/spec129-cross-family-checks-2026-12-07/clone`.
Registration commit `a0d09fc139c099c14fce25b147b471acb3777351` on base
`cda65e2bbd3d736f7c70fce596dc7bd69109fe3b` (origin/main at cascade start).
This record is filed with the cascade commit that follows it.

## Intake (T006)

- 7 appended, 0 already canonical. Ledger 1,253 → **1,260 lines**;
  claims **1,203 → 1,210** (bundle 1,180 → 1,187; extracted 23).
- `validate_ledger.py` PASS over the grown ledger. Grown ledger
  canonical SHA-256:
  `81b032c2aff390d68fb0f28abf230a2a7b0802783e11dd7130028e6095e9d8e1`.

## T405 pair re-execution and pin refresh (T007)

- The pair was re-executed from the incumbents' filed `run.key.command`
  values verbatim (the Spec 123 lesson). New incumbent
  `settling-20261207T234602Z-6ddb87`, new full-register
  `settling-20261207T234602Z-1f6c20`; the incumbent and full-register
  result blocks equal the superseded generation
  (`settling-20261207T184013Z-44c0de`,
  `settling-20261207T184013Z-06d6cf`) in every block except `run` and
  `pins`, verified programmatically. New materialization
  `settling-20261207T234603Z-49838e`.
- `run_settling.py verify-canonicals`: 6/6 PASS. Assignment sets
  unchanged: incumbent 94, full-register 286, H003 out of frame;
  `assignment-sets.json` diff is exactly the producing-run line.
- Stage 4 dual-run comparison re-filed; its diff is exactly the ledger
  pin (1,253 → 1,260 lines;
  `128ad99d1ea9fb46a09bcda34c1ef1f6ce6e9de0f6f9b0d0cd78a3dfbb1dca0a2`
  → `81b032c2…`).
- Pin refreshed at `re_derivations[49]` of settling-canonical.json
  (now 50 entries); `provenance.ledger` moved in the same motion
  (1,260 lines, `81b032c2…`, `expectations_changed: false`).

## Taxonomy, maps, matrix, legacy index (T008)

- Spec 129 appended after Spec 128 in
  `glossa-indus/map/program-map-taxonomy.json` under Program
  infrastructure / Governance, lifecycle & generated layers.
- Program map regenerated: **1,210 claims · 126 studies · 29 unjudged ·
  0 judgment calls**. Matrix regenerated: **1,733 cells** (supports
  1,726, opposes 7, constrains 0); matrix.json SHA-256
  `1ab6cdd738bf940074ec6cbdb01004cf8ad52c4a2d13e99ed3fa51c7bf483680`.
- Legacy index: one act appended; folded census **210 entries**.

## Departures (run-defs v3 §7.1)

- The Spec 128 trio (`settling-20261207T184013Z-44c0de`,
  `settling-20261207T184013Z-06d6cf`,
  `settling-20261207T184014Z-f5ca56`) departed: three departure acts
  appended to run-index.jsonl naming registration commit
  `a0d09fc139c099c14fce25b147b471acb3777351` as `superseded_by_commit`;
  the three run files removed by git rm. Run index: 429 → **438 acts**
  (3 entry acts, 3 supersede acts, 3 departure acts).
- Evidence map regenerated after the departures: **1,859 elements /
  1,733 edges**; falsifier census **1,201 of 1,210**; settling runs
  carried 2; map-data.json SHA-256
  `fd0de0754c3ff8fc30aaba6495fc211d4358d0399a7410b4b414afe1e00478f2`.

## Census pins and test runs

- Census pins updated from the regenerated actuals across five
  backend test files (`test_program_map_conformance.py`,
  `test_spec086_map.py`, `test_spec086_ledger_gate.py`,
  `test_spec095_stage4_instantiation.py`,
  `test_spec095_t403_dashboard.py`) and the two frontend e2e count
  texts (`researcher-dashboard.spec.ts`, `system-graph.spec.ts`:
  "1,203" → "1,210"). Iterated in five rounds against the regenerated
  actuals (107/7, then the per-file fixes, then 110/4, 112/2); final
  census run: **114 passed, 0 failed**.
- Full backend suite (CI-shaped invocation: `backend/`,
  `PYTHONPATH=<clone>/backend`, `GLOSSA_DEV_MODE=1`, GPU test files
  ignored as in CI): **3,101 passed, 0 failed, 23 skipped,
  1 deselected** in 258.60s. The Spec 095 T404 flake pair did not
  occur; no rerun was needed.
- Closing ledger gate after the last census edits: **32 PASS /
  0 FAIL / 1 NOT-RUN, RESULT: PASS**.

## Disclosed incidents

- The AEE engine's epistemic-ledger append refused on a previous-hash
  mismatch at its line 17 (the pre-existing ledger inconsistency seen
  in Specs 120, 123, 124 and 128). The engine's ledger is unmodified;
  the assessment JSON is filed byte-identical in the spec package.
- Tower CPU contention from three sibling coordinators' suites ran
  concurrently with this cascade; wall-clock figures are not
  performance evidence.
