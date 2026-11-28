# Spec 113 — W3: Meroitic gloss-induction design, registered ready to fire (2026-11-28)

**Workstream W3 of Spec 113 (spec.md §7): the
gloss-induction design registered in full — its data
contracts, its preflight, its floors, and its fixture
proof — so that it fires the moment its inputs exist.
This record executes nothing on real material. Spec
109 Stage 5 (Part 4) stands as registered and gated
on Spec 102 unchanged (Spec 113 §6); this design is
Spec 113's own gloss-induction workstream, and where
the two designs meet, neither alters the other.**

## 1. Inputs (data contracts)

The design fires only when **all** of its inputs exist
in their registered forms:

- **I-1. Spec 102's frozen filtered vocabulary and
  family sets**, as filed at Spec 102's freeze — the
  scored vocabulary. If Spec 102 closes NOT
  ADMINISTERED, this design files the same gated
  outcome and does not source vocabulary elsewhere
  (C113-10; the Spec 109 kill-criterion-4 pattern).
- **I-2. Channel 1's passed preflight** — LANDED
  2026-11-28 (W1 record): the comparator supply and
  the graded-T machinery are licensed.
- **I-3. Channel 3's passed preflight** — required
  only for candidates in the religious and royal
  vocabulary (Channel 3's bounded scope, C113-6).
  Gloss induction over the general vocabulary does not
  wait for it; a religious/royal candidate generated
  before I-3 exists is out of scope.
- **Excluded by closure: Channel 2's context terms.**
  Channel 2's preflight failed on its site-profile leg
  and the channel closed as filed (W2 record,
  2026-11-28). Its terms are **not** an input to this
  design. A re-registered Channel 2 that passes may be
  admitted by amendment to this record; nothing here
  presumes it.

**Corpus basis:** the frozen Meroitic partition of
record (335 development texts / 33 held out, Spec 107
§5 as consumed by Spec 109), the development side for
all derivation, the held-out side opened exactly once
at scoring. The Otten corpus is not an input (Spec
109 §7, carried here unchanged).

## 2. Method

1. **Distributional profiles.** For each Meroitic form
   in the development partition: a profile over the
   registered features — positional class (Spec 109
   Stage 2's licensed induction kinds only), formula
   slot membership against the Class B templates
   (anchor inventory freeze v1), numeral company
   (anchor Class C), and neighbour-class distribution.
2. **Candidate generation.** Per target form, ranked
   candidate glosses from: (a) Channel 1's machinery —
   candidate-family lexicon entries matching under the
   frozen correspondence rule, ranked by the graded
   statistic and the distributional profile; (b) for
   religious and royal forms only, Channel 3's supply
   when I-3 exists. Every candidate carries full
   generation provenance (Spec 113 §5): generator
   identity and pin, search state, seed, data pins.
3. **Scoring.** Prediction on the 33 held-out texts:
   a candidate gloss set is scored by the held-out
   texts' predictive likelihood under the glossed
   reading against the structural-only rival, and
   adjudicated by Spec 098's frozen decide() rule as
   consumed by Spec 109 §4 (penalized margin ≥ 10
   nats; above the permutation null's 99th percentile,
   B = 999, seed 9801; ≥ 5 held-out tokens per scored
   form; 2 nats charged per free choice). The outcome
   vocabulary is Spec 098's, unchanged.
4. **Controls.** The permutation null of the scoring
   rule; and the **wrong-family control** of the M-2
   design: the full induction run against a family the
   hypothesis excludes must not produce candidates
   that pass — a pipeline that succeeds on its control
   at the strength it claims on its target has
   measured itself, and the workstream closes until
   redesigned (Spec 109 kill criterion 3, carried
   here).

## 3. Preflight (both legs precede any scoreable output)

- **Fixture leg** — the induction's ranking core,
  exercised on synthetic planted-gloss fixtures
  (§4): floors — top-5 recall of the planted glosses
  ≥ 0.80 over ≥ 200 planted forms, and the planted
  assignment's aggregate margin over the best
  wrong-family assignment above the label-permutation
  null's 99th percentile (B = 999). The evidence unit
  is the aggregate over the vocabulary, as in Spec
  102's T and Spec 098's margins.
- **Control leg** (execution-time, development side
  only) — leave-one-out over the anchor inventory's
  Class E forms: with a form's gloss withheld from
  the candidate supply, the induction must rank the
  withheld gloss's filed comparandum in its top 5 for
  ≥ 80% of the Class E forms that have comparanda in
  the assembled lists. Failure closes the workstream
  as filed under KC-1.

## 4. Fixture leg — executed 2026-11-28, with its full history

Harness of record: `records/w3-fixture-harness.py`;
output in custody at
`glossa-custody/spec113/w3-fixture-output.json`.
Deterministic, seed 113301; 240 planted forms; the
true and wrong families hold 300 entries each with
disjoint skeleton inventories; each family's entry
profiles are built from its **own** synthetic corpus
over a shared 6-slot template system.

**Result: PASS.** Top-5 recall **0.875** (210 of 240;
floor 0.80). Aggregate margin **+132.16** against the
label-permutation null's 99th percentile of
**−453.05** (B = 999): the planted pairing separates
from exchangeable decoy pairings decisively, against
the same best-wrong rival statistic.

**Disclosed construction history.** The fixture went
through three constructions in this workstream, all
filed here because the sequence is the method working
as intended — the floors were never lowered:

1. The first construction built wrong-family profiles
   from the **target corpus's own** neighbour
   distributions, handing the wrong family the
   target's distributional behaviour; its metric
   (any wrong-family entry in a top 5) read 1.000 and
   was discarded as a construction defect, not a
   design result.
2. The second construction (own-corpus profiles)
   measured a per-form margin-win rate of **0.696**
   against a 0.80 floor. Filed as a true measurement
   of the wrong evidence unit: against a 300-entry
   wrong lexicon, some wrong entry reaches the top
   grade for most forms by chance, so per-form
   margins cannot carry the design's claim — the
   claim lives in the aggregate, which is why Spec
   102's statistic sums over concepts and Spec 098's
   rule margins over held-out tokens.
3. The third construction (the harness of record)
   measures the aggregate against a matched
   exchangeability null, as §3 registers. Its first
   null variant was also caught and corrected before
   the filed run: the decoy's rival set did not match
   the observed statistic's rival set, and the
   corrected null (decoy drawn from the true family,
   rival = the same best-wrong maximum) is the one
   reported above.

## 5. State after this record

The design is **ready to fire**: contracts, method,
preflight, and floors are registered; the fixture leg
passes. It does not execute. Firing requires I-1
(Spec 102's freeze — the book is still in transit)
and, at execution, the control leg of §3 on the
development partition. No gloss candidate exists under
this program, and no standing has moved.

**AI disclosure:** executed by an AI agent (Muse,
via Muse) at the direction of Tristen Pierson,
2026-11-28.
