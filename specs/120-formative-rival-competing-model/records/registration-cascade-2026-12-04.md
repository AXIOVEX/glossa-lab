# Spec 120 registration cascade — record

Date: 2026-12-04 (execution 2026-12-05 00:xx–01:xx ET,
tower-compute). Branch: `spec-120-registration-2026-12-04`,
off main at `7612c279` (PR #894 merge). Registration
commit: `929050676cd01d2917bc506a5809900138785725`.

## Summary

Spec 120 is registered with its full cascade: the six
claims (C120-1..C120-6) intaken into the canonical
ledger, the settling canonical pin refreshed at
re_derivations[44], the generated layers regenerated,
the superseded settling generation departed under
run-defs v3 §7.1, and every census pin updated from the
regenerated actuals. The AEE assessment (engine `aee`,
adapter run_aee.py, phase after_plan, over the spec's
aee-claims.json) returned outcome **iterate** — 6 claims
assessed, 27 failure modes, all six draft-capped below
the 0.70 threshold — filed at
`records/aee-assessment-2026-12-04.json`; the adapter
wrapper exited 1 on its evaluator step while the
engine's assessment completed and filed (the Spec 117
pattern; the wrapper's exit is not the assessment's
verdict). TC-120-01…05 all PASS (payload exit 0).

## Cascade figures (measured at execution)

- Baseline: ledger 1,219 lines, canonical SHA-256
  `fe44e4c1fd3e7c1fc99917bec369ae540f8f8b6bffb7fb798f39ad0e140b2338`.
- Intake (`import_bundle.py --spec
  specs/120-formative-rival-competing-model --date
  2026-12-04`): **6 appended, 0 already canonical, 6
  propositions.** Ledger 1,219 → **1,225 lines**;
  `validate_ledger.py` PASS — 1,175 claims (bundle
  1,152, extracted 23); falsifier coverage 1,166 of
  1,175. Canonical hash of the grown ledger:
  `eeeceefdc9789e5a8d113edbb137bac02035ef53dd9004d49579e15a018eaa9e`.
- `verify-canonicals` over the grown build, before the
  pin moved: **6/6 PASS**.
- T405 pair re-executed with the canonical invocations
  from the incumbent records' `run.key.command`:
  incumbent `settling-20261205T051827Z-0b47d1`,
  full-register `settling-20261205T051827Z-3034e2`
  (286 Mahadevan signs). Both result blocks byte-equal
  to the superseded generation's
  (`settling-20261204T042728Z-8c2ef2`,
  `settling-20261204T042728Z-f5b599`); the records are
  equal in every block except `run` and `pins`.
- Stage 4 dual-run comparison re-filed; its diff is
  exactly the ledger pin (sha256 + lines).
- Materialization re-run
  `settling-20261205T051853Z-c52b59`: assignment sets
  unchanged (incumbent 94, full-register 286, H003 out
  of frame).
- Pin refreshed at **re_derivations[44]** of
  `settling-canonical.json`; `provenance.ledger` moved
  in the same motion (1,219 → 1,225 lines;
  expectations_changed false).
- Matrix regenerated: 1,698 cells. Evidence map
  regenerated: supports 1,691, opposes 7. Program map
  regenerated: 1,175 claims · 120 studies · 28 unjudged
  · 0 judgment calls (taxonomy placement: Program
  infrastructure / Governance, lifecycle & generated
  layers, alongside Specs 117/118).
- Legacy-index completion pass: 1 act appended; folded
  census 184 entries.
- Census pins updated from the regenerated actuals in
  `test_program_map_conformance.py`,
  `test_spec086_ledger_gate.py`, `test_spec086_map.py`,
  `test_spec095_stage4_instantiation.py`,
  `test_spec095_t403_dashboard.py` (including the T405
  run of record, now `settling-20261205T051827Z-0b47d1`)
  and the frontend e2e census texts. The six census
  suites under the tower venv: **118 passed, 2 failed**
  on the first cascade run (both second-order falsifier
  pins, 1160 → 1166, corrected from the actuals); the
  closing ledger gate over the final tree
  (`check_ledger_gate.py`): **32 PASS / 0 FAIL / 1
  NOT-RUN — RESULT: PASS**.
- Departures: the superseded generation's three run
  records depart the store (files removed in this
  landing; departure acts in `runs/run-index.jsonl`
  with blob hashes, superseded_by_commit the
  registration commit 92905067…):
  `settling-20261204T042728Z-8c2ef2`,
  `settling-20261204T042728Z-f5b599`,
  `settling-20261204T042813Z-8aa930`.

## Serialization note

The landing clone is shared with concurrent legs
(Specs 119 and 121 were in flight in their own
worktrees during this cascade). This cascade executed
once, in its own worktree off the PR branch, over the
build described above (main at 7612c279 throughout).
If a concurrent registration merges first, this
cascade's ledger figures are superseded by the merged
build and must be re-executed on rebase; nothing in
this record claims figures for any other build.

*Filed by an AI agent (Muse, via Muse) at the
direction of Tristen Pierson, per constitution sec. VI.*
