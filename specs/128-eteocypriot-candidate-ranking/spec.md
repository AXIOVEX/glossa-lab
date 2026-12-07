# Spec 128 — Eteocypriot Candidate Ranking: corpus-level
generation and ranking of candidate readings for the ICS
texts over the frozen corpus v1.2.0

**Status: REGISTERED 2026-12-07. Registration only: this
landing fixes the study's objects, derivation, generator,
preflight, ranking protocol, and consequence map in
advance. No control is generated, no search is run, and
no candidate is produced by this registration; the
execution runs under a follow-up execution landing on
this registration's terms.**

## 1. Objective and commission

The owner's commission of 2026-12-07 (13:27 ET) in the
Glossa-Lab chat: "Do all of these. And also cross
language and context checks under similar families."
"These" is the analysis menu presented to the owner the
same day; the Eteocypriot item is candidate ranking.
This spec is workstream WS-6 of the commission of
2026-12-07 (afternoon).

The study registers discovery part (5) of the program's
discovery governance (owner's order of 2026-11-27,
carried in PROGRAM-STATE): **Eteocypriot candidate
ranking — corpus-level generation and ranking of
candidate readings for the ICS texts.** Generation and
adjudication stay separate: the engine proposes, the
existing frozen gates dispose. A generator's output is
a ranked candidate set with margins and full generation
provenance, never a proclaimed reading. Every generator
passes a conformance preflight on known ground truth
before any of its output on the undeciphered corpus is
scoreable. If the best self-generated candidate cannot
beat the registered bar, the search design is revised,
never the bar.

The objective is stated as a bound, deliberately: **to
generate, over the frozen corpus exactly as frozen, the
ranked set of candidate structural readings of the ICS
texts that the one licensed generator family produces,
each candidate scored against the admission line its own
preflight sets at this corpus profile, and to file the
ranked set — admitted or below the line — as generator
output.** A decipherment is not this study's output
under any outcome. Standings move, if they ever move,
through the program's existing frozen gates (Specs 091,
096, 101), not through this study's say-so. The
frozen-study verdict on this corpus, "Too Thin to
Test," stands until this study's registered criteria
say otherwise; §7 fixes the only forms in which they
can.

## 2. The frozen corpus and the pins

**The corpus of record** is the frozen Eteocypriot
corpus, `specs/096-eteocypriot-program/corpus/
corpus.json` (corpus_id `eteocypriot-pilot-corpus`,
version 1.2.0), file SHA-256
`130f5d3a7a3a0ca1b4f6e52be4730f1aee27f5b830b83e1461583e334a44aff8`.
Version 1.2.0 is the corpus as amended after Spec 117's
edition check (the amendment adopted the edition of
record's segmentation of ICS 196 positions 6–17 as one
segment and its plain *sa* at position 9). The corpus
carries six records. This study's derivation (§3)
determines every record on its face:

- **ICS 196** (stratum `primary-amathus`, split
  `development`). The scoreable record: its
  `eteocypriot_lines` carry 9 segments with length
  vector **[2, 3, 12, 6, 10, 7, 7, 2, 5]**, 54 signs in
  all. The two unread signs of segment 7 (`?`, `?`) are
  carried as signs in their own right, as in every
  prior derivation over this corpus. The record's two
  ground-truth correspondences stand in the corpus
  record itself: segment 4 (1-based),
  *a-ri-si-to-no-se*, ↔ Ἀρίστωνα; segment 5,
  *a-ra-to-wa-na-ka-so-ko-o-se*, ↔ Ἀριστώνακτος. They
  are used in this study only as the reported
  diagnostic of §6, never as a search input and never
  as a bar.
- **ANDROKLES-A** and **ANDROKLES-B** (stratum
  `primary-amathus`, split `development`). Their
  `eteocypriot_side` is null in the corpus record: no
  Eteocypriot sign stream is held for either. They are
  **NOT SCOREABLE AT THIS FREEZE** (gap G-1, §7).
- **ICS 217** (stratum `control-greek-syllabic`, split
  `control`). A Greek syllabic control excerpt. It is
  control material only; it is never corpus, never
  scored as Eteocypriot, and enters this study only
  through the sign inventory of §5.1.
- **ICS 194-195** and **ICS 193** (split `heldout`,
  sealed). Attested forms only, under seal. This
  study never touches them: the derivation of §3 does
  not read their forms, no control is drawn from them,
  and no candidate is scored against them. The seal is
  not this study's to open; unsealing is the owner's
  act, never this study's (KC-3).

**The frozen transcription stands.** The corpus file is
not edited by this study under any outcome.

## 3. The corpus-level derivation (registered, mechanical)

The scoreable stream S is derived from the pinned
corpus file by exactly this rule, and by no other: for
each inscription with stratum `primary-amathus`, in
file order, take the segments of `eteocypriot_lines`
in order, and the segments of `eteocypriot_side` where
that field is a non-null list of segment-bearing
entries; skip empty segments. At this freeze the rule
yields exactly ICS 196's 9 segments, lengths
[2, 3, 12, 6, 10, 7, 7, 2, 5], 54 signs. The derivation
never opens the `attested_forms_only` field of any
record. A derivation that yields anything else has
failed TC-128-02 and the execution does not proceed
(KC-1).

The derivation is corpus-level in the registered
sense: it is stated over all six records of the frozen
corpus, each record's disposition is determined on the
face of §2, and the study's findings are stated about
the frozen corpus as a whole — including the finding,
if it comes, that at this freeze the corpus's scoreable
content is one inscription's 54 signs.

## 4. Relation to the prior studies (all stand as filed)

- **Spec 109, Stage 4** executed discovery part (5)
  under Spec 109's registration and filed **RANKING
  NULL**. That verdict stands. It was reached over the
  pre-amendment corpus (v1.1.1) under Spec 109's own
  design; this study neither re-runs nor appeals it.
- **Spec 116** (Eteocypriot Generation Attack) searched
  the same pre-amendment material under its registered
  families. Its preflight licensed one family, F1
  PLAIN-UNKNOWN (segmentation); F2, F3, and F4 failed
  their cells, and F3 and F4 failed the cross-family
  guard (KC-3 of that spec). Its Part E candidate fell
  below its admission line and was filed as such. All
  of that stands. **This study does not re-run F2, F3,
  or F4**: re-running a failed family under a new
  number, without a revised search design, is exactly
  what the kill-criterion discipline forbids, and no
  revision of those families' designs is registered
  here. Spec 116's closure rule — a retry requires a
  registered amendment revising the search design,
  never the bar — is honoured by the revisions this
  registration does make, and states them on its face
  (§5.3).
- **Spec 101**'s candidate claim C101-1 and its
  frequencies, denominator, and floors stand as filed;
  this study does not recompute them.
- **Spec 110**'s NOT TESTABLE AT THIS POWER verdict
  binds Spec 110's battery at its floors. This study
  does not re-run or appeal it; it asks the generator
  question, as Spec 116 did, at the amended corpus's
  profile.
- **Spec 117**'s edition check and the corpus amendment
  that followed it are the reason the corpus object of
  this study differs from Specs 109/116's: the
  segmentation the generator now searches is the
  edition of record's, adopted by amendment, not the
  superseded 11-segment derivation.

## 5. The generator (Part A)

### 5.1 The candidate form and the statistic

A **candidate reading** under this study is a candidate
structural analysis of the scoreable stream: a
segmentation of every sequence of S into morphemes,
together with the ending inventory (the set of
morphemes appearing sequence-finally). This is the
candidate form of Spec 116's F1 PLAIN-UNKNOWN family —
the one family any preflight in this program has ever
licensed on this corpus — carried without change of
form. A candidate carries no gloss, no language
attribution, and no sign-value assignment beyond the
syllabary values the frozen transcription itself
carries. It is a candidate reading of the texts'
structure, and no record of this study may present it
as more.

The fit statistic is Spec 116 §5.4's, as filed in that
study's execution record, defined exactly:

- Let the corpus (the scoreable stream, or a control)
  have N signs and V distinct sign types, with sign
  counts c(s). **L_sign** = −Σ_s c(s) · ln((c(s) + α) /
  (N + α·V)), with α = 0.1: the code length under the
  corpus's own sign-unigram model.
- For a candidate segmentation with morpheme types
  counted m(t) over T morpheme tokens and M distinct
  types: **L_data** = −Σ_t m(t) · ln((m(t) + α) /
  (T + α·M)); **L_dict** = Σ_t len(t) · ln(V), summed
  over types.
- **Penalized fit F = L_sign − (L_data + L_dict) −
  2·M** (the program's standing 2 nats per free choice,
  here per morpheme type). F is maximized.

The sign inventory for the preflight's control
generator (§6.1) is the union of the sign types of the
scoreable stream and of the ICS 217 control excerpt,
taken from the pinned corpus file; its size is
measured and filed at execution.

### 5.2 The search

Simulated annealing over cut sets, with Spec 116's
operationalizations carried exactly: 20,000 proposals
per restart, 8 restarts, geometric temperature schedule
T from 2.0 to 0.05 over each restart's budget; restart 0
starts from the empty cut set, restarts 1–7 from random
cut sets (each internal position cut with probability
0.3); a proposal toggles one uniformly chosen internal
cut position of one uniformly chosen sequence. Cuts
fall only inside sequences, never across them. Every
search over a corpus uses one RNG,
`random.Random(seed + 700000)`, consumed in restart
order, so results are independent of scheduling.

### 5.3 The design revisions against Spec 116, stated

Three, and only three, each a revision of the search
design or of the object searched — none touches a bar:

1. **The object.** The corpus is v1.2.0: ICS 196 in 9
   segments, not the superseded 11. The cut space is
   45 internal positions (against 43), and the
   12-sign segment is a single search unit.
2. **The ranking protocol (§7).** Spec 116's Part E
   filed the single converged best candidate. This
   study registers the ranked set itself as the
   output: every restart's best candidate, ranked with
   margins, against the admission line.
3. **The preflight control generator (§6.1).** The
   registered isolate composition admits a third stem
   (stem + stem + stem + ending) where the frozen
   length vector requires it: lengths 11–12 are
   unreachable from two stems of length ≤ 4 and an
   ending of length ≤ 2. The revision is confined to
   control generation; the bars of §6.3 are Spec 116's
   in form and value.

## 6. The conformance preflight (Part B — runs first)

### 6.1 Controls

All controls have exactly the frozen profile: 9
sequences, length vector [2, 3, 12, 6, 10, 7, 7, 2, 5],
54 tokens.

- **True controls (20).** Synthetic isolate corpora
  from the registered isolate generator: a 30-sign
  subset of the §5.1 inventory drawn by the
  replicate's seed; 8 stems (length 1–4) and 4 endings
  (length 1–2) over that subset; each sequence composed
  stem + ending, stem + stem + ending, or stem + stem
  + stem + ending, the form chosen uniformly among
  those that can realize the sequence's length, until
  the composed length equals the frozen length for
  that position. The inventory is redrawn until every
  length in the frozen vector is realizable (the
  realizability guard filed in Spec 116's execution
  record), so the registered distributions are
  unchanged and only inventories that cannot produce a
  corpus of the frozen shape at all are excluded. The
  planted boundaries are recorded per replicate.
- **False-positive controls (20).** 10 corpora of
  independent tokens drawn from the scoreable stream's
  own sign-unigram distribution, and 10 corpora made by
  globally permuting the 54 tokens of true replicates
  0–9 respectively; both re-segmented by the frozen
  length vector. The null is the corpus's own sign
  frequencies, because the ranking question of §7 is
  whether structure exists in the stream beyond what
  its own frequencies explain.

### 6.2 Seeds

Base seed 128001. True replicate r (0–19): generation
seed 128001 + r. False-positive iid replicate r
(0–9): seed 128101 + r. Permutation replicates use
their paired true replicate's token stream and seed
128201 + r for the permutation draw. Part C run j
(0–9): seed 128901 + j. Search RNGs per §5.2.

### 6.3 The frozen bars

The preflight **passes** iff both hold:

1. **Recovery**: median morpheme-boundary F1 of the
   search's best candidate against the planted
   boundaries, over the 20 true replicates, ≥ 0.80.
2. **Separation**: the minimum penalized fit over the
   20 true replicates strictly exceeds the maximum
   penalized fit over the 20 false-positive replicates.

The **admission line** is the minimum true-replicate
penalized fit, filed at execution. If the preflight
fails, the generator is not licensed: no real-corpus
output is scoreable, Part C does not run, and the
study closes under KC-2 with the measured
identifiability bound at this profile as its result.
Bars are never revised to rescue the generator; a
retry requires a registered amendment that revises the
search design, and the amendment is a new act with its
own record.

## 7. The ranking run (Part C) and the consequence map

Part C runs only for a generator that passes §6, under
this same commission, with the identical harness and
the Part C seeds. Ten runs over the scoreable stream.
The candidate set is the best candidate of each restart
of each run (80 slots; duplicates by cut set collapsed,
each surviving candidate carrying the provenance of
every run and restart that produced it). Candidates
are ranked by penalized fit, descending. Each filed
candidate carries: its rank; its fit; its margin to
the next rank; its margin to the admission line; its
full generation provenance (run seed, restart, proposals
consumed, the cut set in full, the segmentation, the
ending inventory, and the data pins of §2); and the
anchor diagnostic — for segments 4 and 5 of ICS 196,
whether the candidate leaves the anchored segment whole
as one morpheme or splits it, and if split, the pieces.
The diagnostic is reported, never scored.

- **Outcome A — at least one candidate at or above the
  admission line.** The candidates at or above the line
  are filed as ADMITTED CANDIDATES: generator output,
  ranked, with margins. Admission is a statement about
  the generator and the line, not about any text: no
  candidate is a reading, no standing moves, and any
  adjudication of a candidate is future work through
  the frozen gates of Specs 091, 096, and 101 under a
  new freeze, not part of this study.
- **Outcome B — no candidate at or above the line.**
  The ranked set is filed below the line with its
  margins, and the study's finding is NO ADMITTED
  CANDIDATE AT THIS FREEZE. The "Too Thin to Test"
  verdict stands. The gaps are named, not routed
  around:
  - **G-1 (witness growth, our own route).** The
    Androkles pair carries no Eteocypriot sign stream
    in the frozen corpus. What would change it: a held
    Eteocypriot side for either inscription — the
    routes already open are the Steele second-reader
    letter (sent 2026-11-23, unanswered) for
    Androkles A, and the Karnava squeeze images for the
    surviving Amathus texts, orderable through the IG
    archive's request form (route opened by the BBAW
    reply of 2026-12-07). Either landing is intake
    under its own record and a corpus amendment under
    the owner's adjudication, never this study's act.
  - **G-2 (corpus growth, the owner's act).** ICS 193
    and ICS 194-195 sit sealed in the frozen corpus.
    Unsealing them, or admitting new Amathus material
    (for example the IG XV 1 drawings and squeezes for
    texts the corpus does not hold), would grow the
    scoreable stream. Both are the owner's decisions,
    named here as what he would need to decide; this
    study neither requests nor performs them.
- **The preflight-failure closure (KC-2)** is a third
  form, distinct from both outcomes: the study closes
  with per-replicate recovery and separation figures at
  9 sequences / 54 tokens as the measured
  identifiability bound, and Part C is recorded as not
  run.

Under every form, the frozen corpus file is not
edited, no standing, verdict, anchor, frequency,
denominator, floor, or tally anywhere in the program
is changed by this study, and the sealed records are
not touched.

## 8. Sequencing and closure

- **Registration landing (this PR).** The package
  (spec.md, claims.md, plan.md, tasks.md, test-cases.md,
  aee-claims.json), the AEE assessment, the TC-128
  checks executed over the package and the pins, the
  claims intake (C128-1..C128-7) and the full
  registration cascade, the history-ledger entry.
- **Execution landing (a follow-up PR).** The harness,
  the preflight execution with per-replicate verdicts
  filed from the raw outputs, then Part C or the KC-2
  closure, the outcome record under §7's map, and the
  history-ledger completion. Only the execution landing
  files generation results; this registration files
  none.
- **Closure.** The study closes when its outcome record
  is filed under §7 (either outcome, or the KC-2
  closure). No outcome re-opens any prior study.

## 9. Non-interference

This study moves no standing, verdict, anchor, or
tally in any program. It does not re-run Spec 110's
battery, appeal Spec 101's C101-1, re-open Spec 109
Stage 4's RANKING NULL, re-run Spec 116's failed
families, or touch the sealed ICS 193 and ICS 194-195
material (the derivation of §3 never reaches it: those
records' forms are never read). The frozen transcription
stands (§2). Eteocypriot remains the parallel secondary
front; Meroitic's primacy is untouched.

## 10. Kill criteria

- **KC-1 (pin or derivation failure).** If the corpus
  file's hash at any stage differs from the pin in §2,
  or the derivation of §3 yields anything but the 9
  segments and 54 signs of §2, the study does not run.
  The mismatch is reported, and the object is re-pinned
  by amendment before any search is made.
- **KC-2 (preflight failure).** If the generator fails
  either bar of §6.3, Part C does not run under any
  framing, and the study closes with the identifiability
  bound (§7).
- **KC-3 (seal).** If any derivation, control, or
  candidate reaches the sealed records' forms, the
  execution is void and the breach is reported; the
  study does not proceed on tainted output.
- **KC-4 (design change).** Any proposal to lower a
  bar, change the statistic, widen the candidate form,
  change the budgets or seeds, or add a family after
  registration is an amendment or nothing; work executed
  under an unregistered design voids the study's claims
  (C128-1).
- **KC-5 (presentation).** Any record of this study
  presenting a candidate as a reading, a decipherment,
  or a standing voids the study's claims (C128-5).

*Registered by an AI agent (Muse, via Muse) at the
direction of Tristen Pierson, per constitution sec. VI.*
