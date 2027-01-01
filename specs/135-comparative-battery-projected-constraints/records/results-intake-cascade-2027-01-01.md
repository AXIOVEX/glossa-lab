# Spec 135 — Results claims intake cascade record (2027-01-01)

The closing-phase ledger-growth cascade for the Spec 135 result
claims, executed in the owner-approved Battery C clone
(~/glossa-work/spec135-battery-c-2027-01-01 on mini-server;
owner approval for that clone given in the Glossa-Lab chat
2027-01-01 08:53 EST) after Battery C landed (PR #963, merge
f130be09). Intake commit bf24fa5d; departures commit 308340d3.
Every figure below was measured on this build at execution time.

## 1. The intake

Four result claims, one per battery family, each a draft under
its leg's own execution record, falsifier attached to each,
appended to the bundle in the further bundle file
specs/135-comparative-battery-projected-constraints/
claims-results.json (a bundle once intaken is never amended;
later claims ride a further bundle file, per the intake route's
own rule — the first draft of this act amended aee-claims.json
and was reverted before any cascade step consumed it, because
the settling source verification refuses a bundle whose recorded
hash no longer matches its file; the further-file route is the
sanctioned one, first instance Spec 107's
claims-m2-reregistration.json, and Spec 109's claims-r6.json):

- C135-10 Battery A result (SUPPORTED A2 Indus; A3 Indus and
  Meroitic-dev; NOT SUPPORTED as recorded; descriptives verdict-
  free), under records/battery-ab-results-2027-01-01.md.
- C135-11 Battery B result (B1/B3 SUPPORTED Indus-Meroitic-dev
  only; B2 NOT ADMINISTERED, all pairs; B4 intervals only),
  under records/battery-ab-results-2027-01-01.md.
- C135-12 Battery C result (A2/A3 SUPPORTED for all three
  admitted comparators; B1-style SUPPORTED 6 of 9, the three
  Eteocypriot-dev pooling pairs NOT SUPPORTED; named gaps
  untested), under records/battery-c-results-2027-01-01.md.
- C135-13 Battery D result (D1(i) NOT SUPPORTED; D1(ii),
  D1(iii), D2, D3(ii) NOT ADMINISTERED at their gates; D3(i)
  NOT SUPPORTED), under records/battery-d-results-2027-01-01.md.

Importer output, verbatim in substance: 4 appended, 9 already
canonical, 13 propositions. Ledger validation after intake:
PASS, no errors. Falsifier census after intake (matrix
generator): 1,281 of 1,290 claim entries carry a falsifier; the
9 without are the pre-existing extracted entries, unchanged.

## 2. The ledger

- Before: 1,339 lines / 1,286 claims; canonical SHA-256
  2c4490e30490510ba6268e8f70679253c395f90e5f4d59a0e659b7a47d20535f.
- After: 1,343 lines / 1,290 claims; canonical SHA-256
  5d6b1287d4cd92d21f875cd9c989a246cd7b0f453391b220874edc697d0f7acd.
- Append-only verified: the first 1,339 lines hash to the prior
  canonical exactly.

## 3. The cascade

- verify-canonicals BEFORE the pin moves: 6/6 registered
  canonicals reproduce.
- T405 pair, executed verbatim from the superseded records'
  run.key.command (code_version = intake commit bf24fa5d):
  incumbent settling-20270101T143659Z-21e50b, full-register
  settling-20270101T143702Z-999ecd; each equals its superseded
  generation in every block except run and pins (programmatic
  diff verified).
- Materialization settling-20270101T143720Z-b43511: incumbent
  73 assignments, full-register 286, H003 out of frame;
  assignment-sets.json updated by that run.
- Stage 4 comparison re-filed at
  specs/086-winning-combination-adoption/records/
  stage-4-dual-run-comparison.json; diff exactly the ledger pin.
- settling-canonical.json: re_derivations[66] appended;
  provenance.ledger moved to 5d6b1287... / 1,343 lines;
  expectations_changed: false. File SHA-256 after the refresh:
  5cfa96c03ad1fb6f1377526766de40a60434d100092a314eb88777035a15acc3.
  verify-canonicals AFTER the refresh: 6/6.
- The prior trio (settling-20270101T123144Z-464ef3,
  settling-20270101T123147Z-3eafd0,
  settling-20270101T123154Z-756ec7) departed the store under
  run-defs v3 section 7.1: git rm in commit 308340d3, departure
  acts appended via glossa_lab.run_records.append_act naming
  that commit as superseded_by_commit, with each record's git
  blob id and blob SHA-256.
- Legacy index: dry run 1 act; real run 1 act appended (the
  re_derivations[66] legacy event); folded census 277 entries.
  Run index stands at 591 acts.
- Generated layers regenerated in the same tree state: program
  map 1,290 claims / 136 studies / 29 unjudged studies /
  1 judgment call (program-map.json SHA-256 e2723c91...;
  finds a225ce5c...; html d514ac7e...); matrix 1,290 rows x 666
  columns (documents 338, anchors 287, research checks 31,
  studies 10), 1,819 cells (1,810 supports / 9 opposes),
  matrix.json SHA-256 fbc0cb78...; evidence map 1,956 elements /
  1,819 edges, map-data.json SHA-256 c17cf1a1....
- Closing gates on this tree: check_ledger_gate.py --all: 32
  PASS / 0 FAIL / 1 NOT-RUN; --regen: 35 PASS / 0 FAIL /
  0 NOT-RUN.

## 4. Test census pins

Census pins in the five scoped ledger suites
(backend/tests/test_spec086_ledger_gate.py, test_spec086_map.py,
test_program_map_conformance.py, test_spec095_t403_dashboard.py,
test_spec095_stage4_instantiation.py) were updated from the
actuals of this build, in the cascade commit and one pin
correction commit (fc1c361b): claims 1286 -> 1290; ledger lines
1339 -> 1343; matrix cells and map edges 1815 -> 1819 (supports
1806 -> 1810, opposes 9 unchanged); falsifier-present 1277 ->
1281; claims untouched by any run 1285 -> 1289; bundle
population 1263 -> 1267 (extracted 23 unchanged); draft status
1262 -> 1266; program-map open class 1264 -> 1268; evidence
elements 1949 -> 1956; matrix columns 663 -> 666 (documents
335 -> 338: the three battery execution records became document
columns when the result claims cited them); no-stage-recorded
54 -> 58 (the four result claims carry no stage, the recorded
consequence of the further-bundle-file route, as Spec 107's
C107-12 does); the T403 dashboard's named incumbent run updated
to settling-20270101T143659Z-21e50b. Verification: a pre-commit
run of the five suites gave 96 passed / 18 failed, every failure
a census pin of this growth; after the pin updates the suites
gave 109 passed / 5 failed (the second pin round above), and
each of the five holdouts then passed individually on the final
tree. The full five suites and the repository CI stand as the
closing verification for the merge.

## 5. What this act does not do

No claim's standing moved; the four result claims are drafts.
No reading, tier, or decipherment is asserted anywhere in this
cascade. The atlas DLA-R2 assessment and the RCPH/Ladder tie-in
record are filed alongside (records/dla-r2-assessment-2027-01-01.md,
records/rcph-ladder-tie-in-2027-01-01.md); the Ladder's own files
are untouched.
