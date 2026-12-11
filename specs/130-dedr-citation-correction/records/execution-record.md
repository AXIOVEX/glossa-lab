# Prepared execution record

Before/after SHA-256:

- `README.md` 93a662cba8f9e9924a8743163356364ffae0c207a9815d882bbd752e625bf6d1 -> 171145c5116f9d6f710766392cca639470057435e62d9714b1695c52ab924402
- `research/indus/README.md` bc0f2615368022c87d54f6a8a08bfa5085d9fe376b0c9961094c0652445df9c9 -> 8062d8ea00d50d72710f6b1d0e61d14cbbfd48244ad9d79006bac8f93b6b086d
- `research/indus/anchor_table.csv` ddc3f9b2fe87d85868f7713d2a0d531c32f7993d65f8182934a070fd20a534e0 -> c366e24717075976aa8bcd136a431bfe0175ca3603b23387a2bc3f98c966fa13
- `research/indus/anchor_table.json` 47f417c5650761f283e0dcf9162fecb9f2bc2452875404747f5ed088fb93358c -> 104a7c1073bd52fa3535114d084036450ff1dd650884a9b600ff858703a9b137
- `research/indus/indus-anchor-model/data/public/anchor_table_397.csv` ddc3f9b2fe87d85868f7713d2a0d531c32f7993d65f8182934a070fd20a534e0 -> c366e24717075976aa8bcd136a431bfe0175ca3603b23387a2bc3f98c966fa13
- `backend/scripts/foundation_check.py` 47647606b6f8ac3650c780a9aea73c3af55c913e6638c2d8ff5bc1c3dbdc830c -> b5b0f806a9fd669886e04e02612be4d2b0d5c1b59d1578b319a65e45a05fa52d
- `backend/glossa_lab/api/signs.py` b1e10bb786777acb85ff9df4784c0702dd368cba7336ebe4d35b32958afb8c49 -> bf7c936bafd9e41ef29b062eefe711767d1e950cafc31081c3ba5c6f92fe6fff
- `frontend/src/components/SignsView.tsx` dfb93cbfadbee09c998ad478bbb11be9a856362378feb020f25a3985bff67518 -> 36472aa0112c9950154b2dac6fe087ba88b2a4c0b261111ad7509fa791141288
- `CITATIONS.md` 23ab41dd5fede80a95c9cb6964949c85498d6be5a56178dd204199b641681f04 -> e37385dcda2c762110714c7271db467edd3131e98babe497844793bfb1308925
- `research/indus/DATA_LICENSES.md` 4c36c20c777d54e1bc26956da2d6d6bee8c092e348e96692088bd084523f29ff -> aa09c1894dd60814066391a718f9e15925b6e2a8739fac15da17d07f1bb18823
- `ATTRIBUTION.md` 6aa2cff1e8e9ff838e40219669f6e0bf512bab52f5df6ce489cc4e6658ed6c12 -> 6aa2cff1e8e9ff838e40219669f6e0bf512bab52f5df6ce489cc4e6658ed6c12

Allowlist relations: 74. No canonical anchors, historical, deposit, ledger or pin change. Local-CI substitution must be stated on any landing PR; Actions billing-locked, re-run owed.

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
