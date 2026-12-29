# Study record — A-5 re-execution: the §5.4.6 reflex set for proto-SON *m(a)- under the program's correspondence criteria

Source-expansion follow-on, 2026-12-29, commissioned by the
owner's act of 2026-12-29 07:46 ET ("Yes do open items now, all
of them"), which named the A-5/A-6 study designs as open
follow-ons of the status he approved. This file is the
registered study record for the re-execution that candidate
A-5's falsifier names, for claim C102-7 of this package.
Sections 1–5 were written and committed before the computation
of §6 was run; §6 records the outcome and was appended after
the run. The outcome is a study result for adjudication
through the normal path: this record changes no gold entry, no
claim standing, and no count anywhere, and it does not perform
the confidence review whose merit it tests — that review, if
adjudication orders it, is a separate act.

## 1. Question

Does the family-wide reflex set on which Rilly 2010 §5.4.6
(pp. 398–399) derives the Meroitic negation m- from proto-SON
*m(a)-, re-executed under the program's own sound-
correspondence criteria, pass those criteria for a majority of
the cited reflexes — the ground on which claim C102-7 states
that the gold morphology's m- entry (currently rated
probable) merits a confidence review?

## 2. The claim and its falsifier (fixed before the run)

Claim A-5 (Phase A record §5, verbatim; registered as
C102-7): "m- negation merits a confidence review in the gold
morphology (currently "probable"): §5.4.6 derives it from
proto-SON with a family-wide reflex set."

Falsifier (Phase A §5 and claims.md C102-7, verbatim):
"Re-execution of that reflex set under the program's own
sound-correspondence criteria fails for a majority of the
cited reflexes."

Carried on the claim's face, and on this record's: the
countervailing evidence is that the book endorses Millet's
hypothesis — the analysis of REM 1333's kdi-m-dhe on which the
Meroitic attestation rests — as « vraisemblable », and m-
failed clause E-2 on that ground in the G-124-1 certification
(PR #937). That evidence concerns the attestation's certainty.
This study tests only the correspondence side of the
derivation, which is what the falsifier names; it does not
re-open, and cannot cure, the E-2 ground.

## 3. Basis

All inputs are custody files, hash-verified by the run script
against the extraction tree's filed `SHA256SUMS.txt` before
any scoring:

- `correspondence_series.jsonl` (SHA-256
  `19a914d154edcebd87a339e0d4d15b8fb81dc9483fea83f62e44b28720fce32f`),
  the Phase A extraction's Ch. 4 correspondence apparatus —
  in particular the proto-SON correspondence record of
  §4.2.8.2 (pp. 309–310) and the proto-Nubian correspondence
  record of §4.2.5.2 (pp. 231–232).
- `morphology54_records.jsonl` (SHA-256
  `2c5d1cea014d38b40f4523459ff284b902415fa2531ac287460311ea275a3f66`),
  the §5.4 record — in particular the §5.4.6 record
  (pp. 398–404 as extracted).
- `annexe_series.jsonl` (SHA-256
  `21f2f99c43fc4e96097922c3fcfd05574975313fd36682f4aceb69c5ee68341d`),
  for the attestation layer named in §4 (series 112, 178,
  199).

The gold entry under review (read, not modified):
`gold_morphology.json` (Spec 097 custody, SHA-256
`a9759ef2d1181d29d70a1d2c8957b97e84b291510fb910d99dbd6cdec02d7af7`
— the pin the G-124-1 certification moved it to), entry m-:
form "m-", function "negative marker", confidence
"probable", sources Rilly & de Voogt 2012 p. 171 and
Lipiński 2011 (noting Rilly 2010 pp. 398–399 and the
kdi-m-dḫe analysis, Millet 1996); corpus form null.

The book's own pointer fixes where the reflex set lives:
§5.4.6's derivation of the Meroitic particle rests on the
correspondence apparatus at pp. 309 and 350 (its note to
p. 309 and p. 350), and p. 350 restates *m(a)- as one of only
two attested proto-SON prefixes, « à rôle privatif et
négatif (voir p. 309) ». The set is therefore assembled from
§4.2.8.2 (p. 309), with §4.2.5.2 as the Nubian-internal
apparatus and §5.4.6 as the Meroitic comparand.

## 4. The criteria, and the population and rule fixed before the run

**The criteria.** The program's re-execution standard for
correspondence claims is the correspondence criteria of
§4.2.5.3 / §4.2.8.2 — the standard the Phase A memo names in
candidate A-7's falsifier ("the correspondence criteria of
§4.2.5.3 / §4.2.8.2 on re-execution") — that is, the book's
own correspondence sets for proto-Nubian (§4.2.5) and
proto-SON (§4.2.8), which the program holds as extracted
data. A reflex conforms when the sound correspondences it
exhibits are the ones those sets state, including a
conditioned development where the set states it and the
reflex's environment meets the stated conditioning.

**The population (fixed).** The cited reflexes of proto-SON
*m(a)- "negation", at the branch level at which §4.2.8.2's
table cites them, plus the Meroitic comparand of §5.4.6:

- **R1 — Meroitic m-** (§5.4.6, pp. 398–399): the particle
  of REM 1333's kdi-m-dhe, stated by the book to correspond
  exactly, in form and in its prefixed position, to
  proto-SON *m(a).
- **R2 — Nara mà-** (§4.2.8.2 table, exemple 2, p. 309): a
  prefix frozen in composition.
- **R3 — Nubian *m(a)-** (§4.2.8.2 table, exemple 2): the
  proto-Nubian reflex, active in verbal negation (the
  discussion's example ma-bara-t « il n'a pas frappé »). Its
  daughter instantiations are cited in the §4.2.5.2 table's
  exemple 2 and are checked as R3's attestation layer under
  §4.2.5.2's own stated correspondences, including their
  stated conditioning (NK *m > *b unless a second nasal in
  the word blocks it; Midob *m > *b > /p/).
- **R4 — Taman mV-** (§4.2.8.2 table, exemple 2): a prefix
  frozen in composition in Tama; the attached prose cites
  Mararit, a Taman-branch language, as carrying it actively
  with the same value.
- **R5 — Nyima fá** (§4.2.8.2 table, exemple 2): the
  negation become an independent particle placed before the
  verb in Nyimang.

Named non-members, so the denominator cannot be gamed: the
table's SPNN cell for exemple 2 is an empty citation (—) —
no reflex is cited, and a non-citation is not a cited
reflex; Mararit carries no cited form distinct from the
Taman branch citation (R4) and is recorded there, not
scored separately; annexe series 112 « mauvais », 178
« stérile », 199 « voler, dérober », which p. 309 names as
carrying the prefix in composition, are an attestation layer
for the set's spread across branches, not branch reflexes,
and are not scored.

**The checks (fixed).** Each reflex is scored PASS or FAIL
on three checks:

- **C-a, initial consonant.** The reflex's initial consonant
  is the outcome the §4.2.8.2 set states for proto-SON *m in
  that branch — the table's header row (*m → m in Nara,
  Nubian, SPNN, Taman, Nyima alike); for Meroitic, §5.4.6's
  own statement of exact correspondence of form — or it is
  derived by a conditioned development the same apparatus
  states, with the reflex's actual environment satisfying
  the stated conditioning.
- **C-b, vocalism.** A cited vowel is *a or its regular
  outcome under the sets. The proto-form's parenthesised
  *(a) — the vowel not reconstructible to a single value —
  means an uncited or variable vowel in a reflex does not
  fail it.
- **C-c, the book's own standing.** The book does not itself
  mark the item as rejected, not holding, or too approximate
  (the C-4 pattern of the Phase A register).

A reflex PASSes iff every applicable check passes.

**Registered caveat on R5, stated before the run.** The
table's listing of fá as Nyima's exemple-2 reflex is a
citation of the reflex, not a correspondence statement; the
correspondence statement for the branch is the header row,
and the only development of *m toward /f/ the apparatus
states is the one the attached discussion states for
Nyimang with its conditioning. C-a decides R5 on the
header outcome and the stated conditioning, not on the
table's say-so.

## 5. Outcome rule (fixed before the run)

Fails for a majority of the five scored reflexes — three or
more — meets the falsifier's condition: candidate A-5 is
falsified on this basis, and the outcome is reported for
adjudication of C102-7 as such. Two or fewer fails means
the falsifier's condition is not met: the reflex set passes
the program's correspondence criteria for a majority of the
cited reflexes, and the confidence review C102-7 asks for
is merited on the claim's stated ground — reported for
adjudication, which alone can order the review and decide
what it concludes. Either way this study modifies no gold
file and sets no standing.

## 6. Outcome (appended after the run, 2026-12-29)

Executed exactly as registered in §§1–5 (script
`a5_m_negation_run.py`, filed in this records folder; its
machine-readable result `a5_result.json` is in the Spec 102
custody extraction tree, `checks-a5a6/`, SHA-256
`3ae739e7b0c6cce660c6b14b2ed32463a19c80171a0d5742185f48dd07278e74`).
All three input pins verified against the extraction tree's
filed `SHA256SUMS.txt` before scoring (the run's first
execution read the sums file's `./`-prefixed paths as
unfiled and reported `matches_filed_sum: false`; the parser
was corrected and the run re-executed, so the filed result
carries the true verification — the tally was identical in
both executions, and two consecutive executions of the final
script produce a byte-identical result file, which is test
case TC-102-09's pass condition). Every textual fact §4's
rule applies was asserted present in the extracted records
by the script before scoring.

**The set as scored.**

| # | reflex | C-a | C-b | C-c | verdict |
|---|---|---|---|---|---|
| R1 | Meroitic m- | pass | pass | pass | **PASS** |
| R2 | Nara mà- | pass | pass | pass | **PASS** |
| R3 | Nubian *m(a)- | pass | pass | pass | **PASS** |
| R4 | Taman mV- | pass | pass | pass | **PASS** |
| R5 | Nyima fá | **fail** | pass | pass | **FAIL** |

R1: §5.4.6 states the particle corresponds exactly, in form
and prefixed position, to proto-SON *m(a); initial m is the
set's stated outcome, and the parenthesised *(a) covers the
unwritten vowel. R2: initial m, the branch's stated outcome;
the cited vowel is the proto-form's own a. R3: proto-Nubian
*m is the stated outcome, and the §4.2.5.2 attestation layer
conforms to that section's stated sets including their
stated conditioning (NK *b blocked by a second nasal in the
word; Midob /p/ by the stated chain *m > *b > /p/); the book
states the reflexes present « une belle régularité », and
the active attestation ma-bara-t is on the record. R4:
initial m, the branch's stated outcome; the vowel cited as
variable V is covered by the *(a) parenthesis; Mararit is
recorded under this branch citation per §4. R5: initial f
is not Nyima's stated outcome for *m (the header row gives
m, as exemple 1 confirms), and the only *m > /f/
development the apparatus states is conditioned on internal
position (« généralement attesté en position interne »),
while this reflex is an independent particle placed before
the verb — word-initial — so the stated conditioning does
not cover its environment, and C-a fails under the rule as
fixed in §4. The mitigation stands on the record in full:
the development is real in Nyimang, and the book itself
files fá as the branch's reflex; the failure is a failure
of the stated correspondence under the stated conditioning,
not a claim that the book's etymology is wrong.

**Outcome under the §5 rule.** Fails: 1 of 5 scored
reflexes; a majority is 3. **The falsifier's condition is
NOT met. The reflex set passes the program's own
sound-correspondence criteria for a majority of the cited
reflexes (4 of 5), and the confidence review claim C102-7
asks for is therefore merited on the claim's stated
ground.** This outcome is reported for adjudication of
C102-7 through the normal path. It does not perform the
review, does not state what the review must conclude, and
does not touch the countervailing evidence carried on the
claim's face: the Meroitic attestation itself remains the
thin, « vraisemblable »-endorsed Millet analysis on which
m- failed clause E-2 in the G-124-1 certification, and a
review that weighs both sides may still leave the rating
where it stands. The gold morphology is not modified by
this study, and no standing changes.

**AI disclosure:** executed by an AI agent (Muse, via
Muse) at the direction of Tristen Pierson, per
constitution sec. VI.
