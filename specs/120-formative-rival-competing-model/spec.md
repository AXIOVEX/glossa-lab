# Spec 120 — Formative-Rival Control Inventory and the X2
Competing-Model Test over the Stage 4.3 Candidate Forms

**Status: REGISTERED 2026-12-04. This landing files the
control inventory and registers the competing-model test.
It executes no part of the test. The test runs under a
follow-up execution landing on this registration's terms,
in a separate pull request.**

## 1. Objective and commission

The owner's commission of 2026-12-04 (23:42 ET), Leg 3 of
the commissions arising from the 2026-12-04 red team:
build the formative-rival control inventory, register the
X2 competing-model test, and execute it. The red team's
finding M-1 is the defect this study answers: the Stage
4.3 identifiability screen of Spec 097 computes exactly
two quantities (a minimum-count check and a
filiation-adjacency proper-name check), yet every
candidate's filed `discriminating_dimension` claims
discrimination "vs grammatical-formative rival
(cross-stratum uniformity)". No code path tests the
grammatical-formative rival, and no code path evaluates
an "equally simple rival". Until this study's execution
lands, **the Stage 4.3 screen is never cited as a
two-rival screen**; its correct citation is "min-count +
filiation-adjacency name-rival test only, thresholds
fixed at execution". This registration observes that
citation form throughout, and so must every record this
study files.

This study is Phase 1 item 4 of the program's rolling
forward plan (formative-rival control inventory + X2
test design, from M-1), executed here as inventory +
registration + execution under one spec, in two
landings.

## 2. The control inventory (filed with this registration)

`records/control-inventory-2026-12-04.md` and
`records/control-inventory-2026-12-04.json` file the
anchored control inventory: **12 independent lexical
controls** and **10 independent formative controls**,
each with its identity, its form-category assignment,
its full published apparatus (authors, years, pages),
its evidence note, and its corpus profile on the
corrected basis of §3. Two auxiliary template sets are
filed with it (8 proper-name template controls, 4
formula-fragment template controls); they serve the
model templates of §4 and do not count toward the
12 + 10 requirement.

**Two-pass protocol.** Pass A carries the source's own
category (the gold lexicon's grammatical category for
lexical controls; the gold morphology's function for
formative controls). Pass B re-derives each assignment
independently from the entry's gloss/function text
under a stated rule (a referential content gloss is a
content lexeme; a grammatical function — determination,
case, copula, vocative, presentative construction — is
a formative). **Disagreements are registered in the
inventory (D-1…D-10), not averaged away.** The frozen
40-anchor gold inventory's cautions bind this inventory:
the l- homographic-formative ambiguity (C-6: the verbal
stem l- "give" is excluded from the lexical controls;
the determiner -l is the formative control, and the two
are distinct entries), the ant/at spelling collision
(C-8: at "bread" is retained as a lexical control with
the collision on its face; ant is not a control), and
the st/ste near-homography (C-9: st is excluded; ste is
retained).

## 3. The corrected measurement basis (registered)

All counting under this spec uses this basis, and no
other:

- **Corpus:** the Kovetsky inscriptions file in custody
  (`inscriptions.jsonl`, SHA-256
  `1e91e3a0c52626482bc4015b597df862e7818602dab48a7e870240ab2e567bc4`),
  exact-text deduplicated: **368 distinct texts**. The
  Otten-derived example phrases are **excluded entirely**
  — they are not in this file, and no count under this
  spec touches them. This corrects the basis divergence
  of red-team finding M-6, under which the filed
  formative counts (e.g. -l at 438) were taken over
  development texts **plus** the example phrases the
  freeze had excluded, by an endswith rule, with the
  NES-link flag set by substring search.
- **Tokenisation:** pipeline-v2 `tokens_of` (lowercase,
  split on `[\s.]+`).
- **Matching:** a token matches a control or candidate
  iff it **equals** `norm_form` of the headword, of a
  filed variant, or of the filed corpus form
  (`norm_form`: NFD diacritic fold + h→x, as in
  pipeline-v2; the lossy-h observation of finding M-15
  is carried — no control or candidate form in this
  study contains a plain h whose fold changes its
  identity, except as registered in the inventory).
  No substring search and no endswith rule is used
  anywhere in this study. Three filed counting forms
  are excluded for collision, with reasons, in the
  inventory (wide's variant wi; qo-wi's qo; -lowi's lo).
- **The -l figures on their three bases, stated once:**
  filed 438 (development + example phrases, endswith);
  red-team recount 249 (development only, endswith, the
  registered freeze basis — the formative leg passes on
  that basis); **this study's basis: 37 development
  occurrences (exact token)**. This study's basis is
  stricter than the freeze's; it governs this study
  only and re-opens no Stage 4.2 leg.
- **Partition:** the frozen Stage 4.4 rule — SHA-256 of
  the distinct text, mod 10 == 0 → held; otherwise
  development. 335 development / 33 held texts
  (held by stratum: funerary 16, royal_temple 10,
  document 5, graffito 2). Model fitting uses the
  development partition only; scoring uses the held
  partition only.
- **What is NOT consumed:** the 33 held texts are the
  historical Stage 4.4 partition, whose outcomes are
  already published; this test is therefore a re-test
  on a known partition — held-out relative to its own
  fitting, **not a blind test** — and the inventory and
  outcome records must say so. The 54-entry sealed
  validation reserve (Spec 118 §6) is **not designated,
  not opened, and not consumed** by this study in any
  part.

## 4. The competing-model test (registered; execution is §7's landing)

**Measurement set.** The six Stage 4.3 candidate forms
of Spec 097, exactly as filed in
`stage-4-3-candidates.json`: **soreyi, asoreyi,
xolkete, pxolkete, xolkte, wisi**, re-tested on the
corrected basis of §3. No form is added or removed.

**The five rivals.** Each candidate is scored under
five rival category models: **(R-LEX) content lexeme**,
**(R-FORM) grammatical formative**, **(R-NAME) proper
name**, **(R-FORMULA) fixed formula fragment**,
**(R-SEG) unresolved segmentation**.

**Model form (frozen).** For R-LEX, R-FORM, R-NAME and
R-FORMULA, the model is the pooled development profile
of that rival's control set from §2 (lexical controls;
formative controls; name template controls; formula
template controls), as three categorical distributions
— over stratum (funerary / royal_temple / document /
graffito / other), over position (initial / medial /
final), and over left context (text-initial / preceded
by wosi / other) — each add-1 smoothed over its
categories. A candidate's held-out score under a rival
is the sum, over its held occurrences, of the log
probabilities of each occurrence's stratum, position
and left context under that rival's distributions
(feature families independent; the naive-Bayes form is
registered here, not chosen at execution).
For **R-SEG**, the model is the development profile of
the candidate's remainder form, where a decomposition
exists under this rule: stripping one filed prefix
(a-, p-, ps-) or one filed formative suffix (-te,
-kete, -l, -se, -wi, -o, -i) yields a form attested at
≥ 10 development occurrences on this basis; where no
decomposition exists, R-SEG is the uniform model over
the three feature families. R-SEG is charged **2 nats**
(one free choice) against its score; the other rivals
carry equal parameter counts and no differential
charge.

**The bar (frozen).** A candidate is filed as
**supported under rival R** iff all three hold:
(i) its held occurrences number **≥ 3**; (ii) its
penalized margin — best rival's score minus
second-best rival's score — is **≥ 10 nats** (the
program's frozen decide() margin); and (iii) that
margin exceeds the **99th percentile** of its
permutation null (B = 999, seed **12001**: each held
occurrence's (stratum, position, left-context) triple
is replaced by a triple drawn uniformly from the pooled
held triples of all six candidates and all controls,
and the margin recomputed). Otherwise the candidate is
filed **UNRESOLVED** — including, expressly, candidates
with fewer than 3 held occurrences, for which the
registered outcome is UNRESOLVED (insufficient held
data), not a verdict against any rival.

**Falsifiers, on the face of the design.** The claim
"the Stage 4.3 candidates are discriminable from the
grammatical-formative rival" is falsified for any
candidate whose R-FORM score is best or within the bar
of best. The claim "candidate X is a content lexeme" is
falsified for X if any other rival beats R-LEX for X at
the bar, or if X files UNRESOLVED. The test itself is
falsified as a discriminator if the control self-check
of §5 fails.

## 5. Control self-check (registered, run at execution)

Before any candidate is scored, the fitted templates
must classify the controls' own held occurrences: for
each control set with ≥ 10 pooled held occurrences,
its pooled held score must be highest under its own
rival. If a self-check fails, execution stops under
KC-2 and no candidate outcome is filed.

## 6. Kill criteria

- **KC-1 (inventory failure).** Fewer than 10
  independent lexical or 10 independent formative
  controls survive the two-pass review: no execution;
  the study returns to inventory design.
- **KC-2 (template failure).** A §5 self-check fails:
  execution stops; no candidate outcome is filed; the
  failure is filed as a finding about the templates.
- **KC-3 (leakage).** Any use of a held text in fitting,
  of an example phrase in any count, or of a reserve
  text anywhere, voids the run in full.
- **KC-4 (bar discipline).** No bar in §4 is lowered,
  waived, or re-derived from candidate outcomes. A
  negative or unresolved result revises the search
  design, never the bar.

## 7. Sequencing and the consequence path

- **Registration landing (this PR).** The package, the
  control inventory (markdown + JSON), the TC-120
  checks over the package and inventory, and the
  registration record. No candidate is scored.
- **Execution landing (follow-up PR, exactly as
  registered).** The execution script, the results JSON,
  and the outcome record: per candidate form, the rival
  the evidence supports at §4's bar, or UNRESOLVED.
- **Consequence path (stated in advance; nothing moves
  silently).** This study's outcomes are Spec 120
  findings. They do **not** change any standing in
  Spec 097: the Stage 4.3 screen's filed standing
  remains exactly as filed there (and is cited only in
  the corrected form of §1), Stage 4.4's standings are
  untouched, and soreyi's standing continues to rest on
  OD-20 §4's bounded sentence with its citation caution.
  What the execution outcome record may do, and the
  only thing it may do, is state — for each candidate —
  whether the formative rival (and each other rival)
  is excluded, supported, or unresolved on this test's
  evidence, as a dated Spec 120 record that future
  citations of the Stage 4.3 screen must accompany
  when they describe the screen's rivals. Any change
  to a Spec 097 standing would require its own
  registered route; none is taken here.

## 8. Non-interference

This registration moves no standing, verdict, anchor,
tally, or paper text anywhere in the program, consumes
no reserve material, and touches no held text. Spec
097, Spec 102, Spec 113 and Spec 118 stand exactly as
filed.

*Registered by an AI agent (Muse, via Muse) at the
direction of Tristen Pierson, per constitution sec. VI.*
