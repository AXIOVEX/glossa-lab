# Registration cascade record — Spec 134 (2026-12-30)

Branch `spec/134-deep-language-atlas` on PR #956, base main
`9580759c6d3dc3f45a45441879ede6a1bffa086e`, registration (intake) commit
`88e243af9907a141f364946517b9946f79b3934f`. Owner commission: Glossa-Lab
chat, 2026-12-30 15:34 EST (deep language research / language atlas);
tower-processing clearance 2026-12-30 09:09 EST. Ledger-growth cascade
only; anchors unchanged, no reading, tier, or standing moved. The Phase 1
graph build itself appended nothing to the ledger.

- Intake: 5 appended (C134-1..5), 0 already canonical. Ledger 1,330
  lines / 1,277 claims (1,254 bundle + 23 extracted), falsifiers
  1,268/1,277 (9 pre-existing extracted gaps), canonical
  `39f6621a64e175745a8034fe4316825deeb47e582359e68e4cf12ca5b06e76ae`.
  Validate PASS.
- verify-canonicals before pin moves: 6/6. `expectations_changed: false`.
- T405 pair verbatim from `run.key.command`, code_version = intake
  commit: incumbent `settling-20261230T210215Z-7da20e`, full-register
  `settling-20261230T210215Z-a6d861`; both equal to the superseded R-6
  generation in every block except run and pins (programmatic diff).
  Materialization `settling-20261230T210216Z-25ac52` (73/286, H003 out of
  frame). Stage 4 comparison re-filed, diff exactly the ledger pin.
- `re_derivations[64]` appended, provenance ledger pin moved, anchors
  pin unchanged; verify-canonicals 6/6 after. Prior trio
  (`…145917Z-83a5a3`, `…145918Z-b16ea0`, `…145918Z-fa9f11`) departed the
  store under run-defs v3 §7.1 (commit `33985eff…`), departure acts
  appended naming that commit and each record's blob.
- Legacy index: 1 act (the re_derivations[64] legacy event); folded
  census 270 entries.
- Taxonomy tail: `134-deep-language-atlas-crosslinks`, Program
  infrastructure / Governance, lifecycle & generated layers (same
  assignment as Specs 106/108).
- Program map 1,277 claims / 135 studies / 29 unjudged / 1 judgment call.
- Matrix columns 662 (documents 334, anchors 287, research checks 31,
  studies 10), 1,806 cells (1,797 supports / 9 opposes)
  (`b918f90f…`; md `1d12763d…`).
- Evidence map 1,939 elements / 1,806 edges (`cad96327…`).
- Census pins updated from actuals in the census test files
  (test_spec086_ledger_gate, test_spec086_map,
  test_program_map_conformance, test_spec095_t403_dashboard,
  test_spec095_stage4_instantiation) and two e2e texts (1,277 claims /
  1,330 lines / 1,268 falsifiers / 135 studies / Program infrastructure
  55 / new T405 ids). No freeze or historical pin touched.
- Closing gates on this tree: ledger gate `--all` 32 PASS / 0 FAIL /
  1 NOT-RUN, `--regen` 35 PASS / 0 FAIL / 0 NOT-RUN. Scoped suites
  (the six census/gate/map/dashboard families): 100 passed on the final
  tree after the last pin updates; the full hosted suite is the landing
  verdict on PR #956.

No AEE engine assessment was run in this leg; the bundle claims are
draft and no claim stage was advanced.
