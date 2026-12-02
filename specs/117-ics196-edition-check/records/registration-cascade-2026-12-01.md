# Spec 117 registration cascade — record

Date: 2026-12-01 (execution 2026-12-01 19:23 ET – 2026-12-02 00:52Z, tower-compute)
Branch: `spec-117-registration`, off main at `a8ffe4af` (the Spec 116 execution merge, PR #886)
Registration commit: `50cd40c1856c0fe73cc2605a4087aad9afab7869`

## Summary

Spec 117, ICS 196 Edition Check, is registered. The registration fixes
the frozen object (the ICS 196 entry of the Spec 096 frozen corpus,
pinned by the corpus file's SHA-256), the witness (the Masson portion
copy in tower custody, pinned by custody path and SHA-256, with the
absence of the photographic plate stated on its face), the named
positions, a two-pass position-by-position comparison protocol over
all 54 positions and 10 boundaries, and a consequence map under which
the study files the comparison and changes no standing by itself
under any outcome. Registration only: no pass was made, no position
was compared, and no transcription, frequency, denominator, floor, or
standing changed. Execution of the comparison is task T009, a
separate later step.

## Ground truth

- Commission: the owner (Tristen Pierson) directed this registration
  in the Glossa-Lab chat on 2026-12-01 19:19 ET ("Commission the ICS
  196 edition-check registration (recommended)", tapped and confirmed
  in words).
- Route: the owner's ruling of 2026-11-29 (personalized-tasks triage
  item C-4) — HOLD; the frozen transcription stands; the IG XV 1,7
  divergence stays open; it is revisited only when the Masson portion
  copy or a reply to the Steele second-reader letter lands, and then
  only through a fresh registration. The Masson copy landed
  2026-12-01; the Steele letter remains unanswered and is a parallel
  input, not a dependency.
- Frozen object, verified by recomputation at registration: the ICS
  196 entry of `specs/096-eteocypriot-program/corpus/corpus.json`
  (corpus_id `eteocypriot-pilot-corpus`, version 1.1.1), file SHA-256
  `2954283d6250803d25c98679174e2e534cb7a2c11e57b10711f9873198d23597`;
  11 segments of lengths [2, 3, 5, 4, 3, 6, 10, 7, 7, 2, 5], 54 signs,
  cumulative boundaries [2, 5, 10, 14, 17, 23, 33, 40, 47, 49, 54];
  `se` at 23/33/40, segment-final `i` at 10 and 14, `ko` at 31, `[sa]`
  at 9, unread signs at 44–45. The frozen corpus of record is Spec
  096's; Spec 101's corpus holds ICS 194/195 only, and Spec 101's
  candidate frequencies, denominator, and floors are the downstream
  quantities the consequence map names.
- Witness: tower custody
  `glossa-custody/spec096/ics196-masson-ill-2026-12-01/masson-ics-pp206-209.pdf`,
  SHA-256
  `629d6829234b6c3b2bc0ef28c30e63e0515147275f3e401866389cd24809d72f`,
  1,547,611 bytes; printed pp. 206, 207, 208 (Fig. 57), 209 and the
  title page; the photographic plate Pl. XXIX, 2 was not supplied.
  ILL terms (private study only) keep the file out of the repository;
  TC-117-03 verifies mechanically that no file of its size in the
  tree hashes to its SHA-256 and that no PDF stands under the spec
  directory.

## Verification at registration

- TC-117-01 package form: PASS (payload exit 0).
- TC-117-02 frozen-object reproduction: PASS (payload exit 0) — the
  pinned corpus file reproduces the frozen entry exactly, as above.
- TC-117-03 witness pin form: PASS. TC-117-04 protocol and
  consequence form: PASS. TC-117-05 non-interference: PASS.
- AEE assessment (engine `aee` 1.5.3, adapter
  `.specify/extensions/aee/scripts/python/run_aee.py`, phase
  after_plan, input the spec's own `aee-claims.json`): outcome
  **iterate** — 6 claims assessed, 26 failure modes, 12 residual
  unknowns, all six claims draft-capped below the 0.70 confidence
  threshold; schema 1.0, methodology 2.0. Filed at
  `records/aee-assessment-2026-12-01.json`, byte-identical to the
  generated assessment. The adapter wrapper exited 1 on its evaluator
  step while the engine's own assessment completed and filed; both
  numbers are the record (the wrapper's exit is not the assessment's
  verdict).

## Cascade figures (measured at execution)

- Intake (`tools/ledger/import_bundle.py --spec
  specs/117-ics196-edition-check --date 2026-12-01`): 6 appended, 0
  already canonical, 6 propositions.
- `validate_ledger.py`: PASS — 1,211 lines; 1,161 claims (bundle
  1,138, extracted 23); falsifier coverage 1,152 of 1,161 (the 9 gaps
  are the pre-existing extracted-population gaps; all six new claims
  carry falsifiers).
- Canonical hash of the grown ledger (SHA-256 of the file):
  `09218bc137960d1eeb3251dbcca57fdb1d9351147c5aaa4f23a242d7c7cad37c`.
- `run_settling.py verify-canonicals` over the grown build, before
  the pin moved: 6/6 registered canonicals reproduce.
- T405 pair re-executed with the canonical invocations taken verbatim
  from the incumbent records' `run.key.command`: incumbent
  `settling-20261202T002950Z-a50263`, full-register
  `settling-20261202T002950Z-ac78e3` (286 Mahadevan signs). Both
  result blocks byte-equal to the superseded generation's
  (`settling-20261130T173244Z-cdb429`,
  `settling-20261130T173245Z-8ce130`); the records are equal in every
  block except `run` and `pins`, and the pins differ only in the
  ledger pin.
- Stage 4 dual-run comparison re-filed at
  `specs/086-winning-combination-adoption/records/stage-4-dual-run-comparison.json`;
  its diff is exactly the ledger pin (sha256 + lines).
- Materialization re-run `settling-20261202T003125Z-907f24`: the
  assignment sets are unchanged (incumbent 94 assignments,
  full-register 286, H003 out of frame).
- Canonical pin refreshed at `re_derivations[42]` of
  `glossa-indus/ledger/settling-canonical.json`;
  `provenance.ledger` moved in the same motion (1,205 →
  1,211 lines; expectations_changed false). The refresh's diff is a
  single hunk: the appended entry and the two provenance lines.
- Matrix regenerated: 1,684 cells (`matrix.json` SHA-256
  `65d44ee25a94fcf869b62da0c8fbf3c938e05cb4566570a176f6b05635bfb179`).
- Evidence map regenerated: 1,810 elements, 1,684 edges, falsifier
  census 1,152 of 1,161, settling runs carried 2 (`map-data.json`
  SHA-256
  `ff0607a3751957c844bdbab4f0cb7ca5351ec92d7b953e27e4b4e1e3d660b4cf`).
- Program map regenerated: 1,161 claims · 118 studies · 28 unjudged ·
  0 judgment calls.
- Legacy-index completion pass: 1 act appended (the legacy entry act
  for re-derivation [42]); folded census 176 entries.
- Census pins updated from the regenerated actuals in
  `backend/tests/test_program_map_conformance.py`,
  `backend/tests/test_spec086_map.py`,
  `backend/tests/test_spec086_ledger_gate.py`,
  `backend/tests/test_spec095_stage4_instantiation.py`,
  `backend/tests/test_spec095_t403_dashboard.py` (including the T405
  run of record) and the frontend e2e census texts
  (`researcher-dashboard.spec.ts`, `system-graph.spec.ts`). The five
  backend files under the tower venv: first run 106 passed / 8 failed,
  every failure a second-order census literal (draft count 1,137,
  supports edges 1,677, untouched claims 1,160, domain total 38,
  study counts 118), each corrected from the regenerated actuals;
  second run **114 passed**.
- Closing ledger gate over the final tree (`check_ledger_gate.py`):
  32 PASS / 0 FAIL / 1 NOT-RUN — RESULT: PASS.

## Finalization

- Registration commit `50cd40c1856c0fe73cc2605a4087aad9afab7869`:
  the Spec 117 package, the AEE assessment and its spec-local ledger
  files, the taxonomy placement, the grown ledger, the refreshed
  canonical, the re-filed comparison, the new run records, the
  assignment sets, the matrix, the evidence map, and the program map.
- Departures (this completion commit): the superseded generation's
  three run records depart the store (files removed in the
  registration commit; their departure acts in
  `glossa-indus/ledger/runs/run-index.jsonl`, with blob hashes and
  the registration commit named as `superseded_by_commit`):
  `settling-20261130T173244Z-cdb429`,
  `settling-20261130T173245Z-8ce130`,
  `settling-20261130T173245Z-c2101b`, under run-defs v3 §7.1.
- Serialization: this cascade executed once; no competing
  registration landed during execution (main stood at `a8ffe4af`
  throughout). Two internal defects were caught and corrected inside
  the execution, neither touching the record: the first T405 driver
  script failed on a shell-escaping defect before any run executed
  (exit 126; the run store verified untouched by git status), and the
  pair was then executed once, cleanly, from a transferred script;
  and the pin refresh's first write re-encoded the canonical file's
  `\uXXXX` escapes as raw UTF-8, which was reverted in full and
  rewritten with the file's own escaping, the landed diff being the
  single hunk recorded above.
