# Paper review adjudication — Meroitic paper, Round R (2026-11-29)

**Kind:** CO-SCIENTIST PAPER REVIEW ROUND + ADJUDICATION.
**Actor:** the Glossa-Lab program, under the owner's standing
orders: papers iterate through Co-scientist review before any
deposit finalizes (2026-11-27), and claim-changing items return
to the owner. This round stops before any deposit. Nothing in
this round was deposited anywhere, and no Zenodo, Academia, or
ResearchGate action was taken.

## 1. Commission, rules, and session

Paper under review: "Reproducing a Computational Meroitic
Study, Then Testing Its Corpus", preprint v4, 13 pages,
deposited 2026-11-25 (DOI 10.5281/zenodo.24545036). The v4
attachment was independently hash-matched by the session:
SHA-256
`1203431526ba7eea9828e86941bea96e14f7e0b455c577df6755f041ee30aa81`.

Session: the Meroitic Academia Co-scientist session. Repository
pin as supplied: `bd5e3332`, resolving to
`bd5e333294a1aaedaf879fc20853904922b78dfe`. Brief as sent:
8,804 chars, FNV-1a `5fc1a7ac`, filed at the goal's
`hidden_files/round-r-2026-11-28/brief-meroitic.txt`. Full
response filed in the same directory as `resp-meroitic.txt`,
with session documents
`meroitic-round-r-paper-review-2026-11-29.md` and
`meroitic-round-r-verification-2026-11-29.json`; 59 targeted
checks passed. The session's checks included recounting the
168 recommendation rows (123 done, 24 accepted, 0 open, 21
rejected), reconciling the 72 valid alignment runs,
recomputing model-conditional MDEs and the normalized site
distance, replaying the synthetic gloss fixture, and
corpus-free culture-channel diagnostics. Not inspected or
replayed by the session: original corpus and embedding inputs,
custody PDFs, source-page morphological witnesses, the new
14/7 extraction, correspondence inboxes, or shipping evidence.

The brief asked for a full technical review against the record
as it now stands, covering: statements the updated record makes
wrong, stale, or overstated (including the closing position,
which predates the reading program); the new material the record
requires the paper to carry (the structure-induction closures
with their calibration framing, the corrected affiliation-gate
arithmetic, and the reading program's existence, preflight
outcomes, and position, at the strength the record supports and
no stronger); verdicts on the seven held paper items against
the v4 text as attached; and anything claim-changing, flagged
explicitly and kept separate, for the author to decide.

## 2. Delivery incidents (disclosed plainly)

The delivery of this round's brief is recorded without
omission:

- The first send attempt posted the v4 attachment alone, when
  its fill step errored. No brief text accompanied that first
  message.
- The assistant then asked a clarifying question in the
  session.
- The brief followed as a second message answering that
  question. Its opening was amended for that circumstance, and
  the amendment is on the saved brief as filed.
- The guarded send then required a native-setter state reset
  to enable the composer send control, after which the guard
  verified session URL, length, and FNV-1a, and sent.
- No message was sent twice, and no other session was touched.

## 3. Section A — the seven held items: already discharged by v4

The session found all seven held items already discharged by
the deposited v4 text. They are not reissued as new
recommendations. The ledger rows move accepted to done on this
finding, each with its passage location:

- **H1 — C-M-3, section 3.3, p. 5.** The second alignment arm
  is described as independently implemented, with independently
  trained Meroitic-side embeddings against the published
  Egyptian embeddings; the independence is expressly
  implementation and Meroitic-training independence, not
  independent Egyptian data. The challenged "fully independent"
  description is absent.
- **H2 — C-M-5, Abstract, p. 1.** Both preregistration
  qualifications accompany the first abstract-level campaign
  description: registered in the program's own repository
  history without an external timestamp, with the
  candidate-screen thresholds fixed at execution and registered
  after the fact, on a frozen corpus of 368 distinct texts
  (335 development, 33 held out).
- **H3 — C-M-6, Abstract, p. 1, and closing summary, p. 12.**
  The partial result is bounded to a retrieval route, not a
  reading: one PARTIALLY SUPPORTED spelling variant of an
  already-anchored theonym, five UNSUPPORTED, none SUPPORTED,
  with the later baseline reassessment accounting for the pass
  by genre and formula. The closing wording states it recovered
  a known theonym variant without demonstrated semantic gain
  beyond genre/formula baselines.
- **H4 — C-M-7, Abstract, p. 1.** The Afroasiatic exclusion
  carries its model-conditional qualification: under the
  audit's detector, sampled concepts, and assumed detection
  rates, the rival's failure excludes correspondence above the
  stated bound. Section 4.4 additionally carries the
  homogeneous-binomial qualification.
- **H5 — C-M-16, section 5, p. 11.** The out-of-genre survival
  test carries its separately justified occurrence prediction:
  non-survival would not by itself close the candidate, because
  the form's distribution is carried by the wosi invocation and
  is genre-bound under the anchor-variant interpretation
  itself.
- **H6 — C-M-18, section 4.7, p. 10.** The generalization is
  removed: the question, as put to that respondent, was not one
  he could answer in that form, as his redirect and parse
  objection show.
- **H7 — C-M-19, section 5, p. 11.** The awaited reply no
  longer settles the anchors: Rilly's answer could materially
  revise the assessment of the anchors' standing, on the
  evidence he gives.

## 4. Section B — R-M-1 to R-M-11: APPLY, applied in the v5 package

All eleven textual and reporting units are adjudicated APPLY.
They request no new scientific disposition. They are applied
in the v5 revision package prepared 2026-11-29 (goal-side,
`files/papers-eteocypriot-meroitic-2026-11-22/`): 16 pages;
TeX SHA-256
`63c975ad039dd38de994571904a8e663dd1236c15ee8d938a0db494e31662d6d`;
PDF SHA-256
`49488766f6e084e8f085090140d15e7e199a1008bc29e397538fc1062b99f5ea`;
compiled and verified 2026-11-29 (three pdflatex passes, exit
0; zero LaTeX warnings, zero undefined references or citations;
the adopted closing quotation byte-identical between v4 and
v5; the section 3.3 unsupervised-cells sentence unchanged, as
R-M-12 is held; banned-pattern sweep over the extracted text
clean). The v5 change map is filed at the goal's
`hidden_files/round-r-2026-11-28/v5-change-map.md`.

- **R-M-1** — Fresh affiliation test: replace the obsolete
  present-tense acquisition paragraph with a dated account at
  28 November 2026 (sources partly acquired, Rilly 2010 ordered
  and in transit with no confirmed delivery date, execution
  commissioned and armed, digitisation, attestation, freeze and
  both gates still required; "requires at least 40 eligible
  scored concepts per family test").
- **R-M-2** — Structure induction: new subsection reporting
  both closed designs (median boundary F1 0/0; slot-sequence
  match 1/95, 73/95; reference-inventory precision 4/36, 5/14),
  both studies closed, no output licensed, no third execution
  commissioned, successor direction uncommissioned, with the
  full calibration limits; short summary in the abstract.
- **R-M-3** — Affiliation shortfall: custody extraction's 14
  concepts (seven outside the twelve) as uncertified counts; at
  least 28 outside implied by 40 total, hence at least 21
  additional outside concepts even if all five missing inside
  concepts become eligible; 14 + 13 + 5 = 32 against the
  separate-deficit framing; source admissibility, per-family
  filtering and power gate preserved; no gate has run.
- **R-M-4** — Reading program: new subsection stating the
  objective (connected-text translation beyond the royal and
  funerary templates under the program's stated validation
  requirement), the five proposed relation types distinguished
  from demonstrated relations, three scoring channels and
  three context/constraint channels, Meroitic as sole active
  front; dated current-status paragraph appended after the
  adopted quotation, which is left verbatim.
- **R-M-5** — Channel outcomes: comparanda five pairs at
  p = 0.0001 with one pair unmeasured at 27 concepts; find
  context 0.1506 closed, re-registered pass at 0.1403;
  culture/religion bounded 15/15, null p99 0.4667, with
  controls, unmeasured case and bounded licenses as
  adjudicated. (R-M-14 held; no full-conformance assertion.)
- **R-M-6** — Gloss design: registered distributional and
  comparanda design, religious/royal restriction on
  culture-derived supply, context terms under the frozen site
  table, held-out predictive comparison with a structural-only
  rival and wrong-family control, fixture 210/240 = 0.875 with
  margin +132.16 against the null 99th percentile of -453.05,
  execution-time control leg expressly not passed, sole
  remaining input the fresh test's freeze, NOT ADMINISTERED
  consequence stated, no real candidate produced. (R-M-13 held:
  no untouched-validation promise made.)
- **R-M-7** — Constraint channels: no published genome-wide
  Meroitic-period dataset; Kulubnarti's 66 Christian-period
  individuals and the single Kerma-era genome bounded; two
  falsified population scenarios expressly not linguistic
  affiliations; seven date anchors with ranges, no flood-record
  series, reservoir dating typological; no known native
  astronomical/calendrical corpus, orientation classifications
  map/literature-derived at about one degree, no independently
  Sudanese tradition identified, Egyptian-calendar assumption
  retained; channels score nothing.
- **R-M-8** — The 662 result explained in the body (new
  paragraph at the end of section 3.1): the separate unmodified
  external cleaning pipeline reproduction yields 662 cleaned
  and name-masked units and 18,075 tokens, copy counts
  accounting for the 18,090 input lines, distinguished from the
  368 exact distinct texts, cited in the paper's existing
  Kovetsky (2026) form with no new source pin. (R-M-15 held.)
- **R-M-9** — Power audit: detectable-effect figures given as
  ranges across the two grids (0.43–0.44 at d = 1.0, 0.57–0.58
  at d = 0.75, 0.85–0.87 at d = 0.5), each grid's values stated,
  grid ceilings noted, homogeneous-binomial qualification
  retained immediately below.
- **R-M-10** — Refusal protocol: the 2026-11-27 supplement
  expressly covers the paper's Zenodo versions, Academia and
  ResearchGate copies, supplements and controlled public
  summaries, with the linked notice and repository notification
  procedure for copies that cannot be removed, under the
  existing timetable.
- **R-M-11** — Bibliography: Kuckertz (2021) given its
  identifiable entry ("Meroe and Egypt", UCLA Encyclopedia of
  Egyptology, pp. 18, 20, indirect consultation through the
  gold lexicon's apparatus preserved); Griffith split into
  Meroitic Inscriptions I–II (London: Egypt Exploration Fund)
  and Karanog: The Meroitic Inscriptions of Shablul and Karanog
  (Philadelphia: University Museum); Rilly (2010) added as the
  awaited source of the fresh affiliation test, not presented
  as consulted; final program-records entry extended in plain
  descriptions so the new records are directly locatable.

## 5. Section C — R-M-12 to R-M-15: referred to the owner, NOT applied

These four are claim-changing or validation-affecting. They
are recorded in substance, referred to the owner on
2026-11-29, and not applied in the v5 package. Reported
measurements and historical standings remain as filed unless
the owner adjudicates otherwise.

- **R-M-12 — The unsupervised-cells empirical contradiction
  (claim-changing).** Section 3.3 states 0.0 in the
  unsupervised cells. The session reconciled the original and
  repair indexes into 72 distinct valid runs, excluding the 18
  superseded cells, and found 7 of 24 valid unsupervised runs
  nonzero, each 1/84 = 1.19 percent (Arm 1, dimension 120, seed
  1337; Arm 2, dimension 20, seed 2025; Arm 2, dimension 100,
  seeds 42, 1337, 2025; Arm 2, dimension 120, seeds 1337,
  2025). The recommended owner decision is a dated correction
  of the empirical statement: small nonzero unseen results
  occur in both seeded and unsupervised settings. The existing
  "fixed points not held" conclusion is unaffected, and no
  demonstrated meaningful transfer or reading follows. The v5
  package leaves the sentence unchanged pending that decision.
- **R-M-13 — Prospective validation reuse (validation-
  affecting, prospective only).** The reading objective
  requires texts no part of the reading's construction touched.
  The gloss design proposes the old 335/33 partition; those 33
  texts already produced public candidate outcomes and baseline
  analyses, and the new culture preflight builds its context
  profiles over all 368 distinct texts. No new reading has yet
  been generated or scored. The owner is asked to adjudicate
  the exposure and feature-construction boundary before the
  design is presented as capable of validating a true reading
  on genuinely untouched material; an exposed batch may supply
  a reuse or development check but cannot silently become fresh
  untouched evidence. No historical outcome is voided.
  **Disposition (2026-11-28): ADOPTED by the owner** in the
  Glossa-Lab chat ("Adopt the R-M-13 boundary"). The boundary
  as adopted: the 33-text batch, and any material that has
  produced public candidate outcomes or baseline analyses or
  that feature construction has touched (including the
  culture preflight's profiles over all 368 distinct texts),
  may serve as development and reuse checks only and cannot
  be presented as genuinely untouched validation; a claim of
  a validated true reading requires validation material
  genuinely untouched by any part of the reading's
  construction, designated as a reserve before construction
  begins. Recorded as Section 8 of the W3 gloss-induction
  design record (Spec 113) and in Spec 113's history ledger;
  the recommendations-ledger row R-M-13 moves to done. No
  historical outcome is voided, and nothing in the v5
  package changes on this item: the package made no
  untouched-validation promise for that batch.
- **R-M-14 — Culture preflight feature-construction
  qualifications (conformance-affecting; the numerical pass is
  preserved as executed).** The preflight states that no form's
  identification is used as evidence for itself, but: (1) the
  feature constructor obtains the target's true group and
  forces that group's co-occurrence coordinate to zero, so the
  target group assignment is used in feature construction
  before leave-one-out ranking; (2) the implemented
  temple/royal share counts every kind except funerary and
  "not known", so a synthetic graffito receives share 1, not
  zero — an implementation/description discrepancy whose
  incidence in the historical inputs was not measured; and
  (3) a bounded diagnostic with all context vectors zero still
  recovers 15/15 forms, so the perfect recovery does not
  establish added value from the cult-context component. The
  owner is asked to decide the conformance qualification before
  the paper describes this as fully label-withheld cultural
  validation. No corrected control is declared to fail, and no
  standing changes on this referral.
- **R-M-15 — The 662 record's nonresolving source pin
  (provenance, record-side; the paper is unchanged).** The
  supporting 662 record names source pin
  `145af0836ce1e90ef...`, which does not resolve (repository
  lookup: no commit found), against the paper's resolving pin
  `145af0836c071e...`. Failure to resolve today does not by
  itself prove what was or was not executed historically. The
  owner is asked to check the actual execution identity and
  decide whether the 662 record needs a dated pin correction.
  The paper's resolving pin is not changed, and the 662
  measurement is not overturned by this finding.

## 6. Section D — retentions

No historical verdict, standing, or tally moved in this round.
The benchmark tally (4 exact / 1 discrepant / 3 untestable / 2
basis-unstated), the custody caveat, Leg B's uninterpretable
fixture, and Leg C's fixed-points qualification are preserved;
R-M-12 is a narrowly identified empirical correction, not a new
NOT REPRODUCED ruling. The original affiliation verdict stands
UNDECIDABLE AT THIS POWER. The candidates stand at one bounded
PARTIALLY SUPPORTED anchor variant and five UNSUPPORTED. The
anchors stand ANSWERED-BY-REDIRECT / NOT CONFIRMED. C-M-14,
C-M-21, and Q-M-2 are not discharged by this review. Passed
preflights are not candidate verdicts, and constraint
assemblies are not linguistic scores.

## 7. Closing statement

The v5 package is prepared and verified, and is NOT deposited.
No Zenodo, Academia, or ResearchGate action was taken in this
round. Version 4 remains the deposited version. Any deposit of
v5 remains the owner's separate act on the actual text.

## 8. R-M-12 — the owner's approval and its application (2026-11-29)

The owner approved the R-M-12 correction in the Glossa-Lab
chat on 2026-11-28 ("Approve the R-M-12 correction"). It was
applied on 2026-11-29, as follows. R-M-13, R-M-14, and R-M-15
remain referred and unapplied.

- **The paper.** The section 3.3 fixed-point sentence in the
  v5 package now reads that unseen-dictionary precision at 10
  "was not exactly 0 percent" (observed values {0.0, 1.19,
  1.45, 1.72, 3.45} across the valid runs, the non-zero values
  at chance level; in the unsupervised cells, 7 of the 24
  valid runs scored 1.19 percent, one correct pair in 84, and
  the rest scored 0.0), and a correction note dated
  29 November 2026 follows the paragraph, stating the earlier
  versions' error and that no conclusion changes. The
  "fixed points not held" citation form is unchanged. The
  package was recompiled (TeX Live 2026, three passes, exit 0;
  16 pages; zero undefined references or citations) and
  re-verified: the corrected sentence and the correction note
  are present in the extracted text, the adopted closing
  quotation is byte-identical to v4, and the banned-pattern
  sweep is clean. New hashes: TeX SHA-256
  `dd687ebd9af52b5817692f44b4d0da9fc53b3c9b6b7521dd711b5b81f6a1f571`;
  PDF SHA-256
  `4ff1289db26fbe2df65c5c3a31d6fecb809be99905993ed4f5adde7c9c061cfb`.
  The v5 package remains NOT deposited; v4 remains the
  deposited version.
- **The outcome narrative.** The same error in the benchmark
  outcome record of 2026-11-20 ("0.0 in the unsupervised
  cells; the non-zero values are the seeded cells") is
  corrected by the dated correction record
  `records/leg-c-unsupervised-cells-correction-2026-11-29.md`;
  the outcome record itself is not edited.
- **The ledger.** Row R-M-12 in the Co-scientist
  recommendations ledger moves from accepted to done on this
  application.

## 9. R-M-14 — the owner's approval and the qualification as filed (2026-11-29)

The owner approved the filing of the R-M-14 conformance
qualification in the Glossa-Lab chat on 2026-11-28
("File the R-M-14 qualification"). The qualification
is filed at section 6 of the Channel 3 preflight
record (`specs/113-meroitic-reading-program/records/channel3-preflight-2026-11-28.md`),
with a cross-reference appended to the W3
gloss-induction design record where input I-3 is
recorded as satisfied. Its construed standing: the
preflight's numerical pass stands exactly as executed
(P1 1.000, 15/15; P2 observed 1.000 above the null
p99 0.4667) and is construed as a name-form recovery
result; the cult-context component's added value is
not established; any future scoring use of Channel 3
requires a corrected feature construction registered
in advance. Nothing was rerun, rescinded, or
re-scored, and Channel 3's supply of religious/royal
candidates to W3 under I-3 stands as recorded, now
carrying the qualification. Row R-M-14 in the
Co-scientist recommendations ledger moves from
accepted to done on this filing.

**AI disclosure:** this record was compiled by an AI agent
(Muse, via Muse) at the direction of Tristen Pierson, per
constitution sec. VI. It compiles the session's response and
the adjudications of record; it adjudicates nothing beyond the
dispositions stated and changes no standing, class, verdict,
or tally.

## 10. Owner dispositions — 2026-11-28

The owner decided all four Section C items in chat on
2026-11-28: R-M-12 (the dated correction of the
section 3.3 empirical statement is approved), R-M-13
(the validation-reuse boundary is adopted), R-M-14 (the
culture preflight's conformance qualification is to be
filed), and R-M-15 (the 662 record's source pin is to be
corrected). R-M-12's application is recorded at
section 8 above and R-M-14's qualification at
section 9; each remaining application's landing is
reported by its own act. This section completes
R-M-15's disposition.

R-M-15 — disposition completed. The verification the
item asked for was performed on 2026-11-28 against the
program's own clone of MikeKovetsky/meroitic on
tower-compute: the 662 record's filed pin
`145af0836ce1e90ef...` resolves to no object in that
repository, and the paper's pin `145af0836c071e...`
resolves to the build commit dated 2026-11-17 whose
tree carries REPORT.md and the five pipeline scripts
the 662 record ran (src/pool.py, src/dedup.py,
src/collapse.py, src/corpus.py, src/clean_v2.py). The
dated correction is appended at section 5 of
`records/662-distinct-texts-reproduction-2026-11-22.md`,
landed in the same PR as this section. The paper is
unchanged and the 662 measurement stands as filed.
Ledger row R-M-15 stands done.

---

## Round S dated correction note (2026-11-29)

Appended 2026-11-29 under the Round S adjudication
(`specs/091-anchor-comparison-integrity/records/coscientist-sweep-adjudication-2026-11-29-round-s.md`).
This record stands unedited; the corrections below govern
how it is cited.

1. **The "59 targeted checks" framing (S-RT-R1).** The 59
   checks were recomputations within the brief's framing:
   recounts and recomputations of filed figures (ledger
   rows, run reconciliations, model-conditional MDEs, a
   normalised site distance, a synthetic fixture replay)
   at pin `bd5e3332`. The underlying inputs were not
   inspected — as this record's own §1 disclosure already
   lists (original corpus and embedding inputs, custody
   PDFs, source-page morphological witnesses, the new
   14/7 extraction, correspondence inboxes, shipping
   evidence). Wherever "59 checks" is cited, the scope is
   cited with it.
2. **H5 / M-P5 (S-RT-R2).** The H5 discharge is
   **WITHDRAWN**. The Meroitic session itself withdraws
   it in Round S: the v4 passage quoted states a condition
   (an out-of-genre test closes the candidate only under a
   separately justified occurrence prediction) and supplies
   no occurrence prediction; no such test is registered.
   The recommendations-ledger row C-M-16 (item M-P5)
   reverts from done to accepted in the Round S landing,
   and the item returns to the held set for the owner.
3. **"At chance level" (S-RT-R6).** The phrase, carried in
   the R-M-12 corrected sentence for the 1.19% (1/84)
   values, has **no null anywhere in the record**: no
   calibrated precision-at-10 null was found in the
   inspected alignment records, and small scores alone do
   not establish chance equivalence (nor does the absence
   of calibration establish above-chance performance).
   The record-side fact is stated here; the paper-side
   phrase is held for the owner.

**AI disclosure:** appended by an AI agent (Muse, via
Muse) at the direction of Tristen Pierson, 2026-11-29.
