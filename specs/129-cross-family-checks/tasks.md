# Spec 129 — Tasks

- **T001** — Draft the package: spec.md (objective
  and commission; the objects and pins, including the
  quarantine state and the family supply asymmetry;
  the per-slot priors and their derivation rule;
  rules Q, A, L, B, N; methods M-1, M-2, M-3 with
  their directions; preflights PF-0..PF-3; thresholds
  TH-1..TH-6; sequencing; non-interference; kill
  criteria KC-1..KC-7), claims.md (C129-1..C129-7,
  each with falsifier and does-not-establish line),
  aee-claims.json (the same claims in bundle form),
  plan.md, tasks.md, test-cases.md
  (TC-129-01..TC-129-05).
- **T002** — Implement and execute the registration
  test cases (records/tc129-checks.py): TC-129-01
  package form; TC-129-02 object pin and quarantine
  reproduction over the custody objects; TC-129-03
  prior re-derivation from the pinned Spec 119 grid;
  TC-129-04 decision-point completeness against the
  registered decision table. All four pass before the
  registration commit.
- **T003** — Run the AEE after-plan assessment over
  aee-claims.json and file it at
  records/aee-assessment-2026-12-07.json, byte-identical
  to the generated assessment; disclose the adapter's
  epistemic-ledger behaviour in the cascade record,
  as in Specs 120, 123, 124, and 128.
- **T004** — File records/registration-2026-12-07.md
  (what was registered, what the registration does
  not do, the package, the test-case results, the AEE
  outcome) and the Spec 129 history-ledger entry.
- **T005** — Execute the claims intake
  (C129-1..C129-7) and the full T405 registration
  cascade following the procedure of record (Spec
  113's cascade record; most recent executions Specs
  124 and 128): ledger validation, canonical
  verification, the T405 pair and materialization
  re-executed with the canonical invocations from the
  incumbent records, the Stage 4 comparison re-filed,
  the pin refreshed, departures under run-defs v3
  §7.1, legacy-index completion, taxonomy placement,
  the regenerated layers, census pins updated from
  the regenerated actuals.
- **T006** — Run the local gates over the final
  registration tree: the five census files to green,
  the full backend suite under the CI-shaped
  invocation (the known Spec 095 T404 flake pair may
  be rerun once, disclosed), and the closing ledger
  gate re-run after the last census-pin edits. File
  records/registration-cascade-2026-12-07.md with
  every figure measured in the tree and any incident
  disclosure.
- **T007** — Land the registration by pull request:
  per-job CI read individually (the Shell wrappers
  (macOS) job is read and reported but is not a merge
  gate, per the owner's ruling of 2026-12-07; the
  remaining jobs must be genuinely green; zero-step
  runs are NO VERDICT), merge, branch and worker
  clone deleted in the merge motion, git read-back of
  the landed files, PROGRAM-STATE updated. If
  origin/main moved past the cascade base (PRs #905,
  #908 ahead in merge order), refresh the cascade
  over the new base first and record the refresh.
- **T008** — Execution preflights (execution landing):
  run PF-0..PF-3 exactly as registered in spec.md §8
  and file their outputs in the execution record
  before any scored figure. A method whose preflight
  fails files its design finding and produces no
  scoreable output; the remaining methods proceed on
  their own preflights.
- **T009** — Execution (execution landing): run M-1,
  M-2, and M-3 exactly as registered (spec.md
  §§5–7) over the pinned objects, under the §9 bars
  and streams; file the exhibits (the M-1 hit maps
  and concept mapping table, the M-2 propagation
  results and profiles, the M-3 attribution table and
  ambiguity tally), the execution script and results
  JSON, the disagreement register (D-129-n in
  encounter order), and the outcome record with every
  reading and finding on its face. No bar, stream,
  population, or rule is adjusted under any outcome.
- **T010** — Land the execution by pull request:
  TC-129-05 (execution reproduction) executed, the
  history-ledger entry completed, per-job CI read
  under the same discipline as T007, merge, branch
  and worker clone deleted in the merge motion, git
  read-back, PROGRAM-STATE updated. The study closes
  on this landing.
