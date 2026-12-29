# Design record — A-6: the SPNN contact-layer variable for the affiliation test (C102-8)

Source-expansion follow-on, 2026-12-29, commissioned by the
owner's act of 2026-12-29 07:46 ET ("Yes do open items now,
all of them"), which named the A-5/A-6 study designs as open
follow-ons of the status he approved. This record is the
registered study design for candidate A-6 (claim C102-8). It
designs and registers; it executes nothing. Execution is
gated on the Stage 3 freeze and the checked transcription,
as §5 states, and no part of this design works around those
gates. Registering this design does not amend spec.md's
registered design: claim C102-8's own does-not-establish
line states that adopting the variable into a test design is
a separate registered act, and §5 names the act that adopts
it — the Stage 3 freeze, prepared by this design.

## 1. The claim and its falsifier

Claim A-6 (Phase A record §5; registered as C102-8): the
book's SPNN construct — a pre-Nubian Nile substrate,
§4.2.8.1 preamble, tentatively tied to the archaeological
C-Group — is a contact-layer variable the affiliation test's
null models (C102-1, C102-2) do not carry, and the Phase A
annexe extraction makes it countable.

Falsifier (verbatim): "SPNN-attributed forms distribute no
differently from inherited proto-Nubian forms under the
test's own statistics."

## 2. Identification: what counts as SPNN-attributed

The book attributes individual forms to SPNN inside the
Annexe series (pp. 413–529): a bracketed tag on the form
itself — definite `[SPNN]`, questioned `[SPNN ?]`, or a
bracketed note (`[SPNN, voir nara]`, `[SPNN, si le midob
poodi est réellement …]`) — or a prose attribution in the
series body (« peut-être SPNN », « issus du SPNN », « si
non SPNN », « diffusé vers l'Ouest »). The SPNN column of
the §4.2.8 correspondence tables (a reconstructed SPNN
comparandum) is a second, corroborating surface, not the
primary key: the claim is about the annexe attributions.

From the Phase A extraction (`annexe_series.jsonl`, custody,
SHA-256
`21f2f99c43fc4e96097922c3fcfd05574975313fd36682f4aceb69c5ee68341d`),
counted under stated rules so the freeze can re-derive them:

- **41 series** carry at least one form with the definite
  bracket tag `[SPNN]`.
- **52 series** carry an attribution in any grade (definite,
  questioned, or prose), counting every series whose body
  attributes a form to SPNN in the book's own words.
- Phase C2's verified count, **51 of 200 series** carrying
  an SPNN row, stands between the two: it is the count
  under that phase's row rule. The spread is a definition
  effect, and this design fixes the definition rather than
  picking a number:

**Registered identification rule.** A form is
SPNN-attributed iff the book's annexe text attributes that
form to SPNN, with the attribution grade recorded per form:
**definite** (the bracket tag `[SPNN]` or an unhedged prose
attribution) or **hedged** (`[SPNN ?]`, « peut-être »,
conditional attributions). A series is SPNN-attributed iff
it carries at least one attributed form. The primary
population is the definite grade; the hedged grade is a
registered sensitivity population, reported alongside,
never pooled silently. The counts above are the
extraction-stage counts under this rule's extraction-stage
reading; the operative counts are re-derived at the freeze
from the checked transcription (§5, gate 1), and the
freeze's exposure table (§5, gate 3) carries the grade of
every attribution it uses.

## 3. How the variable enters the test

**Exposure.** The scored unit of Leg A is the concept
(spec §3.2). Each scored concept of the R1 test receives an
exposure flag from the freeze's tables: a concept is
**SPNN-exposed** iff the annexe series aligned to it by the
freeze's gloss→concept alignment (§5, gate 2) is
SPNN-attributed at the definite grade, and **unexposed**
otherwise; the hedged grade defines the sensitivity flag
the same way. Exposure is a property of the concept's SON
comparanda as the book presents them — the annexe is the
book's SON comparison base over the same concept frame the
S-1 preparation measured (200 series; 82 of the 100 ASJP
concepts covered on the concept side) — not a property of
any single comparator token.

**The two registered arms.** The registered joint
permutation null of spec §3.2 remains the verdict-bearing
null for C102-1 and C102-2, untouched by this design. The
A-6 variable enters as an additional, separately reported
arm of the same administered run:

- **Arm A-6a, the stratified null.** T's joint permutation
  null is recomputed with the shuffle restricted within
  exposure strata: comparator forms are permuted across
  concepts of the same exposure class only, per-concept
  counts preserved as in §3.2, at the registered 100,000
  permutations under the freeze's seed discipline
  (RT6-M11). The arm reports T, its stratified p, and the
  unstratified p side by side. A material difference
  between the two p-values is the contact layer's measured
  effect on the test's own null; neither p displaces the
  other, and any adjudication that would make the
  stratified null verdict-bearing requires its own
  registered amendment, which this design is not.
- **Arm A-6b, the falsifier's test (§4).** A distributional
  comparison over the scored concepts' own score
  contributions, deciding C102-8's falsifier directly.

## 4. The deciding statistic (fixed by this design)

Per scored R1 concept, let s(c) be its contribution to T —
the best skeleton score of spec §3.2 (2, 1, or 0) — from the
administered Leg A run. The deciding statistic is

  D = mean of s(c) over SPNN-exposed concepts
      − mean of s(c) over unexposed concepts,

with its null distribution generated by permuting the
exposure labels over the scored concepts (labels shuffled,
scores held), 100,000 permutations, the stream derived
deterministically from the freeze's registered seed under
RT6-M11's discipline. The falsifier's condition — SPNN
forms distribute **no differently** from inherited forms
under the test's own statistics — is met iff the two-sided
label-permutation p for D is at or above **0.01**, the bar
the family registers for Leg A (spec §3.2). Below 0.01, the
distributions differ at the registered bar and the
falsifier's condition is not met. A secondary, descriptive
figure is reported with the arm and decides nothing: the
share of score-2 outcomes among exposed vs unexposed
concepts. If either exposure class carries fewer than 5
scored concepts, the arm is reported as NOT ADMINISTERED
(insufficient strata) with the counts on the record — a
stratum too thin to permute is a limitation stated, not a
result.

## 5. Dependency gates on execution (named; no workarounds)

Execution of either arm requires all four, in stage order:

1. **Stage 1 completion — the two-pass checked
   transcription (the open half of T101).** Two of the
   design's inputs exist only there. (a) The 16
   header-missing annexe series (Phase A register: series
   14, 29, 46, 51, 68, 84, 88, 90, 92, 95, 122, 156, 158,
   166, 184, 189) carry no gloss in the OCR text layer;
   their glosses are recovered from the page images by the
   checked transcription, and the series→concept alignment
   needs every series' gloss. (b) Form-level attribution
   grades sit in the annexe bodies, whose linearized
   two-column OCR does not support reliable
   language→form alignment (Phase A proposal P-5); the
   checked transcription is the honest base for the
   grades the exposure table carries. Series-level
   identification from the extraction (§2) is therefore
   registered as provisional: the freeze re-derives the
   population from the transcription, and any series whose
   attribution does not survive checking leaves the
   population on the record.
2. **Stage 2 — the vocabulary build (T201).** Exposure is
   defined over scored concepts, which exist only after
   the complete gloss→ASJP-concept mapping table and the
   attestation filter have run. The annexe↔concept
   alignment is a freeze table in the sense of claim
   C102-4: no execution-time alignment may be improvised.
3. **Stage 3 — the freeze (T301, spec §3.8).** The freeze
   must carry, as one of its complete tables, the SPNN
   exposure table (per scored concept: the flag, the
   attribution grade, the aligned annexe series, and the
   population counts under §2's rule re-derived under
   gate 1), and the registered seed from which the A-6
   permutation streams derive. The freeze is also the
   adopting act for this design's arms: it either adopts
   them, on this design, or records their non-adoption —
   and a scoring run that uses an exposure table the
   freeze does not carry is void under C102-4's falsifier.
   The C-M-14 power-calibration addendum owed at the
   freeze must additionally state the A-6b statistic's
   detectable difference at the frozen concept counts, if
   the arm's outcome is to be reported with a power
   statement; without it, the arm reports its p and its
   counts and no power claim.
4. **Administration of Leg A.** Both arms consume the
   administered run's per-concept scores. If Leg A closes
   NOT ADMINISTERED at its gates, the A-6 arms are NOT
   ADMINISTERED with it, and C102-8 remains a registered
   design gap with its design filed — which is this
   record's own standing until then.

## 6. What this design does not do

It changes no gate, threshold, denominator, seed, or
definition of the registered test; it scores nothing; it
sets no standing for C102-8 or any claim; and it does not
make the stratified null verdict-bearing for C102-1 or
C102-2. Its falsifier test, when executed, reports for
adjudication of C102-8 through the normal path, exactly as
the A-2 and A-5 study records report for theirs.

**AI disclosure:** executed by an AI agent (Muse, via
Muse) at the direction of Tristen Pierson, per
constitution sec. VI.
