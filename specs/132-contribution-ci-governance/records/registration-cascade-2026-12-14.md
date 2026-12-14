# Registration cascade record — Spec 132 (2026-12-14)

Local branch `spec-132-contribution-ci-governance`, base main
`ac78f5ceffcc8871587317dd44c6e4455a7e5698`, registration commit
`16d0715f69277bc5cec5746c7d80831a1462ef3b`. Local only: no GitHub write,
not landed. Ledger-growth cascade only; anchors unchanged, no reading, tier,
or standing moved.

- Intake: 7 appended (C132-1..7), 0 already canonical. Ledger 1,307 lines /
  1,257 claims (1,234 bundle + 23 extracted; 31 annotation, 19
  reclassification), falsifiers 1,248/1,257 (9 pre-existing extracted gaps),
  canonical `63d6b60f6f2c4af13518b5b42a0b47064c3bc7cd277059d98852557107e9fc05`.
  Validate PASS.
- verify-canonicals before pin moves: 6/6. `expectations_changed: false`.
- T405 pair verbatim from `run.key.command`, code_version = registration
  commit: incumbent `settling-20261214T124851Z-c262d5`, full-register
  `settling-20261214T124851Z-24f3cc`; both equal to the superseded Spec 131
  generation in every block except run and pins (programmatic diff).
  Materialization `settling-20261214T124851Z-69a4f3` (73/286, H003 out of
  frame; assignment-sets diff is exactly the producing run id). Stage 4
  re-filed, diff exactly the ledger pin.
- `re_derivations[56]` appended, provenance ledger pin moved, anchors pin
  unchanged; verify-canonicals 6/6 after. Settling-canonical SHA-256
  `1ab3c07cb441acdeb8f881ed1582288ca0dd9711ef6d985f1da77ba8b69b3828`.
- Legacy index: 1 act (dry run first), folded census 238. Spec 131 trio
  departed under run-defs v3 section 7.1 naming the registration commit;
  run index 501 acts.
- Taxonomy tail: `132-contribution-ci-governance`, Program infrastructure /
  Governance, lifecycle & generated layers.
- Program map 1,257 claims / 133 studies / 29 unjudged / 0 judgment calls
  (`fd87a296753ee833e85bb1325f18f8e74908845c41fff09a7c6094a40667a16b`;
  finds `d16fb3663fa0795545315f25d7a8684e44230a39c8ebcdfdafea5c715933bea9`;
  HTML `a2c02f465b7452e4528d36e6fa2add145b0e0d6b6d038cf07f18d94af548fa9a`).
- Matrix columns 652 (documents 324, anchors 287, research checks 31,
  studies 10), 1,780 cells (1,773 supports / 7 opposes)
  (`fc9ea72f3ebd43df684030f0e28e46a9fe6956fe9816fe9e996de3991ec8a86c`,
  905,513 bytes; md `04317c9c8ff18d18300bfb8d7a0a17965f25491581556bbaf3cbed99b3cad07d`).
- Evidence map 1,909 elements / 1,780 edges
  (`55edf1ee6742235436950eacb851f3781a8790be662378c06a9ec90d3a3e8fde`,
  6,276,021 bytes).
- Census pins updated from actuals in the five census test files and two e2e
  texts (1,257 / 1,307 / 1,248 / 133 / 1,909 / 1,780 / supports 1,773 /
  columns 652 / documents 324 / new T405 id / Program infrastructure 53).
  No freeze or historical pin touched.

No AEE engine assessment was run in this leg; the bundle claims are draft and
the assessment is owed before any landing claim. Lanes are reported in the
implementation record.
