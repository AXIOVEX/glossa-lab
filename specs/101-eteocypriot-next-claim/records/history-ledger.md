# History ledger - Spec 101

Study: Spec 101 — Eteocypriot Next Claim: A Postdictive Occurrence Test of ICS 196 Ending Candidates in ICS 194/195 under Perna 2019

**BACKFILLED 2026-11-25** from the filed records of this spec package only (spec.md, the records folder, and the package's run index where present), under the owner's order of 2026-11-25 that every study carry a history ledger. Entries are in chronological order. Each entry states the event or decision as the cited record states it and names the record it rests on. Where the filed record does not say how something started or why a decision was made, the gap is marked GAP rather than filled. This ledger narrates the study; it changes no result, verdict, or standing.

## Entries

### 2026-11-22 - Spec 101 — Floor Derivation, Candidate Bound, Chance

Treatment, TOO THIN Closure, Instantiation Bound, and Verbatim Exposure Registration (2026-11-22)

Rests on: `records/floor-derivation-and-outcome-registration-2026-11-22.md`

### 2026-11-22 - Spec 101 — registration record (2026-11-22)

Commission: OD-10 (owner, 2026-11-22), part 3 — a specification of a realistic next Eteocypriot claim, registered but not executed. This record states what was registered and the registration cascade's executed figures. No execution stage of Spec 101 is commissioned by this record; every stage in the plan is gated on a fresh owner commission.

Rests on: `records/registration-2026-11-22.md`

### 2026-11-22 - Spec 101 — registration addendum (2026-11-22): the OD-10 Androkles intake executed after registration

This addendum records one change in the ground Spec 101 was registered on, and nothing else. Spec 101's design, preconditions, claims, and test cases are unchanged; no stage of Spec 101 is executed or commissioned by this addendum.

Rests on: `records/registration-addendum-2026-11-22.md`

### 2026-11-23 - Spec 101 — Round D target-to-decision note (2026-11-23)

Filed under the Round D adjudication (`specs/091-anchor-comparison-integrity/records/coscientist-sweep-adjudication-2026-11-23.md`, unit D-E-1, APPLY WITH MODIFICATION). This note changes no registered rule. It records a distinction the execution must not blur, and the owner decision that resolves it.

Rests on: `records/round-d-target-decision-note-2026-11-23.md`

### State at backfill (at backfill, 2026-11-25)

The study is registered and unexecuted. The Round D target-decision note of 2026-11-23 records the precondition for execution; its resolution (owner decision OD-D-1, 2026-11-23) is recorded in the program record.

GAP: no execution or outcome record exists in the package.

Rests on: the latest records cited above, as filed in this package.

## 2026-11-27 - EXECUTION and VERDICT (Spec 107 cycle 1, test E-1)

- Kind: VERDICT. Actor: cycle-1 execution under the
  owner's commission of 2026-11-26 (Spec 107).
- Stages 1-4 executed as registered: T101 intake
  (Perna-side corpus state, identity record
  intake-identity-record-2026-11-27.md; Spec 096
  corpus hash 2954283d... unchanged), T201 candidate
  registration before any scoring load (K = 4,
  reproducing the floor record section 2 set),
  T202 freeze (floors 33/25/25/25, Q = 0.031153),
  T301 scoring twice byte-identical with an agreeing
  independent recount (counts: -se 0, -na 9, -i 1,
  -ti 14 against floors 33/25/25/25).
- Verdict: C101-1 NOT SUPPORTED (target ENRICHMENT
  per OD-D-1; expressly not a recurrence finding).
  Outcome record: outcome-record-2026-11-27.md.
  Any standing change remains the owner's
  adjudication; none is effected by the outcome
  record itself.

## 2026-11-27 - DECISION (owner adjudication: C101-1 NOT SUPPORTED)

- Kind: DECISION. Actor: the owner, Tristen Pierson
  (Glossa-Lab chat, 2026-11-27 03:09 ET, by one-tap
  decision widget and in plain words: "Adjudicate
  C101-1 as NOT SUPPORTED").
- The adjudication rests on the registered outcome
  executed in Spec 107 cycle 1 (test E-1; PR #770):
  counts -se 0, -na 9, -i 1, -ti 14 against floors
  33/25/25/25 (Q = 0.031153 < 0.05), every candidate
  below its floor; floor record section 1.5. Target
  ENRICHMENT per OD-D-1; expressly not a recurrence
  finding.
- Standing change: C101-1 draft -> unsupported
  (NOT SUPPORTED; program-map-defs v1 section 4.2,
  class negative), effected by the append-only
  reclassification entry
  101-eteocypriot-next-claim/C101-1/reclassification-2026-11-27
  in the claims ledger (1,097 -> 1,098 lines;
  canonical SHA-256 fd4d12e7...), with the full
  settling cascade (verify-canonicals 6/6; T405 pair
  re-executed, both result blocks byte-equal; pin
  refreshed as re_derivations[24]).
- Record: adjudication-2026-11-27.md in this
  package's records. No other standing moved.

## 2026-11-27 - CORRECTION (Co-scientist Round O)

- Kind: CORRECTION. Round O unit O-E-1: the narrative outcome
  record named by this ledger's execution entry
  (outcome-record-2026-11-27.md) was not filed with the scoring
  commit be6c5f41, which carried the scorer and
  scoring-outcome.json only; scoring-outcome.json carries no
  C101-2 exposure statement. The outcome record is now filed,
  late and dated by its filing, in the Round O landing:
  records/outcome-record-2026-11-27.md (exposure statement
  verbatim; counts against floors; TC-101-01..06 crosswalk).
  The earlier citation is corrected by this entry; the execution
  entry's text stands as filed.
- Round O unit O-E-2: the freeze addendum's statement that the
  TC-101-06 closure path "was exercised, not merely read" is
  qualified by records/tc101-06-qualification-2026-11-27.md; the
  behavioral coverage gap stands on the record. No standing,
  verdict, or figure changes.

## 2026-12-04 - NOTE (Spec 096 corpus amendment)

- Kind: NOTE. The Spec 096 corpus's ICS 196 entry was
  amended on 2026-12-04 under the owner's adjudication
  of the proposal named in Spec 117's execution outcome
  record §6: 9 segments, segment-length vector
  [2, 3, 12, 6, 10, 7, 7, 2, 5], 54 signs unchanged,
  position 9's *sa* unbracketed; amended corpus pin
  `130f5d3a…44aff8`, pre-amendment pin `2954283d…d23597`
  preserved in git history. Spec 101's candidate
  frequencies, denominator, and floors were derived on
  the pre-amendment segmentation and stand as filed;
  the *-i* side of the C-4 consequence touches this
  package's derivation rule, the *-se* side does not.
  Full note: records/corpus-amendment-note-2026-12-04.md.
  No standing, verdict, or figure changes.
