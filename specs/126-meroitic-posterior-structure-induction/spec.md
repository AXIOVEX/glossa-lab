# Spec 126 — Meroitic Posterior Structure Induction:
segmentation, recurrent partials, positional classes,
and the numerical subsystem over the joined corpus,
under a real-corpus deciphered-control preflight

**Status: REGISTERED 2026-12-07 — registration and
execution under one commission. The owner's
commission of 2026-12-07 in the Glossa-Lab chat (the
full analysis program across the corpus, with cross
language and context checks under similar families)
commissioned this study by name: the fourth Meroitic
structure-induction design, and the first under a
new owner commission, as Spec 114's claim C114-5
requires — a further successor design is a new
registration on a new owner commission, and this
commission is that commission, stated here on the
face of the registration. No corpus output of any
kind exists at registration, and no output is
scoreable until the fixture proofs of §4 pass, the
deciphered-control preflight of §5 (P-0) passes, and
the conformance preflight of §5 (P-1, P-2, P-3)
passes in full.**

**Provenance.** Spec 109's Stage 1 preflight (G2)
licensed two structure-induction output kinds on its
controls — positional classes (recovery 1.000) and
the numerical/metrological family (median 1.000) —
while its segmentation statistic family failed and
was closed as filed, and recurrent partials were not
licensed (the shuffle control at the boundary). Spec
112 (as registered), Spec 112 (as revised), and Spec
114 (the Q-M-2 joint successor) each passed their
fixture proofs at or near ceiling and each FAILED
the same frozen preflight on the real corpus: P-1
median boundary F1 = 0 in all three executions; P-2
1/95, then 73/95, then 37/95; P-3 precision 1/9,
then 5/14, then 1/3. All three closed as filed, the
floors never lowered. The calibration account filed
under Round Q (Q-M-1) governs what this study's
measures mean (§3.7). This registration carries the
floors unchanged, excludes the three failed
statistic families as filed, and changes the two
things the record identifies as genuinely new: the
corpus (the full joined corpus of record, §2) and
the preflight's control basis (a real-corpus-shaped
deciphered control, §5 P-0, because the fixture/real
gap — ceiling fixture proofs, median F1 = 0 on the
real corpus, three times — is the filed recurring
phenomenon).

## 1. The study

This study induces corpus-internal structure over
the development partition of the joined corpus of
record: (a) segmentation of forms into recurrent
constituent parts; (b) recurrent partials —
affix-like parts with positional profiles; (c)
formula-slot structure over the funerary texts,
induced as positional classes; (d) the
numerical/metrological subsystem as its own
induction target. Its outputs, if the preflight
licenses them, are ranked candidate structures with
full generation provenance, filed as candidates for
the program's existing adjudication gates. An
induced segmentation is not a reading, an induced
partial is not a morpheme identification, an induced
slot is not a translation, and an induced numeral
class assigns no value to any form. Nothing in this
study assigns a meaning to any Meroitic form.

## 2. The corpus, pinned

- **The joined corpus of record (RT-M1, full join
  2026-12-06):** the 368 distinct texts re-derived
  from the pinned inscriptions source (Kovetsky
  build commit
  `145af0836c071e7c9796d37d4b36add00d347c8a`;
  `inscriptions.jsonl` SHA-256
  `1e91e3a0c52626482bc4015b597df862e7818602dab48a7e870240ab2e567bc4`),
  reproducing the filed split exactly (335
  development / 33 held out under the registered
  partition), joined to the witness/attestation
  layer (join artifacts in tower custody
  `corpus-join-2026-12-04/work/fulljoin/`:
  `texts-full.csv` SHA-256 `b731c7dd…`,
  `attestations-full.jsonl` SHA-256 `3de92a48…`;
  1,102 attestation records over 517 distinct
  non-protected texts). The REM-derived Otten text
  set in custody (the second stream of record since
  Spec 112: `mero-corpus.txt`, 18,090 lines, source
  SHA-256
  `b7f3350c2f2118a8223854462a8e881c424cba6b26c01ebfb676efa92ea253ce`,
  custody pin `c9158f6865325877112b6b9ceef83b3c80a93c56`),
  held under the custody terms of record (owner
  risk acceptance; never redistributed; aggregate
  statistics only), development lines only, is the
  joined corpus's second stream. Induction and
  pooling run over the development partition only:
  the 335 development texts and the Otten
  development lines.
- **Seal discipline.** The 434 NEWLY ACQUIRED SEALED
  texts and the 33 held-out texts are never touched,
  under any outcome; the development partition is
  the whole induction corpus.
- **The gold morphology of record** (Kovetsky
  `data/gold_morphology.json`, post-audit SHA-256
  `644a148d55adb1a72d2179cffebc9357fd14f3e750b34b5c54ce9cb5f943362d`,
  custody `glossa-custody/spec097/meroitic-kovetsky-src/data/`),
  from which the ground-truth sets of §5 are
  re-extracted at the execution freeze by Spec 112's
  filed construction and re-pinned there (the
  Spec 112 filed set: 1,719 forms, SHA-256
  `a9e30b54…`, extracted over the pre-audit pin
  `c5dc8f34…`). The audit of 2026-12-05 corrected
  corpus_form values in this file — among them the
  -o, -le, and -lewi entries, written with
  lowercase e where the pre-audit file wrote
  capital E — and the extraction consumes
  corpus_form, so the re-extracted set differs from
  the filed set: 1,917 forms, the suffix union 20
  strings against the filed 24 (the E/o stream
  duplicates collapse), with 465 forms added, 267
  removed, and 141 changed against Spec 114's filed
  extract. The freeze record states this delta in
  full before the preflight runs (TC-126-02). The
  floors of §5 are unchanged; what changed is the
  reference data, corrected by the program's own
  audit before this registration existed, and the
  predecessors' verdicts stand as filed against
  the extraction of their day.
- **The deciphered control corpus (§5, P-0):** the
  Latin text of Caesar, *De Bello Gallico* I–IV
  (Project Gutenberg eBook #218), SHA-256
  `84ac8411841a4d8f5f4a49b6a2cd1f466917c6a5af72916d5e0b2b1ecb2f659c`,
  169,899 bytes — the program's own deciphered
  control bytes of record (Spec 107 custody; Spec
  109's Stage 1 control), re-fetched and
  hash-verified at the execution freeze.

## 3. The design

Four targets, two machineries. The form level is a
Bayesian nonparametric posterior segmentation — a
statistic family none of the three predecessors
used: the predecessors scored point-estimate parses
(a positional-unigram DP; sequence-anchored positional
bands; a joint semi-Markov span Viterbi).
Those three families are excluded as filed. This
design scores posterior boundary marginals under a
hierarchical inventory prior, estimated by Gibbs
sampling; no parse score of any predecessor is
computed anywhere in it. The text level is
positional-class induction, the family Spec 109's
G2 preflight licensed (recovery 1.000), registered
here as a first-class target rather than a
by-product; the numerical/metrological subsystem,
the second G2-licensed family (median 1.000), is
likewise a first-class target (§3.4).

### 3.1 Form level: posterior segmentation

The pool is the set of distinct word forms of the
development partition (both streams). A segmentation
of a form is a concatenation of parts. Parts are
drawn from an inventory under a Chinese-restaurant
prior: given the current state (the segmentations
of all other forms), the weight of an existing part
*w* is its token count *c(w)* in the state; the
weight of a novel part *w* is α · P0(*w*), where
P0 is the registered base distribution over strings:
P0(*w*) = (1 − q) · q^(L−1) · Π P_char(*c*), with
L the part's length, q = 0.6, and P_char the pooled
corpus character distribution with add-0.1
smoothing. α = 1.0. Inference is Gibbs sampling:
sweeps pass over the pooled forms in sorted order;
for each form its parts are first removed from the
state, then a new segmentation is sampled by
forward filtering and backward sampling over the
form's character lattice under the current weights
(the denominator N + α is constant within a form's
sampling step and cancels). Registered constants:
60 sweeps, the first 30 discarded as burn-in, one
sequential `random.Random(20261207)` stream. The
**filed segmentation** of a form places a boundary
at a character position iff the position's
posterior boundary probability — the share of
post-burn-in samples carrying a boundary there —
is at least 0.5 (the median-probability
segmentation). Every constant was fixed at drafting
and chosen on the fixture proofs and the P-0
control only (§3.6); there is no parameter fitting
against the preflight's ground truth anywhere in
the design.

### 3.2 Partial proposals

A partial is proposed iff it is the final part
(length at least 2) of the filed segmentation of a
pooled development form whose residual (the
concatenation of the preceding parts) has length at
least 3, with distinct-residual support at least
τ_post, where τ_post is the maximum
distinct-residual support of any length-at-least-2
final part when the identical sampler (same
constants; null sampler seed 20261208) is run on a
character-shuffled null corpus (characters shuffled
within each pooled form, `random.Random(20261207)`,
the carried construction). The shuffle legs are
the carried conjunction: the character-shuffle
proposal ratio (a second shuffled corpus, seed
20261209; its sampler seed 20261210) at most 0.20,
and the slot-yield ratio (§3.3; token-shuffled
texts, seed 20261211) at most 0.20.

### 3.3 Text level: positional classes and slots

Units are tokens of the development funerary texts
(the carried funerary stream: kind *funerary*,
at least 4 tokens). Each token type carries a
positional profile: its occurrence-weighted
histogram over 10 normalized position bins. Classes
are induced by deterministic leader clustering:
types are processed in descending occurrence order
(ties by type string); a type joins the first
existing class whose centroid (the
occurrence-weighted mean profile of its members)
has cosine similarity at least 0.90 with the type's
profile, and otherwise founds a new class; centroids
update on each join. A class whose types carry
under 2% of all token occurrences is FILLER and is
excluded from the sequence statistic. If more than
six classes survive, adjacent classes in mean
position are merged (smallest mean-position gap
first) until six remain; if fewer survive, the
unrealized slots simply never appear. The surviving
classes are aligned to the six template slots by
positional rank: classes sorted by their mean
normalized position take the template order
(invocation, presentation, filiation1, filiation2,
offering, closing) in order. A text's induced
sequence is the distinct aligned slots of its
tokens in realized first-occurrence order, FILLER
excluded. Slot filler entropies count each token
occurrence once, to its token's aligned slot. A
slot's yield leg is realized iff its aligned class
occurs in at least 1/3 of the funerary texts; the
yield is the count of realized legs (of 6), and the
slot-yield ratio of §3.2 is the token-shuffled
yield over the real yield under the identical
machinery.

### 3.4 The numerical/metrological subsystem

The numerical target is the positional-class
machinery of §3.3 read for the quantity-bearing
class: on the development corpus, the induction
files (only on a full preflight pass, with the
rest of the induction) the induced class inventory
with, for each class, its member types and
positional profile, and names as the candidate
numeral class the class whose members'
occurrence-weighted positions concentrate in the
post-presentation region (mean normalized position
in the middle third of texts) with the lowest
positional spread — stated as a distributional
candidate, with no value assigned to any member.
Its conformance is measured on the deciphered
control (§5, P-0 leg (iii)): the same machinery run
on the profiled Latin control must place the
registered Latin numeral types in few classes, and
the measurement is filed whatever it shows. No
Meroitic floor is set for this target: no numeral
ground truth for Meroitic exists in the record,
and the target's license is the G2 precedent plus
the filed control measurement — stated here so no
later record can upgrade it silently.

### 3.5 Complexity control (fixed)

The model's only learned quantities are the part
inventory's counts (form level) and the class
centroids (text level). α, q, the smoothing, the
sweep and burn-in counts, the 0.5 filing threshold,
the clustering threshold and order, the FILLER
share, and every seed are fixed at registration.
The class count is bounded by the merge rule of
§3.3. There is no re-estimation loop and no
held-out fitting anywhere in the design.

### 3.6 Evaluation separation

Design development used the fixture proofs of §4
and the P-0 deciphered control only, plus
non-verdict corpus statistics (the predecessors'
filed development statistics reused as filed). The
preflight's ground-truth sets are touched only by
the frozen harness's single preflight run. The
verdict figures are judged by an independent
recomputation from the filed outputs, sharing no
code with the harness beyond the corpus pins
(TC-126-05).

### 3.7 What the measures mean (the Q-M-1 dependence)

This design's dependence on Q-M-1 is stated on its
face. The preflight's reference labels are
rule-constructed (Spec 112's calibration account,
over the filed 1,719: suffix-alone 1,703,
suffix+filiation 12, suffix+theonym 3,
filiation-alone 1; over the re-extracted 1,917 of
§2: suffix-alone 1,901, suffix+filiation 10,
suffix+theonym 3, filiation-alone 2, and 1 form
carrying two filiation rules; per-form independent
warrant is absent and marked absent). P-3 "precision" is
membership in the reference suffix inventory, not
demonstrated morphemes. This study's verdicts are
therefore verdicts about the specified design
against the operational reference on the pinned
inputs — as the three predecessors' closures
were — and no figure in this study is a claim
about Meroitic morphology itself. The P-0
control's labels are likewise rule-constructed
(longest-match against the registered Latin ending
list, §5), and the parallel is stated there: the
control measures machinery conformance against a
rule of the same family as the reference
construction, on a corpus whose language is known.

## 4. The fixture proofs (precondition of the control and the preflight)

Run by the frozen harness before P-0; both refuse
without them. The form fixtures are the carried
builders of Specs 112/114 (seed 20261130): the easy
fixture, the hard fixture (planted inventory the 24
gold strings), and the ambiguous-endings fixture.
Gated proofs are pass/fail preconditions; the
contrasts are filed measurements.

- **(a) Degeneracy.** On both form fixtures, the
  share of ground-truth forms whose filed
  (median-probability) segmentation is a single
  part is at most 5%.
- **(b) Planted recovery.** Median boundary F1 at
  least 0.80 on both the easy and the hard fixture,
  scored on the filed segmentations.
- **(c) Ambiguous endings.** On the
  ambiguous-endings fixture: median boundary F1 at
  least 0.80 on the suffixed forms (gated). The
  bare forms' isolation rate — the share whose
  filed segmentation isolates the suffix-like
  ending as its final part — is filed as a
  measurement, with the carried registration note:
  in that fixture population the ending is final
  exactly in the bare forms, so it behaves
  distributionally as a suffix there, and the
  operational reference construction itself would
  label it one.
- **(d) Matched control (filed).** The P-3 analogue
  on the hard fixture: proposals under the §3.2
  construction with τ from the character-shuffled
  fixture forms, precision against the planted
  inventory, and the second shuffle's proposal
  ratio, all filed verbatim.

Not carried, with the reason stated: Spec 114's
text-fixture path contrasts and its uncoupled-arm
ablation belong to the joint design's path
statistic and to that design's own predecessor;
this design's text machinery is a different family,
and its real-corpus contrast is the P-0 control of
§5 together with the carried shuffle legs, not a
synthetic text fixture. The fixture/real gap is
the reason: three designs passed synthetic text
fixtures and failed the real corpus, so this
registration spends its contrast budget on real
text.

## 5. The preflight (P-0 control first, then the carried floors)

### P-0 — the deciphered-control conformance (new; gates everything after it)

The control corpus is the pinned Latin text of §2,
profiled to the development corpus: the Gutenberg
header and footer are stripped at their registered
markers; the text is lowercased and tokenized to
[a-z] sequences; sentences (split on sentence-final
punctuation) are accumulated in text order,
cycling, into 335 pseudo-texts whose token lengths
are the sorted token lengths of the 335 development
texts, each pseudo-text truncated at its target
length. The identical machinery of §3 then runs on
the control pool (the pseudo-texts' distinct
types), with the control sampler seed 20261212.
Control ground truth is rule-constructed, stated
here in full: a labeled form is a control type of
length at least 5 occurring at least twice in the
pseudo-texts; its boundary is the position before
the longest matching ending of the registered
Latin ending list (ibus, orum, arum, erum, ebus,
em, im, um, us, am, as, os, es, is, ae, ei, ui, nt,
a, e, o, i, m, s, t) that leaves a stem of length
at least 3; a form with no matching ending is
unlabeled. Legs:

- **(i) Segmentation recovery.** Median boundary
  F1 at least **0.80** over the labeled forms,
  scored exactly as P-1 is scored.
- **(ii) Partial validity.** Precision at least
  **0.80** against the registered ending inventory
  (the endings of length at least 2 in the list
  above) under the §3.2 construction (control seeds:
  τ corpus 20261213, τ sampler 20261214, ratio
  corpus 20261215, ratio sampler 20261216), AND the
  character-shuffle proposal ratio at most **0.20**.
- **(iii) Numeral-class measurement (filed, not
  gated).** The §3.3 machinery's classes over the
  pseudo-texts, read against the registered Latin
  numeral types (unus, duo, tres, quattuor,
  quinque, sex, septem, octo, novem, decem, undecim,
  duodecim, viginti, triginta, quadraginta,
  quinquaginta, centum, mille, milia): the share of
  present numeral types falling in the modal
  numeral class, and that class's numeral
  precision, filed verbatim.

**A P-0 failure closes this study at the control
gate (§8, KC-2), before any Meroitic ground truth
is touched:** a design that cannot recover
rule-constructed suffix structure from real
deciphered text at this corpus's scale has not
passed conformance, and its Meroitic figures would
be uninterpretable. A P-0 pass licenses the
preflight below; it establishes nothing about
Meroitic.

### P-1, P-2, P-3 — the conformance preflight (floors carried unchanged)

The floors are Spec 112's frozen floors, carried
unchanged; the constructions they are evaluated
under are this design's, as registered in §3.

- **P-1, segmentation recovery.** Median boundary
  F1 at least **0.80** over the ground-truth set
  (1,719 forms as filed under Spec 112; 1,917 forms
  as re-extracted at the freeze over the post-audit
  pin of §2, the delta stated there and in the
  freeze record, TC-126-02), scored on the filed
  (median-probability) segmentation's boundaries
  under the carried scoring rule (exact rational
  arithmetic).
- **P-2, formula-slot recovery.** The positional-
  class sequence statistic's induced sequence
  matches the label (the template order restricted
  to the labeled present slots, with every labeled
  slot realized) on at least **90%** of the 95
  labeled texts, and the presentation (name) slot
  is the highest-variance slot (strictly greatest
  filler entropy).
- **P-3, partial validity and the shuffle
  controls.** Precision at least **0.80** against
  the gold suffix union (24 strings as filed under
  Spec 112; 20 strings as re-extracted at the
  freeze over the post-audit pin, §2), AND the
  character-shuffle proposal ratio at most
  **0.20**, AND the slot-yield ratio at most
  **0.20** — the carried conjunction.

**No corpus output is scoreable until P-0, P-1,
P-2, and P-3 all pass.** A failure at any leg
closes this study as filed (§8); it is a finding
about this design at this corpus (or, at P-0,
about the design at any corpus of this shape), and
it moves no standing anywhere.

## 6. Relation to Spec 102, Spec 109 Stage 5, and Spec 113

This study is corpus-internal structure only. It
neither consumes nor alters any gate of Spec 102,
supplies no vocabulary to it, and leaves Spec 109
Stage 5 gated on Spec 102 exactly as registered.
It writes nothing into Spec 113's tree and changes
no channel, preflight, or gate of the Reading
Program; if its structures are ever proposed as
inputs to any of them, that proposal is a new
registration decided on its own record. It assigns
no gloss to any form.

## 7. Execution sequence (registered)

1. Registration landing: package, claims intaken
   through the ledger path with the full cascade,
   taxonomy placement, pull request, CI green per
   job (the Shell wrappers (macOS) job read and
   reported, not gating, under the owner's ruling
   of 2026-12-07), merge, read-back.
2. Execution freeze: the harness and the verifier
   committed and hash-frozen in a freeze record
   before any computation under them; the
   ground-truth sets re-extracted and re-pinned in
   the same record.
3. Fixture proofs (§4) run and filed; any gated
   proof failing closes the study at the fixture
   gate without a control or preflight run.
4. P-0 control run and filed; a failure closes the
   study at the control gate without a preflight
   run.
5. Preflight run once, judged by the independent
   recomputation (TC-126-05); verdict filed
   verbatim against the floors.
6. Only on PASS IN FULL: the induction runs as
   registered — ranked segmentations with posterior
   margins and full generation provenance, the
   partial proposals and the full partial set, the
   positional-class slot assignments, and the
   numerical subsystem's candidate class — and its
   outputs are filed by a separate landing.
7. The close record files the outcome either way;
   PROGRAM-STATE is updated with the figures.

## 8. Kill criteria

- **KC-1.** A gated fixture proof fails: the study
  closes at the fixture gate, as filed, without a
  control or preflight run.
- **KC-2.** A gated P-0 leg fails: the study closes
  at the control gate, as filed, without a
  preflight run. The response to a failure at any
  gate is a revised search design under a new
  registration on a new commission, never a lowered
  floor.
- **KC-3.** Any preflight leg fails its floor: the
  study closes as filed.
- **KC-4.** A shuffle control yields above its cap:
  the induction is falsified as a measurement,
  whatever the real run produced, and no output is
  filed as a candidate.
- **KC-5.** Seal breach: any use of a held-out text
  or a newly acquired sealed text in pooling,
  profiling, or scoring kills the affected stage;
  the breach is filed as the outcome.
- **KC-6.** A candidate structure is presented
  anywhere as a reading, a morpheme identification,
  a translation, or a numeral value: that
  presentation is out of scope of this registration
  and the study's record is corrected to say so.

## 9. What this study does not do

It does not decipher anything. It does not test
affiliation, extend the vocabulary, score a
concept, or compare Meroitic with any other
language. Its strongest possible product is a set
of candidate structures that survive the frozen
floors under a genuinely different design on the
joined corpus — or a fourth filed failure at the
same floors (or a first filed failure at the
control gate), which is also a result: it would
bound what corpus-internal structure induction of
this family can recover from the pinned corpus, on
the record, at an unmoved bar.

*Registered by an AI agent (Muse, via Muse) at the
direction of Tristen Pierson, per constitution
sec. VI.*
