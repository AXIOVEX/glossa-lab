# Spec 122 registration cascade — record

Date: 2026-12-04 (package authored 2026-12-04; landing
executed 2026-12-05, tower-compute). Branch:
`spec-122-registration`, off main at `6387db60`
(Merge PR #901). Registration commit:
`48857fea940fb2583e481d5ffda2341b13a61dc3`.

## Summary

Spec 122, the Eteocypriot 224-Record Stratification
(RT-E2), is registered. The registration fixes the
stratification pass over the 224 Tier A rows of the
Eteocypriot package (137 witness rows, 87 context
rows; both files pinned by SHA-256 and the split
pins of record), the four independent per-row fields
(script, language class, ICS/IG XV number, Perna 2015
delimitation membership), the ten-rule table and the
mechanical stratum rule, the consequence map (the
honest count statement; the dataset correction as an
owner-gated proposal only, the published dataset
unmodified), the Androkles name-bearing adjudication
(E-9) and the Spec 101 §2 correction note as
execution-landing scope, and kill criteria KC-1..KC-4.
Registration only: no row was classified, no count
was computed, nothing was adjudicated, and no
correction note was filed. Execution is task T009, a
separate later landing. Spec 101's successor
execution (RT-E7) is owner-gated and is not part of
this study.

## Ground truth

- Commission: the owner (Tristen Pierson) directed
  this registration in the Glossa-Lab chat on
  2026-12-04 (23:42 ET), as commission leg 5 (RT-E2).
  Owner clearance for this landing, given in the
  Glossa-Lab chat on 2026-12-05 21:18 ET: "Go ahead:
  run git work in the preserved leg clones, Spec 122
  registration first (recommended)".
- Design sources: census §12 entry RT-E2; red-team
  findings E-4, E-9 and E-11 (2026-12-04).
- The package as filed here is byte-identical to the
  package authored 2026-12-04 (the leg-5 package and
  the untracked package in the standing clone
  `round-s-tooling-fix-20261129` agree file for file,
  SHA-256 for SHA-256), plus the AEE assessment filed
  at `records/aee-assessment-2026-12-04.json`.

## Verification at registration

- TC-122-01 package form: PASS (payload exit 0).
- TC-122-02 package pin reproduction: PASS (payload
  exit 0; both file hashes, both split pins, and the
  224-row census reproduce over the staged package
  copy on tower-compute).
- TC-122-03 fields and rule-table form: PASS.
- TC-122-04 consequence and non-interference form:
  PASS.
- AEE assessment (engine `aee`, adapter run_aee.py,
  phase after_plan, input the spec's own
  `aee-claims.json`): outcome **iterate** — 7 claims
  assessed, 30 failure modes, all seven claims
  draft-capped below the 0.70 confidence threshold;
  filed at `records/aee-assessment-2026-12-04.json`,
  byte-identical to the generated assessment
  (2026-12-05T045335Z), whose generated files are
  carried in this package under `.specify/`. The
  adapter wrapper exited 2: the engine's assessment
  completed and filed, but its append to the AEE
  epistemic ledger was refused on the pre-existing
  inconsistency in that ledger at its line 17 (the
  file is unmodified by this cascade, and no
  spec-local epistemic-ledger files are carried).
  The wrapper's exit is not the assessment's verdict.

## The prior interleave, and this re-execution

The Spec 122 package was first intaken on 2026-12-04
in the standing landing clone, interleaved with the
Spec 119 cascade: C122-1..C122-7 appended to the
combined ledger (1,233 lines / 1,183 claims) that the
Spec 119 registration carried on the unmerged branch
`spec-119-registration` (head `bc893074`). That
intake never landed on main. Main meanwhile took the
Spec 120 cascade (ledger 1,225 lines / 1,175 claims).
This cascade therefore re-executes the registration
in full over the merged build of record: the claims
enter main's ledger once, through the sanctioned
importer, over the 1,225-line build, and every figure
below is this build's figure. The reconciliation of
the three ledger builds (1,219 baseline / 1,225 main
/ 1,233 branch) is filed in the program record
(claims-ledger reconciliation, big-run remainder,
2026-12-05).

## Cascade figures (measured at execution)

- Baseline: ledger 1,225 lines / 1,175 claims,
  canonical SHA-256
  `eeeceefdc9789e5a8d113edbb137bac02035ef53dd9004d49579e15a018eaa9e`.
- Intake (`import_bundle.py --spec
  specs/122-eteocypriot-stratification --date
  2026-12-04`): **7 appended, 0 already canonical, 7
  propositions.** Ledger 1,225 → **1,232 lines**;
  `validate_ledger.py` PASS — 1,182 claims (bundle
  1,159, extracted 23); falsifier coverage 1,173 of
  1,182 (the 9 gaps are the pre-existing
  extracted-population gaps; all seven new claims
  carry falsifiers). Canonical hash of the grown
  ledger: `7068f59556c6ab285eae59316db27b2b64ba4bce28b58eb596a829b48a445716`.
- `verify-canonicals` over the grown build, before
  the pin moved: **6/6 PASS**.
- T405 pair re-executed with the canonical
  invocations taken verbatim from the incumbent
  records' `run.key.command`: incumbent
  `settling-20261206T022253Z-086161`, full-register
  `settling-20261206T022330Z-eec9c0` (286 Mahadevan
  signs). Both result blocks byte-equal to the
  superseded generation's
  (`settling-20261205T051827Z-0b47d1`,
  `settling-20261205T051827Z-3034e2`); the records are
  equal in every block except `run` and `pins`.
- Stage 4 dual-run comparison re-filed at
  `specs/086-winning-combination-adoption/records/stage-4-dual-run-comparison.json`;
  its diff is exactly the ledger pin (sha256 + lines).
- Materialization re-run
  `settling-20261206T022253Z-2bb75e`: the assignment
  sets are unchanged (incumbent 94 assignments,
  full-register 286, H003 out of frame).
- Pin refreshed at **re_derivations[45]** of
  `glossa-indus/ledger/settling-canonical.json`;
  `provenance.ledger` moved in the same motion
  (1,225 → 1,232 lines; expectations_changed false).
- Matrix regenerated: 1,705 cells (`matrix.json`
  SHA-256 `cabe0b7e4031c769ebb016ae07951413820afdce2dad89607c324f0b28f80c25`).
- Evidence map regenerated: 1,831 elements, 1,705
  edges, falsifier census 1,173 of 1,182, settling
  runs carried 2 (`map-data.json` SHA-256
  `329525bbc0dde88d2e690b4e679cc30d6ecfb5694d821a7465fb23acb018844c`).
- Program map regenerated: 1,182 claims · 121
  studies · 28 unjudged · 0 judgment calls. Taxonomy:
  Spec 122 placed in `program-map-taxonomy.json`
  under Program infrastructure / Governance,
  lifecycle & generated layers, alongside the other
  registered studies of record (the placement the
  interleaved cascade of 2026-12-04 also used).
- Legacy-index completion pass: 1 act appended (the
  legacy entry act for re-derivation [45]); folded
  census 188 entries.
- Departures (this completion commit): the superseded
  generation's three run records depart the store,
  each with its departure act in
  `glossa-indus/ledger/runs/run-index.jsonl` carrying
  blob hashes and the registration commit `48857fea`
  as `superseded_by_commit`, under run-defs v3 §7.1:
  `settling-20261205T051827Z-0b47d1`,
  `settling-20261205T051827Z-3034e2`,
  `settling-20261205T051853Z-c52b59`.
- Census pins updated from the regenerated actuals in
  `backend/tests/test_program_map_conformance.py`,
  `backend/tests/test_spec086_map.py`,
  `backend/tests/test_spec086_ledger_gate.py`,
  `backend/tests/test_spec095_stage4_instantiation.py`,
  `backend/tests/test_spec095_t403_dashboard.py`
  (including the T405 run of record, now
  `settling-20261206T022253Z-086161`) and the frontend
  e2e census texts (1,182). The five census files
  under the tower venv: first run 95 passed / 19
  failed, every failure a census literal of the kinds
  above; second run 113 passed / 1 failed (the studies
  pin in the T403 dashboard file); the corrected file
  passes alone (16 passed) and the five files pass in
  full on the final tree (114 passed).
- Closing ledger gate over the final tree
  (`check_ledger_gate.py`): **32 PASS / 0 FAIL /
  1 NOT-RUN — RESULT: PASS**. Both gated publications
  (matrix, map) were re-run over the final tree and
  passed the full gate, so the published bytes are
  the gated bytes.

## Serialization note

This cascade executed once, in its own clone
(`spec122-resumption-2026-12-05` under the glossa
worktree root on tower-compute), over main at
`6387db60` throughout; the standing clone
`round-s-tooling-fix-20261129` was read, never
modified. Two execution incidents are disclosed:
(1) the first T405 driver died on a run-record field
name after the incumbent leg had executed and filed
its record (`settling-20261206T022253Z-086161`); the
pair was completed with store-based identification
and only the full-register leg was executed again —
no duplicate run exists; the materialization re-run
landed in the same minute as the incumbent leg, ahead
of the full-register leg, over the same grown build.
(2) The first gated matrix publication was refused
while the program map still carried the prior build;
the layers were regenerated in order and both gated
publications then passed over the final tree, as
recorded above.

*Filed by an AI agent (Muse, via Muse) at the
direction of Tristen Pierson, per constitution sec. VI.*
