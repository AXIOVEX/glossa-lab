# Spec 131 registration record (2026-12-11, uncommitted)

v15 is prepared, clean-reviewed, and awaiting owner deposit approval; it is NOT deposited. v14 remains the deposited version (DOI 10.5281/zenodo.24656611).

Base d71ff600fce46d6ee1e15f55a7a10814778249b2, clean at start, specs through 130. Byte-identical PDF 511ac65699def7d511c056a9eb199ea19b4ed18f7f6878f0033ea1bf745bf855, source e5b9f619b68ae2a1d4d4cfc3b2e58d259a0dfd444183e24608f062095bff63d9, note c104508de4a78ea2d38126db9cad67ff83936f3675a92709b9b621f107989c5e. Ledger before: 1,294 lines / 1,244 claims (bundle 1,221, extracted 23), validate PASS. Intake/cascade NOT run: convention requires an authorized registration commit first (settling code_version is HEAD; departures must name that commit; base does not contain Spec 131). No foundation edit. Test and AEE results appended below after execution.

## Results

- AEE after-plan (shim to glossa-ci venv aee, stale tower launcher): outcome **iterate**, 6 claims, 25 failure modes, all 6 below 0.70, 12 residual unknowns, shared evidence noted. Filed byte-identical `records/aee-assessment-2026-12-11.json` SHA-256 `e63c327533554c2b34e324181a8cd4673e99ce72b10e13b9b8f928650e8e3697`; generated `.specify/` files `aee-after_plan-20261211T135306Z.json` carried as in Spec 130. Wrapper exit 2 on pre-existing epistemic-ledger line-17 inconsistency; that ledger unmodified. Not a green assessment and not proof.
- Targeted: `tc131-checks.py` ALL PASS; pytest Spec 131 (6) + Spec 130 guard/counts (3) = **9 passed**. Ruff clean on Spec 131 Python after import-format fix. Ledger validate PASS unchanged (1,294/1,244) because intake is gated above.
- `.gitignore` gains the v15 canonical-PDF exception (PDF policy otherwise hides it). Living `AGENTS.md`/`PREPRINT_VERSIONING.md` carry Spec 131 status banners; older v8 fields explicitly historical.
- Parallel worker files in the shared tree were left untouched (foundation/scheduler/main/release_gate/audit scripts and its test at last check). Full lanes not run.
- Owed in order: authorized registration commit including settled parallel work, ledger intake (expect 6 claims only if no collision; report actuals), full cascade/pins/gates, Lane 2/3, landing, separate deposit approval.
