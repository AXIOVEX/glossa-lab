# Spec 124 — Formative-Rival Control Inventory (audited
rebuild) and the X2 Competing-Model Test over the
Stage 4.3 Candidate Forms

**Status: REGISTERED 2026-12-07. This landing files
the rebuilt control inventory and registers the
competing-model test. It executes no part of the
test. The test runs under a follow-up execution
landing on this registration's terms, in a separate
pull request, and only after the inventory gate of
§7 (KC-1) clears.**

## 1. Objective and commission

This study completes Phase 1 item 4 of the program's
rolling forward plan (formative-rival control
inventory + X2 test design, from red-team finding
M-1). Spec 120 built the first inventory and
registered and executed the first X2 test; its filed
outcome stands (all six candidates UNRESOLVED) and is
not re-opened here. The Spec 120 audit of 2026-12-05
(audit synthesis and Leg A requirement-fidelity
record, program audit dossier) confirmed M-1 and
found the inventory's independence claim overstated
(amendment B-7: of Spec 120's 10 formative controls,
at most 7 are strongly independent), its eligibility
rule unregistered (B-1), and six design points the
registration had left for the execution to fill
(findings F-1, F-2, F-4, F-5, F-6, F-9). This
registration rebuilds the inventory from the pinned
gold files under a registered independence criterion,
completes the eligibility rule the audit registered,
and registers the successor X2 design with every one
of those six findings answered on its face (§§2–6
state the answer at the point each finding touches).

The defect M-1 names is unchanged: the Stage 4.3
identifiability screen of Spec 097 computes exactly
two quantities (a minimum-count check and a
filiation-adjacency proper-name check), yet every
candidate's filed `discriminating_dimension` claims
discrimination "vs grammatical-formative rival
(cross-stratum uniformity)". No code path in that
screen tests the grammatical-formative rival. Until
this study's execution lands, **the Stage 4.3 screen
is never cited as a two-rival screen**; its correct
citation is "min-count + filiation-adjacency
name-rival test only, thresholds fixed at execution".
This registration observes that citation form
throughout, and so must every record this study
files.

## 2. The control inventory (filed with this registration)

`records/control-inventory-2026-12-07.md` and
`records/control-inventory-2026-12-07.json` file the
rebuilt inventory, built by
`records/build_inventory.py` from the pinned gold
files: **15 counted lexical controls** and **8 counted
formative controls**, each with its identity, its
form-category assignment under the two-pass review,
its full published apparatus, its evidence note, and
its corpus profile on the basis of §3; **3 formative
tier-2 filings** (filed, never counted); and two
auxiliary template sets (13 proper-name template
controls, 3 formula-fragment template controls) that
serve the model templates of §4 and do not count
toward the 15 + 8. **Every one of the 82 gold-lexicon
entries and every one of the 26 gold-morphology
entries is accounted for** — as a counted control, a
tier-2 filing, an auxiliary template control, or a
registered exclusion with its cause stated (the
JSON's `excluded_register`; summary at inventory §7).

**Eligibility and independence (registered; clauses
E-1..E-7).** A control is counted in its class iff
all of the following hold:

- **E-1 (distinct entry).** It is a distinct entry
  in the gold file of record for its class, one
  control per entry, and it appears in no other
  control set.
- **E-2 (confidence).** It is rated *certain* in the
  source of record. An entry failing only this clause
  at *probable* confidence, and meeting every other
  clause, is filed at tier 2: on the record, never
  counted, fitting no template.
- **E-3 (two-pass placement).** Pass A (the source's
  own category or function) and Pass B (re-derived
  from the gloss/function text under the rule below)
  place it in the same class, or the disagreement is
  registered in the inventory and the placement the
  two-pass record makes is the one filed.
- **E-4 (non-derivation).** The source's own
  gloss/function text does not state that the form is
  composed of other inventory entries, and the form
  is not a bound-internal component of other forms
  (it occurs as a whole token standing for itself).
- **E-5 (no live collision).** No counting form of
  the control is a counting form of another counted
  control or of a measurement-set candidate; the
  counting forms excluded for collision are named
  exhaustively in §3, and a control whose only
  counting forms are so excluded or shared is not
  counted.
- **E-6 (attestation floor).** It carries at least
  one development occurrence on the basis of §3. A
  control with no development mass contributes
  nothing to a template fitted on development; a
  control with no mass anywhere contributes nothing
  at all — no mass and no smoothing, smoothing being
  per feature category (audit C-4).
- **E-7 (class eligibility).** Lexical class: gold
  lexicon entries of category noun, adjective or
  kinship; no titles, no verbs, no candidate forms;
  deity and place entries feed the auxiliary name
  template, not this class. Formative class: entries
  whose function is grammatical (determination, case,
  copula, vocative, demonstrative, conjunction,
  pronoun, verbal ending or prefix), from either gold
  file; the filiation/relationship predicates are
  the formula class, not this class. This clause
  adopts, on this registration's face, the
  eligibility rule the audit registered for Spec 120
  in amendment B-1, completed there for the lexical
  class (the completed set is this inventory's §1:
  the filed 12 plus abr, asr, tewiseti; kdite, mkdi
  and ked are exclusions under E-6/E-7, as filed).

**Two-pass protocol.** Pass A carries the source's
own category (the gold lexicon's grammatical category
for lexicon entries; the gold morphology's function
for morphology entries). Pass B re-derives each
assignment independently from the entry's
gloss/function text under this rule: a referential
content gloss is a content lexeme; a grammatical
function (determination, case, copula, vocative,
demonstrative, conjunction, pronoun, verbal ending)
is a formative; a filiation or relationship
predicate of the epitaph formula is a formula
fragment. **Disagreements are registered in the
inventory (D-124-1…D-124-11), not averaged away.**
The frozen 40-anchor gold inventory's cautions bind
this inventory: the l- homographic-formative
ambiguity (C-6, D-124-7), the ant/at spelling
collision (C-8, D-124-6), and the st/ste
near-homography (C-9, D-124-8).

**The formative shortfall (gap G-124-1).** The
counted formative inventory is 8, short of the floor
of 10 this study registers for itself (the forward
plan's requirement, and Spec 120's KC-1 in successor
form). The gold files of record contain no further
entry meeting E-1..E-7: the remaining morphology
entries are source-stated composites (-lowi, qo-wi,
ps-), a bound-internal marker (-b-), a formless
construction (juxtaposition), debated entries (-yte,
-ke, p-, -se (each)), or probable entries failing a
further clause (-wi, -w, m-, -bḫ(e), -te
(imperative)). The shortfall is filed as named gap
**G-124-1** in the inventory (§5 there), with its
three closers: (1) acquisition — Rilly 2010's full
published morphology, the Spec 102 acquisition
expected in custody around 2026-12-16, from which
further formatives can be certified into the gold
files at *certain* confidence by gold-file amendment;
(2) expert adjudication — the program's outstanding
letter to Claude Rilly (sent 2026-11-22), whose
ruling could raise a tier-2 or debated entry to
certain standing; (3) our own experiment — a
distributional nomination pass over the full joined
corpus nominating candidate formatives, each
nomination certified or rejected against Rilly
2010's published morphology before it may enter the
gold files by amendment. No closer relabels an entry
inside this inventory; certification always arrives
from the published grammar or the expert route, and
the inventory is then re-filed by amendment. Under
§7 (KC-1), **the X2 execution does not open until
the counted formative inventory reaches 10** by one
of these closers.

## 3. The corrected measurement basis (registered)

All counting under this spec uses this basis, and no
other:

- **Corpus:** the Kovetsky inscriptions file in
  custody (`inscriptions.jsonl`, SHA-256
  `1e91e3a0c52626482bc4015b597df862e7818602dab48a7e870240ab2e567bc4`),
  exact-text deduplicated: **368 distinct texts**. The
  Otten-derived example phrases are **excluded
  entirely** — they are not in this file, and no count
  under this spec touches them.
- **Gold files:** `gold_lexicon.json` SHA-256
  `1215f194be37d3c03c22638a0710e55f4e5d80bc306b6fbd61b42ea7cc0c4055`
  and `gold_morphology.json` SHA-256
  `644a148d55adb1a72d2179cffebc9357fd14f3e750b34b5c54ce9cb5f943362d`,
  the post-audit pins of 2026-12-05 (the audit's
  custody corrections are already in these files;
  this study consumes them, it does not amend them).
- **Tokenisation:** pipeline-v2 `tokens_of`
  (lowercase, split on `[\s.]+`).
- **Matching:** a token matches a control or
  candidate iff it **equals** `norm_form` of the
  headword, of a filed variant, or of the filed
  corpus form. `norm_form` is defined operatively
  here, with no cross-reference shorthand (audit
  F-8): NFD normalisation, removal of combining
  diacritical marks, h→x substitution, and stripping
  of a leading or trailing hyphen from the form side.
  (Pipeline-v2's function additionally strips every
  non-[a-z] character; that step is **not** part of
  this basis, because it would reduce the hyphenated
  form qo-wi to `qowi`, a form occurring nowhere in
  the corpus.) No substring search and no endswith
  rule is used anywhere in this study.
- **Excluded counting forms (exhaustive; audit F-3).**
  Exactly four filed counting forms are excluded for
  collision, with reasons in the inventory: wide's
  variant `wi`; qo-wi's variant `qo`; -lowi's
  variants `lo` and `l-o-wi`. No other exclusion is
  permitted at execution; an execution artefact
  carrying a fifth exclusion voids the run under
  KC-5's discipline (a design deviation, filed as
  such).
- **The -l figures on their three bases, stated
  once:** filed 438 (development + example phrases,
  endswith, not reproducible from the pinned corpus);
  red-team recount 249 (endswith excluding the
  standalone token, development only — audit B-8
  states its exact basis); **this study's basis: 37
  development occurrences (exact token)**. This
  study's basis is stricter than the freeze's; it
  governs this study only and re-opens no Stage 4.2
  leg.
- **Partition:** the frozen Stage 4.4 rule — SHA-256
  of the distinct text, mod 10 == 0 → held; otherwise
  development. 335 development / 33 held texts (held
  by stratum: funerary 16, royal_temple 10, document
  5, graffito 2). Model fitting uses the development
  partition only; scoring uses the held partition
  only.
- **What is NOT consumed:** the 33 held texts are the
  historical Stage 4.4 partition, whose outcomes are
  already published; this test is therefore a re-test
  on a known partition — held-out relative to its own
  fitting, **not a blind test** — and the inventory
  and outcome records must say so. The 54-entry
  sealed validation reserve (Spec 118 §6) is **not
  designated, not opened, and not consumed** by this
  study in any part.

## 4. The competing-model test (registered; execution is §8's gated landing)

**Measurement set.** The six Stage 4.3 candidate
forms of Spec 097, exactly as filed in
`stage-4-3-candidates.json`: **soreyi, asoreyi,
xolkete, pxolkete, xolkte, wisi**, re-tested on the
basis of §3. No form is added or removed. Their
profiles on this basis are filed in the inventory
JSON (development / held occurrences: soreyi 137 /
10; asoreyi 23 / 2; xolkete 23 / 1; pxolkete 20 / 0;
xolkte 16 / 2; wisi 10 / 0).

**The five rivals.** Each candidate is scored under
five rival category models: **(R-LEX) content
lexeme**, **(R-FORM) grammatical formative**,
**(R-NAME) proper name**, **(R-FORMULA) fixed
formula fragment**, **(R-SEG) unresolved
segmentation**.

**Model form (frozen).** For R-LEX, R-FORM, R-NAME
and R-FORMULA, the model is the pooled development
profile of that rival's control set from §2 (counted
lexical controls; counted formative controls; name
template controls; formula template controls), as
three categorical distributions — over stratum
(funerary / royal_temple / document / graffito /
other), over position (initial / medial / final),
and over left context (text-initial / preceded by
wosi / other) — each add-1 smoothed **per feature
category** (audit C-4: smoothing is over the
categories of each feature family, never over
controls). A candidate's held-out score under a rival
is the sum, over its held occurrences, of the log
probabilities of each occurrence's stratum, position
and left context under that rival's distributions
(feature families independent; the naive-Bayes form
is registered here, not chosen at execution). Tier-2
and excluded entries fit no template (KC-5).
For **R-SEG**, the model is the development profile
of the candidate's remainder form, where a
decomposition exists under this rule: stripping one
filed prefix (a-, p-, ps-) or one filed formative
suffix (-te, -kete, -l, -se, -wi, -o, -i) yields a
form attested at ≥ 10 development occurrences **on
the basis of §3** — the remainder's attestation is
counted on the §3 union/`norm_form` basis, not as a
single raw token (**this answers audit F-1**: Spec
120's §4 said "on this basis" and its execution
counted a single raw token; the audit's recount
showed both bases force the identical R-SEG model
for every candidate of this measurement set, and
this registration adopts the §3 basis expressly, so
the text and the execution cannot diverge).
**Decomposition priority (registered; this answers
audit F-5):** where more than one decomposition
qualifies, prefixes are tried in the order **ps, a,
p**, then suffixes in the order **kete, te, se, wi,
l, o, i**, and the first qualifying remainder is
taken. The order is part of the frozen design; an
execution applying any other order is a deviation,
filed as such. Where no decomposition exists, R-SEG
is the uniform model over the three feature
families. R-SEG is charged **2 nats** (one free
choice) against its score; the other rivals carry
equal parameter counts and no differential charge.

**The null (pinned; this answers the RNG half of
audit B-7/C-5).** The permutation null uses **one
sequential `random.Random(12401)` stream** serving
all six candidates in measurement-set order, with no
per-candidate reseeding. Each replicate replaces
each held occurrence's (stratum, position,
left-context) triple by a triple drawn uniformly from
the pooled held triples of all six candidates and
all controls, and recomputes the margin. B = 999.

**The bar (frozen).** A candidate is filed as
**supported under rival R** iff all three hold:
(i) its held occurrences number **≥ 3**; (ii) its
penalized margin — best rival's score minus
second-best rival's score — is **≥ 10 nats** (the
program's frozen decide() margin); and (iii) that
margin exceeds the **99th percentile** of its
permutation null, the percentile computed by the
**nearest-rank estimator, named here (this answers
audit F-4)**: the null values sorted ascending, the
percentile is the value at rank ⌈0.99 × 999⌉ = the
**990th smallest of 999**. Otherwise the candidate
is filed **UNRESOLVED** — including, expressly,
candidates with fewer than 3 held occurrences, for
which the registered outcome is UNRESOLVED
(insufficient held data), not a verdict against any
rival; and including candidates whose best-scoring
rival is not a validated template under §5's F-9
rule, filed UNRESOLVED with that cause stated.
**Zero-occurrence artefacts (this answers audit
F-7):** for a candidate with no held occurrences, no
best rival exists; every execution artefact (results
JSON included) files its best and second rivals as
none, and no tie-break over empty scores is
permitted in any artefact.

**Falsifiers, on the face of the design.** The claim
"the Stage 4.3 candidates are discriminable from the
grammatical-formative rival" is falsified for any
candidate whose R-FORM score is best or within the
bar of best. The claim "candidate X is a content
lexeme" is falsified for X if any other rival beats
R-LEX for X at the bar, or if X files UNRESOLVED.
The test itself is falsified as a discriminator if
the control self-check of §5 fails.

## 5. Control self-check and the validated-template rule (registered)

Before any candidate is scored, the fitted templates
must classify the controls' own held occurrences:
for each control set with ≥ 10 pooled held
occurrences, its pooled held score must be highest
under its own rival. **The comparison set is the
four pooled templates only (R-LEX, R-FORM, R-NAME,
R-FORMULA); R-SEG is not in the comparison set (this
answers audit F-6)** — R-SEG has no pooled template,
being defined per candidate form, so no pooled
self-check comparison against it is implementable,
and none is registered. If a self-check fails,
execution stops under KC-2 and no candidate outcome
is filed. On the inventory as filed, the applicable
sets are R-LEX (pooled held 40), R-FORM (pooled held
30) and R-NAME (pooled held 25); **R-FORMULA is not
applicable** (pooled held 0, against the ≥ 10
threshold).

**The validated-template rule (registered; this
answers audit F-9).** A rival whose template was not
applicable to the self-check — pooled held
occurrences below the ≥ 10 threshold — is **not a
validated template**. If such a rival scores best
for a candidate, the candidate is filed
**UNRESOLVED** with the cause stated as "best rival
not self-checkable at the registered threshold",
whatever its margin; a candidate may be filed
supported only under a validated template that
passed the self-check. The rule is stated in advance
and binds the execution as filed: on this inventory
it means no candidate can be filed supported under
R-FORMULA in this execution, because the formula
template (pooled held 0) cannot be validated. Spec
120's execution returned exactly this configuration
undecided (its best rival for the only scoreable
candidate was the unvalidated R-FORMULA); this
registration decides the question on its face, as
the audit required of any successor.

## 6. Reporting duties (registered; this answers audit F-2)

Spec 120's inventory §5 registered a reporting duty
its outcome record never discharged, on a premise
that was factually wrong. This registration
therefore (a) verifies every overlap claim it makes
against the gold files at registration — the one
overlap claim here is D-124-11, verified: the
candidate is asoreyi, sorey's counting forms are
{asorey, asori, sere, sorey, sori}, none is a
candidate form — and (b) enumerates the execution's
reporting duties as a checklist the outcome record
must discharge item by item, each item marked
discharged or not-applicable with its reason:

- **RD-1.** The name template's sorey-variant mass
  (development 4, held 0, as filed in the inventory)
  reported beside any soreyi outcome.
- **RD-2.** The formative template's composition as
  fitted, including the -leb composition question
  (D-124-9) stated, not suppressed.
- **RD-3.** Each template's pooled development and
  held masses as fitted, beside the inventory's
  filed figures, with any divergence explained.
- **RD-4.** The self-check result for each applicable
  template, and the applicability status of each
  template under the ≥ 10 pooled-held threshold.
- **RD-5.** For each candidate: best rival, second
  rival, penalized margin, null 99th percentile by
  the registered nearest-rank estimator, and the
  outcome the bar produces — or the registered
  insufficient-data or unvalidated-best-rival
  outcome, with its cause.
- **RD-6.** Any deviation from this registration
  encountered in execution, or an explicit statement
  that there was none.

An outcome record that omits an RD item is
incomplete against this registration, and the
omission is itself a finding.

## 7. Kill criteria

- **KC-1 (inventory floor).** The X2 execution does
  not open while any counted class is below the
  registered floor of 10. As filed, the lexical
  class meets it (15) and the formative class does
  not (8; gap G-124-1). A closer under §2 re-files
  the inventory by amendment; the amended inventory
  is re-verified (TC-124-02 re-executed) before the
  execution landing is commissioned. No tier-2 or
  excluded entry may be promoted into the count by
  any route other than a gold-file amendment under
  the custody discipline followed by that re-filing.
- **KC-2 (template failure).** A §5 self-check
  fails: execution stops; no candidate outcome is
  filed; the failure is filed as a finding about the
  templates.
- **KC-3 (leakage).** Any use of a held text in
  fitting, of an example phrase in any count, or of
  a reserve text anywhere, voids the run in full.
- **KC-4 (bar discipline).** No bar in §4 is lowered,
  waived, or re-derived from candidate outcomes. A
  negative or unresolved result revises the search
  design, never the bar.
- **KC-5 (inventory discipline).** Any use of a
  tier-2 or excluded entry in a fitted template, or
  of a fifth counting-form exclusion beyond §3's
  four, voids the run; the deviation is filed as the
  finding.

## 8. Sequencing and the consequence path

- **Registration landing (this PR).** The package,
  the control inventory (markdown + JSON) with its
  builder, the TC-124 checks over the package and
  inventory, and the registration record. No
  candidate is scored; the execution gate (KC-1) is
  closed as filed, on the face of this record.
- **Gap-closure amendment (conditional).** If a
  G-124-1 closer lands, an amendment re-files the
  inventory with the certified entries counted,
  TC-124-02 re-executes, and the gate state is
  restated. Nothing else in this registration
  changes by that amendment.
- **Execution landing (follow-up PR, exactly as
  registered, only after KC-1 clears).** The
  execution script, the results JSON, and the
  outcome record discharging §6's duties item by
  item: per candidate form, the rival the evidence
  supports at §4's bar, or UNRESOLVED with its
  registered cause.
- **Consequence path (stated in advance; nothing
  moves silently).** This study's outcomes are Spec
  124 findings. They do **not** change any standing
  in Spec 097: the Stage 4.3 screen's filed standing
  remains exactly as filed there (and is cited only
  in the corrected form of §1), Stage 4.4's standings
  are untouched, and soreyi's standing continues to
  rest on OD-20 §4's bounded sentence with its
  citation caution. Spec 120's filed outcome (all six
  candidates UNRESOLVED) also stands exactly as
  filed; this study is its successor test, not its
  correction. What the execution outcome record may
  do, and the only thing it may do, is state — for
  each candidate — whether the formative rival (and
  each other rival) is excluded, supported, or
  unresolved on this test's evidence, as a dated Spec
  124 record that future citations of the Stage 4.3
  screen must accompany when they describe the
  screen's rivals. Any change to a Spec 097 standing
  would require its own registered route; none is
  taken here.

## 9. Non-interference

This registration moves no standing, verdict, anchor,
tally, or paper text anywhere in the program,
consumes no reserve material, and touches no held
text beyond the counting the inventory files (which
is the registered basis work, not a scoring). Spec
097, Spec 102, Spec 113, Spec 118, Spec 120 and Spec
123 stand exactly as filed. The gold files are
consumed at their pins, not amended.

*Registered by an AI agent (Muse, via Muse) at the
direction of Tristen Pierson, per constitution sec. VI.*
