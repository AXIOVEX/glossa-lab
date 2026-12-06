# Spec 119 registration cascade — merged-build re-execution record

## Summary

Spec 119 (Permutation-Native Power Audit, RT-M2) was registered on
branch `spec-119-registration` on 2026-12-04, in an interleaved
cascade with Spec 122 over the shared 1,219-line baseline (combined
build 1,233 lines / 1,183 claims). That branch never landed: PR #897's
CI failed on the register mismatch caused by Spec 122's registration
files being absent from every committed tree, and on the settling
mirror disagreement between the branch build and main's divergent
cascade (both wrote pin slot `re_derivations[44]` over different
builds).

This record is the cascade of record for the landing. Spec 122
registered on main first (PR #902, merge `beb1ba37`, pin
`re_derivations[45]`), then this branch merged current main and the
Spec 119 cascade was re-executed over the merged build under the
owner's clearances of 2026-12-05 21:18 ET and 22:57 ET in the
Glossa-Lab chat (the second naming this worktree and the merge step).
The branch's original cascade record
(`records/registration-cascade-2026-12-04.md`) stands as the record
of the unlanded execution; nothing in it is altered.

## The merge, and its reconciliation

Merge commit `813310f1a7b6c672fd3edc92c797a581a61344fb` (branch
`spec-119-registration` at `bc893074` + origin/main at `7240ff79`).
Every conflict sat in the cascade surfaces, as forecast. Resolution:
all generated surfaces (ledger, settling-canonical, assignment sets,
matrix, evidence map, program map, Stage 4 comparison, census-pin
test files) took main's landed versions; the Spec 119 specification
files and records merged cleanly; the cascade below then regenerated
every surface over the merged build.

The run index (`glossa-indus/ledger/runs/run-index.jsonl`) is
append-only and could not take either side: the two cascades had
independently superseded and departed the same fork-point generation
(settling-20261204T042728Z-8c2ef2, -f5b599,
settling-20261204T042813Z-8aa930). The merged index keeps main's 388
acts plus 11 of the branch's 17 acts (the entry acts for the branch's
six runs, the two intra-branch supersedes acts, and the branch's
departure acts for its own intermediate generation
settling-20261205T045335Z-4405e2, -045340Z-ec8051,
-045341Z-ed299e). Six branch acts were dropped, each because the
merged history can carry only one of the two: the two supersedes
acts naming the fork-point pair (main's successors stand), the
branch's three departure acts for the fork-point trio (main's
departures of the identical records stand), and the branch's legacy
entry act for `re_derivations[44]` (slot [44] on main is Spec 120's;
this landing's pin is [46]).

Two execution incidents are disclosed. (1) The first merge commit
carried conflict-marker content inside the six settling run records
of the two cascades: a batch `checkout --theirs/--ours` pass over the
rename-detected run files reported success while leaving the merged
working-tree content in place. It was caught by direct read-back
before any gate or test ran on those files, and repaired by
restoring each record byte-exact from its owning side's blob (main's
trio from origin/main, the branch's trio from `bc893074`); a
whole-tree marker sweep then read zero. The merge commit was amended
in place (never pushed in its defective form). (2) The first T405
re-execution attempt folded the unreconciled union index and refused
on the double successor for settling-20261204T042728Z-8c2ef2, after
writing its run record; the orphan record
(settling-20261206T040150Z-773e3a) was removed, the index reconciled
as above, and the pair re-executed clean. No duplicate run exists.

## Cascade figures (measured at execution)

- Baseline: ledger 1,232 lines / 1,182 claims, canonical SHA-256
  `7068f59556c6ab285eae59316db27b2b64ba4bce28b58eb596a829b48a445716`.
- Intake (`tools/ledger/import_bundle.py --spec
  specs/119-permutation-native-power-audit --date 2026-12-04`):
  **7 appended, 0 already canonical, 7 propositions.** The appended
  C119-1..C119-7 lines are byte-identical to the branch originals at
  `bc893074`. Spec 122's claims were not re-intaken: they are already
  canonical on main, and the merged ledger carries each exactly
  once. Ledger 1,232 → **1,239 lines / 1,189 claims**, canonical
  SHA-256
  `7a75932e4ff26ba31e3e06902ae1da0d0624696a807a60fe1654cc4c365968ee`;
  `validate_ledger.py` PASS — 1,189 claims (bundle 1,166, extracted
  23); falsifier coverage 1,180 of 1,189 (the 9 gaps are the
  pre-existing extracted-population gaps; all seven new claims carry
  falsifiers).
- `verify-canonicals` over the grown build, before the pin moved:
  **6/6 PASS**.
- T405 pair re-executed with the canonical invocations taken
  verbatim from the incumbent records' `run.key.command`: incumbent
  `settling-20261206T040339Z-3bcd54`, full-register
  `settling-20261206T040340Z-1a56bd`. Both result blocks are equal
  to the superseded generation's
  (`settling-20261206T022253Z-086161`,
  `settling-20261206T022330Z-eec9c0`) in every block except `run`
  and `pins`.
- Stage 4 dual-run comparison re-filed at
  `specs/086-winning-combination-adoption/records/stage-4-dual-run-comparison.json`;
  its diff is exactly the ledger pin (sha256 + lines).
- Materialization re-run `settling-20261206T040340Z-b29819`: the
  assignment sets are unchanged (incumbent 94 assignments,
  full-register 286, H003 out of frame).
- Pin refreshed at **re_derivations[46]** of
  `glossa-indus/ledger/settling-canonical.json`;
  `provenance.ledger` moved in the same motion (1,232 → 1,239
  lines; expectations_changed false).
- Legacy-index completion pass: 1 act appended (the legacy entry
  act for re-derivation [46]); folded census 198 entries.
- Taxonomy: Spec 119 placed in `program-map-taxonomy.json` under
  Program infrastructure / Governance, lifecycle & generated
  layers, immediately after Spec 122 — the placement the branch's
  own cascade used — alongside the other registered studies of
  record.
- Program map regenerated: 1,189 claims · 123 studies · 29 unjudged
  · 0 judgment calls.
- Matrix regenerated: 1,712 cells (`matrix.json` SHA-256
  `64b4930c224c5269afdbb231d24f9e8f94504a289748e085d73311c54b189737`).
- Evidence map regenerated: 1,838 elements, 1,712 edges, falsifier
  census 1,180 of 1,189, settling runs carried 2 (`map-data.json`
  SHA-256
  `409e42cf4f4aa267cacfe053560aa9c022d3698909213d02a6b554dbd02da114`).
  Generation order note: the map refuses a stale matrix (truth
  flows one way), and it refused each superseded run generation in
  turn until both were departed; the departures below therefore
  precede the map in execution order.
- Departures (this cascade commit): six run records depart the
  store, each with its departure act in
  `glossa-indus/ledger/runs/run-index.jsonl` carrying blob hashes
  and the merge commit `813310f1a7b6c672fd3edc92c797a581a61344fb`
  as `superseded_by_commit`, under run-defs v3 §7.1: the Spec 122
  cascade's generation (`settling-20261206T022253Z-086161`,
  `settling-20261206T022330Z-eec9c0`,
  `settling-20261206T022253Z-2bb75e`), superseded by this cascade's
  pair and materialization over the grown ledger; and the unlanded
  branch cascade's generation
  (`settling-20261205T045336Z-9a3709`,
  `settling-20261205T045810Z-58fe69`,
  `settling-20261205T045810Z-5e3db2`), executed over the branch's
  1,233-line build (ledger
  `260d53bcf38de48b8495f1efefe66be15e1ee8953a1882d11d036ab5b6d5f493`),
  which never landed — a run over a different build cannot be
  carried by the merged build's evidence map (D-D). First-draft
  departure acts named the merge commit in short form; the census
  suites caught the defect (`superseded_by_commit` must be a full
  commit id) and the acts were corrected before landing.
- Census pins updated from the regenerated actuals in
  `backend/tests/test_program_map_conformance.py`,
  `backend/tests/test_spec086_map.py`,
  `backend/tests/test_spec086_ledger_gate.py`,
  `backend/tests/test_spec095_stage4_instantiation.py`,
  `backend/tests/test_spec095_t403_dashboard.py` (including the
  T405 run of record, now `settling-20261206T040339Z-3bcd54`) and
  the frontend e2e census texts (1,189). The five census files
  under the CI-parity venv: rounds 94 passed / 20 failed → 110
  passed / 4 failed → 113 passed / 1 failed → **114 passed** on the
  exact tree. Every failure in every round was a census literal of
  the kinds above or the departure-act defect named there; no
  threshold or assertion structure changed.
- Closing ledger gate over the final tree
  (`check_ledger_gate.py`): **32 PASS / 0 FAIL / 1 NOT-RUN —
  RESULT: PASS**.

## Serialization note

This cascade executed once, in the preserved leg clone
(`leg3-spec119-2026-12-05` under the glossa worktree root on
tower-compute), over the merge of origin/main `7240ff79` into
`spec-119-registration`, under the owner clearances named in the
summary. The standing clone `round-s-tooling-fix-20261129` was not
used and not modified.
