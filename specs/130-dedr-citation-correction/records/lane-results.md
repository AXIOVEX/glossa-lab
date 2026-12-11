# Lane results — prepared tree, 2026-12-10 (local only)

Lane 1 targeted: guard + M222 6 passed. Guard fails planted DEDR 5765, tick, and placeholder in executable test, passes named live surfaces. Ledger validate PASS (1,287 lines, unchanged). Ruff clean on changed Python after one import fix. Freeze-gate machinery 25 passed.

Lane 2 full backend CI-shaped (GPU files ignored): 3,089 passed, 16 failed, 23 skipped, 1 deselected. All 16 are program-map/ledger-gate/dashboard census failures caused by Spec 130 existing without taxonomy/claims intake/cascade, which waits on owner canonical-vs-overlay and adjudication rulings. Closing ledger gate: 28 PASS / 4 FAIL / 1 NOT-RUN, the 4 V10 program-map legs for the same reason. No pin was bent to make this green. Boot/smoke beyond the full backend suite not separately run; foundation check not run because this secondary tree is not established as the corpus venue and it writes a report.

Lane 3: NOT RUN on a final ruled tree (frontend Playwright alone, ledger --all/--regen, foundation from corpus venue, public checks remain owed). No node_modules in this tree. Release waits for Lane 3. Actions billing-locked; local verdict only, substitution to be stated on any landing PR, Actions re-run owed.

## Phase 1 execution (2026-12-10)

Owner rulings executed locally: canonical/live delete-only correction
(all live DEDR including census-correct numbers; 74 correct relations
only in the allowlist), 19 rows to R, defective-gate tiers revoked,
strict membership recomputed in one act, audit v2/C091-13, pointers.
Former 94 3E/66I/4R/3P/18U -> 3E/47I/23R/3P/18U; tiers 166H/5M/3L/113C
-> 45H/69M/60L/113C (121 changes); strict 94 -> 73 (43H/30M),
4,881/7,002; Q4 S59/N31/M3/A1. Records: `records/canonical-act.md`,
`canonical-act.json`, `anchor-support-audit-v2.json`,
`phase2-cascade-owed.md`. Claims intake, pin cascade, Lane 3, push/PR/
merge, paper v14: NOT done. T401-T403/T501 remain uncommissioned.
Credit: shivaraj-arch exposed six genuinely wrong upstream numbers in
PR #919; PR not merged and not endorsed.

Phase-1 targeted checks are recorded in the phase-1 report/commit; Lane 2/3 not run in phase 1.

## Phase 2 cascade and lanes (2026-12-10)

Claims intake 7 appended; ledger 1,294 lines / 1,244 claims, canonical
`d252005bfdbf79ae5fa3e8e73314edef34770262ee2ab89f7b3a0055a4d38cce`;
materialization before T405; settling `re_derivations[54]`,
`expectations_changed: true`; regenerated program map/matrix/evidence
map; 29 freeze tests by named drift only; foundation 37/0/10.
Lane 1: 186 passed, 3 skipped, plus TC checks, ledger validate,
verify-canonicals 6/6, freeze machinery 25 passed. Lane 2: full backend
3,107 passed, 23 skipped, 1 deselected, plus boot/smoke. Lane 3 backend:
full backend again on the final tree **3,107 passed, 0 failed, 23 skipped, 1 deselected, 31 warnings**. Ledger gates 32/0/1, regen 35/0/0, contamination PASS;
generators --check MATCH; freeze gate PASS; public checks 5/5;
Playwright 310 passed, 6 skipped. UI removal only, wireframes N/A.
AEE after-plan: outcome iterate (7 claims, 27 failure modes, all below 0.70, 14 residual unknowns), filed byte-identical at records/aee-assessment-2026-12-10.json; wrapper exit 2 on the pre-existing epistemic-ledger line-17 inconsistency, ledger unmodified, disclosed in the cascade record. Landing by PR on the exact-tree local verdict; Actions re-run is verification debt only. Full record:
`records/registration-cascade-2026-12-10.md`.
