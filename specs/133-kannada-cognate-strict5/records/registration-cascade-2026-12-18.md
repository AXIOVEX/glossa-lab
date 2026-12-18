# Registration cascade record — Spec 133 (2026-12-18)

Branch `spec-133-kannada-strict5` on PR #925, base main
`22dcaf87580d35b8c9ffae093efff21c94777e2f` (verified live, unchanged at
this leg), registration commit
`2ebbc33f0da984697462b1c1f1d6cadf31efdfe5`, pushed PR head at cascade
start `661172c2171f06983ff9ee67ad497a15098887ae`. Owner approvals:
2026-12-18 07:14 EST prep clearance, 09:07 EST approval of this leg's
scope, and 09:16 EST per-instance clearance, exact words: "Process the
Spec 133 worktree for the intake, cascade, and lanes leg
(recommended)". Ledger-growth cascade only; anchors unchanged, no
reading, tier, or standing moved.

- Intake: 5 appended (C133-1..5), 0 already canonical. Ledger 1,312
  lines / 1,262 claims (1,239 bundle + 23 extracted; 31 annotation, 19
  reclassification), falsifiers 1,253/1,262 (9 pre-existing extracted
  gaps), canonical
  `63ef5b8bcfdebc875f478e941c13ef9b2f4f8707f84b04c6ee15c918b9e1259f`.
  Validate PASS.
- verify-canonicals before pin moves: 6/6. `expectations_changed:
  false`.
- T405 pair verbatim from `run.key.command`: incumbent
  `settling-20261218T142028Z-b9f407`, full-register
  `settling-20261218T142029Z-062fff`; both equal to the superseded
  Spec 132 generation in every block except run and pins
  (programmatic diff). Their code_version names the executed tree's
  HEAD, `661172c2171f06983ff9ee67ad497a15098887ae`, the pushed PR head
  containing the registration commit. Materialization
  `settling-20261218T142035Z-389519` (73/286, H003 out of frame;
  assignment-sets diff is exactly the producing run id). Stage 4
  comparison re-filed, diff exactly the ledger pin.
- `re_derivations[57]` appended, provenance ledger pin moved, anchors
  pin unchanged; verify-canonicals 6/6 after. Settling-canonical
  SHA-256
  `cc18533752f4d9da833919b909ea04f6cac582ef5139d400ee70e1e3d0865059`.
- Legacy index: 1 act; folded census 242. Spec 132 trio departed
  under run-defs v3 section 7.1 naming the registration commit;
  run index 510 acts.
- Taxonomy tail: `133-kannada-cognate-strict5`, Program
  infrastructure / Governance, lifecycle & generated layers.
- Program map 1,262 claims / 134 studies / 29 unjudged / 0 judgment
  calls (`f86d9154c4d6904f13cce88ce9e67093c4b3a58ef57e62e075cbea2970b1cdf3`;
  finds `f5971627776bae875e11be631a2a903198b1e62d687369bf7376d35bb2f1cf40`;
  HTML `4663a318912958c47fd69ab4a37df904271b42c844424251cb03deb5fcdd91aa`).
- Matrix columns 653 (documents 325, anchors 287, research checks
  31, studies 10), 1,785 cells (1,778 supports / 7 opposes)
  (`fefa3c9f879324786e1f0d65c393337da0f0f246a3a5d2e0e245385584cecc93`,
  907,601 bytes; md `3e5dab0e810fa62de0f20e596c1bc413adf9dac3199fbf306cce2c6c3931a9e2`).
- Evidence map 1,915 elements / 1,785 edges
  (`9ffa4b0c7e0a013bec8600b14a693ad2bd518ed0dddc73ffccc7833a4f541727`,
  6,297,097 bytes).
- Census pins updated from actuals in the five census test files and
  two e2e texts (1,262 / 1,312 / 1,253 / 134 / 1,915 / 1,785 /
  supports 1,778 / columns 653 / documents 325 / new T405 ids /
  Program infrastructure 54; map header draft count 1,238). No freeze
  or historical pin touched.
- Closing gates: ledger gate `--all` 32 PASS / 0 FAIL / 1 NOT-RUN,
  `--regen` 35 PASS / 0 FAIL / 0 NOT-RUN. The previously failing
  hosted families (program-map conformance, Spec 086 ledger gate,
  ledger migration reconciliation, Spec 095 dashboard census) pass
  on this tree; exact counts are in the landing lanes record.

No AEE engine assessment was run in this leg; the bundle's after-plan
outcome stands at iterate and no claim stage was advanced.
