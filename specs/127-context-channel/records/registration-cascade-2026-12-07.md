# Spec 127 — Registration cascade record (2026-12-07)

The T405 registration cascade for Spec 127, executed once in this
clone over main at `cda65e2bbd3d736f7c70fce596dc7bd69109fe3b`
(AXIOVEX/glossa-lab), branch `spec-127-registration`. Every figure
below was measured in this clone at execution time.

## Baseline

- Ledger: 1,253 lines / 1,203 claims; canonical SHA-256
  `128ad99d…` (the Spec 128 landing state).
- Run index: 429 acts. Settling canonical: 49 re-derivations
  (re_derivations[0..48]).

## Intake

`tools/ledger/import_bundle.py --spec specs/127-context-channel --date 2026-12-07`:
**7 appended, 0 already canonical, 7 propositions.** Ledger 1,253 →
**1,260 lines**; 1,203 → **1,210 claims**; new canonical SHA-256
`ce4b92fd1cb2176cf7a85ff2a9fcc11929db062585aaf489ae05fb9f14f86cb4`.

`validate_ledger.py`: **PASS** — 1,210 claims (bundle 1,187, extracted
23); falsifier coverage 1,201 of 1,210 (the 9 gaps are the pre-existing
extracted-population gaps; all 7 new claims carry falsifiers).

## Settling

- `run_settling.py verify-canonicals` over the grown build, before the
  pin moved: **6/6 PASS**.
- T405 pair re-executed with the canonical invocations taken verbatim
  from the incumbent records' `run.key.command` (286 Mahadevan signs):
  incumbent `settling-20261207T234532Z-1bdea9`, full-register
  `settling-20261207T234532Z-9d4866`. Both result blocks equal the
  superseded generation's (`settling-20261207T184013Z-44c0de`,
  `settling-20261207T184013Z-06d6cf`) in every block except `run` and
  `pins` (verified programmatically).
- Materialization re-run `settling-20261207T234533Z-aba262`:
  assignment sets unchanged (incumbent 94, full-register 286, H003 out
  of frame); the assignment-sets.json diff is exactly the
  producing-run line.
- Stage 4 dual-run comparison re-filed at
  `specs/086-winning-combination-adoption/records/stage-4-dual-run-comparison.json`;
  its diff is exactly the ledger pin (sha256 + lines).
- Run index: 429 → 434 acts at the registration commit (3 entry acts +
  2 supersedes acts from the new runs).

## Taxonomy and pin

- Spec 127 appended after Spec 128 in
  `glossa-indus/map/program-map-taxonomy.json` under Program
  infrastructure / Governance, lifecycle & generated layers (clean
  5-line diff).
- Pin refreshed at **re_derivations[49]** of
  `glossa-indus/ledger/settling-canonical.json` (50 entries; the act in
  Spec 113's branch-and-record form, no commit hash);
  `provenance.ledger` moved in the same motion to 1,260 lines /
  `ce4b92fd…`; expectations_changed false.

## Maps and matrix

- Program map regenerated: **1,210 claims · 126 studies · 29 unjudged ·
  0 judgment calls**.
- Matrix regenerated: `matrix.json` SHA-256
  `c0fe6c9fa57f0b26426a84ca6c6e4ac265ca3ce7b4d9cdb5398412d6c21c0656`;
  1,733 cells (supports 1,726, opposes 7, constrains 0).
- Evidence map generation was **refused by design** while the
  superseded pair still stood in the run store
  (`backend/glossa_lab/map_generate.py` refuses on the stale pin); it
  was regenerated after the departures: 1,859 elements, 1,733 edges,
  falsifier census 1,201 of 1,210, settling runs carried 2;
  `map-data.json` SHA-256
  `0c76f910a20f9e1fcfcdd5cb2da3c4879ebd39e579052659c3038c1f71cf4a00`.

## Departures

The superseded generation departed the run store under run-defs v3
§7.1 in the closing commit: `settling-20261207T184013Z-44c0de.json`,
`settling-20261207T184013Z-06d6cf.json`,
`settling-20261207T184014Z-f5ca56.json` removed by git rm; three
departure acts hand-appended to `glossa-indus/ledger/runs/run-index.jsonl`
in Spec 123's exact form, each naming registration commit
`ec4ce4836a40add8c138a095f6eb3ae42e2e9afd` as `superseded_by_commit`
and its successor run. Legacy-index completion pass
(`tools/ledger/build_legacy_index.py`): 1 act appended (the legacy
entry act for re_derivations[49]); folded census **210 entries**. Run
index at close: 438 acts.

## AEE assessment

Outcome **iterate**; 7 claims assessed; 29 failure modes; all 7 claims
draft-capped below the 0.70 threshold. Filed byte-identical at
`records/aee-assessment-2026-12-07.json`, SHA-256
`c482a586c34c2375bfa1cba956cad268d1ae47ad1601ffea3d4b25e2ff0062b5`.
No epistemic-ledger file in the tree was modified by the assessment
run; the tree's git status after the run showed only this spec's
package as new, and the assessment's verdict is its outcome field,
not any wrapper's exit.

## Census pins, full suite, ledger gate

- Census (the five census files): round 1 — 19 failed / 95 passed;
  round 2 — 2 failed / 112 passed; round 3 — **114 passed / 0 failed**.
  Pins updated from the regenerated actuals: claims 1,203 → 1,210
  (bundle 1,180 → 1,187, extracted 23); by-class open 1,184 → 1,191;
  by-status draft 1,179 → 1,186; elements 1,852 → 1,859; study nodes
  125 → 126 (including PIN_STUDIES and the dashboard census studies
  pin, round 3); Program infrastructure studies 45 → 46; ledger lines
  1,253 → 1,260; falsifier covered 1,194 → 1,201; matrix cells
  1,726 → 1,733 (supports 1,719 → 1,726); claims untouched by any run
  1,202 → 1,209; T405 run of record
  `settling-20261207T184013Z-44c0de` → `settling-20261207T234532Z-1bdea9`;
  frontend e2e census texts 1,203 → 1,210 in
  `frontend/e2e/system-graph.spec.ts` and
  `frontend/e2e/researcher-dashboard.spec.ts`.
- Full backend suite over the final tree, under the CI invocation
  (cwd `backend/`, `PYTHONPATH=<clone>/backend`): **3,112 passed / 2 failed / 30 skipped / 1 deselected** in 383 s, the 2 failures being exactly the known Spec 095 T404 flake pair (`test_unregistered_pipeline_job_stays_pending_and_pausable`, `test_undispatchable_head_does_not_starve_queue`), which passed on the single disclosed rerun (2 passed); the suite figure of record is therefore 3,114 passed / 0 failed with the flake disclosed.
- Closing ledger gate (`tools/ledger/check_ledger_gate.py`) over the
  final tree, run after the records were filed and re-run after this
  record's final edit so the gated bytes are the published bytes:
  **32 PASS / 0 FAIL / 1 NOT-RUN — RESULT: PASS**.

## Serialization disclosure

The cascade was executed once, in this clone, over main at
`cda65e2b`. Two execution incidents are disclosed. (1) During the AEE
step, the generated assessment directory `.specify/extensions/aee/assessments`
was removed recursively along with its tracked predecessors; the
tracked files were restored from HEAD in the same session
(`git checkout -- .specify/`), no commit ever carried the deletion,
and the assessment copy filed in this package was taken before the
removal and is byte-identical to the generated assessment. (2) The
first census round was launched twice concurrently (a foreground
invocation whose connection dropped and a detached re-launch); the
foreground process was killed once identified, both runs were
read-only against the tree, and the round-1 figures of record are the
detached run's complete log. Helper scripts used by the cascade live
at the worktree root, outside the clone. Evidence-map ordering note:
the evidence map was regenerated after the departures by design (see
above); its bytes therefore postdate the registration commit and land
in the closing commit with the departures, the index acts, the census
pins, and the registration records. PRs #905 (Spec 124 registration)
and #908 (Spec 123 execution) stand open ahead of this branch in merge
order; if origin/main advances past `cda65e2b` before this branch
lands, the cascade figures above are this branch's record and the
landing reconciles at merge.
