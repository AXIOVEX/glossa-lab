# Spec 125 — Meroitic Sign Recogniser: image–text
benchmark construction on the joined corpus, and the
two-track recogniser design under the two-output
contract

**Status: REGISTERED 2026-12-07. Registration only: this
landing fixes the benchmark's objects, tier rules,
split rules, construction-integrity gates, the
recogniser design, the evaluation metrics, and the
consequence map in advance. No benchmark is
constructed, no model is trained, and no recogniser
output is produced by this registration; the benchmark
construction runs under a follow-up construction
landing on this registration's terms, and any
recogniser evaluation runs under its own later
registration.**

## 1. Objective and commission

The owner's commission of 2026-12-07 (13:27 ET) in the
Glossa-Lab chat: "Do all of these." "These" is the
analysis menu presented to the owner the same day; the
recogniser item is Phase 3 of the program's rolling
forward plan (PROGRAM-STATE, Phase 3 — Recogniser).
This spec is workstream WS-3 of the commission of
2026-12-07 (afternoon), completed under the owner's
express clearance of 2026-12-07 18:31 ET for worktree
execution on Specs 125, 126, 127, 129 and the Spec 123
landings.

The study registers the program's Meroitic recogniser
line: **the construction of an image–text benchmark on
the joined corpus, and the design of the two-track
recogniser that any later evaluation will measure
against it.** Under the program's discovery governance
(owner's order of 2026-11-27, carried in PROGRAM-STATE),
generation and adjudication stay separate, and a
generator passes a conformance preflight on known
ground truth before any of its output on new material
is scoreable. For a recogniser the same discipline
takes this form: the benchmark is built and frozen
first, its test set is fixed before any training
exists, and machine output enters the transcription
protocol as pre-annotation for human adjudication,
never as the transcription of record.

The objective is stated as a bound, deliberately: **to
construct, from the pinned join artifacts and nothing
else, a tiered image–text benchmark over the joined
corpus's development material — every item tiered by
the verification it carries, every split grouped by
object and by witness family, the test set frozen and
pinned before any training — and to register the
recogniser design (two tracks, the two-output
contract, the metrics of record) that later
evaluations will be measured under.** A trained
recogniser is not this study's output under any
outcome, and no output of any future recogniser under
this design is a transcription of record under any
outcome.

## 2. The objects and the pins

**The joined corpus** is the full join of the corpus
join commission (RT-M1, landed 2026-12-06), held in
tower custody at
`corpus-join-2026-12-04/work/fulljoin/` under
`~/.syncyard/worktrees/glossa/`. The construction
consumes exactly these pinned artifacts:

- `texts-full.csv` — SHA-256
  `b731c7dd4c50725a40f349f356c33505c318dd5dbca66d0f335018aa41577389`
  (651 rows: one per distinct REM key).
- `objects-full.csv` — SHA-256
  `3a34bfb9124dfd6d41d14c5401b5985f9ae2d2ca82a52259503445b0bae23064`
  (the 41 candidate-grade Object rows).
- `join-summary.json` — SHA-256
  `e66da727a95f42fe5a54ebcf12e5ae3e14455b56f6ee85acb28a5e974fe385af`.
- `page-accounting-full.csv` — SHA-256
  `4009b876778722813dac7529ad5b222fd8c6fd0c2b157a6a655011a4b3413150`
  (18,612 page units).

The join summary of record states, and TC-125-02
reproduces from the pinned files: **651 distinct REM
keys**, of which 344 are multi-witness; keys by
partition class — **CORPUS_DEVELOPMENT 137, HELDOUT
13, RESERVE 67, CANDIDATE_NEW_SEALED 434**;
**1,102 attestation records over 517 distinct
non-protected texts**; page dispositions RESOLVED 369,
PROTECTED_METADATA_ONLY 91, NOTICE_NO_REM 1,176,
NO_HIT 16,976, over 18,612 page units in all.

**The corpus of record** is the frozen Meroitic corpus
in tower custody at
`glossa-custody/spec097/meroitic-kovetsky-src/data/inscriptions.jsonl`,
SHA-256
`1e91e3a0c52626482bc4015b597df862e7818602dab48a7e870240ab2e567bc4`:
368 distinct texts, partitioned 335 development / 33
held-out under the freeze-v2 partition, as the join
summary's recomputation confirms (335 / 33). The gold
lexicon stands at
`glossa-custody/spec097/meroitic-kovetsky-src/data/gold_lexicon.json`,
SHA-256
`1215f194be37d3c03c22638a0710e55f4e5d80bc306b6fbd61b42ea7cc0c4055`;
it is named here as the transcription reference the
benchmark's tiers verify against, and it is not edited
by this study under any outcome. These are the same
pins Spec 123's registration carries for the same
objects.

**The protected partitions are never benchmark
material.** The 33 held-out texts, the validation
reserve (REM 1327–1342, 1343–1367, 0023F, 1368–1379),
and the 434 CANDIDATE_NEW_SEALED keys are excluded
from every tier and every split by rule (§3, G-C3).
They are a different instrument — the validation
reserve for decipherment claims — and this benchmark
neither draws on them nor substitutes for them.

**The 41 Object rows are candidate-grade.** They enter
this study only as grouping keys (§3.3): an Object row
may supply the object identity by which items are
grouped for splitting. No Object row is promoted, no
item's label derives from an Object row, and the rows'
promotion remains the owner's adjudication, outside
this spec (G-C5).

## 3. The benchmark construction (registered, mechanical)

### 3.1 The construction universe

A **benchmark item** is one (text, witness)
attestation unit drawn from the pinned join: an
inscription text as witnessed on a specific witness
page or page set, carrying its partition class from
`texts-full.csv`. The construction universe is exactly
the attestation records whose key's partition class
is CORPUS_DEVELOPMENT, together with the
development-partition corpus texts they attest. Every
other partition class is excluded at the universe
step, before any tiering. The construction files the
measured universe size; this registration fixes the
rule, not the count.

### 3.2 The tiers

Each universe item is assigned exactly one tier, by
the verification it carries on file. (These are
training tiers. They are not the census's publication
tiers, which govern any later dataset publication and
are outside this spec.)

- **T1 — verified sign-image alignments.** Sign-level
  correspondence between image regions and the frozen
  transcription's sign sequence, verified — by the
  human two-pass protocol of the census, or at the
  join's critical-span verification standard.
- **T2 — verified image-to-line transcriptions.** A
  line image joined to its transliterated line and
  verified at line level, without sign-level
  alignment.
- **T3 — verified image-to-inscription joins.** The
  photograph's identity as a witness of the
  inscription is verified, with no verified line
  transcription attached.
- **T4 — unlabelled photographs.** Witness page images
  with no verified join to a transcription. An item
  may carry object and site metadata and still be T4.
- **T5 — synthetic augmentation only.** Items derived
  from T1–T3 items by registered transforms
  (geometric and photometric). A T5 item inherits its
  source item's split, is never a source of test
  material, and exists on the training side only.

**Assignment rule.** An item takes the strongest tier
(lowest number) whose verification it carries on
file. An item whose verification basis is absent or
unstated is T4 — demotion by default, never promotion
by silence. Tier membership is filed per item, with
its basis, in the construction manifest.

### 3.3 The splits

From the tiered universe (T1–T4; T5 follows its
sources), the construction forms three splits —
**train, validation, test** — grouped by object and by
witness family:

- **Grouping keys.** Object identity (the inscribed
  object; the 41 candidate Object rows may supply it
  as grouping keys, candidate-grade, under G-C5) and
  witness family (the witness's publication and plate
  lineage as recorded in the join).
- **Grouping rule.** All items sharing an object fall
  in exactly one split; all items sharing a witness
  family fall in exactly one split. The split groups
  are the closure of the item set under the two
  relations together: two items that share an object,
  or a witness family, or a chain of such sharings,
  are in the same group, and a group is never divided
  between splits.
- **The test freeze.** The test split's membership and
  the construction manifest's SHA-256 are pinned in
  the construction record **before any training run
  exists under this spec**. Test material is never
  used for training, for validation, for tier-rule or
  split-rule decisions, or as an augmentation source.
  Any later change to test membership is an amendment
  that re-freezes the whole benchmark.

### 3.4 Construction-integrity gates (set at registration)

These gates are construction-integrity gates: they
certify that the benchmark is what its manifest says
it is. They are set at drafting from the record. No
recogniser performance figure appears among them;
performance bars belong to the first evaluation
registration (§4.6).

- **G-C1 (grouping integrity).** Zero split groups
  straddle splits, verified mechanically over the
  filed manifest. Any straddle voids the freeze
  (KC-3).
- **G-C2 (tier integrity).** Every manifest item
  carries exactly one tier with its verification basis
  stated; basis-less items stand at T4. The manifest
  files per-tier, per-register counts.
- **G-C3 (protection).** Zero items from the protected
  partitions (§2) appear in any tier or split,
  verified by cross-checking every manifest item's
  partition class against the pinned join.
- **G-C4 (freeze).** The test membership and the
  manifest hash are pinned in the construction record
  before any training exists; the freeze is verified
  against the manifest at any later evaluation.
- **G-C5 (candidate-grade objects).** The 41 Object
  rows serve as grouping keys only: no promotion, and
  no item label derives from an Object row.

### 3.5 Scale honesty

The construction files the measured per-tier,
per-register yields. The census's ground-truth
guidance stands as the reference scale, stated as
guidance and not as a bar of this spec: on the order
of 800 transliterated lines for a cursive line model
with a small grapheme inventory, and a few thousand
boxed signs for the hieroglyphic track. If the
measured yields fall short of that scale for a track,
the construction record states the shortfall plainly,
names the gap and its route (annotation under the
census two-pass protocol; line and box ground truth
manufactured from held transliterations by alignment,
per the census design), and no evaluation
registration may cite the benchmark as sufficient for
a track whose yield it does not support. The
construction measures; it does not redesign, and it
does not lower a tier rule to manufacture yield.

## 4. The recogniser design (registered; not executed by this spec)

Meroitic has 23 signs with known values (Griffith) in
two registers, cursive and hieroglyphic. The design is
the census design (context sweep census,
ocr-and-datasets.md §§1–2), stated here as the
registration of record.

### 4.1 The cursive track

Line-level CTC recognition over line images, in the
Kraken-class line-recognition pattern the census
recommends: trained on transliterated lines, target
alphabet the frozen Meroitic transliteration, no
glyph-segmentation prerequisite, and **language-model
stages off** — for these corpora a language-model
decoder would manufacture readings, and none is part
of the design.

### 4.2 The hieroglyphic track

Sign detection and classification over the 23 sign
classes, with **explicit reading order**: the track
emits its detections and a stated reading order as
separate, inspectable outputs. Reading order is a
model output with its own error accounting; it is
never silently inherited from box geometry alone.

### 4.3 The two-output contract

For every evaluated item the system files two outputs:

- **ŷ_visual** — the reading the visual stage produces
  from the image alone.
- **ŷ_assisted** — where a formulaic or language prior
  is applied, a rescoring **restricted to the visually
  admissible set L(I)**: the set of sign sequences the
  visual stage assigns non-negligible support. The
  prior may rescore within L(I) only. It can never
  introduce a sign, or a sequence, outside L(I) into
  any output.

The diplomatic output of any pre-annotation is
ŷ_visual. ŷ_assisted is a separate, labelled layer,
never merged silently into the diplomatic output.

### 4.4 Abstention

Abstention is a first-class output, per sign and per
line. Abstentions are counted and reported with the
metrics. An abstention is never filled by the prior:
a damaged or unsupported sign is reported as unknown,
because a guess would enter the record wearing the
machine's confidence.

### 4.5 Metrics of record

- **SER (sign error rate)**, per track and per
  register, over the frozen test split: the sign-level
  edit distance (substitutions + deletions +
  insertions) between the filed output and the frozen
  transcription of record, divided by the reference
  sign count. For the hieroglyphic track, SER is
  computed over the reading-ordered output, so
  reading-order errors surface inside SER; detection
  precision and recall are reported alongside it.
- **Calibration.** A confidence reliability table over
  decile confidence bins (per-bin mean confidence,
  empirical accuracy, and count), the expected
  calibration error over those bins, and
  accuracy-at-coverage under abstention.
- Both outputs of §4.3 are scored and filed separately
  wherever a prior is applied; ŷ_assisted is never
  reported as the system's output without its label.

### 4.6 Preflight, track separation, and where the bars live

The two tracks are **evaluated separately before any
unified recogniser** is registered. No recogniser
output on material outside the benchmark is scoreable
until a conformance preflight — the recogniser run on
material whose transcription is already frozen, its
agreement filed — has passed under an evaluation
registration for that track. **Performance bars are
set by the first evaluation registration, from the
construction's measured yields; none is set here.**
The acceptance gates proposed in the ChatGPT review
(50 held-out inscriptions; SER ≤15% cursive / ≤25%
hieroglyphic; accepted-sign precision ≥98%; zero
unmarked restorations) are recorded as proposed and
are expressly **not adopted**; the red-team
adjudication (M3) carries them at exactly that status.

### 4.7 The pre-annotation rule

Machine output enters the transcription protocol as
**pre-annotation and candidate list for human
adjudication** under the census two-pass protocol. It
is never the transcription of record. The
transcription of record changes only through human
adjudication under the existing protocol, and no
landing under this spec changes it.

## 5. Relation to prior work (all stands as filed)

- **Dixit et al. 2025** (the ASR-net precedent; census
  §2.B6) is the Indus recogniser precedent and this
  design's engineering reference for the
  detection-plus-classification pattern: 963
  hand-annotated seals, 40 grapheme classes, 94.5%
  validation accuracy on clean seals, damaged seals
  excluded — the source's own limiting caveat. It is
  not a Meroitic result, it supplies no bar for this
  program, and its existence bounds the novelty claim
  (§5, last item).
- **The census design** (context sweep,
  ocr-and-datasets.md) is the design's source: the
  common spine (carrier normalisation; sign spotting
  and line segmentation; classification or line
  recognition; candidate list with confidences and
  abstention; human two-pass adjudication), artefact-
  grouped splits, the conformance preflight, and the
  per-register Meroitic routes of §4. The census also
  establishes that **no Meroitic image-recognition
  system exists anywhere** (§2.B7).
- **Spec 123** consumes the same joined corpus for the
  gloss-induction benchmark, under the same join pins.
  The two benchmarks measure different things and
  neither moves the other's standings; the 434 sealed
  keys are excluded from both.
- **The gold inventory freeze** (the 40 anchors) and
  Spec 124's formative-rival inventory stand as filed;
  this study consumes neither as training material and
  moves neither.
- **The novelty bound.** The claim of this line is
  exactly **Meroitic-first and benchmark-first**: the
  first image–text benchmark for Meroitic, and the
  first Meroitic recogniser design registered against
  a frozen benchmark. No wider first is claimed for
  ancient-script recognition in general; Dixit et al.
  2025 stands against any such claim.

## 6. Sequencing and closure

- **Registration landing (this PR).** The package
  (spec.md, claims.md, plan.md, tasks.md, test-cases.md,
  aee-claims.json), the AEE assessment, the TC-125
  checks executed over the package and the pins, the
  claims intake (C125-1..C125-7) and the full
  registration cascade, the history-ledger entry.
- **Construction landing (a follow-up PR).** The
  builder over the pinned join artifacts; the tiered
  manifest with per-item tier and basis; the grouped
  splits with the test membership frozen; the
  construction record filing the measured yields, the
  gate results G-C1..G-C5, and the manifest pin. Only
  the construction landing files benchmark material;
  this registration files none.
- **Evaluation registrations (later, per track).**
  Each track's first evaluation is its own registered
  act, setting its performance bars from the
  construction's measured yields, under §4.6.
- **Closure.** The study closes when the construction
  record is filed under §3 with the manifest pinned.
  Training is not part of this spec under any landing,
  and no outcome of the construction re-opens any
  prior study.

## 7. Non-interference

This study moves no standing, verdict, anchor, or
tally in any program. It does not edit the corpus of
record, the gold files, or any join artifact; it does
not open, draw on, or score against the protected
partitions; it does not promote any of the 41 Object
rows; and it changes no transcription of record, which
only human adjudication under the census protocol can
change. Meroitic's primacy in the program is
untouched; this spec is the Meroitic line's Phase 3.

## 8. Kill criteria

- **KC-1 (pin failure).** If any pinned artifact's
  hash at any stage differs from its §2 pin, the
  affected stage does not proceed. The mismatch is
  reported, and the object is re-pinned by amendment
  before any construction or evaluation is made.
- **KC-2 (protection breach).** If any
  protected-partition item enters any tier or split,
  or any test-split material is used for training,
  validation, tier or split decisions, or augmentation
  sourcing, the affected construction (or evaluation)
  is void and the breach is reported; the study does
  not proceed on tainted material.
- **KC-3 (grouping breach).** If any split group
  straddles splits, the split freeze is void. The
  construction re-runs under the same registered rules
  or closes unbuilt; the grouping rule is not relaxed
  to make a freeze pass.
- **KC-4 (design change).** Any proposal to change a
  tier rule, a split rule, the two-output contract, a
  metric definition, or the track separation after
  registration is an amendment or nothing; work
  executed under an unregistered design voids the
  study's claims (C125-1).
- **KC-5 (presentation).** Any record of this study
  presenting machine output as a transcription of
  record, the benchmark as evidence about the Meroitic
  language, a candidate reading as a decipherment, or
  the novelty claim beyond Meroitic-first and
  benchmark-first, voids the study's claims (C125-4,
  C125-6).

*Registered by an AI agent (Muse, via Muse) at the
direction of Tristen Pierson, per constitution sec. VI.*
