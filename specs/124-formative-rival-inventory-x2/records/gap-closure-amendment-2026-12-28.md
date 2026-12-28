# Spec 124 — G-124-1 Certification and Gap-Closure Amendment (T010), 2026-12-28

## 1. What this record is

Gap **G-124-1** (spec.md §2): the counted formative inventory stood
at **8** against the registered floor of **10**, and under KC-1 the
X2 execution did not open. The reassessment of 2026-12-28
(`records/g124-1-reassessment-2026-12-28.md`) found closer 1 —
acquisition, Rilly 2010's full published morphology — **ARMED, NOT
LANDED**: the book was in custody, its capture complete, and the
Spec 102 source basis frozen, but no formative had yet been read
out of the book, certified against its published morphology, or
entered into the gold files. This record is that certification
work, executed as task **T010** (gap-closure amendment), and the
re-filing that follows from it.

It was commissioned by the owner on 2026-12-28 (16:01 EST), and it
proceeded under the owner's express processing approval of the
same day (16:11 EST) covering git operations in the glossa-lab
clone and the Spec 097 custody tree and the running of this spec's
inventory builder and checks, an earlier execution having stopped
on execution-risk checks over those trees with nothing certified
and nothing mutated.

**Outcome, stated first: three formatives are certified —
-ḫ(e), -kete, and kelw — and the counted formative inventory is
11. G-124-1 closes by closer 1, and KC-1 clears.** Every other
candidate tested failed on a named clause, on evidence stated in
§3; nothing was certified to reach a number. The ≥2 figure was
closer 1's requirement, not a quota: each entry below stands or
falls on its own clauses.

## 2. Method

- **Source of record.** Claude Rilly, *Le méroïtique et sa famille
  linguistique* (Peeters, 2010), read in French in the corrected
  corpus of the frozen Spec 102 capture basis (manifest SHA-256
  `c9d3283fa4def031bdb38aed9a112dbac91465518930014f4106ffa3791289a8`),
  with readings checked against the frozen edition where a candidate
  turned on one. No translation was used as an analysis source.
  The book's morphology of record for this certification is its
  chapter 5.4, "Correspondances morphologiques" (pp. 381–410),
  together with its worked text analyses elsewhere in the volume.
- **The candidate set.** Every gold entry not counted in the filed
  inventory that could stand in the formative class: the three
  tier-2 filings (-ḫ(e), -kete, kelw — each registered as meeting
  every clause except E-2) and all fourteen morphology exclusions.
  The 49 lexicon exclusions are lexical-class dispositions (titles,
  verbs, deity/place classes, E-2/E-6 causes) and were not formative
  candidates; the only lexicon entry in the formative conversation
  is kelw, tested below.
- **Tests.** Each candidate was tested against E-1..E-7 as
  registered (spec.md §2), falsifier-first: for each, the record
  states what the book would have had to say to certify it, and
  what it in fact says. Attestation figures are on the §3 basis,
  computed with the builder's own counting (and verified by the
  re-filed inventory, §5).
- **Baseline first.** Before anything was amended, TC-124-02 was
  re-verified against the pre-amendment pins: the filed
  `control-inventory-2026-12-07.json` reproduces in parsed content
  exactly (368 distinct texts; 15 lexical 643/40; 8 formative
  177/30; tier-2 22/3; name 200/25; formula 6/0; candidates as
  filed). One disclosure: the filed builder and `tc124-checks.py`
  name the retired Syncyard custody path; the reproduction was run
  with the path corrected to the ChronoMesh custody tree, the files
  at that path being byte-identical to the registered pins
  (SHA-256 verified before any amendment). The amendment builder
  (§5) carries the corrected path, disclosed on its face; the
  registration builder is untouched.

## 3. The candidates, tested

### Certified (3)

**-ḫ(e) — verbal dative / object pronoun, 3rd sg. CERTIFIED.**
The tier-2 filing left only E-2 open. Rilly 2010 §5.4.5
(pp. 395–398) is a dedicated section, "Les pronoms objets suffixés
-ḫ(e) / -bḫe (ex-« datif verbal »)", and it states the morpheme
without qualification: a suffix "ajouté directement au radical du
verbe", 3rd person only, sg. -ḫ (late -ḫe), with text attestations
(*pwrite l-h-te* "donne-lui la vie !", REM 1151; the plural at
REM 0018), and a sustained argument concluding to "la nature
essentiellement pronominale du morphème méroïtique". The residual
hypothesis-language in the section concerns the proto-SON
reconstruction (whether the pronoun's full form was simplified),
not the Meroitic morpheme's identity or function. E-2 is met by
the source of record. The remaining clauses stand as the tier-2
filing registered them: E-7 (pronoun), E-3 (two-pass agreement),
E-4 (no source-stated composition of inventory entries; the
proto-SON derivation *-an-ga is diachronic origin, not composition
— contrast D-124-9's registered standard), E-5 (counting forms
{kx(e), x, x(e), xe} collide with no counted control and no
candidate), E-6 (13 development / 1 held occurrences). The book's
refined terminology (object pronoun, the "verbal dative" name
expressly retired) is recorded in the gold entry's amended
evidence note; the function text itself is unchanged.

**-kete — plural imperative/optative ending of the benediction
verbs. CERTIFIED.** The tier-2 filing left only E-2 open. In the
book's own interlinear analyses of the benediction formulas
(pp. 394–395), -kete is glossed "impér." three times without a
query mark, in gloss lines where genuinely uncertain elements do
carry "?"; at p. 397 the book names "la désinence d'impératif
pluriel -kete" as an established desinence; and the book expressly
separates its lexeme translations ("très hypothétique") from its
syntax, which "semble assurée" (p. 394 n. 479) — the desinence
belongs to the assured side of that line. The segmentation visible
at p. 69 (*pso-he-k(e)-te*) is the book's parsing of the whole
verbal complex and states no composition of -kete from inventory
entries; under E-4 as registered (source-stated composition,
D-124-9), and given the counted -kwi precedent (a plural element
inside a counted copula), E-4 stands as the tier-2 filing
registered it. E-7 (verbal ending), E-3 (D-124-4 placement),
E-5 ({kes, kese, kete} collide with nothing counted and with no
candidate — exact-token matching admits no path from *xolkete*),
E-6 (8 development / 2 held). E-2 is met.

**kelw — conjunction "and, also" (gold lexicon). CERTIFIED.**
The tier-2 filing (D-124-2) left only E-2 open. The book states
kelw's connective function in the author's own voice, without
hedging, twice over: at p. 86 n. 151, "le connectif -kelw «et»,
«ainsi que»", where its coordinating function is a load-bearing
premise in the argument against the date reading of REM 0064/0070;
and at p. 398, where the book's own presentation of REM 1333
glosses *kellw* "ainsi que". (A third occurrence, in the list at
p. 35, is the Trigger/Bender residue list the book is pruning and
is **not** relied on.) E-7 (conjunction), E-3 (D-124-2), E-4,
E-5 ({kelw, kelwe} collide with nothing), E-6 (1 development /
0 held occurrences — the floor is ≥1, and it is met exactly; the
thinness of the attestation is a fact about the corpus, and the
bar is not this record's to raise, KC-4). Of the three
certifications this is the one resting on the fewest passages;
it is recorded with its evidence ranked accordingly, and the
reversal route of §7 applies to it as to the others. The gold
entry's Rilly 2010 citation, previously secondhand ("pages as
reported in Lipiński 2011"), is replaced by the direct citation.

### Not certified (each on a named clause)

**-bḫ(e) — E-6 (attestation floor), dispositive.** Rilly 2010
states the plural object pronoun as firmly as the singular
(§5.4.5), so E-2 would cure; but its counting forms
{bx(e), bx, bxe, bkx(e)} have **zero** occurrences on the §3 basis
in both partitions (verified by direct count). A control with no
mass contributes nothing; it is not certified.

**-w — E-5 (live collision), dispositive.** The book states the
nominal object marker's function assertively (pp. 394–395: "la
désinence d'accusatif -w"; the marker "n'indique pas seulement
l'objet direct (accusatif), mais aussi le bénéficiaire (datif)"),
and that statement is recorded here in its favour. But -w's filed
variant counting form **xe** is a counting form of the now-counted
-ḫ(e) — the late spellings of the nominal -ḫe variant and the
verbal pronoun converge, and the token cannot be assigned
unambiguously — and §3's registered exclusion set (exactly four
forms) admits no fifth exclusion by which xe could be carved out
of -w's forms in this amendment. -w is not certified. (Its
registered exclusion also notes no corpus_form filed in the
source; the collision alone decides.)

**m- — E-2.** Rilly 2010 (§5.4.6, pp. 398–399) endorses Millet's
negation analysis in expressly probabilistic terms: the hypothesis
"semble vraisemblable", rests on "très peu d'attestations", and is
"fortement corroborée" as a *suggestion* — probable-grade language
in the source of record itself. The registered separability defect
also stands (no corpus_form filed; the token *m* is not
attributable to the negation on this basis). Not certified.

**-ke — E-2.** The book does not settle the direction of the
relation -ke marks; it reproduces the ambiguity. Its early lists
gloss -k(e) «à partir de» (pp. 33, 35 — there reporting the
Trigger/Bender correspondences), while its own later treatments
gloss it «vers (?)» with the remark that it "semble posséder
plusieurs valeurs" (p. 97), and "directif -ke" by citation of
Rilly 2007 (pp. 141, 147, 379). Under D-124-10's registered
reading — E-2 does not distinguish category-certainty from
reading-certainty — an entry whose function text must carry the
disjunction is not certain in the source of record. Not certified.

**-yte — E-2.** The book contains no treatment of -yte as a
postposition at all; the form occurs only inside inscription texts
it quotes. There is no statement in the source of record to
certify against. Not certified. (Its basis mass, dev 2 via the
variants *yete* / *ite*, is noted for completeness; E-2 decides.)

**p- — E-2.** The book leaves the benediction prefix's value
expressly undecided (p. 69: the optative/factitive question, "il
n'est malheureusement pas possible de déterminer pour l'heure").
Its counting form *b* is also shared with the excluded -b-.
Not certified.

**ps- — E-4 and E-2**, as registered (source-stated composition,
p- + s-element; confidence debated). The book's discussion
(p. 69) does not disturb either ground. Not certified.

**-wi — E-5**, as registered: its only counting form *wi* is the
token excluded from wide for homography (D-124-5). Rilly 2010's
own presentation of the *mlo-l-o-wi* clauses (p. 395) treats -wi
as an emphatic particle, which does not touch the collision.
Not certified.

**-te (imperative) — no distinct counting form** (its form is the
locative control -te's), as registered; the book's "impér."
glosses belong to -kete and do not individuate a singular
imperative entry. Not certified. **-se (each) — no distinct
counting form**, as registered; nothing in the book individuates
it. Not certified.

**-b- — E-4**, as registered: a bound-internal plural marker
inside the determiner and pronouns; the book's §5.4.3 (p. 389)
treats it in exactly those internal terms. Not certified.
**-lowi, qo-wi — E-4**, as registered: their function texts state
their compositions, and the book's analyses (e.g. §5.4.2 on the
-lo / -lebkwi sequences) confirm rather than disturb that
standing. Not certified. **(juxtaposition)** is a construction,
not a form; nothing to certify.

## 4. The gold-file amendment (custody discipline)

Executed 2026-12-28 against the custody files of record
(Spec 097 custody tree, `meroitic-kovetsky-src/data/`):

- `gold_morphology.json`: exactly two entries changed. **-ḫ(e)**
  and **-kete**: confidence *probable* → *certain*; the Rilly 2010
  source appended with its pages and a note quoting the certifying
  treatment; the evidence note extended with the dated
  certification sentence. Function texts, variants, and corpus
  fields untouched.
- `gold_lexicon.json`: exactly one entry changed. **kelw**:
  confidence *probable* → *certain*; its Rilly 2010 source replaced
  by the direct citation (p. 86 n. 151; p. 398), superseding the
  secondhand citation via Lipiński 2011 (whose own entry remains);
  the evidence note extended likewise.
- Verified by parsed diff against the pre-amendment files: no
  other entry in either file differs. Pre-amendment copies are
  preserved outside the repository at
  `~/.chronomesh/worktrees/glossa/spec124-certification-2026-12-28/gold_*.pre-amendment-2026-12-28.json`
  on tower-compute, at the registered pins (lexicon
  `1215f194…4055`, morphology `644a148d…362d`), so the amendment is
  reversible by restoration. New pins: lexicon
  `783273c390782e955d61e964e72204f285bb11e1de39600e7c9c2d724142d835`,
  morphology
  `a9759ef2d1181d29d70a1d2c8957b97e84b291510fb910d99dbd6cdec02d7af7`.
  The corpus file is untouched (pin unchanged). No Rilly page
  image or book text entered the repository or any public surface;
  the amendment carries only what the gold-file format itself
  carries, as prior amendments have.

## 5. The re-filed inventory (T010) and TC-124-02 re-executed

- The amended inventory is filed as
  `records/control-inventory-amendment-2026-12-28.md` / `.json`,
  built by `records/build_inventory_amendment-2026-12-28.py`, a
  derived builder whose every change from the registration builder
  is enumerated on its face: the custody path (retired Syncyard
  tree → ChronoMesh tree; content addressed by pin), the three
  certified entries moved from the tier-2 tables to the counted
  formative tables, the gap block restated, and an amendment block
  carrying the new pins. Counting code, basis, candidate set, and
  exclusion registers are byte-for-byte the registration's logic.
- **Amended figures.** Counted formatives **11** (the original
  eight, -ḫ(e) 13/1, -kete 8/2, kelw 1/0), pooled development
  **199**, pooled held **33**. Tier-2 filings: none. Lexical
  controls 15 (643/40), name template 13 (200/25), formula
  template 3 (6/0), candidate profiles, basis block, and the
  exclusion register are identical in parsed content to the
  2026-12-07 filing — the parsed diff of the two inventory JSONs
  is confined to `formative_controls`,
  `formative_tier2_not_counted`, `gap`, and the added `amendment`
  block.
- **TC-124-02 re-executed** in both directions: the original
  filing reproduces from the pre-amendment pins (§2), and the
  amended filing reproduces from the amended pins (builder re-run,
  parsed-equal). TC-124-01, TC-124-03 and TC-124-04 concern the
  registration package, which this amendment does not touch;
  TC-124-05 belongs to the execution landing.

## 6. Gate state, restated

- **G-124-1: CLOSED**, by closer 1 (acquisition). Closer 2 (the
  expert letter of 2026-11-22) remains unanswered and is now moot
  for this gap; closer 3 (the nomination experiment) was not run
  and is not needed for this gap.
- **Counted formative inventory: 11** (floor 10). Lexical class
  15, as filed.
- **KC-1: CLEARS.** The condition of spec.md §7 — a closer under
  §2, the inventory re-filed by amendment, TC-124-02 re-executed —
  is satisfied in full.
- **The X2 execution does not run under this record.** T011 (the
  execution landing) is a separate follow-up pull request, exactly
  as registered, now commissionable; nothing in this amendment
  scores a candidate, fits a template, or pre-judges the
  execution's outcome. With the formative template now at pooled
  held 33, the §5 self-check's R-FORM leg remains applicable;
  R-FORMULA remains not applicable, as registered.
- **No claim standing changes.** C124-1..C124-6 stand as filed
  (they describe the registration as filed, including the gap as
  it then stood); this amendment is a Spec 124 record under T010
  and makes no AEE ledger entry. Spec 097 standings, the Stage 4.3
  screen's filed standing, and Spec 120's filed outcome are
  untouched, per spec.md §8/§9.

## 7. Falsifiers and the reversal route

Each certification is falsified by a showing, from the book
itself, that the treatment relied on is hedged in a way this
record missed: for -ḫ(e), a qualification of §5.4.5's pronominal
analysis; for -kete, a passage withholding the imperative
desinence; for kelw, a passage withholding the connective value.
Any such showing reverses the affected certification by the same
route that made it — a further gold-file amendment under the
custody discipline, a re-filing, and a restated gate — and the
count, G-124-1, and KC-1 would be restated accordingly. Nothing
in this record is insulated from that route.

**AI disclosure:** executed by an AI agent (Muse, via Muse)
at the direction of Tristen Pierson, per constitution sec. VI.
