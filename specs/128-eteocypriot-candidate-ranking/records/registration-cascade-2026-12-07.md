# Spec 128 — Registration cascade record (2026-12-07)

The T405 registration cascade for Spec 128, executed once in this
clone over main at `b1175625148337538d4056471d10c48600ca6272`
(AXIOVEX/glossa-lab), branch `spec-128-registration`. Every figure
below was measured in this clone at execution time.

## Baseline

- Ledger: 1,246 lines / 1,196 claims; canonical SHA-256
  `6ba09ea9…` (the Spec 123 landing state).
- Run index: 420 acts. Settling canonical: 48 re-derivations
  (re_derivations[0..47]).

## Intake

`tools/ledger/import_bundle.py --spec specs/128-eteocypriot-candidate-ranking --date 2026-12-07`:
**7 appended, 0 already canonical, 7 propositions.** Ledger 1,246 →
**1,253 lines**; 1,196 → **1,203 claims**; new canonical SHA-256
`128ad99dff277e9cc70e6e59ad927a4fcef8bcca544a990dce1a11e154b8a882`.

`validate_ledger.py`: **PASS** — 1,203 claims (bundle 1,180, extracted
23); falsifier coverage 1,194 of 1,203 (the 9 gaps are the pre-existing
extracted-population gaps; all 7 new claims carry falsifiers).

## Settling

- `run_settling.py verify-canonicals` over the grown build, before the
  pin moved: **6/6 PASS**.
- T405 pair re-executed with the canonical invocations taken verbatim
  from the incumbent records' `run.key.command` (286 Mahadevan signs):
  incumbent `settling-20261207T184013Z-44c0de`, full-register
  `settling-20261207T184013Z-06d6cf`. Both result blocks equal the
  superseded generation's (`settling-20261206T120950Z-e3a3ba`,
  `settling-20261206T120950Z-994641`) in every block except `run` and
  `pins` (verified programmatically).
- Materialization re-run `settling-20261207T184014Z-f5ca56`:
  assignment sets unchanged (incumbent 94, full-register 286, H003 out
  of frame); the assignment-sets.json diff is exactly the
  producing-run line.
- Stage 4 dual-run comparison re-filed at
  `specs/086-winning-combination-adoption/records/stage-4-dual-run-comparison.json`;
  its diff is exactly the ledger pin (sha256 + lines).
- Run index: 420 → 425 acts (3 entry acts + 2 supersedes acts from the
  new runs).

## Taxonomy and pin

- Spec 128 appended after Spec 123 in
  `glossa-indus/map/program-map-taxonomy.json` under Program
  infrastructure / Governance, lifecycle & generated layers (clean
  5-line diff).
- Pin refreshed at **re_derivations[48]** of
  `glossa-indus/ledger/settling-canonical.json` (49 entries; the act in
  Spec 113's branch-and-record form, no commit hash);
  `provenance.ledger` moved in the same motion to 1,253 lines /
  `128ad99d…`; expectations_changed false.

## Maps and matrix

- Program map regenerated: **1,203 claims · 125 studies · 29 unjudged ·
  0 judgment calls**.
- Matrix regenerated: `matrix.json` SHA-256
  `33bd5eb8a6262d3f685a3917119b1320f2b0bef8f0c905919142d656b1c1e2bf`;
  1,726 cells (supports 1,719, opposes 7, constrains 0).
- Evidence map generation was **refused by design** while the
  superseded pair still stood in the run store
  (`backend/glossa_lab/map_generate.py` carries every scenario
  evaluation record and refuses on the stale pin); it was regenerated
  after the departures: 1,852 elements, 1,726 edges, falsifier census
  1,194 of 1,203, settling runs carried 2; `map-data.json` SHA-256
  `1dc1e6eb6d73d64a8e94f1433e6c1f755c58efa3c7a7eda139d43d77e137823e`.

## Departures

The superseded generation departed the run store under run-defs v3
§7.1 in the closing commit: `settling-20261206T120950Z-e3a3ba.json`,
`settling-20261206T120950Z-994641.json`,
`settling-20261206T121051Z-fcf398.json` removed by git rm; three
departure acts hand-appended to `glossa-indus/ledger/runs/run-index.jsonl`
in Spec 123's exact form, each naming registration commit
`b00a69caebd16df78ad3e5dae95b7b328065a73c` as `superseded_by_commit`
and its successor run. Legacy-index completion pass
(`tools/ledger/build_legacy_index.py`): 1 act appended (the legacy
entry act for re_derivations[48]); folded census **206 entries**. Run
index at close: 429 acts.

## AEE assessment

Outcome **iterate**; 7 claims assessed; 31 failure modes; all 7 claims
draft-capped below the 0.70 threshold. Filed byte-identical at
`records/aee-assessment-2026-12-07.json`, SHA-256
`0c983ea6de0de6c25d2ccf0b796207e012fb400b19a80ac932356496905cb761`. The
engine's epistemic-ledger append refusal ("line 17: previous_hash
mismatch") is the pre-existing inconsistency also seen in Spec 123's
cascade; the ledger file is unmodified and the refusal is not the
assessment's verdict. (The adapter's root `.specify/` generated files
were removed after the assessment copy was filed; helper scripts used
by the cascade live at the worktree root, outside the clone.)

## Census pins, full suite, ledger gate

- Census (the five census files): round 1 — 19 failed / 95 passed;
  round 2 — 7 failed / 107 passed; round 3 — 2 failed / 112 passed;
  round 4 — **114 passed / 0 failed**. Pins updated from
  the regenerated actuals: claims 1,196 → 1,203 (bundle 1,173 → 1,180,
  extracted 23); by-class open 1,177 → 1,184; by-status draft 1,172 →
  1,179; elements 1,845 → 1,852; study nodes 124 → 125; Program
  infrastructure studies 44 → 45; ledger lines 1,246 → 1,253;
  falsifier covered 1,187 → 1,194; matrix cells 1,719 → 1,726 (supports
  1,712 → 1,719); claims untouched by any run 1,195 → 1,202; T405 run
  of record `settling-20261206T120950Z-e3a3ba` →
  `settling-20261207T184013Z-44c0de`; frontend e2e census texts 1,196 →
  1,203 in `frontend/e2e/system-graph.spec.ts` and
  `frontend/e2e/researcher-dashboard.spec.ts`; studies 124 → 125
  (PIN_STUDIES and the dashboard census) in round 3's follow-up.
- Full backend suite over the final tree, under the CI invocation
  (cwd `backend/`, `PYTHONPATH=<clone>/backend`): **3,114 passed / 0
  failed / 30 skipped / 1 deselected** in 418 s. Disclosure: a first
  local run without `PYTHONPATH` failed 6 `test_verified_write.py`
  subprocess tests with `ModuleNotFoundError: No module named
  'glossa_lab'` (3,108 passed); the failure was the local invocation,
  not the tree — the same 6 tests pass under the CI invocation, and
  the full-suite figure of record is the CI-invocation run.
- Closing ledger gate (`tools/ledger/check_ledger_gate.py`) over the
  final tree, run after the records were filed and re-run after this
  record's final edit so the gated bytes are the published bytes:
  **32 PASS / 0 FAIL / 1 NOT-RUN — RESULT: PASS**.

## Serialization disclosure

The cascade was executed once, in this clone, over main at
`b1175625`. origin/main had not advanced at the last fetch before the
registration commit; a remote branch `spec-119-execution-2026-12-07`
exists, unmerged. If main advances before this branch lands, the
cascade figures above are this branch's record and the landing
reconciles at merge. Evidence-map ordering note: the evidence map was
regenerated after the departures by design (see above); its bytes
therefore postdate the registration commit and land in the closing
commit with the departures, the index acts, the census pins, and the
registration records.
