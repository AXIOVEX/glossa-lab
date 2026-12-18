# Spec 133 landing lanes — 2026-12-18

Exact tree: HEAD `2b769e63571833bed2ee8717ff1bcc822aa0c731`
(cascade commit on registration `2ebbc33f` on contributor commit
`0ec5fddc`), base main `22dcaf87580d35b8c9ffae093efff21c94777e2f`
verified live and unchanged. All runs local on tower-compute in the
glossa-ci venv; in-tree test regenerations were restored before the
tree was read back clean.

## Lane 2

- Full backend suite (CI shape: `pytest tests/ --tb=short -q`,
  PYTHONPATH=backend, GLOSSA_DEV_MODE=1): **3,156 passed, 30 skipped,
  1 deselected**, exit 0.
- Boot gate: uvicorn boot of this tree's backend, `/api/v1/health`
  returned the exact six-key identity (status healthy, component
  glossa-lab-backend, auth token).
- Smoke: Spec 133 test file and the governance subset are inside the
  full suite and pass (subset counted separately under Lane 3).

## Lane 3

- Full backend suite, second run on the same exact tree: **3,156
  passed, 30 skipped, 1 deselected**, exit 0.
- Ledger gate: `--all` 32 PASS / 0 FAIL / 1 NOT-RUN; `--regen`
  35 PASS / 0 FAIL / 0 NOT-RUN.
- Freeze gate: machinery tests 25 passed; `check_freeze_gate.py
  --all` PASS.
- Governance subset (Spec 133 test + Spec 132 change-gate and
  gitlink tests + governance lint): 29 passed.
- Change gate against main on the final tree: PASS (governing:
  133-kannada-cognate-strict5).
- Playwright alone, against a throwaway token-auth backend on this
  tree serving this tree's built frontend: **310 passed, 6 skipped,
  0 failed**, exit 0. A first run against an auth-off backend failed
  2 jobs.spec.ts cases; both pass 12/12 under the CI-shaped
  token-auth backend, and the full token-auth run is the verdict of
  record. The two updated e2e census texts (1,262 claims) pass.
- Previously failing hosted families all pass on this tree:
  test_spec086_ledger_gate.py, test_program_map_conformance.py,
  test_spec086_map.py, test_spec086_ledger_migration.py,
  test_spec095_t403_dashboard.py, test_spec095_stage4_instantiation.py
  (combined closing run: all passed after the census pins landed).

Not run locally: Docker cloud smoke, Windows/macOS shell wrappers
(hosted CI ran those green on the bundle tree in run 50295299758;
they are unaffected by the cascade's generated layers). No AEE
assessment was run in this leg; the after-plan outcome stands at
iterate and no claim stage was advanced.
