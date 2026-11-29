# Spec 114 — Tasks

- **T001** — Author the package (spec.md, claims.md,
  plan.md, tasks.md, test-cases.md, aee-claims.json)
  implementing the Q-M-2 successor direction, with
  the design developed and fixture-validated ahead
  of the freeze (development drivers and their
  measurements filed with the registration record).
- **T002** — Run the AEE assessment; file it at
  records/aee-assessment-2026-11-28.json.
- **T003** — Execute TC-114-01 (package form),
  TC-114-02 (corpus pins), and TC-114-03
  (ground-truth byte-identity) over the package.
- **T004** — Place Spec 114 in the program-map
  taxonomy alongside Specs 109, 112, and 113
  (Program infrastructure / Governance, lifecycle &
  generated layers — the placement those
  registrations used; if the taxonomy offers a
  Meroitic-study placement of the same family, use
  it and record the choice in the cascade record).
- **T005** — Intake C114-1..C114-7 through the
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
  cascade record as the procedure of record.
- **T007** — File records/registration-2026-11-28.md
  and records/registration-cascade-2026-11-28.md
  (the cascade record carries the figures measured
  at execution and the serialization disclosure),
  and the Spec 114 history-ledger entry.
- **T008** — Land the registration by pull request:
  CI 10/10 genuine per job (the known Spec 095 T404
  flake pair may be rerun once, disclosed; zero-step
  CI is NO VERDICT), merge, branch deleted in the
  merge motion, git-blobs read-back of the landed
  files, PROGRAM-STATE updated in the same motion.
- **T101 (execution landing)** — Commit the frozen
  harness and verifier under records/ and file
  records/execution-freeze-2026-11-28.md (hashes,
  design constants, pins) before any computation.
- **T102 (execution landing)** — Run the fixture
  proofs; file records/fixture-output.json. Any
  gated proof failing closes the study at the
  fixture gate (KC-1) and T103 does not run.
- **T103 (execution landing)** — Run the preflight
  once; run the independent verifier (TC-114-05);
  file records/preflight-output.json,
  records/verify-output.json, and the verdict
  record records/preflight-2026-11-28.md with the
  figures verbatim against the floors.
- **T104 (execution landing, only on PASS IN FULL)**
  — Run the induction; file its outputs to custody
  and the close record records/close-2026-11-28.md.
  On any failure, the close record files the
  closure instead and no induction runs.
- **T105 (execution landing)** — Land by pull
  request under the same discipline as T008;
  PROGRAM-STATE updated with the verdict figures
  in the same motion.
