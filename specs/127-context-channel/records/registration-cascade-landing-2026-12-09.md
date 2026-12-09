# Spec 127 — Registration cascade landing record (2026-12-09)

The landing refresh of the Spec 127 registration cascade, executed
once in this clone over main at `7a518933` (AXIOVEX/glossa-lab,
post-Spec-129), branch `spec-127-registration`. The cascade first
executed 2026-12-07 over `cda65e2b` (record:
`registration-cascade-2026-12-07.md`) went stale when Spec 129
landed over the same baseline and took pin `re_derivations[49]`;
this refresh re-executes every cascade step over the current build
of record. Every figure below was measured in this clone at
execution time.

## Baseline

- Ledger: 1,260 lines / 1,210 claims; canonical SHA-256
  `81b032c2aff390d68fb0f28abf230a2a7b0802783e11dd7130028e6095e9d8e1`
  (the Spec 129 landing state).
- Run index: 438 acts. Settling canonical: 50 re-derivations
  (re_derivations[0..49]).

## Intake

`tools/ledger/import_bundle.py --spec specs/127-context-channel --date 2026-12-07`:
**7 appended, 0 already canonical, 7 propositions.** Ledger 1,260 →
**1,267 lines**; 1,210 → **1,217 claims** (bundle 1,187 → 1,194,
extracted 23); new canonical SHA-256
`f64ff7d4749c697ed34b6d7c53cca5ed07eed3d53820e9393a439581407031a7`.
The seven appended lines are byte-identical to the 2026-12-07
execution's (verified by direct comparison of the ledger tails);
the claims keep their 2026-12-07 dates.

`validate_ledger.py`: **PASS** — 1,217 claims; falsifier coverage
1,208 of 1,217 (the 9 gaps are the pre-existing extracted-population
gaps; all 7 new claims carry falsifiers).

## Settling

- `run_settling.py verify-canonicals` over the grown build, before
  the pin moved: **6/6 PASS**.
- T405 pair re-executed with the canonical invocations taken
  verbatim from the incumbent records' `run.key.command` (the
  Spec 129 generation): incumbent
  `settling-20261209T093958Z-99f967`, full-register
  `settling-20261209T093958Z-688595`. Both result blocks equal the
  superseded generation's (`settling-20261207T234602Z-6ddb87`,
  `settling-20261207T234602Z-1f6c20`) in every block except `run`
  and `pins` (verified programmatically).
- Materialization re-run `settling-20261209T093959Z-0bc099`:
  assignment sets unchanged (incumbent 94, full-register 286, H003
  out of frame); the assignment-sets.json diff is exactly the
  producing-run line.
- Stage 4 dual-run comparison re-filed at
  `specs/086-winning-combination-adoption/records/stage-4-dual-run-comparison.json`;
  its diff is exactly the ledger pin (sha256 + lines).
- Run index: 438 → 443 acts at the registration commit
  (`dfa5e0aa`: 3 entry acts + 2 supersedes acts from the new runs).

## Taxonomy and pin

- Spec 127 appended at the end of the studies list (after Spec 129)
  in `glossa-indus/map/program-map-taxonomy.json` under Program
  infrastructure / Governance, lifecycle & generated layers
  (clean 5-line diff); studies 126 → 127.
- Pin refreshed at **re_derivations[50]** of
  `glossa-indus/ledger/settling-canonical.json` (51 entries; the act
  in Spec 113's branch-and-record form, no commit hash);
  `provenance.ledger` moved in the same motion to 1,267 lines /
  `f64ff7d4…`; expectations_changed false.

## Maps and matrix

- Program map regenerated: **1,217 claims · 127 studies · 29
  unjudged · 0 judgment calls**.
- Matrix regenerated: `matrix.json` SHA-256
  `4f0a7882722d3115255d0957e7ac17b7dc84950972d485182fe73f64548ab41d`;
  1,740 cells (supports 1,733, opposes 7, constrains 0).
- Evidence map regenerated after the departures (generation is
  refused while a superseded pair stands in the run store):
  1,866 elements, 1,740 edges, falsifier census 1,208 of 1,217,
  settling runs carried 2; `map-data.json` SHA-256
  `9a1359a597b96e1b9df5c1ceb2cc8d0560983177e355b546add39599f485ec19`.

## Departures

The superseded generation (the Spec 129 cascade's trio) departed
the run store under run-defs v3 §7.1 in the closing commit:
`settling-20261207T234602Z-6ddb87.json`,
`settling-20261207T234602Z-1f6c20.json`,
`settling-20261207T234603Z-49838e.json` removed by git rm; three
departure acts appended to `glossa-indus/ledger/runs/run-index.jsonl`,
each naming registration commit
`dfa5e0aa1dc916f1314ad03289e8eb773b375e1a` as `superseded_by_commit`
and its successor run. Legacy-index completion pass
(`tools/ledger/build_legacy_index.py`): 1 act appended (the legacy
entry act for re_derivations[50]); folded census **214 entries**.
Run index at close: 447 acts.

## AEE assessment

Unchanged from the 2026-12-07 execution: outcome **iterate**; 7
claims assessed; filed byte-identical at
`records/aee-assessment-2026-12-07.json`, SHA-256
`c482a586c34c2375bfa1cba956cad268d1ae47ad1601ffea3d4b25e2ff0062b5`.

## Census pins, full suite, ledger gate

- Census (the five census files): round 1 — 19 failed / 95 passed;
  round 2 — 1 failed / 113 passed; round 3 — **114 passed /
  0 failed**. Pins updated from the regenerated actuals: claims
  1,210 → 1,217 (bundle 1,187 → 1,194, extracted 23); by-class
  open 1,191 → 1,198; by-status draft 1,186 → 1,193; elements
  1,859 → 1,866; study nodes 126 → 127 (including PIN_STUDIES and
  the dashboard census studies pin); Program infrastructure
  studies 46 → 47; ledger lines 1,260 → 1,267; falsifier covered
  1,201 → 1,208; matrix cells 1,733 → 1,740 (supports 1,726 →
  1,733); claims untouched by any run 1,209 → 1,216; T405 run of
  record `settling-20261207T234602Z-6ddb87` →
  `settling-20261209T093958Z-99f967`; frontend e2e census texts
  1,210 → 1,217 in `frontend/e2e/system-graph.spec.ts` and
  `frontend/e2e/researcher-dashboard.spec.ts`.
- Full backend suite over the final tree, under the CI invocation
  (cwd `backend/`, `PYTHONPATH=<clone>/backend`): **3,101 passed /
  0 failed / 23 skipped / 1 deselected** in 497 s. The Spec 095
  T404 flake pair did not occur; no rerun was needed.
- Closing ledger gate (`tools/ledger/check_ledger_gate.py`) over
  the final tree, run after the records were filed and re-run
  after this record's final edit so the gated bytes are the
  published bytes: **32 PASS / 0 FAIL / 1 NOT-RUN — RESULT: PASS**.

## Serialization disclosure

The cascade was executed once, in this clone, over main at
`7a518933`. The 2026-12-07 record
(`registration-cascade-2026-12-07.md`) stands as the first
execution's record over `cda65e2b`; this record supersedes its
figures as the build of record for the landing. The stale branch
tip (`3ffb9987`) was preserved locally as
`spec-127-registration-stale` for the duration of the landing and
never pushed. Helper scripts used by the refresh live at the
worktree root, outside the clone. Evidence-map ordering note: the
evidence map was regenerated after the departures by design (see
above); its bytes therefore postdate the registration commit and
land in the closing commit with the departures, the index acts,
the census pins, and the registration records.
