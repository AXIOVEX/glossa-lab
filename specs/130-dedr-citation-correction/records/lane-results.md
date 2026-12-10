# Lane results — prepared tree, 2026-12-10 (local only)

Lane 1 targeted: guard + M222 6 passed. Guard fails planted DEDR 5765, tick, and placeholder in executable test, passes named live surfaces. Ledger validate PASS (1,287 lines, unchanged). Ruff clean on changed Python after one import fix. Freeze-gate machinery 25 passed.

Lane 2 full backend CI-shaped (GPU files ignored): 3,089 passed, 16 failed, 23 skipped, 1 deselected. All 16 are program-map/ledger-gate/dashboard census failures caused by Spec 130 existing without taxonomy/claims intake/cascade, which waits on owner canonical-vs-overlay and adjudication rulings. Closing ledger gate: 28 PASS / 4 FAIL / 1 NOT-RUN, the 4 V10 program-map legs for the same reason. No pin was bent to make this green. Boot/smoke beyond the full backend suite not separately run; foundation check not run because this secondary tree is not established as the corpus venue and it writes a report.

Lane 3: NOT RUN on a final ruled tree (frontend Playwright alone, ledger --all/--regen, foundation from corpus venue, public checks remain owed). No node_modules in this tree. Release waits for Lane 3. Actions billing-locked; local verdict only, substitution to be stated on any landing PR, Actions re-run owed.
