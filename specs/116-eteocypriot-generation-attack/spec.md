# Spec 116 — Eteocypriot Generation Attack: Census Extension,
Context Assembly, Brute-Force Generator, Conformance Preflight

**Status:** registered 2026-11-30. Registration record:
`records/registration-2026-11-30.md`. This spec is a
generation-side study under the owner's discovery governance of
2026-11-27: the engine proposes, the frozen gates dispose; a
generator's output is a ranked candidate set with margins, never a
proclaimed reading; every generator passes a conformance preflight
on known ground truth before its output on the undeciphered corpus
is scoreable; if the best self-generated candidate cannot beat the
registered bar, the search design is revised, never the bar.

## 1. Objective and commission

The owner, Tristen Pierson, commissioned this study in the
Glossa-Lab chat on 2026-11-30 (12:03 ET), in these terms: a
brute-force attempt on Eteocypriot decipherment, assuming it could
be a coded language for obfuscation or something else, with a full
context assembly across all variables (time period, DNA, people
movement, architecture, politics, culture, wars, government,
laws, religion, agriculture, nomadic vs settled), preflight first.

The owner argued, and the program concedes on this record, that
the obfuscation precedent survey of 2026-11-27 covers the attested
and recognized record only: corpora that were destroyed, and
corpora that were mis-deciphered as something else or written off
as non-language, are invisible to it. Absence of precedent is
therefore a prior, not a closure. This study is the instrument
that converts that open possibility into a measured one: it asks,
at exactly the frozen corpus's size, whether any brute-force
search over the admissible hypothesis families can tell a real
enciphered or mis-categorized corpus from noise — and only then,
for any family that proves it can, what the search finds in the
real corpus.

The objective is stated as a bound, deliberately: **to measure,
per hypothesis family, whether generation over that family is
identifiable at 11 texts / 54 tokens, and to file whatever the
licensed searches produce as ranked candidates with full
provenance.** A decipherment is not this study's output under any
outcome. Standings move, if they ever move, through the program's
existing frozen gates (Specs 091, 096, 101), not through this
study's say-so.

## 2. The frozen corpus and the data pins

The corpus of record is the frozen Eteocypriot corpus, taken
exactly as Spec 110's registration derived it from Spec 096's
corpus record:

- Source: `specs/096-eteocypriot-program/corpus/corpus.json`,
  SHA-256
  `2954283d6250803d25c98679174e2e534cb7a2c11e57b10711f9873198d23597`.
- Derivation (Spec 110's, applied mechanically): inscriptions with
  stratum `primary-amathus`; sequences are the segments of
  `eteocypriot_lines` (and the `eteocypriot_side` of the Androkles
  pair in the same segment form); the `[sa]` bracketed token and
  the `?` token are each carried as a sign in their own right; the
  Greek control inscription ICS 217 is not part of the corpus.
- Profile, measured at this registration: **11 sequences, length
  vector [2, 3, 5, 4, 3, 6, 10, 7, 7, 2, 5], 54 tokens, 32 sign
  types.** The length vector is the size every control in Part D
  must match exactly.
- The frozen transcription stands. The IG XV 1,7 divergence
  (underdotted *ro* at the three frozen -se positions; the
  re-segmentation of ICS 196) is HELD by the owner's ruling of
  2026-11-29 and is not adopted, used, or scored anywhere in this
  study.
- The two ICS 196 name anchors are comparanda of record (Spec 096
  corpus record, `ground_truth_correspondences`; Spec 109 Stage 4
  freeze): Ἀρίστωνα ↔ segment 6, *a-ri-si-to-no-se*;
  Ἀριστώνακτος ↔ segment 7, *a-ra-to-wa-na-ka-so-ko-o-se*. They
  are used in this study only as a reported diagnostic on Part E
  candidates (§7), never as a search input and never as a bar.

Control material (Part D) is drawn from the IG XV 1 syllabic
harvest in tower custody
(`glossa-custody/spec109/cypro-minoan-comparanda-2026-11-28/`),
CC BY 4.0 as served, whose index
(`ig-xv-1-bbaw-dse/harvest-index.csv`) is pinned by hash in the
registration. The Greek pool construction is registered in §6.2.

## 3. Part A — Hypothesis census extension

Part A extends, and does not replace, Spec 115 Part 2's
Eteocypriot census (seven classes; Class 6, whole-corpus
non-linguistic, already excluded on the parallel-text record;
Classes 1, 2, 4, 5, 7 live; Class 3 untestable at this power by
Spec 110's battery, whose floors sit at N ≥ 1,000 tokens). The
extension, filed at
`records/hypothesis-census-extension-2026-11-30.md`, re-expresses
the live classes as generator families, each with what it
predicts about the corpus, what evidence would kill it, and the
bounded parameter space the generator searches:

- **F1 PLAIN-UNKNOWN** (Spec 115 Class 2; the standing
  assumption). The language is unknown and the writing is plain.
  The generator produces candidate structural analyses —
  morpheme segmentations and ending inventories — under the
  Spec 115 Part 1 universals envelope. It produces no readings.
- **F2 PLAIN-KNOWN** (Class 1). The language is an admissible
  known language written with the syllabary's standard values,
  possibly under a defective or unusual convention from the
  registered convention set (§5.2).
- **F3 CIPHER** (Class 3). The readable values are a
  transformation layer over a plain writing of an admissible
  known language. Scheme classes, bounded as registered in §5.3:
  F3-SUB fixed substitution; F3-TRN transposition (reversal, or a
  fixed position permutation per length class); F3-NUL null-sign
  insertion; F3-HOM homophonic substitution; F3-SUB+TRN the one
  registered combination (substitution composed with reversal).
  Subtype 3S of the census (a whole-corpus fixed substitution) is
  F3-SUB; the census's point that 3S is invisible to internal
  statistics is exactly why this study tests it from outside,
  against a known language's model, under preflight discipline.
- **F4 MIS-CATEGORIZATION** (Classes 5 and 7, and the owner's
  mis-recognition point). F4-FRM: a formula-only corpus misread
  as connected prose. F4-MIX: a mixed-language corpus. F4-NOT: a
  partly non-linguistic notation (a subset of sequences is marks,
  tallies, or counts, not language).
- **F5 SUBSTRATE** (Classes 2 and 7 with the Cypro-Minoan
  descent of record). F1's machinery with the Cypro-Minoan
  correspondence prior of §5.4.

The census extension also files, per family, the family's
relation to Spec 110's NOT TESTABLE AT THIS POWER verdict: that
verdict binds Spec 110's battery at its floors; this study does
not re-run or appeal it. This study asks a different question —
not "do the corpus's statistics show a cipher signature" but
"can a generator recover a planted transformation at this size
without also recovering one from noise" — and its verdicts are
about the generator, not about Spec 110's families.

## 4. Part B — Context assembly (constraint and priors only)

The context assembly,
`records/context-assembly-2026-11-30.md`, assembles the sourced
record for Iron Age Cyprus across the owner's variables: time
period, DNA and population history, people movement,
architecture, politics, culture, wars, government, laws,
religion, agriculture, nomadic versus settled. Its role is
**constraint and priors only**, on the model of Spec 113's
constraint channels (Channels 4–6 constrain and score nothing):

- It fixes the admissible source-language set for F2 and F3:
  languages actually present in that place and century, on
  sourced evidence.
- It fixes the admissible convention and scheme classes by the
  precedent survey's mechanism grades.
- It never supplies a reading, a gloss, a segmentation, or a
  score, and no candidate's fit may cite it.
- Every claim in it carries a verifiable citation; what is not
  known is stated as carefully as what is. The standing caution
  is carried on its face: **ancestry is not language**; ancient
  DNA is admissible as population evidence only.

Executability is a separate column from admissibility: a
language is executable only if a machine-usable training corpus
for it exists in program custody, pinned in the registration.
At this registration the executable set is Ancient Greek
(Cypriot dialect), via the §6.2 pool. Every other admissible
language is registered NOT EXECUTABLE with its reason, in the
assembly's determination table; its families are registered, not
silently dropped, and produce no output under this commission.

## 5. Part C — The generator

### 5.1 The language model and the fit function

For F2, F3, and F4-MIX the fit function is a syllable-bigram
language model of the source language, defined exactly:

- Inventory: the syllabary value set of the §6.2 pool.
- Model: bigram with add-α smoothing, α = 0.1, over the pool,
  with the scored replicate's own control window held out (§6.2);
  for the real corpus (Part E) the model is trained on the full
  pool.
- Score of a decoded corpus: the sum, over sequences, of
  log P(first sign) under the model's unigram distribution plus
  Σ log P(s_i | s_{i−1}) within the sequence, in nats. No
  cross-sequence bigrams.
- Penalized fit: **F = score − 2·k**, the program's standing
  2 nats per free choice, with k counted per family in §5.5.

### 5.2 F2 conventions (closed set)

- **ID**: identity — the standard values as written.
- **D1**: word-final economy — a word-final syllable `se` or
  `si` is unwritten; the search restores by optional insertion
  at pool word boundaries (Part D controls carry their
  boundaries; on the real corpus D1 is not applicable, the
  corpus record carrying no word boundaries, and the record
  says so).
- **D2**: one registered value confusion, `ke` written `ka`;
  the search restores by optional `ka`→`ke` re-reading at a
  per-token penalty counted in k.

### 5.3 F3 scheme classes (closed set)

- **F3-SUB**: a permutation π of the pool inventory; decoding
  applies π⁻¹. k = number of signs π moves.
- **F3-TRN**: (a) reversal of every sequence; (b) one position
  permutation per distinct sequence length, applied to every
  sequence of that length. k = 1 for (a); for (b), k = the
  number of positions moved, summed over length classes.
- **F3-NUL**: a null set of 2 signs carrying no content;
  decoding deletes them. k = 2 + (number of tokens deleted is
  data, not a choice; the choice is the set).
- **F3-HOM**: a partition of cipher signs into plain values in
  which up to 3 plain signs have exactly 2 cipher variants each;
  decoding merges variants. k = number of merges.
- **F3-SUB+TRN**: F3-SUB composed with F3-TRN(a). k = signs
  moved + 1. This is the only registered combination; any other
  combination is outside this study's bound and is named as
  such in the census extension.

### 5.4 F1 and F5 machinery; F4 statistics

- **F1**: segmentation search. A candidate is a segmentation of
  every sequence into morphemes plus an ending inventory (the
  set of morphemes appearing sequence-finally). Statistic:
  description-length gain — the corpus's total code length
  under a unigram model over morphemes with a per-type cost,
  against the unigram-over-signs baseline, in nats, penalized
  2 nats per morpheme type. Candidates must also sit inside the
  Spec 115 Part 1 envelope on the statistics that layer defines
  for candidate objects; an out-of-envelope candidate is
  discarded, not scored (the layer's standing character as a
  panel-derived filter, per the owner's ruling of 2026-11-29).
- **F5**: F1's machinery with a Cypro-Minoan correspondence
  prior: signs carried on a pinned cross-script correspondence
  table would carry a registered prior weight in the
  segmentation's type cost. **No such table exists in the
  custody assembly** — the Spec 109 comparanda assembly derived
  the two sign lists (Cypriot 55 signs; Cypro-Minoan 99) and
  expressly built no cross-script correspondence table, and
  Cypro-Minoan sign values are themselves unattested, so no
  mechanical derivation of the prior is available. F5 is
  therefore registered **conditionally**: its cells execute
  only if a correspondence table is pinned by a registered
  amendment before the harness build; absent the pin, its
  cells close NOT EXECUTED — NO PINNED PRIOR at the harness
  build, a registration-level determination, not a preflight
  failure, and the family produces no output. Constructing the
  table is a scholarly act outside this study's bound.
- **F4-FRM**: template model. A candidate is a set of templates
  (fixed sign frames with slots) covering the 11 sequences.
  Statistic: description-length ratio — code length under the
  template model against the sign-unigram baseline, penalized
  2 nats per template and per slot.
- **F4-MIX**: per-sequence attribution. Each sequence is scored
  under the Greek model and under a background model (the
  pool's unigram distribution, sequence score = Σ log P(s_i));
  a sequence is attributed Greek iff its Greek-model per-token
  score exceeds its background per-token score by the
  registered margin of 0.5 nats/token. Statistic: the count of
  sequences attributed to the residue, with the per-sequence
  margins filed.
- **F4-NOT**: per-sequence tally screen. A sequence is flagged
  iff some sign occupies ≥ 0.6 of its tokens and it uses ≤ 3
  distinct signs. Statistic: the set of flagged sequences.

### 5.5 Search discipline and provenance

Every search is a stochastic optimization with a frozen budget:
simulated annealing / iterated hill-climbing over the family's
parameter space, 20,000 proposals per restart, 8 restarts,
geometric temperature schedule T from 2.0 to 0.05 over the
budget (scheme-specific proposal operators are the harness's,
filed with its hash at execution). Seeds follow the registered
formula of §6.4. Every candidate carries full generation
provenance: family, scheme, language, seed, restart, proposals
consumed, the transformation in full, the penalized fit, and
the data pins of §2 and §6. Output is a ranked candidate set
with margins. No candidate is a reading of any text, and no
record of this study may present one as such.

## 6. Part D — Conformance preflight (runs first)

### 6.1 The question and the legs

The preflight is executed before any real-corpus run, at
exactly the real corpus's size: every control corpus has the
length vector [2, 3, 5, 4, 3, 6, 10, 7, 7, 2, 5] — 11 sequences,
54 tokens. Two legs, both with the bars of §6.5 frozen here:

- **RECOVERY**: on controls whose generating process is known,
  the family's search must identify the generating scheme and
  language and recover the transformation.
- **FALSE POSITIVE**: the identical search, run on corpora with
  no planted structure, must not produce fits at the level the
  true controls reach. The separation bar of §6.5 is this leg's
  mechanical form.

### 6.2 The Greek pool and control construction

- Pool: every IG XV 1 harvest entry whose index title does not
  contain `eteokyprisch`, plus the ICS 217 Greek syllabic
  excerpt from Spec 096's corpus record. Edition text is taken
  from the entry's edition division; cleaning is mechanical:
  brackets and direction arrows are replaced by spaces;
  combining marks (the underdot, U+0323, among them) are
  removed; the text is split on whitespace into words and on
  hyphens into syllables; leading and trailing non-letter
  characters are stripped from each syllable; a syllable is
  kept iff what remains is exactly a value of the Cypriot
  syllabary per the custody derived sign list; a word is kept
  whole or dropped whole (a word with an unkept syllable is
  dropped and counted).
- Pool verification (a registered stop condition): the pool is
  verified iff all four hold — (i) at least 1,500 tokens;
  (ii) at least 50 of the 55 syllabary values attested;
  (iii) `pa-si-le-wo-se` (the Cypriot Greek genitive of the
  king-word, with its dialect digraph spelling) occurs at
  least 3 times as a whole word; (iv) at least 8 distinct
  whole words end in the syllable pair (wo, se), the Cypriot
  Greek genitive signature. If any fails, the pool
  construction is wrong; execution stops and the failure is
  filed, not worked around. The verification is morphological
  rather than lexical because the harvest's fascicle (Amathus,
  Kourion, Marion) is fragment- and name-driven: common
  function words are rare in it while the genitive morphology
  is everywhere, as the registration's preparation measurement
  records.
- Control replicate: a contiguous 54-token window of the pool's
  word stream (words concatenated; the window may cut a word at
  either end; boundaries inside the window are retained for
  F2's D1), re-segmented by the length vector. The language
  model scoring that replicate is trained on the pool with that
  window's tokens removed.
- Encipherment applies the family's registered scheme with the
  replicate's registered seed. Scheme constructions are exact:
  SUB draws a uniform random permutation of the pool inventory;
  TRN(b) draws one uniform position permutation per distinct
  length; NUL chooses 2 signs absent from the drawn window as
  nulls and inserts m ∈ {6,…,10} of them at uniform positions
  into a 54−m token window before re-segmentation; HOM splits
  the window's 3 most frequent signs, each gaining a variant
  drawn from signs absent from the window, each occurrence
  encoded by a fair coin.
- F2 controls apply ID, D1, or D2 (replicates divided evenly,
  ID included so the search must also recognize plain writing).
- F1 controls are synthetic isolate corpora: a registered
  isolate generator (a random syllable-bigram grammar over a
  30-sign subset of the syllabary with a planted morpheme
  structure: 8 stems, 4 endings, sequences composed stem +
  optional stem + ending, cut to the length vector) with its
  own registered seeds. F5's controls, if its cells ever
  execute under an amendment, plant the correspondence
  structure of the amendment's pinned table.
- F4-FRM controls come from a registered formula generator
  (3 templates with 2 slots each, slot fillers from filed
  sets, instantiated to the length vector). F4-MIX controls
  mix Greek windows and isolate sequences sequence-wise at
  proportion 0.5. F4-NOT controls are Greek windows with
  exactly 2 sequences replaced by tally sequences (one sign
  repeated, or a counting pattern over ≤ 3 signs).
- FALSE-POSITIVE controls: 20 per family cell — 10 corpora of
  independent tokens drawn from the pool unigram distribution,
  and 10 corpora made by globally permuting a true window's 54
  tokens — both re-segmented by the length vector. For F4-FRM,
  whose question is whether prose fits a formula model, the 10
  permutation corpora are replaced by 10 unmodified Greek
  windows; the registration's cell table states each cell's
  false-positive composition on its face.

### 6.3 Cross-family guard (the hallucination leg)

The F2, F3, and F4 searches are also run, unchanged, on the
F1/F5 isolate controls. A scoring family that attributes an
isolate control at or above its own admission line (§6.5) in
more than 2 of 20 controls fails the guard, and with it its
preflight, whatever its recovery leg shows: a search that finds
Greek ciphers in a planted non-Greek corpus is not licensed to
speak about the real one.

### 6.4 Replicates and seeds

R = 20 true replicates per family cell; R = 20 false-positive
replicates per cell (10 + 10 as above); R = 20 isolate controls
for the guard and for F1/F5. Base seed 116001. The seed for cell
c, replicate r is 116001 + 1000·c + r, with cells numbered in
the registration's cell table. Part E seeds are 116901 + j for
j = 0..9.

### 6.5 The frozen bars (per family cell)

A cell **passes** iff all three hold:

1. **Identification**: the search's top candidate names the
   true scheme (and, where applicable, convention and language)
   in ≥ 18 of 20 true replicates.
2. **Recovery**: median decode accuracy over the 20 true
   replicates ≥ 0.80. Decode accuracy is token-weighted: for
   SUB, TRN, HOM, D2, the fraction of the 54 positions whose
   decoded sign equals the true sign; for NUL, the fraction of
   the 54−m true tokens correctly recovered after stripping;
   for D1, the fraction of true tokens recovered including
   restored finals; for F1/F5, morpheme-boundary F1 against the
   planted segmentation; for F4-FRM, slot-boundary F1; for
   F4-MIX, per-sequence attribution accuracy; for F4-NOT, exact
   identification of both planted sequences counting as 1,
   one of two as 0.5, none as 0, with the bar applied to the
   mean.
3. **Separation**: the minimum penalized fit (or family
   statistic) over the 20 true replicates strictly exceeds the
   maximum over the 20 false-positive replicates. For F4-MIX
   and F4-NOT, whose statistics are counts and sets, separation
   is replaced by their recovery bars applied symmetrically:
   on pure-Greek controls the mixture screen must attribute
   ≥ 0.80 of sequences to Greek in ≥ 18 of 20, and the tally
   screen must flag no sequence in ≥ 19 of 20.

F5's cells, absent the §5.4 pin, close NOT EXECUTED — NO
PINNED PRIOR and stand outside the pass/fail count of this
section; the closure record carries the reason.

A cell's **admission line** is its minimum true-replicate
penalized fit (or statistic), filed at execution. A family
passes iff at least one of its cells passes and the guard of
§6.3 is met. **A family that fails its preflight produces no
scoreable output on the real corpus.** If every family fails,
the study closes under §8 with the measured identifiability
bound — per-cell recovery and separation figures at 54 tokens —
as its published result. Bars are never revised to rescue a
family; a retry requires a registered amendment that revises
the search design, and the amendment is a new act with its own
record.

## 7. Part E — The real-corpus run

Part E runs only for families that pass §6, under this same
commission, with the identical harness and the Part E seeds.
For each licensed family: the search runs on the frozen corpus;
every candidate at or above the family's admission line is
filed with its full provenance and its decoded form; candidates
below the line are filed as below the line, with the best
below-line fit stated so the margin is on the record. For
F2/F3 candidates the ICS 196 anchor diagnostic is reported:
whether the decoded segments 6 and 7 are compatible with
Ἀρίστωνα and Ἀριστώνακτος under Spec 109 Stage 4's A1
derivation. The diagnostic is reported, never scored. If no
family passes, Part E does not run and the closure record
says so in terms.

## 8. Sequencing and closure

1. Registration and claims intake (the cascade), with Parts A
   and B filed in the registration landing.
2. Harness build; pool construction and its verification;
   preflight execution (Part D) with per-cell verdicts filed
   from the raw outputs.
3. Part E for licensed families, or the closure record.
4. PROGRAM-STATE updated at each landing.

Closure forms: (a) all families fail — the study closes with
the identifiability bound as its result; (b) some family
passes and Part E files candidates — the study closes with the
candidates filed as candidates; any adjudication of a candidate
is future work through the existing gates under a new freeze,
not part of this study.

## 9. Non-interference

This study moves no standing, verdict, anchor, or tally in any
program. It does not re-run Spec 110's battery, appeal Spec
101's C101-1, re-open Spec 109 Stage 4's RANKING NULL, or touch
the sealed ICS 194/195 and ICS 193 material (the corpus
derivation of §2 never reaches it: those inscriptions carry no
`eteocypriot_lines` in the corpus record and are not in the
primary-amathus segment stream). The frozen transcription
stands (§2). Eteocypriot remains the parallel secondary front;
Meroitic's primacy and Spec 102's gate are untouched.

## 10. Kill criteria

- **KC-1.** The pool verification of §6.2 fails: execution
  stops; the construction is re-derived from the sources or
  the study closes as not executable. The verification is
  never waived.
- **KC-2.** Every family fails its preflight: the study closes
  with the identifiability bound (§8a). No real-corpus run is
  made under any framing.
- **KC-3.** The guard of §6.3 fails for a family: that family
  is unlicensed regardless of its other legs.
- **KC-4.** Any proposal to lower a bar, widen a scheme class,
  or add a language after registration is an amendment or
  nothing; executed work under an unregistered design voids
  the study's claims (C116-1).
