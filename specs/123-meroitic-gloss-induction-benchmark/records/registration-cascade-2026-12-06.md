# Spec 123 registration cascade — record

Date: 2026-12-06. Branch: `spec-123-registration`, off
main at `e0d94498` (Merge PR #897). Registration
commit: `19e1bdda0c4feac36034f1129dae972e7d3a390f`.

## Summary

Spec 123, the Meroitic Gloss-Induction Successor
Benchmark (RT-M3), is registered. The registration
fixes the two-stage design (Stage A: the
expressibility audit re-run over the frozen RT-M4
pools and the RT-M1 joined corpus by an independent
adjudicator — coverage C, pool ambiguity, direct-lookup
flags, the genre/stratum adjudication of the 434 NEWLY
ACQUIRED SEALED texts as Stage A scope, and the
eligible-set freeze; Stage B: the blind recovery
benchmark over the frozen eligible set), the four
governing rules (Q source quarantine, A channel
attribution, L LLM contamination, D direct-lookup
exclusion), the detection-rate exhibit with apedemk
and qore carried as CT-uncovered-by-form, the Part V
constraint-based arms test as candidate architecture,
thresholds TH-1..TH-6 as registration decisions, and
kill criteria KC-1..KC-6. Registration only: neither
stage was executed, nothing was adjudicated or scored,
and no standing moved. Stage A and Stage B are tasks
T009 and T010, separate later landings.

## Ground truth

- Commission: the rolling forward plan Phase 2 item 3
  (RT-M3), which Spec 121's history ledger announced
  as following by its own landing; the registration's
  inputs (RT-M4 pools, RT-M1 full join) were built
  under the owner's commission of 2026-12-06
  (Glossa-Lab chat, 2026-12-06 04:42 ET).
- Thresholds TH-1..TH-6 were set at drafting from the
  record: TH-3/TH-4 carry Spec 118's null conventions
  unchanged (label-permutation null 99th percentile,
  B = 999, Δ ≥ 0.05); TH-1/TH-2 are sized from the
  Stage A measurements and the pools' measured
  coverage. No external proposal's numbers were
  adopted. Every threshold is flagged for the owner
  in the landing report.

## Verification at registration

- TC-123-01 package form: PASS (payload exit 0).
- TC-123-02 object pin reproduction: PASS (payload
  exit 0; the freeze rule over the pinned gold lexicon
  returns exactly 40 anchors; the four pool pins
  reproduce with 141 entries and 55 quarantine flags;
  texts-full.csv matches its pin and join-summary.json
  reproduces 651 keys, 434 CANDIDATE_NEW_SEALED,
  18,612 page units).
- TC-123-03 stage and rule form: PASS.
- TC-123-04 consequence and non-interference form:
  PASS.
- AEE assessment (engine `aee`, adapter run_aee.py,
  phase after_plan, input the spec's own
  `aee-claims.json`): outcome **iterate** — 7 claims
  assessed, 32 failure modes, all seven claims
  draft-capped below the 0.70 confidence threshold;
  filed at `records/aee-assessment-2026-12-06.json`,
  byte-identical to the generated assessment
  (2026-12-06T120747Z), whose generated files are
  carried in this package under `.specify/`. The
  adapter wrapper exited 2: the engine's assessment
  completed and filed, but its append to the AEE
  epistemic ledger was refused on the pre-existing
  inconsistency in that ledger (the file is
  unmodified by this cascade, and no spec-local
  epistemic-ledger files are carried). The wrapper's
  exit is not the assessment's verdict. The tower's
  `aee` launcher carries a stale interpreter path
  from a retired venv location; the assessment ran
  through a shim invoking the same installed `aee`
  package from the current venv, with no package
  content altered.

## Cascade figures (measured at execution)

- Baseline: ledger 1,239 lines / 1,189 claims,
  canonical SHA-256
  `7a75932e4ff26ba31e3e06902ae1da0d0624696a807a60fe1654cc4c365968ee`.
- Intake (`import_bundle.py --spec
  specs/123-meroitic-gloss-induction-benchmark
  --date 2026-12-06`): **7 appended, 0 already
  canonical, 7 propositions.** Ledger 1,239 →
  **1,246 lines**; `validate_ledger.py` PASS —
  1,196 claims (bundle 1,173, extracted 23);
  falsifier coverage 1,187 of 1,196 (the 9 gaps are
  the pre-existing extracted-population gaps; all
  seven new claims carry falsifiers). Canonical hash
  of the grown ledger:
  `6ba09ea90c731fefa576750550fa8a8e27447a206dbca1725bfd1ff66f9cca29`.
- `verify-canonicals` over the grown build, before
  the pin moved: **6/6 PASS**.
- T405 pair re-executed with the canonical
  invocations taken verbatim from the incumbent
  records' `run.key.command`: incumbent
  `settling-20261206T120950Z-e3a3ba`, full-register
  `settling-20261206T120950Z-994641`. Both result
  blocks are equal to the superseded generation's
  (`settling-20261206T040339Z-3bcd54`,
  `settling-20261206T040340Z-1a56bd`) in every block
  except `run` and `pins`.
- Stage 4 dual-run comparison re-filed at
  `specs/086-winning-combination-adoption/records/stage-4-dual-run-comparison.json`;
  its diff is exactly the ledger pin (sha256 + lines).
- Materialization re-run
  `settling-20261206T121051Z-fcf398`: the assignment
  sets are unchanged (incumbent 94 assignments,
  full-register 286, H003 out of frame).
- Pin refreshed at **re_derivations[47]** of
  `glossa-indus/ledger/settling-canonical.json`;
  `provenance.ledger` moved in the same motion
  (1,239 → 1,246 lines; expectations_changed false).
- Legacy-index completion pass: 1 act appended (the
  legacy entry act for re-derivation [47]); folded
  census 202 entries.
- Taxonomy: Spec 123 placed in
  `program-map-taxonomy.json` under Program
  infrastructure / Governance, lifecycle & generated
  layers, appended after Spec 119's entry, following
  the pattern of every recent registration (Specs
  116–122).
- Program map regenerated: 1,196 claims · 124
  studies · 29 unjudged · 0 judgment calls.
- Matrix regenerated: 1,719 cells (`matrix.json`
  SHA-256
  `4bd980824997f7e711c45e30266f26462108ad00aaa2cf88be26694ec84907c0`).
- Evidence map regenerated: 1,845 elements, 1,719
  edges, falsifier census 1,187 of 1,196, settling
  runs carried 2 (`map-data.json` SHA-256
  `5abf77e9b6f13f04027030182c7213ba4e620a484473ba88e9d7208a64947ac8`).
- Departures (this cascade commit): the superseded
  generation's three run records depart the store,
  each with its departure act in
  `glossa-indus/ledger/runs/run-index.jsonl` carrying
  blob hashes and the registration commit `19e1bdda`
  as `superseded_by_commit`, under run-defs v3 §7.1:
  `settling-20261206T040339Z-3bcd54`,
  `settling-20261206T040340Z-1a56bd`,
  `settling-20261206T040340Z-b29819`.
- Census pins updated from the regenerated actuals
  in `backend/tests/test_program_map_conformance.py`,
  `backend/tests/test_spec086_map.py`,
  `backend/tests/test_spec086_ledger_gate.py`,
  `backend/tests/test_spec095_stage4_instantiation.py`,
  `backend/tests/test_spec095_t403_dashboard.py`
  (including the T405 run of record, now
  `settling-20261206T120950Z-e3a3ba`) and the frontend
  e2e census texts (1,196). The five census files
  under the CI-parity venv: first run 95 passed / 19
  failed, every failure a census literal of the kinds
  above; second run 112 passed / 2 failed (the
  by-class open count and the map element total);
  the corrected files pass in full on the final tree
  (114 passed).
- Full backend suite over the final tree: 3,112
  passed / 2 failed, the 2 failures being exactly
  the known Spec 095 T404 flake pair
  (`test_unregistered_pipeline_job_stays_pending_and_pausable`,
  `test_undispatchable_head_does_not_starve_queue`),
  which passed on the single disclosed rerun (2
  passed); 30 skipped, 1 deselected.
- Closing ledger gate over the final tree
  (`check_ledger_gate.py`): **32 PASS / 0 FAIL /
  1 NOT-RUN — RESULT: PASS**, re-run after the last
  census-pin edits so the published bytes are the
  gated bytes.

## Serialization note

This cascade executed once, in its own clone
(`leg-rtm3-successor-2026-12-06` under the glossa
worktree root on tower-compute), over main at
`e0d94498` throughout; the standing clone
`round-s-tooling-fix-20261129` was read, never
modified. One execution incident is disclosed: the
first Stage 4 comparison invocation named the run
records without their store paths and failed before
writing; the comparison file was restored from HEAD
and the comparison re-executed with the store paths,
producing exactly the ledger-pin diff recorded above.
No duplicate run exists.

*Filed by an AI agent (Muse, via Muse) at the
direction of Tristen Pierson, per constitution sec. VI.*
