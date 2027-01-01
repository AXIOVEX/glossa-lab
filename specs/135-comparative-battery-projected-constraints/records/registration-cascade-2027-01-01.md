# Registration cascade record — Spec 135 (2027-01-01)

Branch `spec/135-comparative-battery` on PR (opened at landing),
base main `774e7d11` (merge of PR #959), registration commit
`ae4ada91`, intake commit `559ea521575aab1fef3d2f6ba1fbdc27fc73cc48`.
Owner commission: Glossa-Lab chat, 2027-01-01 07:07 EST ("Run a
standard set of experiments across all corpus... These should all
tie into the RCPH research (ladder as well) somehow");
mini-server clone processing clearance 2026-12-31 09:37 EST.
Ledger-growth cascade only; anchors unchanged, no reading, tier, or
standing moved. No experiment in the battery was executed by this
registration; the battery freeze is at
records/battery-freeze-2027-01-01.md.

- Intake: 9 appended (C135-1..9), 0 already canonical. Ledger 1,339
  lines / 1,286 claims (1,263 bundle + 23 extracted), falsifiers
  1,277/1,286 (9 pre-existing extracted gaps), canonical
  `2c4490e30490510ba6268e8f70679253c395f90e5f4d59a0e659b7a47d20535f`
  (before intake: 1,330 lines, canonical
  `39f6621a64e175745a8034fe4316825deeb47e582359e68e4cf12ca5b06e76ae`;
  the first 1,330 lines of the grown ledger recompute to the before
  hash, so every pre-existing line stands byte-identical and in
  order). Validate PASS.
- verify-canonicals before pin moves: 6/6. `expectations_changed:
  false`.
- T405 pair verbatim from `run.key.command`, code_version = intake
  commit: incumbent `settling-20270101T123144Z-464ef3`, full-register
  `settling-20270101T123147Z-3eafd0`; both equal to the superseded
  Spec 134 generation in every block except run and pins
  (programmatic diff). Materialization
  `settling-20270101T123154Z-756ec7` (73/286, H003 out of frame).
  Stage 4 comparison re-filed, diff exactly the ledger pin.
- `re_derivations[65]` appended, provenance ledger pin moved,
  anchors pin unchanged; verify-canonicals 6/6 after. Prior trio
  (`settling-20261230T210215Z-7da20e`, `…T210215Z-a6d861`,
  `…T210216Z-25ac52`) departed the store under run-defs v3 §7.1
  (commit `e0f2bc24`), departure acts appended naming that commit
  and each record's blob.
- Legacy index: 1 act (the re_derivations[65] legacy event); folded
  census 274 entries.
- Taxonomy tail: `135-comparative-battery-projected-constraints`,
  Program infrastructure / Governance, lifecycle & generated layers
  (same assignment as Specs 106/108/134).
- Program map 1,286 claims / 136 studies / 29 unjudged / 1 judgment
  call.
- Matrix columns 663 (documents 335, anchors 287, research checks
  31, studies 10), 1,815 cells (1,806 supports / 9 opposes)
  (`fc838861…`; md `74ca567d…`).
- Evidence map 1,949 elements / 1,815 edges (`4bd7afbb…`).
- Census pins updated from actuals in the census test files
  (test_spec086_ledger_gate, test_spec086_map,
  test_program_map_conformance, test_spec095_t403_dashboard,
  test_spec095_stage4_instantiation) and two e2e texts (1,286 claims
  / 1,339 lines / 1,277 falsifiers / 136 studies / Program
  infrastructure 56 / new T405 ids). No freeze or historical pin
  touched.
- Closing gates on this tree: ledger gate `--all` 32 PASS / 0 FAIL /
  1 NOT-RUN, `--regen` 35 PASS / 0 FAIL / 0 NOT-RUN (run under the
  backend dependency environment; a system-python run refuses the
  V3/V5 recomputations for a missing aiosqlite module, an
  environment absence, not a tree failure). Census pins were
  updated from the generated actuals above; the full hosted suite
  is the landing verdict on the PR.

No AEE engine assessment was run in this leg; the bundle claims are
draft and no claim stage was advanced.
