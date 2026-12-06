# Spec 119 registration cascade — record

Date: 2026-12-04 (execution 2026-12-04 23:47 ET – 2026-12-05, tower-compute)
Branch: `spec-119-registration`, off main at `7612c279` (the Spec 096 ICS 196 amendment merge, PR #894)
Registration commit: `c14332d2ebe48eb1cf8f112c84f504c5a6269d6d`

## Summary

Spec 119, the Permutation-Native Power Audit (RT-M2), is
registered. The registration fixes the audit of Spec 097's
Stage 4.2 affiliation test on its frozen machinery (the
published pipeline of record; the gold lexicon and ASJP
custody pins; the 12 scored concepts; the R1 NES and R2
Afroasiatic pools; `perm_p` at B = 10,000 over the
all-100-concept shuffle; the unmoved bar p < 0.01 AND
S ≥ 5); the (k, r) injection parameterisation (k of the 12
concepts designated truly corresponding per replicate,
each realised with probability r, exactly one synthetic
comparator form per designated concept, injected through
the matching machinery into the real pools, never into
the statistic; the frame prospective); the grid (2 pools
× k ∈ {0, 3, 6, 9, 12} × r ∈ {0.50, 0.75, 1.00} = 30
cells, 500 replicates per cell, derived seeds); the
outputs read from the permutation distribution directly
(P(pass) and P(S ≤ S_obs) per cell, with every replicate
filed); the reproduction gate before any replicate; the
two-question decision frame (Question A: exclusion of the
specified strong Afroasiatic model, R2 k = 9 r = 1.00, iff
P(S ≤ 1) < 0.05; Question B: compatibility of the
specified moderate NES model, R1 k = 6 r = 0.75, iff
P(S ≤ 4) ≥ 0.05, compatibility as non-exclusion, never
affiliation); the citation rule that OD-15's binomial θ
bounds are cited only as model-conditional until the
execution lands; and kill criteria KC-1..KC-4.
Registration only: no replicate was run, no form was
injected, and no question was answered. Execution is
task T009, a separate later landing.

## Ground truth

- Commission: the owner (Tristen Pierson) directed this
  registration and its execution in the Glossa-Lab chat
  on 2026-12-04 (23:42 ET), as Phase 2 item 1 of the
  rolling forward plan.
- Design sources: census §12 entry RT-M2; red-team
  finding M-10 (the binomial frame's withdrawal); the
  ChatGPT adjudication of 2026-12-04, item M4 (the
  (k, r) parameterisation and the two-question frame,
  attached to RT-M2 as adjudicated).
- Machinery: Spec 097 freeze v2 §4 and the filed
  Stage 4.2 results (R1 S = 4, p = 0.032596740325967405;
  R2 S = 1, p = 0.824017598240176); the published
  CODECHECK package at HEAD `59623d03` (pipeline-v2.py
  SHA-256 `2320efb2…`), cloned into Spec 119 custody on
  tower-compute for this study; its pool extractions
  verified identical to the custody pools (R1 374 forms,
  R2 496 forms) before any use.

## Verification at registration

- TC-119-01 package form: PASS (payload exit 0).
- TC-119-02 machinery and pins form, custody hash legs
  executed on tower-compute: PASS (payload exit 0).
- TC-119-03 injection construction: PASS (payload
  exit 0) — all 12 concepts expressible in both pools
  under §3's construction; both uninjected pools
  reproduce the filed S under `gloss_score()`.
- TC-119-04 grid and decision-frame form: PASS
  (payload exit 0).
- TC-119-05 non-interference: PASS (payload exit 0;
  the tree diff over every other spec against
  origin/main is confined to the cascade surfaces
  named in this record).
- AEE assessment (engine `aee` 1.5.3, adapter
  `.specify/extensions/aee/scripts/python/run_aee.py`,
  phase after_plan, input the spec's own
  `aee-claims.json`): outcome **iterate** — 7 claims
  assessed, 31 failure modes, 14 residual unknowns, all
  seven claims draft-capped below the 0.70 confidence
  threshold; schema 1.0, methodology 2.0. Filed at
  `records/aee-assessment-2026-12-04.json`,
  byte-identical to the generated assessment. The
  adapter wrapper exited 2: the engine's assessment
  completed and filed, but its append to the AEE
  epistemic ledger was refused on a pre-existing
  inconsistency in that ledger at its line 17 (expected
  sequence / previous_hash mismatch in the file as it
  stands on main; the file is unmodified by this
  cascade). Both numbers are the record; the wrapper's
  exit is not the assessment's verdict. The `aee`
  command was reached through a shim (`python -m aee`)
  because the glossa-ci venv's `aee` script carries a
  stale shebang, as in the Spec 118 cascade.

## The interleave (coordinator sequencing order, 2026-12-04)

This cascade and the Spec 122 registration cascade ran
concurrently in the standing landing clone and
interleaved on the shared claims ledger and settling
store: the Spec 122 intake (C122-1..C122-7) appended
between this cascade's intake and the second leg of its
T405 pair, and the Spec 122 cascade wrote its own T405
incumbent re-execution and materialization records into
the store before stopping, on the coordinator's order,
before any commit. Under that order this registration
finishes its cascade and lands first, carrying the
combined ledger and the combined store state; the Spec
122 package files (specs/122-eteocypriot-stratification/)
were not touched, deleted, or committed by this cascade,
and the Spec 122 cascade sequences after this landing.
Every figure below is the combined figure, stated as
such; the Spec 122 cascade's own record will re-derive
its figures over the landed state.

## Cascade figures (measured at execution)

- Intake (`tools/ledger/import_bundle.py --spec
  specs/119-permutation-native-power-audit --date
  2026-12-04`): 7 appended, 0 already canonical, 7
  propositions (ledger 1,219 → 1,226 lines at this
  intake; 1,233 after the interleaved Spec 122 intake).
- `validate_ledger.py` over the combined ledger:
  PASS — 1,233 lines; 1,183 claims (bundle 1,160,
  extracted 23); falsifier coverage 1,174 of 1,183 (the
  9 gaps are the pre-existing extracted-population
  gaps; all seven new claims carry falsifiers).
- Canonical hash of the combined ledger (SHA-256 of
  the file): `260d53bcf38de48b8495f1efefe66be15e1ee8953a1882d11d036ab5b6d5f493`.
- `run_settling.py verify-canonicals` over the grown
  build, before the pin moved: 6/6 registered
  canonicals reproduce.
- T405 pair re-executed with the canonical invocations
  taken verbatim from the incumbent records'
  `run.key.command` (including their `--scenario`
  legs): incumbent `settling-20261205T045335Z-4405e2`
  (over the 1,226-line intermediate build), full-register
  `settling-20261205T045336Z-9a3709` (over the 1,233-line
  combined build, the Spec 122 intake having landed
  between the pair's legs). Both result blocks
  byte-equal to the superseded generation's
  (`settling-20261204T042728Z-8c2ef2`,
  `settling-20261204T042728Z-f5b599`); the records are
  equal in every block except `run` and `pins`, and the
  pins differ only in the ledger pin. Because the pair
  straddled the interleave, the incumbent leg was
  re-executed once more over the combined build
  (`settling-20261205T045810Z-58fe69`) so the Stage 4
  dual-run comparison is one ledger build read two
  ways, as the comparison machinery requires.
- Stage 4 dual-run comparison re-filed at
  `specs/086-winning-combination-adoption/records/stage-4-dual-run-comparison.json`;
  its diff is exactly the ledger pin (sha256 + lines).
- Materialization re-run `settling-20261205T045810Z-5e3db2`:
  the assignment sets are unchanged (incumbent 94
  assignments, full-register 286, H003 out of frame).
- Canonical pin refreshed at `re_derivations[44]` of
  `glossa-indus/ledger/settling-canonical.json`;
  `provenance.ledger` moved in the same motion (1,219 →
  1,233 lines; expectations_changed false). The
  refresh's diff is a single hunk: the appended entry
  and the two provenance lines. The entry's reason
  states the combined growth (fourteen entries, both
  intakes) on its face.
- Matrix regenerated: 1,706 cells (`matrix.json`
  SHA-256 `d927cda6d1dcbb21c652ec56c16a84395e9d88f93727b9e92ffad88500994bd3`).
- Evidence map regenerated: 1,832 elements, 1,706
  edges, falsifier census 1,174 of 1,183, settling runs
  carried 2 (`map-data.json` SHA-256
  `287701a152023e342769e94104e7465c380360d3ff6407d94b52d81a2b7c6ee1`).
- Program map regenerated: 1,183 claims · 121 studies ·
  28 unjudged · 0 judgment calls.
- Legacy-index completion pass: 1 act appended (the
  legacy entry act for re-derivation [44]); folded
  census 187 entries.
- Departures (this completion commit): six run records
  depart the store, each with its departure act in
  `glossa-indus/ledger/runs/run-index.jsonl` carrying
  blob hashes and the registration commit as
  `superseded_by_commit`, under run-defs v3 §7.1: the
  superseded generation `settling-20261204T042728Z-8c2ef2`,
  `settling-20261204T042728Z-f5b599`,
  `settling-20261204T042813Z-8aa930`; this cascade's own
  intermediate-build incumbent
  `settling-20261205T045335Z-4405e2` (superseded by
  `settling-20261205T045810Z-58fe69` over the combined
  build); and the interleave's two Spec 122 store
  records, `settling-20261205T045340Z-ec8051` and
  `settling-20261205T045341Z-ed299e`, superseded by this
  cascade's same-build successors — the store must
  carry exactly the stored pair the comparison names
  (gate check V5) and one materialization of record,
  and the Spec 122 cascade re-executes its own pair
  when it sequences. The store as landed carries the
  pair (58fe69, 9a3709) and the materialization 5e3db2.
- Census pins updated from the regenerated actuals in
  `backend/tests/test_program_map_conformance.py`,
  `backend/tests/test_spec086_map.py`,
  `backend/tests/test_spec086_ledger_gate.py`,
  `backend/tests/test_spec095_stage4_instantiation.py`,
  `backend/tests/test_spec095_t403_dashboard.py`
  (including the T405 run of record, now
  `settling-20261205T045810Z-58fe69`). The five files
  under the tower venv: first run 94 passed / 20
  failed, every failure a census literal (claim, line,
  falsifier, cell, study, and element counts), the
  T405 run-of-record name, or the ledger gate's V5/V11
  store-state checks, each corrected from the
  regenerated actuals or by the departures above;
  second run 109 passed / 5 failed (five further
  census literals of the same kinds: stage and status
  counts, falsifier covered, claims untouched by any
  run, study nodes); third run 113 passed / 1 failed
  (the studies pin); the conformance file then passes
  alone, 7 passed — the five files green in full.
- Closing ledger gate over the final tree
  (`check_ledger_gate.py`): **32 PASS / 0 FAIL /
  1 NOT-RUN — RESULT: PASS**.

## Finalization

- Registration commit
  `c14332d2ebe48eb1cf8f112c84f504c5a6269d6d`: the Spec
  119 package, the AEE assessment and its generated
  files, the taxonomy placements (Spec 119's and, in
  the same combined file state, Spec 122's), the
  combined ledger, the refreshed canonical, the
  re-filed comparison, the new run records, the
  assignment sets, and the matrix.
- Departures and regenerated layers land in this
  completion commit, with the census pins and this
  record.
- Serialization: the interleave is recorded above;
  no competing registration landed during this
  cascade's execution (main stood at `7612c279`
  throughout; Specs 120 and 121 stood as open PRs
  sequenced by the coordinator, their cascades not
  run against this store).
