# Spec 097 — Claims

Every claim carries at least one falsifier (a concrete observation
that would show it false) and a "does not establish" line (the
over-reading it forbids), per the program's claims discipline. The
same set, normalized into `aee-claims.json` without substantive
change, is validated under the pinned AEE at adoption (Stage 0;
`records/adoption-aee-assessment.json`). The criteria every claim
below binds were fixed before execution in the founding scoping
(`specs/095-red-team-remediation/second-targets/meroitic-benchmark-scoping-2026-11-17.md`),
which is this program's provenance of record.

## Step 0

**C097-1 — Nothing computes before the corpus is pinned and its
licensing is on the record.** No benchmark computation runs before
the paper's corpus repository is pinned by exact commit, its
license (or its absence) is recorded, and a C095-3-style identity
record for the pinned corpus is filed under this spec; the corpus
is held in custody and is never committed to this repository or
redistributed, and only the program's own code and derived
aggregate statistics are published.
*Falsifier:* a benchmark result dated before the step-0 identity
record; a corpus file, authors' embedding, or authors' code file
found in this repository's tree or history; or an identity record
whose pin does not resolve to the commit the computations used.
*Does not establish:* that the corpus is the one the paper's
authors used for every count — only that the benchmark's inputs
are exactly the pinned ones, named.

## The legs

**C097-2 — Leg A reproduces the published census or names each
divergence's cause.** Each of the ten published counts (Table 1:
193, 897, 302, 708; section 5.3: 871, 1,729, 99,338, 1,868,
17,257, 782,761) and each Table 2 dictionary size (26, 18, 15, 14,
9, 6, 3) is either reproduced exactly from the pinned corpus under
a counting basis stated before the count was taken, or reported
as diverged with the traced cause (counting basis, repository
state, or material never published) named on the record.
*Falsifier:* a published count for which the outcome record shows
neither an exact reproduction nor a named, traced cause; or a
counting basis in the outcome record that is absent from the
execution freeze.
*Does not establish:* that a reproduced count validates the
paper's downstream claims — a census match is a statement about
the corpus and the counting, not about decipherment.

**C097-3 — Leg B tests the fixture's sign inventory against the
published corpus.** The corpus's attested sign set is compared
against the fixture's 19 signs after explicit reconciliation of
the paper's E-for-/o/ convention (and a dotted-variant fold stated
in the freeze); computed frequency ranks are compared against the
fixture's ME rank order at the fixed Spearman rho 0.90 bar; and
positional (initial/medial/final) distributions are computed and
archived either way.
*Falsifier:* the outcome record reports criterion (i) met while an
attested sign outside the reconciled 19 goes unnamed; reports the
rho without its computation basis; or lacks the archived
positional distributions.
*Does not establish:* that a mismatch impeaches the fixture's use
as an inventory for other purposes — the leg measures the
fixture's stated frequency-rank convention against this corpus,
and a divergence is a finding about that convention's fit to the
2025 corpus, not about Meroitic sign values, which are not in
question.

**C097-4 — Leg C reproduces the alignment headlines in their
fixed bands, with attempts accounted.** Under the paper's
hyperparameters and the freeze's two arms, unseen-dictionary
precision at 10 equals 0 percent, training-dictionary accuracy
sits in the at-most-25 percent band, and the numerals dictionary
is best or tied at 100 dimensions; every alignment attempt,
including failures, appears in the run index.
*Falsifier:* a headline reported outside its band without the leg
being reported as not reproduced; a run index with a gap against
the frozen settings grid; or a seeded (training) dictionary scored
as unseen.
*Does not establish:* anything about whether Meroitic can be
deciphered by alignment — the leg tests whether the paper's
published headlines reproduce, and the paper's own reading of its
0 percent unseen result (that the signal is lexical memorization,
not transfer) stands as the paper's, not this program's.

## The verdict and the bound

**C097-5 — The falsifier is applied as fixed, not as convenient.**
The outcome record applies the scoping's falsifier verbatim: if
Leg A fails on a majority of its counts with divergences tracing
to the published corpus or the paper's stated methods, the
premise is falsified and the outcome is NOT REPRODUCED; a step-0
failure gives NOT EXECUTABLE AS SCOPED; otherwise each leg carries
its own verdict exactly as its criteria read.
*Falsifier:* an outcome record whose verdict does not follow from
its own per-count table under the stated rule; or a verdict of
NOT REPRODUCED (or REPRODUCED) that the per-leg verdicts do not
support.
*Does not establish:* a judgment on the paper's scholarship beyond
reproducibility — a NOT REPRODUCED outcome under this falsifier is
a statement about the published record's completeness for
reproduction, stated as such.

**C097-6 — No outcome of this benchmark moves any other program
record.** No verdict, count, or statistic produced under this spec
changes any Indus claim, anchor, standing, or fixture of record;
the deciphered Meroitic sign values validate no Indus method; and
any transfer claim to another script is a separate claim, in that
script's own package, with its own falsifier.
*Falsifier:* an Indus record whose text, standing, or count
changes citing this benchmark as its basis; or a transfer claim
filed under this spec's claim ids.
*Does not establish:* that transfer is impossible — only that this
benchmark does not perform it.
## The decipherment campaign (Stage 4, added 2026-11-20)

**C097-7 — Corpus completion is exhaustive over lawful sources
and names every gap.** The campaign's corpus stage consolidates
everything lawfully held into one canonical build with a
per-text provenance register, acquires every further openly
licensed machine-readable Meroitic source (pinned and
license-recorded as step 0 was), and names every remaining gap
against the REM totals (some 1,300 published texts; roughly 900
further known texts unpublished in the REM); no purchase and no
outreach is made to close a gap.
*Falsifier:* an openly licensed Meroitic source, named in the
completion record's own search account, that the corpus neither
acquired nor gap-named with cause; or a corpus text whose
provenance entry lacks a source or a license state.
*Does not establish:* that the completed corpus is the full
ancient record — it is the fullest lawfully obtainable one,
with the unobtainable remainder named.

**C097-8 — Every anchor in the frozen inventory carries its
evidence class, and readings cite only frozen anchors.** The
anchor inventory is frozen as a versioned record; each anchor
states its form, proposed reading, evidence class (A name
correspondences, B formula structure, C numerals, D Egyptian
loanwords and titles, E contextually pinned common words),
source, and the use the class licenses; a candidate reading
depending on an unfrozen anchor is out of scope until a new
freeze version admits it.
*Falsifier:* a scored candidate whose cited anchor is absent
from the freeze in force at its scoring; or a frozen anchor
with no evidence class or no source.
*Does not establish:* that a frozen anchor's reading is beyond
challenge — the freeze fixes what the campaign tests against,
and the expert stage exists to challenge it.

**C097-9 — Affiliation is adjudicated between registered
rivals, never assumed.** The affiliation question is carried as
R1 Northern East Sudanic (Rilly), R2 Afroasiatic (Rowan;
Lipiński), and R3 the isolate/null rival, each with the
registered tests and falsifiers of the campaign design
(correspondence and formative regularity against permutation
baselines for R1; the phonotactic restriction and vocabulary
tests for R2; R3 recordable only as not displaced (wording amended 2026-11-21 to freeze v2 §5: the original sentence read ‘R3 supported exactly when both fail’; under the frozen decision rule a double failure of R1 and R2 is UNDECIDABLE AT THIS POWER with R3 not displaced)); comparative
candidate generation draws only on the family an adjudicated
verdict licenses.
*Falsifier:* a candidate generated from a family's comparative
material before that family's rival passed its registered
tests; or an affiliation verdict recorded without its tests'
outputs.
*Does not establish:* that a passed affiliation verdict proves
any individual reading — it licenses a generation route, whose
products still face identifiability and the blind test.

**Amendment note (2026-11-21, RT1-31):** the R3 wording in this claim now matches freeze v2 §5, the latest registered statement; the campaign design §4 carries the same amendment. The claim's falsifier (a positive affiliation result under the registered tests displacing R3) is unchanged.

**C097-10 — No reading is scored SUPPORTED without the
identifiability protocol and the blind held-out test.** A
candidate reading is scored only after (1) its predictions are
shown to differ from every named rival's on an observable
dimension, (2) the discriminating observations occur in the
corpus at the registered minimum count, and (3) no equally
simple rival survives; failing any leg, the candidate is
recorded NOT IDENTIFIABLE. SUPPORTED additionally requires the
reading, frozen in writing on the development set, to pass its
registered predictions on the sealed held-out inscriptions,
opened once.
*Falsifier:* a SUPPORTED score whose record lacks the
identifiability showing or the held-out result; or a held-out
set opened before its readings were frozen.
*Does not establish:* that a NOT IDENTIFIABLE record means the
reading is wrong — it means this evidence cannot pin it, which
is the expected outcome for most candidates on this corpus.

**C097-11 — Expert verification is designed and owner-gated,
never improvised.** The expert-verification stage is prepared
as a design (panel drawn from the REM and Sudanese-epigraphy
specialist community; frozen records as the review material;
per-item confirm / challenge-with-cause / no-position
instrument; silence recorded as silence) and executes only on
the owner's separate approval; no outreach of any kind is made
under the campaign's earlier stages.
*Falsifier:* any external contact made in the campaign's name
before the owner's approval of the verification package; or a
record that treats a specialist's silence as assent.
*Does not establish:* that expert confirmation would substitute
for the registered tests — it is an independent check layered
on them, and challenges enter the record as evidence.


## Development-only export claims (2026-12-20)

Filed with `records/development-export-2026-12-20.md`, the
development-only Meroitic frame-occurrence export built
under this spec's campaign freeze v2.

**C097-DE-1.** The export at
`records/meroitic-dev-frame-occurrences-v1.csv` contains
exactly 271 data rows: the nonfunerary, development-partition
rows of the pinned source workbook
(`pattern_occurrences.csv`, SHA-256 feb7178701…), over 78
text groups, 93 patterns, and 54 REM inscriptions
(royal-temple 98, document 96, graffito 62, other 15).

*Falsifier:* A rebuild with the filed builder
(`tools/build_meroitic_dev_export.py`) from the pinned
inputs producing any other count, or one exported row that
is funerary or held out under the freeze rule.

*Does not establish:* That the 271 rows are the whole
development corpus, or that any pattern in them is a frame
of any particular inventory; the export is the workbook's
occurrence census filtered by partition, nothing more.

**C097-DE-2.** No exported row belongs to a held-out,
sealed, reserve, or outside-basis text: on every row,
`text_sha256` is the SHA-256 of the row's `open_text`, the
text is one of the freeze basis's 368 distinct texts, and
SHA-256(text) mod 10 is not 0.

*Falsifier:* One exported row whose `text_sha256` differs
from the SHA-256 of its `open_text`, whose hash is 0 mod
10, or whose text is absent from the basis of the pinned
corpus.

*Does not establish:* That development texts are
unpublished or unexposed; they are the program's working
partition and were previously exposed, which is the
export's premise.

**C097-DE-3.** The campaign freeze v2 split reproduces on
the pinned corpus exactly as filed: 368 distinct texts,
335 development / 33 held out, and the strata table
funerary 223/16, royal-temple 41/10, document 42/5,
graffito 22/2, other 7/0.

*Falsifier:* A recomputation from the pinned
`inscriptions.jsonl` yielding any other census or strata
count.

*Does not establish:* That the freeze's split is a good
split; only that the definition this export consumes is
the definition that was frozen.

**C097-DE-4.** The exclusion accounting closes: the source
workbook's 3,443 rows are exactly the 271 exported rows,
plus 40 nonfunerary held-out rows, plus 106 nonfunerary
outside-basis rows, plus 3,026 funerary rows (themselves
2,788 development / 188 held out / 50 outside basis), with
no row unaccounted and no row counted twice.

*Falsifier:* A recount of the pinned workbook under the
filed classification producing any other split, or one row
in two classes.

*Does not establish:* That the outside-basis rows are
unimportant; it establishes only that the freeze assigns
them no partition and they are therefore withheld.

**C097-DE-5.** The export carries no meaning assignments,
no affiliation content, no standings, and no verdict
language: its fields are the workbook's occurrence,
source, and context fields plus `partition` and
`text_sha256`.

*Falsifier:* A field or row of the export assigning a
meaning, an affiliation, or a standing to any pattern or
text.

*Does not establish:* Anything about what the two unlocked
iterations will find; their outputs are leads under their
own briefs, not findings of this spec.

## Study R-1 — the REM 1003 edition-disagreement benchmark (added 2026-12-30)

**C097-12 — At aligned loci, the Griffith and Sayce readings
of REM 1003 disagree on token identity or boundary at a
tabulated rate, and the disagreements concentrate in
identifiable context classes rather than distributing
uniformly.** Registered as study R-1 claim R1-1
(Co-scientist card 1, dispositions of 2026-12-29, section 6),
on the two pinned custody files (Griffith `text_std`; the
Sayce file's `griffith` field), under the execution design
at `records/r1-rem1003-benchmark-design-2026-12-30.md`.
Executed outcome, filed as evidence in
`records/r1-rem1003-benchmark-results-2026-12-30.md`:
coverage 42 of 42 lines (100%); 201 disagreement loci of 378
(53.2%); uniformity rejected on the doubt, kind, and
gap-adjacency dimensions. The claim stands not falsified on
the executed test; no standing is set.
*Falsifier:* the aligned table shows disagreement
distributed uniformly across the table's context classes,
or alignment completes for under 90% of the two files'
lines.
*Does not establish:* anything about any other text, or
about which reading is correct at any locus — only the
rate and distribution of disagreement between the two
published readings of REM 1003.

**C097-13 — A stated set of short contexts (4 signs or
fewer) persists identically at aligned loci in both
readings of REM 1003.** Registered as study R-1 claim R1-2
(Co-scientist card 1, dispositions of 2026-12-29,
section 6), under the execution design's window rule
(paired loci only, within lines, only-slots breaking
windows; depths 2, 3, 4; the filed threshold is the union
of the persistent sets over depths 2–4). Executed outcome,
filed as evidence in
`records/r1-rem1003-benchmark-results-2026-12-30.md`:
label-stable windows 90/44/18 at depths 2/3/4; distinct
persistent contexts 77/41/18 in all forms and 62/30/12 in
the both-sides-unmarked subset. The claim stands not
falsified on the executed test; no standing is set.
*Falsifier:* no context of length 2 or more persists
identically at aligned loci in both readings, or the
persistent set is empty at the filed threshold.
*Does not establish:* that the persistent contexts are
linguistically meaningful units — only that the two
published readings carry them identically at aligned loci.

## Study R-2 — the Meroitic prediction-error attribution (added 2026-12-30)

**C097-14 — The contextual predictors' text-macro log-loss
regression against the dependence-purged folds is
attributable: a named subset of frame classes and source
texts accounts for a majority of it.** Registered as study
R-2 claim R2-1 (Co-scientist card 2, dispositions of
2026-12-29, section 6), over the Round D frozen outputs
only (49 targets, 37 evaluable of 78 held text groups;
frozen protocol SHA-256
251961bce200bf3b115b6f2f4e962fac763fcde3ddf9e6981f48a3f8b7c1013c),
under the execution design at
`records/r2-error-attribution-design-2026-12-30.md`.
Executed outcome, filed as evidence in
`records/r2-error-attribution-results-2026-12-30.md`:
regression +0.337421 (C1) / +0.339524 (C2/C3) under
LOTO_PURGED; the forward prefix `li` accounts for 88.4% /
77.0% of it and the texts REM 0124, REM 0112, REM 0065 for
60.7% / 60.3%, both far inside the 20% cap on every
denominator reading. The claim stands not falsified on the
executed test; no standing is set.
*Falsifier:* no subset of at most 20% of held texts/frames
accounts for at least 50% of the regression.
*Does not establish:* anything beyond the frozen Round D
outputs — no new predictions, no refit, and no statement
about texts outside the 49 frozen targets.

**C097-15 — The Brier improvement and the log-loss
regression have different carriers.** Registered as study
R-2 claim R2-2 (Co-scientist card 2, dispositions of
2026-12-29, section 6), over the same frozen outputs and
weights as C097-14. Executed outcome, filed as evidence in
`records/r2-error-attribution-results-2026-12-30.md`: the
Brier improvement is carried by the prefix `qo` (98.7% C1;
69.8% C2/C3) and the texts F.O. 18, F.O. 14, F.O. 15
(65.5%, C1) / F.O. 10, F.O. 11, F.O. 8 (64.1%, C2/C3),
while the log-loss regression is carried by the prefix
`li` and REM 0124, REM 0112, REM 0065; the driving subsets
are disjoint on both axes (Jaccard 0.000) with negative
cross-shares. The claim stands not falsified on the
executed test; no standing is set.
*Falsifier:* the same subset drives both movements in the
attribution accounting.
*Does not establish:* a cause for either movement — only
that, in the frozen attribution accounting, the two
movements are carried by different texts and prefixes.
