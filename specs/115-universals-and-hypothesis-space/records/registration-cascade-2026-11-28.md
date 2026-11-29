# Spec 115 registration cascade — 2026-11-28

The record of the claims-ledger intake cascade that carried the ten
Spec 115 claims (C115-1..C115-10) onto the canonical ledger, executed
2026-11-28 in the registration worktree (spec113-reg-20261128,
branch spec-115-registration). The discipline followed is the standing
one (run-defs v3 §7; the Spec 113 registration cascade record is the
procedure of record): intake, canonical verification, the T405 pair
re-executed over the grown build, the pin refreshed as a new
re-derivation, the generated layers regenerated, the superseded
generation departed, and every census pin updated from the regenerated
actuals. Every figure below was measured in the worktree at execution
time.

## Serialization disclosure

Main advanced twice around this landing, and the cascade executed
exactly once. The branch was taken from 4dc35ef1 (the merge of
PR #830); before execution began, origin/main had advanced to
8a774ad0 (PR #831, the Spec 113 post-2000 REM supplement harvest
record), and the branch was fast-forwarded onto the new main before
any cascade step ran — the supplement record touches no ledger or
cascade surface, and the baseline below is the 8a774ad0 build. During
the landing, main advanced again to 8105443d (PRs #832–#835: the
spec-kit-aee currency audit, the Spec 109 Cypro-Minoan comparanda
assembly, Round R of the Meroitic paper review, and the F-era claims
intake, which appended 0 claims under D-B). None of those landings
touches the claims ledger (at 8105443d the ledger still stands at
1,180 lines, canonical SHA-256 0e0f2541…), the run store, the
generated layers, or any file in this cascade's surface, so the
cascade was not re-executed: it ran once, over the merged build
described below, and this branch's diff against the new main is
confined to disjoint files. Three execution incidents are disclosed
on their face: (1) the first compare invocation named the new runs
by run id where the tool takes record paths and failed with a
FileNotFoundError before writing anything; the comparison was
re-executed with the record paths and its diff against the previous
filing is exactly the ledger pin. (An intermediate driver step had
copied the failed invocation's empty output over the filed
comparison in the working tree; the file was restored from git
before the correct re-execution, and no commit ever carried the
empty bytes.) (2) The gated matrix publication was first attempted
while the evidence map still stood at the prior build and was
refused on the map legs (V2/V5), and the gated map publication was
refused while the departed generation's entries stood unaccounted
(V11) — the standing order was followed: the layers were generated
plain, the superseded generation departed at the registration
commit, its departure acts were appended, and both gated
publications were then re-run over the final tree and passed the
full gate, so the published bytes are the gated bytes. (3) The
census suite ran as a single detached instance per round, writing
to a file; no duplicate launch occurred. The census pins, the
departure acts, the legacy-index act and this record land in the
completion commit, following the Spec 112/113 form.

## The baseline and the growth

- Baseline (main at 8a774ad0): ledger 1,180 lines, canonical
  SHA-256 0e0f25419788fdd0da4d4a79f27e3ead5cabcec811d561d2dbbc5583e064eb55;
  settling generation of record settling-20261128T183524Z-9996b7
  (incumbent), settling-20261128T183535Z-d0420e (full-register),
  settling-20261128T183557Z-a66f2c (materialization); pin
  re_derivations[38].
- AEE assessment: outcome iterate, ten claims assessed, 43
  failure modes, 20 residual unknowns; all ten claims draft-capped
  below the 0.70 threshold, all below 'explained' under the stage
  cap. Filed at records/aee-assessment-2026-11-28.json (schema
  1.0, methodology 2.0, project 115-universals-and-hypothesis-space,
  phase after_plan), computed by the repo's own AEE engine over
  aee-claims.json, in the same form as Spec 113's filed assessment.
- TC-115-01 (package form): PASS — bundle ids and order equal
  claims.md C115-1..C115-10; every claim carries a falsifier and a
  does-not-establish line in both files; spec.md states the
  objective, the layer and its validation, the census, the
  adjudication design with its frozen decision rule, the
  sequencing, the non-interference, and the kill criteria. The
  check is filed at records/tc115-01-package-form.py and was run
  with payload exit 0.
- TC-115-02 (universals validation reproduction): PASS — the
  harness re-run reproduces the filed validation output
  (records/universals-validation-output.json) semantically exactly:
  the 11-member panel inside every bound under widening rule W,
  and all five constructed violations rejected.
- TC-115-03 (census form): PASS. TC-115-04 (adjudication design
  form): PASS. TC-115-05 (preflight execution record): PASS —
  Part 3's conformance preflight executed in full at this landing.
  TC-115-06 (non-interference): PASS — the tree diff over Specs
  098/102/107/109/110/111/112/113 against origin/main is empty.
  The checks are filed at records/tc115-02-validation-reproduction.py
  and records/tc115-03-04-05-06.py.
- Taxonomy: Spec 115 placed in program-map-taxonomy.json under
  Program infrastructure / Governance, lifecycle & generated
  layers, alongside Specs 109–113 — the taxonomy carries no
  same-family study placement for it, its studies being flat under
  domain/subdomain; studies count 115.
- Intake: 10 appended, 0 already canonical, 10 propositions.
  Ledger 1,180 → 1,190 lines. validate_ledger PASS, errors
  none: 1,140 claims (bundle 1,117, extracted 23); falsifier
  coverage 1,131 of 1,140.
- Canonical verification before the pin moved: verify-canonicals
  6/6 PASS over the grown build.
- The T405 pair, re-executed with the canonical invocations (scope
  verbatim from the incumbent records' key.command, 286 Mahadevan
  signs): incumbent run settling-20261129T024931Z-eecfb5,
  full-register run settling-20261129T024931Z-8cbeb8. Both
  result blocks are byte-equal to the superseded generation's, and
  the records are equal in every block except run and pins —
  the only difference is the ledger pin itself. The Stage 4
  dual-run comparison was re-filed at
  specs/086-winning-combination-adoption/records/stage-4-dual-run-comparison.json;
  its diff against the previous filing is exactly the ledger pin
  (sha256 + lines).
- Materialization re-run: settling-20261129T024932Z-b2fab5; the
  assignment sets are unchanged (incumbent 94 assignments,
  full-register 286, H003 out of frame).
- Canonical hash of the grown ledger:
  6d4240450614638a39ca22ccd0ea8bd5d03bf4aaddbb313dd0f225fec2d8a04b
  (1,190 lines).
- Pin refresh: re_derivations entry [39] appended to
  glossa-indus/ledger/settling-canonical.json in the established
  form (prior pin 0e0f2541…/1,180 → new pin 6d424045…/1,190,
  expectations_changed false, verification naming the pair, the
  comparison and the materialization; the act text records this
  registration and its commission, the owner's 2026-11-28
  possibility-space directive), and provenance.ledger
  moved in the same motion.

## The generated layers and the census

- Matrix: 1,663 cells (matrix.json SHA-256 6e4182b3…).
- Evidence map: 1,789 elements (1,140 claims); edges 1,663;
  falsifier census 1,131 of 1,140 claims carry a falsifier, the
  same 9 pre-existing gaps (the ten Spec 115 claims all carry
  falsifiers); settling runs carried: 2 (the new pair).
- Program map: 1,140 claims · 115 studies · 28 unjudged studies ·
  0 judgment calls; claims by governing class: positive 10,
  negative 7, open 1,121, closed_other 2.
- Census pins updated from the regenerated actuals:
  backend/tests/test_program_map_conformance.py,
  backend/tests/test_spec086_map.py,
  backend/tests/test_spec086_ledger_gate.py,
  backend/tests/test_spec095_stage4_instantiation.py,
  backend/tests/test_spec095_t403_dashboard.py (including the
  T405 run of record, now settling-20261129T024931Z-eecfb5), and
  the two frontend e2e census texts (1,140). Over the final tree
  the five files pass: 114 passed (pin-correction rounds over
  the cascade trees: 19 failed / 95 passed, then 5 failed / 109
  passed, then 4 failed / 110 passed, then 2 failed / 112 passed,
  then 1 failed / 113 passed, then 0 — every failure a census pin
  read from the regenerated actuals).
- Ledger gate over the final tree: 32 PASS / 0 FAIL / 1 NOT-RUN —
  RESULT: PASS.

## Finalization

- Registration commit: 6af98e91ac58d50a4be28549f4e2b14e662648ae
  (the Spec 115 package, the AEE assessment and its ledger files,
  the taxonomy placement, the grown ledger, the refreshed
  canonical, the re-filed comparison, the new run records, the
  assignment sets, the matrix, the evidence map and the program
  map).
- Departures (this completion commit): the superseded generation's
  three run records (9996b7, d0420e, a66f2c) depart the store under
  run-defs v3 §7.1; their departure acts in run-index.jsonl name
  the records, their blob hashes, and the registration commit as
  superseded_by_commit. The legacy-index completion pass appended
  the legacy entry act for re-derivation [39] (folded census 164
  entries). Both gated publications were re-run over the final
  tree and passed the full gate, so the published bytes are the
  gated bytes.
- No standing, verdict or tally moved anywhere in the program: the
  ten claims entered at stage created, status draft, and the
  cascade's only ledger effect is their intake. Part 3's
  adjudication batteries have not run, the layer has not been
  applied to any live candidate, and no candidate of any kind was
  scored under Spec 115 at this landing.

*This record was executed by an AI agent (Muse, via Muse) at the
direction of Tristen Pierson, per constitution sec. VI.*
