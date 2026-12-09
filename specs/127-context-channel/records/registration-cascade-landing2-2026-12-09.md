# Spec 127 — Registration cascade landing record, second refresh (2026-12-09)

The second landing refresh of the Spec 127 registration cascade,
executed once in this clone over main at `2a78fa1b` (AXIOVEX/glossa-lab,
post-Spec-126-registration, post-Spec-125-registration and its T009
construction), branch `spec-127-registration`. The cascade first
executed 2026-12-07 over `cda65e2b` (record:
`registration-cascade-2026-12-07.md`) and was first refreshed over
`7a518933` after Spec 129 landed (record:
`registration-cascade-landing-2026-12-09.md`); that refresh went
stale when the Spec 126 and Spec 125 registrations landed over the
shared baseline and took pins `re_derivations[50]` and
`re_derivations[51]`. This refresh re-executes every cascade step
over the current build of record. Every figure below was measured in
this clone at execution time.

## Baseline

- Ledger: 1,274 lines / 1,224 claims; canonical SHA-256
  `ea3e5d9be45c547f4b523daa48860cc45527debc49ed1acb22a93b1819268f79`
  (the Spec 125 landing state).
- Run index: 456 acts. Settling canonical: 52 re-derivations
  (re_derivations[0..51]).

## Intake

`tools/ledger/import_bundle.py --spec specs/127-context-channel --date 2026-12-07`:
**7 appended, 0 already canonical, 7 propositions.** Ledger 1,274 →
**1,281 lines**; 1,224 → **1,231 claims** (bundle 1,201 → 1,208,
extracted 23); new canonical SHA-256
`c213180c09cdc360ea8fa5d11f1d691a617df8bcb3eaa9a37b001ad9d1427f04`.
The seven appended lines are byte-identical to the 2026-12-07
execution's (verified by direct comparison of the ledger tails
against the first refresh's build); the claims keep their 2026-12-07
dates.

`validate_ledger.py`: **PASS** — 1,231 claims; falsifier coverage
1,222 of 1,231 (the 9 gaps are the pre-existing extracted-population
gaps; all 7 new claims carry falsifiers).

## Settling

- `run_settling.py verify-canonicals` over the grown build, before
  the pin moved: **6/6 PASS**.
- T405 pair re-executed with the canonical invocations taken
  verbatim from the incumbent records' `run.key.command` (the
  Spec 125 generation): incumbent
  `settling-20261209T112759Z-010eae`, full-register
  `settling-20261209T112759Z-f1db65`. Both result blocks equal the
  superseded generation's (`settling-20261209T104514Z-d3c270`,
  `settling-20261209T104514Z-565060`) in every block except `run`
  and `pins` (verified programmatically).
- Materialization re-run `settling-20261209T112759Z-0d44b8`:
  assignment sets unchanged (incumbent 94, full-register 286, H003
  out of frame); the assignment-sets.json diff is exactly the
  producing-run line.
- Stage 4 dual-run comparison re-filed at
  `specs/086-winning-combination-adoption/records/stage-4-dual-run-comparison.json`;
  its diff is exactly the ledger pin (sha256 + lines).
- Run index: 456 → 461 acts at the registration commit
  (`61d00570`: 3 entry acts + 2 supersedes acts from the new runs).

## Taxonomy and pin

- Spec 127 appended at the end of the studies list (after Spec 125)
  in `glossa-indus/map/program-map-taxonomy.json` under Program
  infrastructure / Governance, lifecycle & generated layers
  (clean 5-line diff); studies 128 → 129.
- Pin refreshed at **re_derivations[52]** of
  `glossa-indus/ledger/settling-canonical.json` (53 entries; the act
  in Spec 113's branch-and-record form, no commit hash);
  `provenance.ledger` moved in the same motion to 1,281 lines /
  `c213180c…`; expectations_changed false.

## Maps and matrix

- Program map regenerated: **1,231 claims · 129 studies · 29
  unjudged · 0 judgment calls**.
- Matrix regenerated: `matrix.json` SHA-256
  `58c32d3d7722097a3d427bc7f53bc50addfd3d181ac8c79a7ccadf6c520afaa1`;
  1,754 cells (supports 1,747, opposes 7, constrains 0).
- Evidence map regenerated after the departures (generation is
  refused while a superseded pair stands in the run store):
  1,880 elements, 1,754 edges, falsifier census 1,222 of 1,231,
  settling runs carried 2; `map-data.json` SHA-256
  `aa30f23f08196bcfd87375ff6c6bda2d83539d0e272aaf0828c3f8a29a895334`.

## Departures

The superseded generation (the Spec 125 cascade's trio) departed
the run store under run-defs v3 §7.1 in the closing commit:
`settling-20261209T104514Z-d3c270.json`,
`settling-20261209T104514Z-565060.json`,
`settling-20261209T104514Z-ac44af.json` removed by git rm; three
departure acts appended to `glossa-indus/ledger/runs/run-index.jsonl`,
each naming registration commit
`61d005703b01befbea98cecd1e7255994bf12837` as `superseded_by_commit`
and its successor run. Legacy-index completion pass
(`tools/ledger/build_legacy_index.py`): 1 act appended (the legacy
entry act for re_derivations[52]); folded census **222 entries**.
Run index at close: 465 acts.

## AEE assessment

Unchanged from the 2026-12-07 execution: outcome **iterate**; 7
claims assessed; filed byte-identical at
`records/aee-assessment-2026-12-07.json`, SHA-256
`c482a586c34c2375bfa1cba956cad268d1ae47ad1601ffea3d4b25e2ff0062b5`.

## Census pins, full suite, ledger gate

- Census (the five census files): round 1 — 19 failed / 95 passed;
  round 2 — **114 passed / 0 failed**. Pins updated from the
  regenerated actuals: claims 1,224 → 1,231 (bundle 1,201 → 1,208,
  extracted 23); by-class open 1,205 → 1,212; by-status draft
  1,200 → 1,207; elements 1,873 → 1,880; study nodes 128 → 129
  (including PIN_STUDIES and the dashboard census studies pin);
  Program infrastructure studies 48 → 49; ledger lines
  1,274 → 1,281; falsifier covered 1,215 → 1,222; matrix cells
  1,747 → 1,754 (supports 1,740 → 1,747); claims untouched by any
  run 1,223 → 1,230; T405 run of record
  `settling-20261209T104514Z-d3c270` →
  `settling-20261209T112759Z-010eae`; frontend e2e census texts
  1,224 → 1,231 in `frontend/e2e/system-graph.spec.ts` and
  `frontend/e2e/researcher-dashboard.spec.ts`.
- Full backend suite over the final tree, under the CI invocation
  (cwd `backend/`, `PYTHONPATH=<clone>/backend`): **3,101 passed /
  0 failed / 23 skipped / 1 deselected** in 307 s. The Spec 095
  T404 flake pair did not occur; no rerun was needed.
- Closing ledger gate (`tools/ledger/check_ledger_gate.py`) over
  the final tree, run after the records were filed and re-run
  after this record's final edit so the gated bytes are the
  published bytes: **32 PASS / 0 FAIL / 1 NOT-RUN — RESULT: PASS**.

## Serialization disclosure

The cascade was executed once, in this clone, over main at
`2a78fa1b`. The 2026-12-07 record
(`registration-cascade-2026-12-07.md`) stands as the first
execution's record over `cda65e2b`, and
`registration-cascade-landing-2026-12-09.md` as the first refresh's
record over `7a518933`; this record supersedes their figures as the
build of record for the landing. The superseded branch tip
(`b20c0c63`) was preserved locally as `spec-127-registration-stale2`
for the duration of the landing and never pushed. Helper scripts
used by the refresh live at the worktree root, outside the clone.
Pin-writing note: the pin script's first pass serialized
`settling-canonical.json` with ASCII escaping, which would have
rewritten standing entries that the file carries in raw UTF-8; that
pass was reverted before any commit and the pin was re-appended
with the file's standing encoding, so the committed diff is the
append and the provenance move only. Evidence-map ordering note:
the evidence map was regenerated after the departures by design
(see above); its bytes therefore postdate the registration commit
and land in the closing commit with the departures, the index acts,
the census pins, and the registration records.
