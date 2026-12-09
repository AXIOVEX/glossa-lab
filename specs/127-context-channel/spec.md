# Spec 127 — Meroitic Context Channel: context vectors
over the development corpus and context-profile scoring
of the frozen gold inventory, gated on a genre-recovery
conformance preflight

**Status: REGISTERED 2026-12-07. Registration only: this
landing fixes the channel's construction, its
conformance preflight, its scoring design, its
circularity guard, its thresholds, and its kill
criteria in advance. No vector is built, no preflight
is run, and nothing is scored here; the execution runs
under a follow-up execution landing on this
registration's terms, and no standing, verdict, anchor,
or tally is changed by this registration.**

## 1. Objective and commission

This registration is discovery part (3) of the
program's discovery governance (2026-11-27): the
CONTEXT CHANNEL — site, material, and find-context data
plus seal iconography joined to sign distributions as a
scoring channel for candidates, not provenance only. It
is commissioned by the owner's commission of 2026-12-07
(afternoon, Glossa-Lab chat: "Do all of these. And also
cross language and context checks under similar
families."), workstream WS-5, and it executes the
standing design intent recorded for this component: a
candidate assignment gains or loses support by the
match between an anchor's attested context profile and
a candidate field's expected context profile, under a
circularity guard, gated on a conformance preflight.

**Boundary, stated on the face.** This registration
builds no vector, runs no preflight, and scores
nothing. Its execution produces ranked candidate sets
with margins — generator output — and standings move
only through the program's existing frozen gates. The
sealed validation reserve (REM 1327–1379), the 33
held-out texts of the freeze-v2 partition, and the 434
newly acquired sealed texts are never touched: no
vector is built for any of them, none enters any fit
or score population. The 41 candidate-grade Object
rows of the corpus join are not consumed by this
study: their promotion is a separate owner
adjudication, and nothing in this registration assumes
it. Egyptian material is not consumed by this study's
machinery; where Egyptian material enters the program
at all it is a cultural-contact and genre channel only,
never a genetic-family prior (§6, rule G).

## 2. The objects and the pins

**The corpus of record.** Tower custody
`glossa-custody/spec097/meroitic-kovetsky-src/data/inscriptions.jsonl`,
SHA-256
`1e91e3a0c52626482bc4015b597df862e7818602dab48a7e870240ab2e567bc4`
(652 rows). The population is the freeze-v2 population
of record (Spec 097, campaign freeze v2, 2026-11-20):
the `text` field deduplicated exactly collapses the
file to **368 distinct texts**; a distinct text is held
out iff SHA-256(text) mod 10 == 0, giving **335
development / 33 held out**. Per distinct text, the
context record is its **first-occurrence row** (the
freeze's own convention for genre). Genre strata, from
the first-occurrence `kind` under the freeze's mapping
(funerary; royal or temple → royal/temple; document;
graffito; oracular decree and not known → other),
development counts: **funerary 223, royal/temple 41,
document 42, graffito 22, other 7** (held out:
16/10/5/2/0). This population is re-derived
mechanically at execution and at TC-127-02; any
mismatch is KC-1.

**The gold inventory of record.** The 40-item
operational benchmark as frozen 2026-12-04, over the
gold lexicon in the same custody directory
(`gold_lexicon.json`), SHA-256
`1215f194be37d3c03c22638a0710e55f4e5d80bc306b6fbd61b42ea7cc0c4055`:
gold-lexicon entries rated *certain* whose sources cite
Rilly 2016 or Rilly & de Voogt 2012, enumerated abr,
kdi, ato, ked, l-, mlo, st, qo (basic 8); wos, sorey,
amni, amnpte, apedemk (gods 5); qore, ktke, pqr, ant,
apote, pelmos, ssor (titles 7); bedewe, tolkte, qoreti
(places 3); kdite, ste, wide, sem, mte, yetmde (kinship
6); at, asr, nbr, mk, mkdi, tedḫe, terike, tewiseti, lẖ,
mẖe, kisri (cultural/other 11). The six classes of this
enumeration are the candidate semantic fields of §5.
The freeze's twelve cautions (C-1…C-12) are carried:
no silent upgrades, no silent resolutions. The lexicon
is the adjudication label source (field membership)
and the attestation form source; it is never a feature
source (§6, rule C).

**The joined corpus of record (RT-M1).** The full
corpus join of 2026-12-06 (tower custody
`corpus-join-2026-12-04/work/fulljoin/`): `texts-full.csv`
SHA-256
`b731c7dd4c50725a40f349f356c33505c318dd5dbca66d0f335018aa41577389`
(75,192 bytes, 651 keys), consumed as the join of
record for site cross-checking; the context-sweep
dossiers (tower custody `glossa-custody/context-sweep-2026-12/`)
are custody context for the channel's design and are
not a scored input. Nothing in custody is copied into
the tree.

## 3. The context vectors (construction, frozen)

For each of the 335 development texts, one context
vector, built deterministically from the text's
first-occurrence row of the pinned corpus and from no
other source. A vector carries the site string as
recorded, and four feature families:

- **Genre stratum** — the §2 stratum of the text. This
  family is a feature of the attested profiles of §5
  only; it is never a feature in its own preflight (§4).
- **Find-context class** — a frozen keyword rule over
  the site string, applied in this order: the string
  contains "temple" or "birth-house" → *temple
  precinct*; else it contains "cemetery", "tomb",
  "grave", "pyramid", or "pyr." → *burial ground*; else
  the string is empty → *unstated*; else *other named
  site*.
- **Object type** — from the row's `kind_by` field when
  it has the form `the object is described as "X"`:
  X is normalised by the frozen map {ostrac → ostracon,
  graffit → graffito, papyr → papyrus, stele → stela,
  table of offerings → offering table} and kept iff the
  result is in the frozen carrier set {ostracon, altar,
  stela, graffito, offering table, wall, obelisk, label,
  rock, column, gateway, statue, amphora, pylon, lintel,
  ram, tomb, grave, cartouche, bowl, bark, pyramid,
  relief, jar}; every other value, and every other
  `kind_by` form, gives *unstated*.
- **Material** — *wood* iff `kind_by` is exactly
  `the object is described as "wooden"`, else *not
  stated*. The pinned record carries material for very
  few texts; the family is registered as carried, and
  its sparsity is stated, not repaired.

Text-content-derived `kind_by` values (the invocation
and decree-formula openings) are never features: a
vector is built from context of record — site, carrier,
material, find-context — and from no wording of the
text itself, no translation, and no gloss (§6, rule
C). The seal/iconography component of the standing
design is **not carried** by the pinned sources for
this population: no pinned object joins an iconography
record to these 335 texts, so no iconography family is
registered. The gap is filed as gap G-127-1 (§8): what
would settle it is a registered join of the
context-sweep object dossiers to the development texts
by REM key, under its own registration; this study
does not improvise it.

## 4. The conformance preflight (gate, executed first)

Before any scoreable output, the channel must recover
known ground truth: the genre stratum of development
texts, from context features alone.

- **Classes.** The strata with at least 20 development
  texts (TH-2): funerary, royal/temple, document,
  graffito. The other stratum (7 texts) is below the
  floor: its texts are excluded from the preflight's
  fit and score populations, and the exclusion is
  stated on the execution record's face. The prepared
  design's named classes map to the record's strata as
  follows: funerary is the record's funerary stratum;
  the royal class is the record's royal/temple stratum
  (temple dedications are coded inside it by the REM
  record; the record carries no separate dedicatory
  stratum, and none is invented).
- **Features.** Find-context class, object type, and
  material only. The stratum itself is the label and is
  never a feature here.
- **Classifier.** Per class, a profile over the three
  feature families fitted on the fit subset's texts of
  that class (§6 split): per family, the conditional
  distribution with Laplace smoothing α = 1 over the
  family's value set, the value set being the values
  the family takes over the whole development
  population (a population constant, fixed before any
  fitting). A text's predicted class is the argmax of
  the summed log conditional probabilities over the
  three families; ties break to the earliest class in
  the registered class order (funerary, royal/temple,
  document, graffito).
- **Reading.** Accuracy over the score subset's texts
  of the four classes, read against the
  label-permutation null: the score subset's labels are
  permuted, predictions held fixed, agreement
  recomputed, B = 999 permutations from one sequential
  `random.Random(12701)` stream. The majority-class
  baseline of the score subset is reported alongside.
- **Bar (TH-1).** The preflight passes iff accuracy
  exceeds the null's 99th percentile **and** accuracy
  exceeds the null mean by **Δ ≥ 0.05** (the program's
  Spec 118 null conventions, carried unchanged). On
  failure, the execution closes at the preflight: no
  vector is scored, no candidate set is produced, and
  the failure is filed as a design finding (§10, KC-4).

## 5. The scoring run (executed only past the preflight)

- **Attestation.** The corrected segmentation-aware
  probe of Spec 123's Stage A (v2) over the §2
  population: development texts tokenised on whitespace
  and periods, tokens folded (NFD, combining marks
  stripped, ḫ/ḥ → h, ṭ/ṯ → t, š → s, hyphen dropped) and
  attributed by longest-prefix match against the folded
  forms and registered variants of every entry of the
  gold lexicon of record; a token attests an anchor iff
  the longest prefixing lexicon form is that anchor's
  form or variant. An anchor is probe-decidable iff the
  minimum folded length over its forms and variants is
  at least 2; **l- is not probe-decidable** and is filed
  as such, never scored. (Spec 127's population is the
  freeze-v2 distinct-text population; Spec 123's probe
  ran over its own row-keyed population. The two are
  different constructions over the same pinned file,
  and neither study's figures are the other's.)
- **Expected field profiles.** For each of the six
  fields, the context vectors (all four families,
  genre stratum included — the scored label is the
  anchor's field, a different axis) of the fit subset's
  texts attesting at least one anchor of that field,
  aggregated per family with Laplace smoothing α = 1
  over the family's value set.
- **Anchor profiles.** For each anchor, the context
  vectors of the score subset's texts attesting it,
  aggregated the same way.
- **Match.** match(anchor, field) = the mean over the
  four families of (1 − total variation distance)
  between the anchor's profile and the field's expected
  profile in that family.
- **Ranking and margins.** Per anchor, the six fields
  ranked by match, descending. A **recovery** is the
  anchor's own field ranking uniquely first; a tie for
  first is filed with its tied set and is not a
  recovery. The margin filed per anchor is
  match(own field) − max match over the other fields,
  and the full ranked set with all six match values is
  filed per anchor.
- **Eligibility (TH-3).** An anchor is eligible iff it
  is probe-decidable and attested in at least 2
  score-subset texts. Ineligible anchors are filed with
  their cause (not decidable; attested in fewer than 2
  score-subset texts; unattested in the score subset).
  If fewer than 10 anchors are eligible, the scoring
  run is filed below-floor and no verdict is read
  (TH-3).
- **Verdict (TH-4).** The recovery count over the
  eligible set supports the channel claim only if it
  exceeds the anchor-label permutation null's 99th
  percentile (B = 999, one sequential
  `random.Random(12702)` stream, permuting the field
  labels among the eligible anchors with the match
  matrix held fixed) **and** the recovery rate exceeds
  the null mean rate by **Δ ≥ 0.05**. A pass supports
  only the channel claim: that context profiles
  discriminate the fields of the eligible set at the
  registered bar. It establishes no reading, no gloss,
  and no affiliation for any anchor.

## 6. The circularity guard and the governing rules

- **The split (frozen).** The development population
  splits internally by SHA-256(text) mod 2: even → fit
  subset, odd → score subset. The split is a rule, not
  a list; it is computed at execution and the counts
  are filed (the rule gives 157 fit / 178 score). No
  held-out, reserve, or sealed text enters either
  subset under any outcome.
- **Rule S (split discipline).** The channel's weights
  are its fitted profiles. Every fitted profile — the
  preflight's class profiles and the scoring run's
  expected field profiles — is fitted on the fit subset
  only, and is frozen (its hash filed in the execution
  record) before any score-subset profile is computed.
  No weight is fitted on, or refitted after seeing, the
  material it scores. A breach voids the run (KC-3).
- **Rule C (context only).** No wording of any text,
  no translation, and no gloss enters any vector,
  profile, or score. The gold lexicon enters only as
  the label source (field membership) and the
  attestation form source.
- **Rule G (candidate grade and contact boundary).**
  The 41 candidate-grade Object rows are not consumed
  by this study in any form. Egyptian material is not
  an input to this study's machinery; the program's
  standing boundary — Egyptian material as a
  cultural-contact and genre channel only, never a
  genetic-family prior — is restated here so no
  execution under this registration can cross it.
- **Rule P (preflight gate).** No scoreable output
  exists before the preflight passes TH-1. The scoring
  machinery does not run on a failed preflight, in
  whole or in part.

## 7. Thresholds (registration decisions, set at drafting)

These thresholds are registration decisions, set at
drafting from the record — the Spec 118 null
conventions as carried by Spec 123 (TH-3/TH-4 there),
the freeze's measured strata counts, and the probe's
decidability rule of record — and from no other source.
Each is flagged for the owner in the landing report.

- **TH-1 (preflight admissibility).** Genre-recovery
  accuracy over the preflight's score population
  exceeds the label-permutation null's **99th
  percentile** (**B = 999**) **and** the null mean by
  **Δ ≥ 0.05**.
- **TH-2 (preflight class floor).** A stratum enters
  the preflight only with at least **20** development
  texts; the other stratum (7) is excluded and the
  exclusion filed.
- **TH-3 (scoring eligibility).** An anchor is
  eligible iff probe-decidable and attested in at
  least **2** score-subset texts; the scoring verdict
  is read only if at least **10** anchors are eligible.
- **TH-4 (scoring bar).** Recovery count above the
  anchor-label permutation null's **99th percentile**
  (**B = 999**) **and** recovery rate **Δ ≥ 0.05**
  over the null mean rate.
- **TH-5 (reading discipline).** No threshold in this
  section is adjusted after the preflight opens; the
  ranked candidate sets are generator output with
  margins, never proclaimed readings; standings move
  only through the program's existing frozen gates.

## 8. Sequencing, gaps, and closure

- **Registration landing (this PR).** The package
  (spec.md, claims.md, plan.md, tasks.md, test-cases.md,
  aee-claims.json), the AEE assessment, the TC-127
  checks executed over the package and the pins, the
  claims intake (C127-1..C127-7) and the full
  registration cascade, the history-ledger entry.
- **Execution landing (a follow-up PR).** The context
  vectors, the conformance preflight, and — only past
  the preflight — the scoring run, executed on
  tower-compute against the pinned sources exactly as
  registered, filed as records of this spec with the
  outcome on the record's face; TC-127-05 executed.
  If the preflight fails, the execution landing files
  the preflight outcome and closes the study at the
  preflight (KC-4).
- **Gap G-127-1 (seal/iconography).** The standing
  design's seal/iconography component has no pinned
  supply for this population (§3). It is a kind-2 gap
  (what we need that we do not have): a lawful,
  key-joined iconography record for the development
  texts. The experiment that would settle it is a
  registered join of the context-sweep object dossiers
  to the development texts by REM key, under its own
  registration; until then the channel runs on the four
  families of §3 and says so.
- **Closure.** The study closes when the execution
  landing is filed. Any threshold revision, feature
  change, or split change is a new registration or an
  amendment under the program's amendment discipline,
  never a mid-run change.

## 9. Non-interference

This registration moves no standing, verdict, anchor,
tally, frequency, denominator, or floor anywhere in
the program. Spec 123's channels, exhibits, and
outcomes stand as filed (this study's context channel
is a separate construction from Spec 123's PR/AR/ST
supply channels, over a differently constructed
population, and neither study's figures are read as
the other's); Spec 118's and Spec 121's outcomes
stand; Spec 097's standings are untouched; the gold
inventory freeze is consumed as filed, not amended;
the corpus and the join are consumed at their pins,
not modified; the sealed validation reserve, the 33
held-out texts, and the 434 newly acquired sealed
texts are not touched; no paper is changed and nothing
is deposited. PROGRAM-STATE.md is not edited by this
leg.

## 10. Kill criteria

- **KC-1 (pin mismatch).** If any object of §2 at
  execution differs from its pin (the corpus, the
  lexicon, texts-full.csv), or the re-derived
  population differs from §2's counts (368 distinct,
  335/33, the strata counts, the 40 anchors), the
  stage does not run; the mismatch is reported and the
  object re-pinned by amendment before any vector is
  built or any score computed.
- **KC-2 (seal breach).** Any use of a held-out text,
  a validation-reserve text, or a newly acquired
  sealed text — in a vector, a fit population, or a
  score population — kills the study: the execution
  closes as failed and the breach is filed as the
  outcome.
- **KC-3 (circularity breach).** Any profile fitted
  on score-subset material, any weight changed after
  its freeze, or any feature outside §3's construction
  voids the run in full; the run is re-executed from
  the frozen inputs or the study closes as failed.
- **KC-4 (preflight failure).** A channel that fails
  its preflight produces no scoreable output. The
  execution closes at the preflight as a filed design
  finding; the bar is not moved and the preflight is
  not re-run under a revised design in this study.
- **KC-5 (bar discipline).** A scoring run that fails
  TH-4 is filed as a finding about the channel and the
  information available. The bar is never moved to fit
  a result; a revised search design is a new
  registration.
- **KC-6 (boundary breach).** Consumption of a
  candidate-grade Object row as verified, use of
  Egyptian material as a genetic prior, or presentation
  of a ranked candidate set as a reading voids the
  affected output and is filed as the outcome for the
  affected stage.

*Registered by an AI agent (Muse, via Muse) at the
direction of Tristen Pierson, per constitution sec. VI.*
