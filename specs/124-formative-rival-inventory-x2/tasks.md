# Spec 124 — Tasks

- **T001** — Author the package (spec.md, claims.md,
  plan.md, tasks.md, test-cases.md, aee-claims.json):
  the inventory and its clauses, the gap, the
  measurement basis, the X2 design with the audit
  answers, the reporting duties, the kill criteria.
- **T002** — Build the control inventory from the
  pinned gold files (records/build_inventory.py over
  custody at the post-audit pins) and file it
  (records/control-inventory-2026-12-07.md and .json):
  every gold entry accounted for; the two-pass review
  with disagreements D-124-1…D-124-11 on the record;
  gap G-124-1 filed with its closers.
- **T003** — Run the AEE assessment; file it at
  records/aee-assessment-2026-12-07.json.
- **T004** — Execute TC-124-01 (package form),
  TC-124-02 (inventory reproduction), TC-124-03
  (estimator correctness), TC-124-04 (decision-point
  completeness) over the package and the inventory.
- **T005** — Place Spec 124 in the program-map
  taxonomy (the placement the taxonomy's structure
  dictates for the successor of Spec 120; record the
  choice in the cascade record).
- **T006** — Intake C124-1..C124-6 through the
  sanctioned importer (tools/ledger/import_bundle.py
  over aee-claims.json); validate_ledger PASS.
- **T007** — Execute the full registration cascade
  (verify-canonicals before the pin moves; the T405
  pair re-executed with the canonical invocations;
  pin refreshed at the next re_derivations index;
  matrix, evidence map, and program map regenerated;
  superseded settling generation departed under
  run-defs v3 §7.1 with its departure acts;
  legacy-index completion pass; census pins updated
  from the regenerated actuals, including the
  frontend e2e census texts; ledger gate over the
  final tree), following the Spec 113 registration
  cascade record
  (specs/113-meroitic-reading-program/records/registration-cascade-2026-11-28.md)
  as the procedure of record.
- **T008** — File records/registration-2026-12-07.md
  and records/registration-cascade-2026-12-07.md
  (the cascade record carries the figures measured
  at execution and any incident disclosure), and the
  Spec 124 history-ledger entry.
- **T009** — Land the registration by pull request:
  CI 10/10 genuine per job (the known Spec 095 T404
  flake pair may be rerun once, disclosed; zero-step
  CI is NO VERDICT), merge, branch and worker clone
  deleted in the merge motion, git read-back of the
  landed files. PROGRAM-STATE is updated by the
  commissioning session's completion record for this
  workstream.
- **T010** — Gap-closure amendment (conditional): on
  a G-124-1 closer landing (gold-file amendment under
  the custody discipline), rebuild and re-file the
  inventory by amendment, re-execute TC-124-02, and
  restate the KC-1 gate state on the record. No
  other part of the registration changes.
- **T011** — Execution landing (follow-up PR, only
  after KC-1 clears): the X2 test exactly as
  registered (templates from the counted inventory,
  §5 self-check, candidates scored on held, the
  pinned null, the outcome record discharging
  RD-1..RD-6 item by item); execute TC-124-05
  (execution reproduction); land by pull request
  under the same CI discipline; the study's
  history-ledger entry completed. No bar, estimator,
  order, stream or rule is adjusted, and no tier-2
  or excluded entry is fitted, under any outcome.
