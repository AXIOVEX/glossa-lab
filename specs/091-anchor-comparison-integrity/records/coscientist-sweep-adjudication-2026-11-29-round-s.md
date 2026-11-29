# Co-scientist sweep adjudication — Round S (2026-11-29)

Round S of the standing Co-scientist loop: a red-team round.
An internal red team attacked all work since Round R plus the
standing results it rests on, in three passes (Spec 114 and
the Spec 113 Meroitic machinery, S-RT-M1..M19; Spec 115 in
all three parts including the executed batteries,
S-RT-U1..U23; Round R, the Eteocypriot front, the currency
audit and F-era intake, Spec 102 tooling, the REM harvest
and the forward plan, S-RT-R1..R22), and all three
Co-scientist sessions answered independently (Indus,
units S-I-1..S-I-10 with a separate change-control register;
Eteocypriot, units S-E-1..S-E-7; Meroitic, units S-M-1..S-M-11,
withdrawing its own Round R H5 discharge). This record
adjudicates everything into the record.

Scope: the records only, plus PROGRAM-STATE. No paper text
is edited anywhere in this landing, nothing is deposited,
no claim standing, verdict, bar, floor, or gate in any
spec changes, no registered text is rewritten, and no
original bytes are altered: every record-side act below is
a dated append or a dated new record, following the owning
spec's conventions. The Spec 102 tooling CODE fixes
(S-RT-R18/R19, S-M-8) are a separate worker's act and are
not touched here. The execution record's filed outcome is
not edited; the disputes and recommendations live in this
record and in the referred items (§8).

Base and sources. The round's work was based on origin/main
`46a4b500` (merge of PR #845, the Meroitic v5 deposit
record), in the fresh clone
`~/.syncyard/worktrees/glossa/round-s-adjudication-20261129`
on tower-compute; the flagged clone
`spec113-reg-20261128` was not used for any write. The red
team reports, the three sessions' responses, and the
battery execution record are held at the goal's
`hidden_files/round-s-2026-11-28/` (`redteam-meroitic-machinery.md`,
`redteam-spec115.md`, `redteam-rounds-records.md`,
`resp-meroitic.txt`, `resp-eteocypriot.txt`, `resp-indus.txt`,
`resp-indus-review-file.md`, `resp-indus-evidence.json`,
`exec115-via-github.md`). The sessions pinned the
repository at `6a4f2bf7` and each independently recounted
the recommendations ledger at 183 rows (145 done,
17 accepted, 0 open, 21 rejected).

Disposition vocabulary. APPLIED = the act named lands in
this round's PRs or in PROGRAM-STATE in this landing.
REJECTED = the attack failed or the session unit was not
sustained, with the ground stated. REFERRED = held for the
owner, with the referral stated; referred items change
nothing unless the owner rules. Counts are stated per
source in §9; each finding and unit is counted once, under
its primary disposition.

## 1. The B3 construction dispute (S-RT-U17/U18 against S-I-4) — recommendation stated; the ruling is REFERRED

The red team held that B3's INDETERMINATE is not a sound
construction of the frozen rule: the observed pattern
(Mohenjo-daro and Harappa removed, the remainder still
above the band) matches no registered outcome cell, so the
leg's outcome is UNFILED, and placing it under decision
row 2 as an "open scope limit" borrows a treatment §5/§7
reserve for legs indeterminate in advance.

The Indus session defended the whole-contract residual
construction, and **the session's residual construction is
the better reading of the text as written**: §3 mandates
exactly one of three outcomes for the leg; EXPLAINS and
DOES NOT EXPLAIN are each stated as iff conditions, and
both are false on the executed pattern; the INDETERMINATE
floor clause is stated as "if", not "only if"; row 2 is
not restricted to advance-declared indeterminacies — B2's
"otherwise INDETERMINATE" and B4's runtime clauses prove
runtime indeterminacies are contemplated by the same rule.

**Recommendation: B3 INDETERMINATE stands under the
residual construction.** The design gap is real and is
filed for a future design amendment: the observed pattern
is nowhere enumerated in the rule, and no mixture leg is
registered. Because a filed verdict's meaning was disputed
on the record, **the ruling itself is REFERRED to the
owner with both constructions** (this section states both;
the execution record's addendum carries the referral). No
verdict changes unless the owner rules the exclusive-floor
reading.

S-RT-U18's second arm — the mixture claim — is
**OVERSTATED in part** (S-I-5, concurred): the five
displayed strata hold 1,141 texts / 4,818 tokens; 195 texts
/ 793 tokens are subfloor or unassigned and form 42.25% of
the post-removal remainder, so the remainder comparison
does not isolate pooling among the named strata. A3 is a
ratio whose denominator and pair weights move with
composition, and finite-sample plug-in effects change when
sparse strata are pooled. Mixture/composition stands as a
**named untested lead, not an identified mechanism**.

## 2. B2-b: the multiset nonconformance (S-I-6, strengthening S-RT-U19) — REFERRED as an author decision

B2-b's local leaves-band clause fires exactly as written;
no Indus-level magnitude requirement is retrofitted into
it. But the leg does not hold the token multiset fixed.
From the public length histogram, the three compositions
hold **5,611 / 3,116 / 11,222 tokens**; they cannot be one
multiset, and identical seeds do not repair unequal
multisets. Design §3's governing sentence provides that
all comparisons hold the token multiset exactly fixed
within each leg and that any leg that cannot hold it fixed
is void, not reinterpreted; the design also contains the
incompatible recipe prescription that the execution
followed. The doubled median (0.5377) additionally
under-produces the excursion by 0.0594, about 70% of the
gap (S-RT-U19).

**REFERRED to the owner as an author decision: void vs
recipe-precedence waiver.** Consequences, stated in
advance: if the owner rules void, B2's EXPLAINS falls, B2
becomes indeterminate under the rule's remainder, and row
2 can still fire on B1 alone with length removed from the
named alternatives; the candidate's discharge wording then
needs the owner's corrected outcome statement (S-I-8).
A waiver, if granted, is filed as a waiver and cannot make
the matched-multiset description true. The historical
numbers and their local-clause result are preserved either
way. No verdict changes in this round.

S-RT-U23's unresolved leg is **RESOLVED downward**: design
§3 B2-b pre-specifies the halved/doubled transformation
(lengths ≥ 2 halved rounded up, remainder tokens dropped
from the final sequence; doubled per sequence by two draws
concatenated — design record lines 227–231, verified
first-hand in this adjudication). The executor did not
invent the transformation. U23 reduces to the verifier
spot-check point, which is noted and not further acted on.

## 3. V-ORD (S-RT-U22, S-I-7) — REFERRED for narrow ratification

The V-ORD leg's frozen text says "exactly; any deviation
voids the battery". The filed PASS rests on identical
integer counters with a **2.22e-16** summation-order
artifact, read under a general identity tolerance. The
construction is defensible in substance — the integer-count
invariant is the scientifically appropriate check — and it
was disclosed on the record's face, not concealed; in form
it is an amendment of the specific clause by the general
one. **REFERRED for the owner's narrow ratification**
(identical integer counters; the 2.22e-16 artifact named;
no general tolerance precedent), with the original clause
and the deviation preserved in the execution record's
Round S addendum and here.

## 4. The universals layer's falsifier force (S-RT-U1/U4/U5, S-I-9, S-M-10) — REFERRED as a policy ruling

The numeric PASS results do not change. What is referred
is what they mean. The panel pass is **in-sample
construction consistency**: the harness derives every bound
from the union of the full-size and prefix panel rows and
then tests those same rows against the widened extrema, so
the 11/11 pass at both sizes is guaranteed by construction
for any panel whatsoever, and C115-3's falsifier as
constructed cannot fire on the panel leg (S-RT-U1, S-I-9,
S-M-10 all concur; the Eteocypriot session's S-E-7
independently rederived the same dependency). The
session's constructive counterexamples stand unanswered:
a finite, lossless binary encoding of a known message is
human-learnable yet its V = 2 necessarily fails the
sign-inventory floor of 14; bigram independence coexists
with deterministic higher-order structure (X, Y uniform
modulo q with Z = X+Y mod q: adjacent pairs independent, a
deterministic three-token constraint), so failing the weak
bigram constraint is not a necessary consequence of human
learnability; and the 2,012 cap is contradicted by its own
sources' schooling figures (2,136 jōyō; 3,500 common-use
Chinese) — the cap is 1.5 × 1,341 observed types in a
sampled corpus, not an established maximum learnable
inventory. Further qualifications of record: no constructed
violation exercises the upper V bound (the overlarge
generator has only 2,000 possible signs, below the 2,012
ceiling); applicability begins at 1,000 tokens while the
smallest calibration endpoint is about 5,517; the bare
`check()` enforces no token/sequence floors, so candidate
admission needs a floor-aware wrapper before use (S-E-4).

**REFERRED: whether an outside-envelope candidate is
falsified, or merely outside a panel-derived filter, is
the owner's policy ruling on C115-4/5.** On the present
evidence an outside-envelope candidate can be declared
outside this panel-derived filter; the layer's own text
admits a genuine human system can fall outside the bounds.
Any continuing hard exclusion is the owner's conservative
policy, stated as such, not an inference from the
validation. The "standing falsifier" shorthand travels
only with these qualifications.

Remainders: S-RT-U3 (panel independence — 11 members, 9
languages, correlated strata, one genre) and the remainders
of U4 (bound width) and U5 (violation (iii) tautological as
a validation leg; the only violation not run at the Indus
profile) are REJECTED as independent acts: their substance
is carried by the referral above and no separate act is
sustained on them. S-RT-U6: the identity-candidate test the
layer does not run is **not executed by this round**; it is
queued in the forward plan as a named act (PROGRAM-STATE,
Round S section), and its scope qualifications are carried
in this section's referral.

## 5. B1 (S-RT-U12/U16, S-I-3) — operational result stands; interpretation qualified on the record

B1's operational EXPLAINS stands under its frozen rule —
both real-system legs reach, satisfying the frozen OR-rule,
and row 2 is correctly filed under the rule's letter. The
interpretation is qualified, APPLIED as dated record
qualifications in the execution record's Round S addendum:
sufficiency is shown at unmatched inventory only; the
inventory-matched leg B1-b's realised inventory is ≤ 325
types by construction (56 types reserved to an affix pool
reachable through only 9 positions; filed validation
316–319 realised types against the Indus 372) and reached
0/20; and the native-composition controls at 0.7786 /
0.8073 already exceed the Indus level, so a leg's reaching
does not attribute the crossing to boundary removal. The
rule's "two independent systems" wording overstates the
legs' independence (S-RT-U12) — the two reaching legs share
the inventory confound. Any change to B1's label is the
owner's; none is made here.

## 6. The phase100 pin and PF-0 (S-RT-U13 in part, S-I-1, S-I-2) — attack substantially ANSWERED; provenance completed

The truncated-pin attack is substantially answered on the
code: the battery harness verifies the metadata's **full**
SHA-256 transitively against the gate file's stored pin.
The full chain is appended as a dated addendum to the
design record in this landing: metadata full SHA-256
`c2b14e94971f438cfd25f24123db975de6c02980e0e425cffb91fbc4de4d578c`
(matching the printed prefix `c2b14e94…`); the gate file
(custody `spec110-rev/gate-output-rev2.json`) itself pinned
in design §2 at `53c2af448245003e70f644abbaa949144c5feaa396f4845cc24dfc354d76540c`;
verification stage the harness's run-time `extra_pins`
check, filed output `"pins": {"verified": true,
"mismatches": []}`. No mismatch is demonstrated.

S-I-1's additional miss is sustained and corrected in the
same addendum: any "PF-0 verified the §2 pins" phrasing
overstates PF-0, whose actual manifest is **four pins**;
the fuller set is verified at battery run time, not by
PF-0. And S-RT-U11 is APPLIED in the same place: the
preflight conforms the A3 statistic's sensitivity to
T-SHUF and machinery identity; attribution among
alternatives is unvalidated by it.

## 7. Spec 113 machinery and Spec 114 — the applied notes

- **Channel 3 (S-RT-M13/M14, S-M-1) — APPLIED.** A dated
  supplement (§7) is appended to the Channel 3 preflight
  record: the label-permutation null reuses context
  profiles built from the TRUE labels, so P2's stated
  construction ("the full machinery is re-run against the
  permuted labels") is not what the harness runs; and the
  construed standing is narrowed to
  **spelling-variant-family recovery** (the control groups
  are spelling-variant families; 15/15 does not test
  identification of unfamiliar theonym families). The
  historical numerical result is unchanged; no
  corrected-hybrid pass is presumed; a corrected
  construction registered in advance is required before
  any scoring use, including candidate-supply ranking.
  S-RT-M15's ruling stands: I-3 is not re-opened; the
  qualification as supplemented is sufficient for I-3's
  candidate-supply function as construed. S-RT-M16
  (zero-context ablation wording) — attack REJECTED:
  R-M-14's wording is exactly right.
- **Channel 1 (S-RT-M7/M8, S-M-2) — APPLIED.** A dated note
  is appended to the W1 preflight record: Leg A's controls
  test within-family descent and far unrelatedness, never
  the near-neighbour discrimination the real use requires,
  so the licence is scoped to the filed panel; and Leg B's
  S counts, patterns and decisions are exact while its
  p-values are not reproduced — the locus is the draw
  count (original freeze 10,000 permutations at seed
  20261120; W1 harness 100,000 at the same seed), not a
  nondeterministic rerun. "Reproduces exactly" is wrong
  wherever the record itself says it; the pass stands.
  S-RT-M9 and S-RT-M10 — attacks REJECTED (the
  OLD_NUBIAN→NOBIIN exclusion is disclosed adequately; the
  12-vs-40 coverage refusal is as registered).
- **Channel 2 (S-RT-M11/M12, S-M-3) — APPLIED.** A dated
  note is appended to the re-registration record: the
  normalisation redefined the site estimand between
  registrations (total variation cannot increase under a
  common deterministic coarsening); the rules were frozen
  before the re-run but designed after the diagnosis of
  the known failure; and the scoring statistic has never
  run on a positive control, its floor deriving solely
  from the Indus failure — the channel is
  **licensed-but-unproven as a detector**. The first
  failure and the second pass stand as separate outcomes.
- **Spec 114 (S-RT-M2/M3/M4/M6, S-M-5) — APPLIED.** A dated
  correction/qualification record is filed in Spec 114's
  records: fixture-generator congruence named (the hard
  fixture's inventory is the 24 gold strings; ceiling
  performance is close to tautological as evidence about
  the real corpus); the P-1 median headline's brittleness
  over the suffix-rule labelling (full distribution filed;
  cross-referencing the Q-M-1 calibration account); the
  order-only reading narrowed to the transition-geometry
  statement (presentation and closing emissions are
  identical in the harness; 22 of 34 place closing before
  offering, 12 reverse the filiation order); and the
  closure's kill-criterion citation corrected to the
  preflight-failure criterion (KC-2, not KC-1). No verdict
  changes. S-RT-M1 and S-RT-M5 — attacks REJECTED ("not a
  corpus information limit" is earned; no cherry-picking
  in P-3 hit counting).
- **W3 / I-4 (S-RT-M18, S-M-4) — APPLIED.** A dated note
  (§9) is appended to the W3 design record: no integration
  rule exists for the I-4 terms (no conversion, gating, or
  combination rule connects Channel 2's terms to the
  design's nats margin; no harness exercises the path), so
  W3 is not ready to fire WITH I-4 integrated until an
  integration rule is filed. The firing gate on Spec 102's
  freeze is unchanged for the other inputs. (The session's
  correction of the red team's units diagnosis is carried:
  both sides use natural logarithms; the gap is the missing
  combination rule, not the units.)
- **The R-M-13 reserve (S-RT-M17, S-M-4) — APPLIED.** A
  dated designation record is filed in Spec 113's records:
  **REM 1327–1342, REM 1343–1367, REM 0023F and
  REM 1368–1379 (54 entries)** are designated the sealed
  validation reserve — entries never transcribed, joined,
  profiled, or otherwise used, from the text-layer issues.
  The MNL 27 entries are not designated: that issue is
  image-only and its entries are unread (see §8, R20).
  The seal: excluded from Channel 2's join, all induction
  corpora, and all profiling and scoring, until a
  validation claim designates their use in advance under
  the R-M-13 boundary; an identity reconciliation is
  required before any validation use, performed without
  consuming the texts in construction. The forward plan's
  harvest line is amended accordingly (PROGRAM-STATE).

## 8. Round R, Eteocypriot, audit, tooling, harvest, plan

- **R1 — APPLIED.** Round R's "59 targeted checks" framing
  is corrected wherever the round's own record states it:
  a dated correction note is appended to the Round R
  adjudication record (recomputations within the brief's
  framing, at pin `bd5e3332`; inputs not inspected), and
  the ledger's Round R section carries the scope with the
  count. The checks included genuine arithmetic, synthetic
  replay and new counterexamples (S-M-6a); they did not
  touch the underlying data of any headline figure.
- **R2 — APPLIED (revert) and the item REFERRED.** The
  M-P5/H5 discharge is **WITHDRAWN** — the Meroitic session
  itself withdraws it, and the red team's ground stands:
  the quoted v4 passage states a condition and supplies no
  occurrence prediction, and no test is registered. Ledger
  row C-M-16 reverts done → **accepted** in this landing,
  with the Round S evidence in its cell, and the item
  returns to the held set for the owner: its discharge
  requires a separately justified occurrence prediction,
  which does not exist.
- **R3 — APPLIED as a partial qualification; the wording
  REFERRED.** The M-P3 row (C-M-6) is qualified as
  **partial**: at the no-demonstrated-baseline-gain scope
  the discharge stands (S-M-6c), but the abstract's
  "demonstrates a retrieval route" wording — the surface
  the item named — remains, and repairing it is the
  owner's paper text, held.
- **R4 — REJECTED.** The remaining five M-P discharges
  (H1, H2, H4, H6, H7) are genuine; the attack failed.
- **R5 — REFERRED (paper).** The R-M-12 corrected sentence's
  pooled lead value set can misattribute seeded-cell values
  (up to 3.45%) to the unsupervised cells; every number is
  correct. The unsupervised-first reordering is a
  next-revision paper act, held for the owner.
- **R6 — APPLIED (record side); paper side held.** A dated
  note in the Round R adjudication record states that "at
  chance level" has **no null anywhere in the record** (no
  calibrated precision-at-10 null exists in the inspected
  alignment records). The v5 phrase itself is paper text,
  held for the owner.
- **R7, R10, R11, R12, R14, R22 — REJECTED** (attacks
  failed: the v5 structure-induction calibration framing is
  carried; the Kuckertz bibliography entry verifies; the
  corrected preflight coheres with RANKING NULL — different
  null constructions, the ranking's being uniform
  permutations; IG XV 1 is syllabic material as the record
  states; the Unicode signary caveat is on the record; the
  forward plan schedules no uncommissioned work).
- **R8 — REFERRED (paper).** The v5 paper is stale on the
  successor design: its dated current position counts two
  closed designs and calls the joint successor
  uncommissioned, when the third design (Spec 114) was
  commissioned, executed, and closed before v5 was built.
  Correction is a paper act on the owner's approval of the
  actual text. (The deposit act of 2026-11-29 is recorded
  in PROGRAM-STATE; this item awaits the owner's ruling.)
- **R9 — REFERRED (paper).** The v5 culture-channel
  paragraph does not carry the R-M-14 qualification as
  supplemented in §7 (it carries a bounded form, and omits
  the target-group feature use and the zero-context
  diagnostic). Paper act, held.
- **R13 — APPLIED.** A dated correction is appended to the
  comparanda assembly record: the Fascicle-I limit is
  restored to the framing; the 593 texts are identified as
  Cypriot-syllabary material, not Cypro-Minoan; HoChyMin
  not in custody is stated plainly. (S-E-2 concurs and
  states what the enlarged base licenses: preparation of a
  future design only.)
- **R15 — APPLIED.** A dated note is appended to the
  currency audit record scoping its "zero mismatches"
  assurance as **"present in both"** — the population the
  audit got wrong is outside the assurance by construction —
  and PROGRAM-STATE's stale "never intaken" bullet beside
  the F-era discharge is corrected in this landing.
- **R16 — REJECTED as an attack on the discharge.** The
  F-era discharge stands on the intake's §7
  claim-by-claim exhibit and the full-coverage check; the
  headline import run was pre-checked to be incapable of
  any other verdict and is overstated as verification —
  that presentational point is recorded here and governs
  future discharge records (the reader-checkable exhibit
  is the evidence; the machinery run is the act).
- **R17 — REFERRED (low).** The 45 F-era claims and their
  canonical entries stand at draft/created with no
  adjudication path named anywhere. The owner names the
  disposition (permanent evidence-instance draft, or a
  route); no record decides it silently.
- **R18/R19 (with S-M-8) — REFERRED to the separate
  tooling act.** R19 is sustained as a design finding: the
  Spec 102 check-pass machinery records independence
  without enforcing it (`is_checked` accepts a state the
  schema does not define; the CLI strips the identity
  fields before comparison). R18 is sustained as a hazard:
  the builder transports the custody extraction's
  `form_norm` tokenisation into its output format, where
  it can silently shape S-1. S-M-8 confirms the defects
  with synthetic counterexamples and adds three more
  (builder does not invoke row validation; a nonempty
  adjudicated form overrides with adjudication_state
  "none"; duplicate entry IDs silently collapse). All are
  pre-freeze repairs for the separate Spec 102 tooling
  worker; no code is touched in this round and no gate has
  consumed the defects. S-M-8's boundary is carried: the
  `form_norm` carryover is a future token-count/provenance
  hazard, not a demonstrated quarantine breach.
- **R20 — APPLIED.** A dated correction is appended to the
  harvest record: the 49 MNL 27 entries are image-only,
  counted via MNL 28's restatement, and unread; the
  1278→1379 figure is labelled an identifier metric, with
  the distinct-text position stated (unestablished pending
  transcription and identity reconciliation). S-M-9's
  boundary is carried: the original record did disclose
  the indirect count; the correction states the
  consequences the framing omitted.
- **R21 — APPLIED.** PROGRAM-STATE's forward plan is
  repaired in this landing: owners named on the queue
  lines, the still-open Spec 107 loop entered, landed
  Round R and Spec 102 tooling items moved out of RUNNING.
- **Eteocypriot units.** S-E-1 APPLIED WITH MODIFICATION
  (coherence concurred; the retrovalidation attack
  rejected — the corrected preflight repairs clause S's
  derangement controls, not the ranking's uniform-permutation
  null; standalone summaries carry the scoped form
  "Corrected N/S preflight PASS; original departure
  preserved; ranking unchanged; other qualifications
  standing"). S-E-2 APPLIED (§8, R13). S-E-3 APPLIED WITH
  MODIFICATION (census count retained; the qualifier
  travels — §10 notes; the Class 1(b) postdictive/enrichment
  distinction is carried in the same notes). S-E-4 APPLIED
  WITH MODIFICATION (the shorthand qualified; the form-only
  exception has no separate eligibility rule, and the
  harness's helpers enforce no floors — a floor-aware entry
  point is required before any candidate integration; no
  candidate falsification or clearance is issued). S-E-5
  REJECTED (no affirmative blanket-conformance or licensing
  violation found in the two specified current records).
  S-E-6 APPLIED (the census's "11 texts" is one inscription
  in 11 segments — §10 notes, with the input-role crosswalk
  queued at the census's next amendment). S-E-7 APPLIED
  WITH MODIFICATION (envelope-validation and
  schooling-inventory overstatements corrected by the §10
  notes and the layer note, without changing the filed
  bounds; its policy consequence rides the §4 referral).
- **Meroitic units not already placed.** S-M-7 REFERRED
  (paper: v5 staleness and status statements, on the
  owner's approval of actual text; §8 R8/R9 are its
  red-team form). S-M-10 REFERRED (§4). S-M-11 REFERRED
  (paper metadata: v5 prints the v4 version DOI
  10.5281/zenodo.24545036; the v5 record is
  10.5281/zenodo.24642720; correction at the next
  author-authorized revision, with a dated v5 release
  pointer — held).
- **Indus units not already placed.** S-I-8 REFERRED (the
  candidate's corrected, self-contained outcome statement
  is the owner's, downstream of §2 and §3; the
  no-intent/no-standing boundary of the discharge stands,
  and B1 still fires, so candidate reinstatement does not
  follow automatically). S-RT-U20 APPLIED (the execution
  record's outcome section states the strong version while
  its body carries every caveat — discharged by the Round S
  addendum carrying the qualifications beside the outcome).
  S-RT-U21 REJECTED (the discharge language is narrow and
  discharges the A3-excursion candidate only). S-RT-U14
  REJECTED (B4's V-ORD leg and B2-c are machinery checks the
  design labels honestly as such — the V-ORD construction
  question is §3, not a labelling defect). S-RT-U9 and
  S-RT-U10 REJECTED (the isolate cell is honest as filed,
  tally-presentation noted in §10; the decision-changing
  datum picks stand against the named binding constraints).

## 9. The article check (S-RT-U15)

The red team could not check the 2026-11-28 daily article.
This adjudication checked it: `2026-11-28-deliberate-obfuscation-structure-signature.md`
in the program's research-articles record, against the
design's rule (design §5 rows 1 and 4 and §7: no outcome
establishes anything about encryption or intent in either
direction; the filing proclaims nothing about intent). The
article's title carries "a candidate for checking, not a
conclusion" and "nothing about intent is established"; its
body files the plain explanations first in the record's
fixed order (word-like structure, kind and length effects,
sequence assembly), names the deliberate-scrambling reading
last and expressly not as the conclusion, states that a
signature present is not evidence of intent and an absent
result does not disprove secrecy, and moves no standing.
**Result: no breach.** The item is discharged as checked
and clear; nothing is referred and neither the article nor
any website surface is edited.

## 10. Spec 115 record notes filed in this landing

A dated notes record (`records/round-s-notes-2026-11-29.md`)
files: the census headline qualifier (§4 of this record's
companion rulings — four Indus TESTABLE NOW cells, not
three; Spec 109 Stage 2 POSITIVE and Spec 110's licensed
legs correct the brief's blanket description); the Class 2
residual sharpening; the ICS 196 observation-unit
correction with the input-role crosswalk queued; and the
Family B ABSENT scope guard (nondetection under registered
thresholds is not a general exclusion of site-localised
systems). Dated notes are also appended to the census
summary (the qualifier travels), the census methods note
and the universals layer record (S-RT-U7: sequential
statistics across Specs 110/115 are a single evidence
family), and to Spec 115's claims record (S-RT-U2: the
rule-W ordering claim downgraded to the harness comment's
wording — fixed before any program corpus was scored —
with the `cond_ratio` post-run definition correction
cross-referenced; no registered claim text rewritten).

## 11. Disposition counts

Red team (64 findings): **APPLIED 34, REJECTED 20,
REFERRED 10** — by pass: Meroitic machinery
(M1..M19) applied 14, rejected 5; Spec 115 (U1..U23)
applied 12, rejected 7, referred 4 (U1, U6, U17, U22);
rounds/records (R1..R22) applied 8, rejected 8, referred 6
(R5, R8, R9, R17, R18, R19). R2 and R3 are counted applied
(their acts land here) and their underlying items are
referred, as §8 states.

Sessions (28 units): **APPLIED 18, REJECTED 1, REFERRED 9**
— Indus (S-I-1..10) applied 5, referred 5; Eteocypriot
(S-E-1..7) applied 6, rejected 1 (S-E-5); Meroitic
(S-M-1..11) applied 7, referred 4 (S-M-7, S-M-8, S-M-10,
S-M-11).

**Round total (92 findings and units): APPLIED 52,
REJECTED 21, REFERRED 19** (the applied/referred overlaps
at R2, R3 and the §4 remainders are counted once each,
under the primary disposition named in §§1–8).

## 12. The held referrals, packaged for the owner

1. **B3 construction ruling** (§1): both constructions
   stated; the round recommends the residual construction
   (B3 INDETERMINATE stands). No verdict changes unless
   the owner rules the exclusive-floor reading.
2. **B2-b author decision** (§2): void vs recipe-precedence
   waiver, consequences stated, including the corrected
   outcome statement (S-I-8) that follows a void ruling.
3. **V-ORD narrow ratification** (§3): identical integer
   counters, 2.22e-16 artifact, no general precedent.
4. **Universals falsifier force** (§4): C115-4/5 policy —
   falsified vs outside a panel-derived filter.
5. **M-P5 / H5** (§8 R2): the item returns to the held set;
   discharge requires a separately justified occurrence
   prediction, which does not exist.
6. **Paper items held** (no paper text touched): R3's
   abstract retrieval-route wording (partial discharge
   stands at the narrower scope); R5's sentence reordering
   at the next revision; R6's "at chance level" phrase;
   R8's v5 staleness (Spec 114 successor); R9's culture
   paragraph (R-M-14 qualification as supplemented);
   S-M-7's v5 status statements; S-M-11's printed v4 DOI.
7. **R17** (§8): the 45 F-era claims' draft disposition.
8. **Spec 102 tooling code** (§8 R18/R19, S-M-8): referred
   to the separate tooling worker's pre-freeze act; listed
   here so the referral is packaged, not lost.
9. **Queued act** (§4, S-RT-U6): the identity-candidate
   computation the layer does not run — entered in the
   forward plan as a named act, not executed by this round.

**AI disclosure:** compiled by an AI agent (Muse, via
Muse) at the direction of Tristen Pierson, 2026-11-29.
Every figure above was read first-hand in the records
named, or is quoted from the round's filed reports held at
the goal's `hidden_files/round-s-2026-11-28/`.

## 13. Errata and the owner's dispositions (appended 2026-11-29)

This section is appended the same day, after the second
attack pass over this round's landing (findings
S2-1..S2-22, filed at the goal's
`hidden_files/round-s-2026-11-28/redteam-second-pass.md`)
and the owner's rulings on the §12 held referrals (given
by Tristen Pierson in the Glossa-Lab chat on 2026-11-29,
each referral presented singly and decided before the
next was presented; the rulings are also filed at the
goal's `hidden_files/round-s-rulings-2026-11-29.md`).
Nothing in §§1–12 is edited. No verdict, standing, bar,
floor, gate, claim text, or paper text changes by this
section, beyond the dated amendments the rulings
themselves direct.

### 13.1 The landing figures, corrected (S2-1)

The summary claim circulated with this round's landing —
"all 14 modified repo files are pure appends, 0 deleted
lines" — is WRONG on PR #846's own diff. The corrected
figures: PR #846 touched **19 files — 15 modified and 4
added** (the added four are this adjudication record,
the validation-reserve designation, the Spec 114
correction record, and the Spec 115 Round S notes). The
recommendations ledger carried **4 deleted lines**: the
C-M-6 row and the C-M-16 row, each replaced by the same
row text plus an appended Round S suffix (the PARTIAL
qualification on C-M-6; the REVERT note on C-M-16), and
2 counts-table lines updated to the new totals. **No
record content was removed.** The landing is append-only
for record prose; the ledger's counts table is updated
in place by that file's own convention, and this
record's header scope sentence ("every record-side act
below is a dated append or a dated new record") is to be
read with that exception stated.

### 13.2 The disposition mapping (S2-4)

§11's counts reconcile exactly (verified by the second
pass, S2-3), but twelve items carried no explicit
disposition label in §§1–10, or carried two. Their
primary dispositions, as counted in §11, are stated
here explicitly: **S-RT-M15 — APPLIED** (its act is the
Channel 3 supplement's ruling that I-3 is not re-opened;
§7). **S-RT-M19 — APPLIED** (the PROGRAM-STATE
corrections; §§7–8). **S-RT-U4 — REJECTED** as an
independent act: §4's heading names the referral family
(U1/U4/U5), but §4's body rejects U4's remainder as an
independent act and §11 counts it rejected; the primary
disposition is REJECTED, and the heading is not a second
disposition. **S-RT-U5 — REJECTED** as an independent
act, on the same basis. **S-RT-U8 — APPLIED** (the §10
census-qualifier note). **S-RT-U13 — APPLIED** in part,
the attack substantially answered (the phase100
provenance completion; §6). **S-RT-U15 — APPLIED** (the
article check, discharged as checked and clear; §9).
**S-RT-U18 — APPLIED** in part (the mixture arm
OVERSTATED in part and carried as a named untested lead;
§1). **S-RT-U19 — APPLIED** (strengthening S-I-6; §2).
**S-RT-U23 — APPLIED WITH MODIFICATION** (resolved
downward to the verifier spot-check point; §2).
**S-I-5 — APPLIED** (concurrence carried in §1).
**S-I-10 — APPLIED** (the §10 note). No count in §11
changes.

### 13.3 The reserve summary, in its cautioned form (S2-13)

§7's summary of the validation-reserve designation
describes the 54 entries as "entries never transcribed,
joined, profiled, or otherwise used". The final clause
is broader than the designation's own cautioned text
supports: report-presented texts inside the sealed
ranges were read in the harvest sweep (REM 1333 and
REM 1339 in the MNL 28 range; REM 1360 in the MNL 29
range — harvest record §2). The form to quote when the
reserve is cited from this record is the designation's:
the entries were never transcribed, joined, or profiled;
source reports in the same issues were read during the
harvest; designation is not certification; entries can
overlap prior identities; and an identity reconciliation
is required before any validation use, performed without
consuming the reserve's texts in construction. The
designation record itself is unchanged, and its seal
language stands as filed.

### 13.4 The owner's dispositions of the §12 referrals

Each ruling below was given by the owner, Tristen
Pierson, in the Glossa-Lab chat on 2026-11-29.

1. **B3 construction (§12 item 1; §1) — RULED: B3
   INDETERMINATE stands**, on the Indus session's
   residual construction (the EXPLAINS and DOES NOT
   EXPLAIN outcomes are if-and-only-if conditions, both
   fail on the observed pattern, and INDETERMINATE is
   the remaining available filing). The red team's
   exclusive-floor reading (the outcome is UNFILED) is
   not adopted. No verdict, standing, or number changes.
2. **B2-b (§12 item 2; §2) — RULED: B2-b is VOID**
   under the design's governing sentence (a leg that
   cannot hold the token multiset exactly fixed is void;
   the three compositions total 5,611 / 3,116 / 11,222
   tokens and are not one multiset). B2's EXPLAINS
   falls; B2 is indeterminate under the rule's
   remainder. The Part 3 adjudication's filed outcome is
   restated on B1 alone: **EXPLAINED BY
   [observation-unit mismatch]**, with length removed
   from the named alternatives, and the candidate stands
   discharged as a candidate on that basis; the
   corrected, self-contained outcome statement (S-I-8)
   is worded on this basis. The execution record's filed
   bytes are not edited — this disposition and the
   forward plan's restated line are the amendment of
   record — and B2-b's historical numbers and
   local-clause result are preserved.
3. **V-ORD (§12 item 3; §3) — RULED: ratified,
   narrowly.** The V-ORD leg's reading under the identity
   tolerance is ratified for that leg only (identical
   integer counters; the 2.22e-16 deviation is a
   summation-order artifact). The ratification sets no
   general tolerance precedent and generalises to no
   other leg, battery, or record.
4. **Universals falsifier force (§12 item 4; §4) —
   RULED: the Spec 115 cognitive-universals layer is a
   panel-derived filter, not a falsifier.** A candidate
   outside its envelope is outside a panel-derived filter
   and is not falsified on cognitive grounds on that
   basis alone. The ruling stands until the held-out
   validation remedy runs (the bounds tested against
   systems held out from their own derivation). The
   layer's numeric results are unchanged. A dated
   amendment carrying this ruling is appended to the
   Spec 115 claims record
   (`specs/115-universals-and-hypothesis-space/claims.md`)
   in this landing; no claim text is rewritten.
5. **M-P5 / H5 (§12 item 5; §8 R2) — RULED: the item
   stays in the held set**, undischarged. Ledger row
   C-M-16 remains accepted. Discharge requires a
   separately justified occurrence prediction, which does
   not exist; none is commissioned by this ruling.
6. **Paper items (§12 item 6) — RULED: the Meroitic v6
   package is approved and commissioned**, carrying
   exactly R8, R9, R6, R3, R5, S-M-7, and S-M-11. Build
   only: no deposit is authorised by the ruling, and the
   finished package returns to the owner for his approval
   of the specific text. The build is a sibling worker's
   act, in flight at this landing.
7. **R17 (§12 item 7; §8) — RULED: the 45 F-era claims
   stay at draft/created**, standing as permanent
   evidence-instance drafts in their canonical entries.
   No adjudication route is commissioned and no further
   act is taken on them.
8. **Spec 102 tooling (§12 item 8; §8 R18/R19) —
   clearances given.** The owner cleared the flagged
   clone `round-s-tooling-fix-20261129` by name; the
   pre-freeze tooling fix executes there as the separate
   worker's act. This errata act likewise executes on the
   owner's named clearance of `round-s-errata-20261129`.
9. **Identity-candidate computation (§12 item 9; §4) —
   no ruling sought or given.** The act stays queued in
   the forward plan as a named act, unexecuted.

**AI disclosure:** §13 appended by an AI agent (Muse,
via Muse) at the direction of Tristen Pierson,
2026-11-29. The rulings in §13.4 are the owner's,
recorded as given; every other figure is read first-hand
in the records named.

## 14. Postscript (appended 2026-11-29): §13.4 item 9 superseded — U6 executed on the owner's order

§13.4 item 9 above states of the identity-candidate
computation (finding U6; §12 item 9) that "no ruling
sought or given" and that the act "stays queued in the
forward plan as a named act, unexecuted." That statement
was written before the owner's ruling and is superseded
by this postscript; the §13.4 bytes stand unedited, as
filed.

Later on 2026-11-29 the owner ordered the computation
executed, and it was executed and landed the same day:
PR #848 (merge `cd42a97d`), record
`specs/115-universals-and-hypothesis-space/records/universals-identity-candidate-2026-11-29.md`.
Result, in one line: the identity candidate is outside
the panel-derived filter on statistic T11
(pos_confined_share 0.8986 against the bound
[0.0, 0.5441]) and non-excluded on the other eleven
statistics; no falsification is recorded, per the
owner's filter-not-falsifier ruling at §13.4 item 4.

**AI disclosure:** §14 appended by an AI agent (Muse,
via Muse) at the direction of Tristen Pierson,
2026-11-29.
