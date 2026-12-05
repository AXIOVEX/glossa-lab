# Spec 120 — Tasks

- **T001** — Build the control inventory on
  tower-compute from the gold lexicon and gold
  morphology of record: at least 10 lexical and at
  least 10 formative controls, per-control provenance,
  corpus profiles on the corrected basis (spec.md §3).
- **T002** — Run the two-pass category review; register
  every disagreement (D-1…D-10) in the inventory; file
  the inventory as records/control-inventory-2026-12-04
  .md + .json.
- **T003** — Author the package (spec.md, claims.md,
  plan.md, tasks.md, test-cases.md, aee-claims.json):
  the corrected basis, the five-rival competing-model
  test with its frozen bar, the self-check, the kill
  criteria, the consequence path.
- **T004** — Execute TC-120-01…TC-120-05 over the
  package and inventory (records/tc120-checks.py,
  payload exit 0); file the registration record.
- **T005** — Land the registration by pull request:
  CI 10/10 genuine per job, merge, branch deleted in
  the merge motion, clone left on main clean.
- **T006** — Execution landing, in a follow-up PR off
  the merged registration: run the §5 self-check, then
  score the six candidates exactly as spec.md §4
  registers (tower-compute, detached, progress files);
  file the execution script, results JSON, and outcome
  record with the §7 consequence statement. No bar,
  seed, model form, or measurement-set change is
  permitted in this landing; a defect in the
  registration is corrected by amendment on the record
  before execution, never silently at execution.
