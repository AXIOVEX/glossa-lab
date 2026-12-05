# Spec 119 — Tasks

- **T001** — Author the package (spec.md, claims.md,
  plan.md, tasks.md, test-cases.md, aee-claims.json):
  the question, the frozen machinery and pins, the
  (k, r) injection parameterisation, the grid, the
  replicate protocol and derived seeds, the outputs,
  the two-question decision frame, the falsifiers,
  the kill criteria.
- **T002** — Run the AEE assessment; file it at
  records/aee-assessment-2026-12-04.json.
- **T003** — Execute TC-119-01 (package form),
  TC-119-02 (machinery and pins form), TC-119-03
  (injection construction), TC-119-04 (grid and
  decision-frame form), and TC-119-05
  (non-interference) over the package and the pins.
  TC-119-03 runs on tower-compute against the frozen
  machinery in custody; the rest run over the package.
- **T004** — Place Spec 119 in the program-map
  taxonomy (the placement the taxonomy's structure
  dictates for a registered Meroitic study; record
  the choice in the cascade record).
- **T005** — Intake C119-1..C119-7 through the
  sanctioned importer (tools/ledger/import_bundle.py
  over aee-claims.json); validate_ledger PASS.
- **T006** — Execute the full registration cascade
  (verify-canonicals before the pin moves; the T405
  pair re-executed with the canonical invocations;
  pin refreshed as the next re_derivations entry;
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
- **T007** — File records/registration-2026-12-04.md
  and records/registration-cascade-2026-12-04.md
  (the cascade record carries the figures measured
  at execution), and the Spec 119 history-ledger
  entry.
- **T008** — Land the registration by pull request:
  CI 10/10 genuine per job (the known Spec 095 T404
  flake pair may be rerun once, disclosed; zero-step
  CI is NO VERDICT), merge, branch deleted in the
  merge motion, git read-back of the landed files.
- **T009** — Execution landing, in a follow-up
  worktree off the merged registration, exactly as
  registered and nothing redesigned mid-flight: the
  §6 reproduction gate (KC-1/KC-3 checks first); the
  TC-119-03 construction verification re-run as the
  grid's preflight (KC-2); the 30-cell grid on
  tower-compute (500 replicates per cell, the frozen
  `perm_p` per replicate at B = 10,000, the derived
  seeds of §5); the per-replicate outcome JSON; the
  outcome record with per-cell P(pass) and
  P(S ≤ S_obs), the two questions answered in their
  own terms under §6, and the audit's verdict on
  what the frozen test could and could not have
  detected; the history-ledger completion; land by
  pull request under the same CI discipline. If a
  kill criterion engages, file the outcome as killed
  under the engaging criterion and stop.
