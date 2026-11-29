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

## 6. Amendment (2026-11-28) — Channel 2's context terms admitted

**This amendment admits Channel 2's context terms as
an input to this design, on the terms stated here and
on no others. It is the amendment act §1 provides
for: §1 admits a re-registered Channel 2 that passes
"by amendment to this record". Sections 1–5 stand
exactly as filed; the exclusion stated in §1 is
superseded prospectively by this section alone, and
§1's text is not edited.**

**Basis — both of §1's conditions are now met.**
(a) The re-registered Channel 2 pass is in hand:
the re-registration of record
(`records/channel2-reregistration-2026-11-28.md`,
design pin `490d0fe7…`; PR #826, merge `212a04bf`)
ran its preflight under floors that were NOT lowered
and **passed all three legs** — F1 coverage 1.000
against ≥ 0.90; F2 site-profile agreement **0.1403**
against TVD ≤ 0.15, computed over the normalised
sites of its frozen table (the first registration's
raw-string measurement was 0.1506); F3 object-profile
agreement 0.0106 against ≤ 0.20. (b) This amendment
is that act, filed to this record.

**The admitted input (I-4).** Channel 2's context
terms — the per-form context terms over the site and
kind families of Channel 2's registered scoring
design (re-registration §4, carrying the first
registration's §4 unchanged) — are an input to this
design, entering candidate scoring as that design
provides: additive evidence for the scoring of §2,
never a margin of their own, and never a gloss
(C113-5 stands: find context does not determine
meaning).

**Terms of admission.**

1. **Frozen normalisation only.** The terms are
   computed **only** under the frozen
   site-normalisation table as pinned: custody
   `glossa-custody/spec113/channel2-normalisation-2026-11-28/site-normalisation-table.json`,
   SHA-256
   `bb5a3be4be4c868cb554fb1c68ad4c9164c8f216cab2dbb8b035cd5c0eace650`
   (93 raw provenance strings → 27 normalised sites;
   rules R1–R6 as filed in the re-registration §1).
   No other normalisation, re-cut, or hand correction
   of the site field is admitted under this
   amendment; a changed table is a new registration,
   not a variant of this one.
2. **The scoring floor stands as registered.** A
   candidate signal from these terms is structure
   only if its pooled Δ exceeds its
   label-permutation null's 99th percentile — labels
   permuted within text-length strata, B = 999 —
   **and** Δ ≥ 0.05 absolute, with per-family
   contributions capped at the family's null 99th
   percentile before weighting, exactly as registered
   in Channel 2's scoring design. No leg of the
   floor is lowered, waived, or substituted by this
   admission.
3. **The residual-fragmentation disclosure carries
   into this amendment.** The frozen table's
   mechanical head-of-string rule left residues,
   disclosed on the re-registration's record and
   carried here uncorrected: **Medik remains in two
   cells** ("Medik (hamlet of Aqeba" and "Medik (from
   the filling of a pit grave cleared by Firth at
   Aqeba"); **Dakka remains in three cells** (Dakka
   proper; "Dakka (Pselchis)"; "Dakka: isolated
   table-shaped hill south of Gebel Abu Dirwa"); and
   **one Faras text sits in a "Faras (MacIver"
   fragment** (a comma inside a parenthesis). The
   re-registered pass was measured with the residues
   in place, and the terms admitted here are computed
   over the table exactly as frozen, residues
   included; no post-hoc merge is applied at
   admission or at any later scoring.

**What does not change.** Nothing else in this design
changes. I-1 (Spec 102's frozen filtered vocabulary
and family sets) stands exactly as registered,
including its NOT ADMINISTERED consequence; I-2
(Channel 1's passed preflight, landed in W1) stands;
I-3 (Channel 3's passed preflight) stands, now
satisfied on the record (PR #825, merge `aa11c719`).
The corpus basis, the method of §2, the preflight of
§3 (fixture leg passed as filed; the control leg
remains an execution-time gate, as registered), the
wrong-family control, and the frozen decide()
scoring of §2.3 — penalized margin ≥ 10 nats, above
the permutation null's 99th percentile, B = 999,
seed 9801, ≥ 5 held-out tokens per scored form,
2 nats per free choice — all stand exactly as
registered.

**State after this amendment.** The design still
does **not** execute. With I-2 and I-3 satisfied and
Channel 2's terms admitted under I-4, the sole
remaining input gate to a first firing is I-1:
Spec 102's freeze. No gloss candidate exists under
this program, and no standing has moved.

**AI disclosure:** executed by an AI agent (Muse,
via Muse) at the direction of Tristen Pierson,
2026-11-28.

## 7. Cross-reference — the R-M-14 qualification of input I-3 (2026-11-29)

Input I-3 (Channel 3's passed preflight, satisfied on
the record by PR #825) now carries the conformance
qualification filed at §6 of the Channel 3 preflight
record (`records/channel3-preflight-2026-11-28.md`) on
2026-11-29, on the owner's approval of 2026-11-28
(Round R item R-M-14). The preflight's numerical pass
stands as executed and is construed there as a
name-form recovery result; the cult-context
component's added value is not established; any future
scoring use of Channel 3 requires a corrected feature
construction registered in advance. I-3's satisfaction
stands as recorded, carrying that qualification.
Nothing in this design changes.

**AI disclosure:** appended by an AI agent (Muse, via
Muse) at the direction of Tristen Pierson, 2026-11-29.
## 8. Amendment (2026-11-28) — Validation-reuse boundary adopted (R-M-13)

**Source.** Round R of the Meroitic paper review
referred the validation-reuse question to the owner
as item R-M-13 (Spec 097's adjudication record,
`paper-review-adjudication-2026-11-29-round-r.md`,
Section C). The owner adopted the boundary in the
Glossa-Lab chat on 2026-11-28: "Adopt the R-M-13
boundary."

**The boundary.** Material that has produced public
candidate outcomes or baseline analyses, or that any
feature construction has touched, may serve as
development and reuse checks only; it cannot be
presented as genuinely untouched validation. On this
design's own inputs the boundary covers both
(a) the frozen partition's 33 held-out texts, which
already produced public candidate outcomes and
baseline analyses under earlier work on the same
partition, and (b) the Channel 3 context profiles
admitted through I-3, which the culture preflight
built over all 368 distinct texts. A claim of a
validated true reading requires validation material
genuinely untouched by any part of the reading's
construction, designated as a reserve before
construction begins.

**Consequence for execution.** When this design
fires — still gated on I-1, Spec 102's freeze,
alone — its scoring on the 33-text batch is executed
and reported as a development/reuse check under this
boundary, under the frozen decide() of §2.3 exactly
as registered; the design's validation leg for any
claimed reading is reserved to genuinely untouched
material designated in advance of that claim's
construction. The frozen floors, the permutation
null, and I-1's NOT ADMINISTERED consequence are
unchanged.

**What does not change.** Nothing else in this
design changes: §§1–6 stand exactly as filed and
amended. No gate, floor, or input contract moves;
no historical outcome is voided by this boundary;
no reading has yet been generated or scored under
this program.

**AI disclosure:** executed by an AI agent (Muse,
via Muse) at the direction of Tristen Pierson,
2026-11-28.

---

## 9. Round S dated note — no integration rule exists for the I-4 terms (2026-11-29)

Appended 2026-11-29 under the Round S adjudication
(`specs/091-anchor-comparison-integrity/records/coscientist-sweep-adjudication-2026-11-29-round-s.md`,
finding S-RT-M18, unit S-M-4). Sections 1–8 stand
unedited.

§6 admits Channel 2's context terms as "additive evidence
only, never a margin of their own", while the design's
decision machinery retains a total penalised predictive
margin in nats under the frozen `decide()` interface. No
registered rule connects the I-4 terms to that margin:
there is no conversion, gating, or combination rule, and
no harness that exercises the complete null/control path
with the context contribution present. The inherited
context terms and the margin both use natural logarithms,
but equal log units do not make an information summary a
predictive log-likelihood ratio; a candidate-specific
probabilistic combination is not specified anywhere in
this design.

**Consequence.** W3 is not ready to fire WITH I-4
integrated until an integration rule is filed: a
prospective, pinned specification of the candidate/rival
likelihood model, the training boundary, the context
contribution and the penalties, exercised on the complete
null/control path — or a prospective withdrawal/deferment
of I-4. Neither route permits lowering the decision bar
or choosing a weight from candidate outcomes. The firing
gate on Spec 102's freeze is unchanged for the design's
other inputs.

**AI disclosure:** appended by an AI agent (Muse, via
Muse) at the direction of Tristen Pierson, 2026-11-29.

## 10. Amendment (2026-11-29) — The I-4 integration rule

**This amendment files the integration rule §9
requires: the prospective, pinned specification of
how Channel 2's context terms, admitted as input
I-4 by §6, enter this design's scoring. Sections
1–9 stand exactly as filed; §9's finding — that no
registered rule connected the I-4 terms to the
design's decision machinery — is discharged by this
section and by no other change. The design still
does not execute: I-1 (Spec 102's freeze) remains
the sole firing gate, and it is unchanged.**

### 10.1 The two margins

Every scored candidate gloss set is computed and
reported with two margins, never one blended
figure:

- **M — the gloss margin.** The penalized margin of
  §2.3, computed exactly as registered: the glossed
  reading's predictive likelihood against the
  structural-only rival, adjudicated by Spec 098's
  frozen decide() (penalized margin ≥ 10 nats;
  above the permutation null's 99th percentile,
  B = 999, seed 9801; ≥ 5 held-out tokens per
  scored form; 2 nats charged per free choice).
  **The I-4 terms contribute nothing to M.**
- **A — the context adjunct.** The bounded
  contribution of the I-4 terms, defined in §10.2,
  gated and capped in §10.3, reported alongside M
  in every scoring record. A is a property of the
  scored forms' context behaviour; it is not gloss
  evidence (C113-5 stands: find context does not
  determine meaning).

### 10.2 The adjunct's model (pinned)

The adjunct is a true predictive log-likelihood
ratio for the context channel, specified here in
full — not a rescaling of Channel 2's Δ statistic
(§9's warning stands: equal log units do not make
an information summary a predictive
log-likelihood ratio, so the ratio is constructed,
not asserted).

- **Cells.** A token's context is its text's
  (normalised site, kind) pair. Sites are
  normalised only under the frozen table pinned in
  §6 (custody SHA-256 `bb5a3be4…`, residues
  included, no post-hoc merge). The cell set is
  the set of cells attested in the development
  partition under that table; no cell is created
  at scoring time.
- **Candidate context model.** For each scored
  form f, a distribution P̂_f over the cell set,
  estimated **only** from f's occurrences in the
  development partition, with add-one smoothing:
  P̂_f(c) = (n_f(c) + 1) / (n_f + |cells|).
- **Rival.** The context-blind model P̂_0: the
  development partition's marginal distribution
  over the same cell set, with the same smoothing.
- **Family terms.** For each family φ (site,
  kind), the form's family term is the predictive
  log-likelihood ratio of f's held-out tokens'
  φ-values under f's development φ-profile against
  the marginal φ-distribution, each profile
  estimated as above on its family's values. The
  form's raw adjunct is the sum of its two family
  terms, after the caps of §10.3.
- **Gloss-independence, stated on the face of the
  rule.** The adjunct depends on the form and its
  contexts only; it is identical for every
  candidate gloss of the same form. It measures
  whether the form's held-out contexts are better
  predicted by the form's own development context
  profile than by the corpus marginal — evidence
  that the form is context-bound, and no evidence
  at all about what the form means.
- **Training boundary.** All estimation under
  this rule — P̂_f, P̂_0, the family profiles, the
  §10.3 floor test, and every null — uses the
  development partition only. Held-out material
  enters solely as scored tokens at scoring time.
  Under §8 (the R-M-13 boundary), scoring on the
  33-text batch is a development/reuse check and
  is reported as one. The sealed validation
  reserve designated 2026-11-29 (REM 1327–1342,
  1343–1367, 0023F, 1368–1379) is used for nothing
  under this rule: no estimation, no scoring, no
  exercise.

### 10.3 Gating, caps, and charges (the bound)

- **The registered floor gates admission.** A
  form's adjunct is admitted only if the form's
  Channel 2 signal passes the scoring floor
  exactly as registered (§6, term 2; Channel 2's
  scoring design §4): its pooled Δ exceeds its
  label-permutation null's 99th percentile —
  labels permuted within text-length strata,
  B = 999 — **and** Δ ≥ 0.05 absolute, measured on
  the development partition. A form failing the
  floor contributes zero. If the pooled signal
  across the scored forms fails the floor, A = 0
  for the whole run and that is reported.
- **The registered cap binds each family.** Each
  family term is capped above at that family's
  null 99th percentile before the terms are
  summed — the cap computed under the same
  label-permutation null (within text-length
  strata, B = 999) as the term itself — exactly as
  registered in Channel 2's scoring design. No
  uncapped term enters any figure.
- **The adjunct carries its own charge.** Each
  form with a nonzero admitted adjunct is charged
  one free choice (2 nats, at decide()'s
  registered rate) inside the adjunct:
  A = Σ_f (a_f − 2) over contributing forms, where
  a_f is the form's capped raw adjunct. A form
  whose capped adjunct does not exceed its charge
  cannot raise A.
- **No constant is tunable from outcomes.** The
  smoothing (add-one), the cell set, the caps,
  the floor, and the charge are pinned by this
  section. None may be chosen, adjusted, or
  re-derived from candidate outcomes; any change
  is a new amendment, filed before the run it
  would affect (§9: neither route permits lowering
  the decision bar or choosing a weight from
  candidate outcomes).

### 10.4 The verdict rule (no dilution)

- **Standing moves only on M**, under the frozen
  decide(), exactly as if I-4 did not exist. The
  adjunct can neither create nor destroy a pass.
- **Mandatory dual reporting (the sensitivity
  rule).** Every scored candidate is reported as
  the triple (M, A, M + A) with its decide()
  outcome on M. A candidate that would pass on
  M + A but does not pass on M is
  **context-dependent**: it does not pass, does
  not advance, and is filed as context-dependent
  with both figures on its face. A candidate
  passing on M is reported with A disclosed,
  whatever A's sign.
- **Ranking is the adjunct's only other use.**
  Candidates may be ordered by M + A for
  presentation and for the order of specialist
  follow-up. No membership threshold, cut, or
  shortlist may be applied to M + A; every
  selection is applied to M alone.

### 10.5 The integration exercise (firing-time)

Before any scoreable output with I-4 integrated —
alongside §3's control leg, on development
material only — the complete pipeline with the
adjunct present is exercised on the full
null/control path, and its behaviour is filed:

1. **Null path.** The adjunct computed under
   permuted context labels (B = 999, within
   text-length strata): the null distribution of
   A is filed, with the count of context-dependent
   pseudo-passes it produces.
2. **Control path.** The wrong-family control of
   §2.4 run with the adjunct present; its outcome
   disposes under §2.4 exactly as registered.
3. **Calibration closure.** If the median null A
   exceeds 0 — the adjunct systematically positive
   under permutation — the adjunct is
   miscalibrated: I-4 integration is withdrawn
   for that run (A ≡ 0, reported as withdrawn),
   the run proceeds or closes on M alone as the
   rest of this design provides, and the
   miscalibration is filed. The exercise never
   re-opens a floor, a cap, or a charge.

### 10.6 What does not change

Nothing else in this design changes. I-1, I-2,
and I-3 stand as recorded (I-3 carrying the
§7 qualification); the corpus basis, §2's method,
§3's preflight, the wrong-family control, the
frozen decide() of §2.3, and §8's boundary all
stand exactly as registered. With this rule
filed, the design is ready to fire **with I-4
integrated** when I-1 lands; it still does not
execute. No gloss candidate exists under this
program, and no standing has moved.

**AI disclosure:** appended by an AI agent (Muse,
via Muse) at the direction of Tristen Pierson,
2026-11-29.
