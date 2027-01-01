# Spec 136 — Registration cascade record (2027-01-01)

The ledger-growth cascade for the Spec 136 registration, executed
in the owner-approved mini-server clone
(~/glossa-work/spec135-battery-c-2027-01-01) on branch
spec/136-wave2-registration after the Spec 135 closing cascade
landed (PR #964, merge e550515a). Intake commit 91de66bd;
departures commit 10b70a2a. Every figure below was measured on
this build at execution time.

## 1. The registration

Eight claims (C136-1..8, drafts only) in the bundle file
specs/136-wave-2-comparator-wave/aee-claims.json: wave integrity;
Linear B (W2-2, priority 1 after the Battery C contingency
promotion recorded in records/contingency-check-2027-01-01.md);
Cypriot Syllabic Greek (W2-1, priority 2); Linear A (W2-3,
two-stage); Cypro-Minoan (W2-4); Proto-Elamite (W2-5, numeral
rule); Old Nubian (W2-6, two-stage); placeholders and
dispositions. Importer output: 8 appended, 0 already canonical,
8 propositions. Ledger validation after intake: PASS, no errors.

## 2. The ledger

- Before: 1,343 lines / 1,290 claims; canonical SHA-256
  5d6b1287d4cd92d21f875cd9c989a246cd7b0f453391b220874edc697d0f7acd.
- After: 1,351 lines / 1,298 claims; canonical SHA-256
  4e7a40b6207b01e65c9e5c59de2380cc21e926dfa63b497b96c1d8714fca125e.
- Append-only verified: the first 1,343 lines hash to the prior
  canonical exactly. Falsifier census after intake: 1,289 of
  1,298 claim entries carry a falsifier; the 9 without are the
  pre-existing extracted entries, unchanged.

## 3. The cascade

- verify-canonicals BEFORE the pin moves: 6/6 registered
  canonicals reproduce.
- T405 pair, executed verbatim from the superseded records
  run.key.command (code_version = intake commit 91de66bd):
  incumbent settling-20270101T161504Z-56196c, full-register
  settling-20270101T161506Z-71129c; each equals its superseded
  generation in every block except run and pins (programmatic
  diff verified).
- Materialization settling-20270101T161509Z-3bc9ee: incumbent
  73 assignments, full-register 286, H003 out of frame.
- Stage 4 comparison re-filed; diff exactly the ledger pin.
- settling-canonical.json: re_derivations[67] appended;
  provenance.ledger moved to 4e7a40b6... / 1,351 lines;
  expectations_changed: false. File SHA-256 after the refresh:
  5136ef9712bb98a714dcf9885714bb9ba2015239f017efcee4eb3ef6962ab2ef.
  verify-canonicals AFTER the refresh: 6/6.
- The prior trio (settling-20270101T143659Z-21e50b,
  settling-20270101T143702Z-999ecd,
  settling-20270101T143720Z-b43511) departed the store under
  run-defs v3 section 7.1: git rm in commit 10b70a2a, departure
  acts appended via glossa_lab.run_records.append_act naming
  that commit as superseded_by_commit.
- Legacy index: dry run 1 act; real run 1 act appended (the
  re_derivations[67] legacy event); folded census 282 entries.
  Run index stands at 600 acts.
- Program-map taxonomy amendment: the study
  136-wave-2-comparator-wave assigned to domain Program
  infrastructure, subdomain Governance, lifecycle & generated
  layers (the same assignment as Specs 133-135), appended to
  glossa-indus/map/program-map-taxonomy.json (studies 136 ->
  137); the map generator refuses unassigned spec directories,
  so the assignment precedes regeneration.
- Generated layers regenerated: program map 1,298 claims / 137
  studies / 29 unjudged studies / 1 judgment call
  (program-map.json SHA-256 966fbe6e...; finds d492b7dd...;
  html 3dfdbe02...); matrix 1,298 rows x 667 columns (documents
  339, anchors 287, research checks 31, studies 10), 1,827 cells
  (1,818 supports / 9 opposes), matrix.json SHA-256 c57b9565...;
  evidence map 1,965 elements / 1,827 edges, map-data.json
  SHA-256 1f680db7....
- Closing gates on this tree: check_ledger_gate.py --all: 32
  PASS / 0 FAIL / 1 NOT-RUN; --regen: 35 PASS / 0 FAIL /
  0 NOT-RUN.

## 4. Test census pins

Census pins in the five scoped ledger suites and the two e2e
specs were updated from the actuals of this build: claims
1290 -> 1298; ledger lines 1343 -> 1351; matrix cells and map
edges 1819 -> 1827 (supports 1810 -> 1818, opposes 9 unchanged);
falsifier-present 1281 -> 1289; claims untouched by any run
1289 -> 1297; bundle population 1267 -> 1275 (extracted 23
unchanged); draft status 1266 -> 1274; program-map open class
1268 -> 1276; evidence elements 1956 -> 1965; matrix columns
666 -> 667 (documents 338 -> 339: the wave freeze record became
a document column when the C136 claims cited it); the T403
dashboard named incumbent run updated to
settling-20270101T161504Z-56196c; e2e census text 1,290 ->
1,298 claims. The five suites and the repository CI stand as
the closing verification for the merge.

## 5. What this act does not do

No experiment is executed, no corpus is acquired beyond
census-admission verification, no claim standing moved, and no
placeholder is data. Execution legs are T136-4 onward, each
under its own act.

Addendum (same act): a second pin round followed from the same
actuals — studies 136 -> 137 in the ledger-gate census text, the
program-map conformance PIN_STUDIES, and the T403 dashboard
census, with the Program infrastructure domain total 56 -> 57
(the new study own assignment). Local verification on the
committed tree: a first full run of the five suites gave 110
passed / 4 failed, every failure a studies-count pin of this
growth; after the second round the four holdouts pass.
