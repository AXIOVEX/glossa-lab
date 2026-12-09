# Spec 126 registration cascade — 2026-12-07

Branch `spec-126-registration` in the worker clone at
`/home/tpierson/.syncyard/worktrees/glossa/spec126-structure-induction-2026-12-07/clone`.
Registration commits `5e9fb6e9` and `c64ebcb6` (the filed
`d5b5a765` / `0c68b653` rebased onto origin/main `7a518933`, the
Spec 129 execution merge). This record is filed with the cascade
commit that follows it. The cascade was computed over the
post-Spec-129 ledger; the WS-4 record's §5 blockers (#905, #908)
were overtaken by the owner's parallel-landing order of
2026-12-09, and the pin was taken at the next free index as found.

## Intake (T006)

- 7 appended, 0 already canonical. Ledger 1,260 → **1,267 lines**;
  claims **1,210 → 1,217** (bundle 1,187 → 1,194; extracted 23).
- `validate_ledger.py` PASS over the grown ledger. Grown ledger
  canonical SHA-256:
  `02fdb90a209f2694a31b6957a04832f28f1f8f788ca13cb957563e9109183d34`.

## T405 pair re-execution and pin refresh (T007)

- The pair was re-executed from the incumbents' filed
  `run.key.command` values verbatim. New incumbent
  `settling-20261209T093809Z-13de17`, new full-register
  `settling-20261209T093810Z-4a7f5c`; the incumbent and
  full-register result blocks equal the superseded generation
  (`settling-20261207T234602Z-6ddb87`,
  `settling-20261207T234602Z-1f6c20`) in every block except `run`
  and `pins`, verified programmatically. New materialization
  `settling-20261209T093810Z-1d18e2`.
- `run_settling.py verify-canonicals`: 6/6 PASS. Assignment sets
  unchanged: incumbent 94, full-register 286, H003 out of frame;
  `assignment-sets.json` diff is exactly the producing-run line.
- Stage 4 dual-run comparison re-filed; its diff is exactly the
  ledger pin (1,260 → 1,267 lines;
  `81b032c2aff390d68fb0f28abf230a2a7b0802783e11dd7130028e6095e9d8e1`
  → `02fdb90a…`).
- Pin refreshed at `re_derivations[50]` of settling-canonical.json
  (now 51 entries); `provenance.ledger` moved in the same motion
  (1,267 lines, `02fdb90a…`, `expectations_changed: false`).

## Taxonomy, maps, matrix, legacy index (T008)

- Spec 126 appended after Spec 129 in
  `glossa-indus/map/program-map-taxonomy.json` under Program
  infrastructure / Governance, lifecycle & generated layers.
- Program map regenerated: **1,217 claims · 127 studies · 29
  unjudged · 0 judgment calls**. Matrix regenerated: **1,740
  cells** (supports 1,733, opposes 7, constrains 0); matrix.json
  SHA-256
  `ab4a4910fa78d4412c51abd1903d0d010a0445d83b31999b8de3b7be149c1d74`.
- Legacy index: folded census **214 entries**.

## Departures (run-defs v3 §7.1)

- The Spec 129 trio (`settling-20261207T234602Z-6ddb87`,
  `settling-20261207T234602Z-1f6c20`,
  `settling-20261207T234603Z-49838e`) departed: three departure
  acts appended to run-index.jsonl naming registration commit
  `5e9fb6e99d0aa10f311208d093982edc444a0463` as
  `superseded_by_commit`, with blob hashes; the three run files
  removed by git rm. Run index: 438 → **447 acts** (5 machinery
  entry/supersede acts, 1 legacy entry act for
  `re_derivations[50]`, 3 departure acts).
- Evidence map regenerated after the departures: **1,866
  elements / 1,740 edges**; falsifier census **1,208 of 1,217**;
  settling runs carried 2; map-data.json SHA-256
  `8c978dc6b9b9243e621ce6f5ecdb775c55429cde12ad3a7f35f5dcb15d46922d`.

## Census pins and test runs

- Census pins updated from the regenerated actuals across five
  backend test files (`test_program_map_conformance.py`,
  `test_spec086_map.py`, `test_spec086_ledger_gate.py`,
  `test_spec095_stage4_instantiation.py`,
  `test_spec095_t403_dashboard.py`) and the two frontend e2e
  count texts (`researcher-dashboard.spec.ts`,
  `system-graph.spec.ts`: "1,210" → "1,217"). The T403 dashboard
  tests were re-pointed from the departed incumbent run to the
  new incumbent `settling-20261209T093809Z-13de17` (assigned 94,
  consistent 94). Iterated in three rounds against the
  regenerated actuals (95/19, then 113/1, then the final study
  count pin); final census run: **114 passed, 0 failed**.
- Full backend suite (CI-shaped invocation: `backend/`,
  `PYTHONPATH=<clone>/backend`, `GLOSSA_DEV_MODE=1`, GPU test
  files ignored as in CI): **3,101 passed, 0 failed, 23 skipped,
  1 deselected** in 598.99s. The Spec 095 T404 flake pair did
  not occur; no rerun was needed.
- Closing ledger gate after the last census edits: **32 PASS /
  0 FAIL / 1 NOT-RUN, RESULT: PASS**.

## Disclosed incidents

- Tower CPU contention from sibling coordinators' suites ran
  concurrently with this cascade; wall-clock figures are not
  performance evidence.
