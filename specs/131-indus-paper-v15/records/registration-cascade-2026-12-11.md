# Registration cascade record — Spec 131 (2026-12-11)

Branch `spec-131-indus-paper-v15`, base main
`d71ff600fce46d6ee1e15f55a7a10814778249b2` (re-fetched, unchanged).
Foundation canonical-identity fix `9b157d7d66604873468ed1650e0a4f759c069004`
(its own commit); registration `71561cc460bce471462e620e0e1405ca59edb599`.
Ledger-growth cascade only: anchors unchanged
(`58db9baf65cfd6ea076af862e70d5185e724283812874cd783212ddeb39abbd8`,
287 = 45H/69M/60L/113C, strict 73 = 43H/30M). v15 is prepared,
clean-reviewed, and awaiting owner deposit approval; it is NOT deposited.
v14 remains deposited (DOI 10.5281/zenodo.24656611). No deposit, venue, or
contributor contact in this branch. Landing is by PR on the exact-tree local
verdict (Actions billing-locked, zero steps NO VERDICT; the Actions re-run is
owed as verification debt only and never gates a later merge).

## Cascade, measured

- Intake: 6 appended (C131-1..6), 0 already canonical. Ledger 1,300 lines /
  1,250 claims (1,227 bundle + 23 extracted; 31 annotation, 19
  reclassification), falsifiers 1,241/1,250 (9 pre-existing extracted gaps),
  canonical `3bda08ca68957ac96aa4e5486df878d78c35a69511d3279b4f41f0a70ce57d5b`.
  Validate PASS.
- verify-canonicals before pin moves: 6/6. `expectations_changed: false`.
- T405 pair verbatim from `run.key.command`, code_version = registration
  commit: incumbent `settling-20261211T135605Z-589652`, full-register
  `settling-20261211T135605Z-64da96`; both equal to the superseded Spec 130
  generation in every block except run and pins (programmatic diff).
  Materialization `settling-20261211T135606Z-13a814` (73/286, H003 out of
  frame; assignment-sets diff is exactly the producing run id,
  `8aa75437d0bfd00df1ad5c882807ca11c147bb60715c427364f619c143c2b373`).
  Stage 4 re-filed, diff exactly the ledger pin
  (`668e17633a8a637834a47cd97aea5d6d96773bcb4b017e84dd2f4c39deed488b`).
- `re_derivations[55]` appended, provenance ledger pin moved, anchors pin
  unchanged; verify-canonicals 6/6 after. Settling-canonical
  `da34fd817b7e056d4be030e05de0cba087d574a7a14c4d9c350e055692afc571`.
- Legacy index: 1 act (dry run first). Spec 130 trio departed under
  run-defs v3 section 7.1 naming the registration commit; run index 492.
- Taxonomy tail: `131-indus-paper-v15`, Program infrastructure / Governance,
  lifecycle & generated layers.
- Program map 1,250 claims / 132 studies
  (`b5d1445f3dc0c5af18f4456a2a6808b68389673684954ef4b7586739300ea957`;
  finds `55ef8d384e53a01ab6e38f0cc055df1c6dd604f9a61219562b4d3f359c6b5674`;
  HTML `02bcc4979d7960921552a039e1bf3328cd23ea50e70fd9de525436fe04cdc162`).
- Matrix 1,236 with cell / 14 empty, documents 323, columns 651, 1,773 cells
  (1,766 supports / 7 opposes)
  (`8b3fa77c2c88d72cb33504330ff598207626966bd52e1abd8e1f6733938398ca`, 902,556
  bytes; md `4304804894ddfa39b3f6d16449971ce5fe9688afc7acafa582c226ea21860dcd`).
- Evidence map 1,901 elements / 1,773 edges
  (`f7b0a26695c91747e9fcc1aa21d3fc1791c764b42d3532c47ab3371aa1c919c8`,
  6,247,532 bytes).
- Census pins updated from actuals in the five census test files and two e2e
  texts (1,250 / 1,300 / 1,241 / 132 / 1,901 / 1,773 / supports 1,766 /
  columns 651 / documents 323 / new T405 id). No freeze or historical pin
  touched.

## Foundation fix (prior commit, same branch)

One identity pin site in `release_gate.py` (Spec 130 SHA-256 plus computed
partition) serves the API foundation check, foundation script, data-integrity
audit, and the release gate; stale floors removed, historical/frozen phase
checks untouched. Consequence: any future anchor act updates the pins in the
same act. OpenAlex startup auto-fetch now honours the existing discovery
opt-in. Foundation report regenerated with the gitignored corpus: 37 passed,
0 failed, 10 warnings.

## AEE disclosure

After-plan outcome iterate: 6 claims, 25 failure modes, all below 0.70, 12
residual unknowns (registration record). Wrapper exit 2 on the pre-existing
epistemic-ledger line-17 inconsistency; that ledger unmodified. Not green,
not proof.

Lanes run on the exact final tree and are reported on the landing PR.
Limits carried from Spec 130: Node 22 local vs 24 CI; GPU backend files
ignored as CI; Docker cloud smoke not run (machinery untouched);
Windows/macOS jobs not run on tower.
