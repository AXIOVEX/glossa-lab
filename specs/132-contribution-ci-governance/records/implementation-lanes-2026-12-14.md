# Spec 132 implementation and lanes — 2026-12-14

Local branch only, not pushed, no pull request, not landed. Commits:
registration `16d0715f69277bc5cec5746c7d80831a1462ef3b`, cascade
`3ffa36bb4aadaa264d492222fe037467574f8b5e`, implementation
`d2962da261670b62d6fcdfebeb6a708e1228d3b9`. Lanes below ran on the
implementation tree; this record is the following commit.

- Lane 1 targeted: `backend/tests/test_spec132_change_gate.py` 13 passed,
  1 warning; ruff clean on the gate and its tests; CI YAML parses with
  `contents: read` and 9 jobs; the gate over base
  `ac78f5ceffcc8871587317dd44c6e4455a7e5698` to head passes, governing
  bundle 132. Census files first ran 95 passed / 19 failed before pin updates,
  every failure a census pin; pins moved from regenerated actuals and the
  full suite below carries them green.
- Lane 2: a first full backend run concurrent with Playwright returned
  3,049 passed, 7 failed, 11 errors, 87 skipped, because the live backend's
  sweep rewrote extracted-claim files mid-suite (settling source verification
  refused the mutated tree, correctly). That run is disclosed, not used.
  Ledger gate `--all` 32 PASS / 0 FAIL / 1 NOT-RUN.
- Lane 3, clean tree, nothing concurrent: full backend CI-shaped (GPU files
  ignored as in CI) 3,131 passed, 23 skipped, 1 deselected, 31 warnings.
  Ledger `--regen` 35 PASS / 0 FAIL / 0 NOT-RUN; contamination 1,307
  presentations, 0 flags, PASS. Freeze machinery 25 passed, freeze `--all`
  PASS (Specs 075-078). Indus public validation: all checks passed or
  skipped. Playwright (Node 22 local vs 24 CI, backend on 8017 because tower
  8001 carries another backend): 300 passed, 6 skipped, 10 failed. All 10
  failures are the two spec files that hardcode `http://localhost:8001`
  (`dashboard-actions`, `projects-goals`) hitting that other backend and
  receiving 401; the census e2e texts passed. Not a clean Playwright verdict
  and not claimed as one.
- Not run: Docker cloud smoke, Windows/macOS shell jobs, hosted Actions
  (billing-locked; re-run is verification debt), AEE engine assessment
  (bundle claims draft). Branch protection and required checks not verified.

Test side effects (frontend dist rebuild, sweep and report files) were
restored; the tree was clean before this record.
