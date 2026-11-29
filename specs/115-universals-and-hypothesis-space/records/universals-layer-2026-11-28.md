# Spec 115 Part 1 — Deliverable D: The Layer as a Standing Falsifier (draft text for the spec)

## The Cognitive-Universals Constraint Layer (registered form, draft)

### 1. What the layer is

A standing falsifier for all three programs (Indus, Eteocypriot,
Meroitic). It encodes one premise, the owner's directive of 2026-11-28:
whatever the undeciphered systems turn out to be — natural languages of
known or unknown families, deliberate ciphers, invented languages,
restricted registers, administrative codes — they were produced and
learned by human brains, so any candidate account of them must sit
inside the measurable envelope of what human brains produce and learn.
The envelope is empirical: twelve statistics (statistics-and-
envelopes.md), each tied to a named published universal (sources.md),
with bounds derived from a panel of known, deciphered systems only
(panel.md), under a widening rule fixed before any candidate was
scored, and validated by a conformance preflight (validation.md) in
which every panel member passes and every constructed violation is
rejected on the bound it was built to break.

### 2. What objects the layer applies to (and what it does not)

The layer scores **candidate objects**, never the undeciphered corpora
themselves:

- a candidate **reading** of a text or corpus (a claimed sign-to-value
  assignment together with the segmentation it implies), scored on the
  statistics of the corpus AS READ under that candidate — its implied
  sign inventory, frequency structure, and sequential structure;
- a candidate **gloss set** or decipherment claim, scored on the
  statistics of the word-level objects it posits (its implied
  vocabulary, type-token growth, and frequency shape);
- a candidate **generated assignment** from any program generator
  (Spec 109/112/113 machinery), scored identically, as part of its
  conformance preflight before its output is scoreable anywhere else.

The layer does **not** re-judge the Indus, Eteocypriot, or Meroitic
corpora as wholes. It makes no claim that any of those corpora is or is
not writing, is or is not language, or does or does not fall inside the
envelope as a raw sign corpus. (For the record, and as a panel fact
only: the Meroitic corpus sits inside the sign envelope — it is a
panel member, because its script is deciphered. No corresponding
statement is made or implied for the other two corpora by this layer.)
Any use of this layer to pronounce on a raw undeciphered corpus itself
is a misuse and should be struck wherever it appears.

### 3. The falsification rule

- A candidate object is **scoreable** under this layer only if every
  applicable statistic of the object, computed by the registered
  harness at the candidate's stratum, falls inside the registered
  bound for that statistic.
- A candidate object outside any bound is **falsified on that ground
  alone**: it is excluded from scoring in every program gate until the
  candidate is revised or the bound is revised under §5. The filing of
  a falsification records: the candidate's identity and provenance, the
  statistic, the measured value, the bound, and the harness and panel
  pins — the same record shape as the validation output.
- Corpora below the applicability floors (≥ 1,000 tokens and ≥ 50
  sequences at the candidate's stratum) return NOT TESTABLE from this
  layer. NOT TESTABLE is not a pass: the candidate carries no
  cognitive-universals clearance, and any gate that requires one must
  say how it proceeds without it. (On present corpora this is the
  expected state for most Eteocypriot candidates: the primary Amathus
  corpus of record is 11 sequences / 54 tokens, far below the floors.
  The layer therefore constrains Eteocypriot work mainly through the
  FORM of proposed systems — e.g., a proposed sign inventory or a
  proposed syllabary mapping is checkable against the inventory and
  learnability bounds even when no text statistics can be computed.)

### 4. Limits, stated on the layer's face

- **Universals constrain form, not meaning.** The layer can exclude a
  candidate whose implied statistics no human system exhibits. It
  cannot confirm any reading, gloss, or decipherment. Inside the
  envelope is not evidence of truth; it is non-exclusion on cognitive
  grounds, and nothing in a candidate's file may present it as more.
- **The sequential statistics are bigram-order.** Published entropy
  rates (sources.md S10/S11) show natural language dependence extends
  far beyond bigrams; the layer tests the weakest, mechanically
  safest form of the constraint. Passing it is correspondingly weak;
  failing it is correspondingly strong.
- **Residual risk of a genuine novelty.** The envelope derives from
  attested systems. A genuinely novel-but-human system — a possibility
  the owner's directive expressly keeps open, e.g. a restricted
  administrative code with no natural-language syntax — could in
  principle fall outside a bound while being real. The layer accepts
  this risk deliberately: the cost of admitting every form is a layer
  that falsifies nothing. A candidate excluded on this ground may be
  re-argued as a claimed novelty, but the burden is the claimant's,
  and the exclusion stands in the record meanwhile.
- **Known weak bounds.** Some bounds are vacuous or weak in one
  direction (sign heaps_beta downward; sign dup_rate upward; word
  top1_share downward; MI at small N — validation.md §5). The layer's
  force comes from the joint envelope, and no falsification may rest
  on a bound filed as vacuous in its direction.

### 5. What revises a bound

A bound changes only through amendment discipline, on evidence, in
this order: (1) new attested-system data added to the panel (a newly
obtained known-system corpus, prepared and provenanced as in
panel.md), with the envelope re-derived under the SAME widening rule
and the preflight re-run in full — panel members passing, violations
still rejected; or (2) a demonstrated defect in a statistic's
definition or the harness, corrected with the correction filed as
validation.md §5.3 was. A bound is never widened to admit a specific
candidate, never revised after a candidate it would affect has been
scored under it, and never loosened because a program generator's
output keeps failing it — under the program's kill-criterion
discipline, repeated exclusion of generated candidates is a finding
about the generator's search design, and it is the search design that
gets revised.

### 6. Provenance of this draft

Statistics, bounds, panel, and validation: the Part 1 drafts in this
directory (`sources.md`, `statistics-and-envelopes.md`, `panel.md`,
`validation.md`, `harness.py`, `validation-output.json`), produced
2026-11-28 under Spec 115 Part 1. Harness seed 115001. Panel pins and
corpus hashes are in panel.md; the Indus and Meroitic pins are the
custody spec105 builds of record (SHA-256 84476daa…, a8f551e5…).

---

## Round S dated note — cross-instrument scope (2026-11-29)

Appended 2026-11-29 under the Round S adjudication
(`specs/091-anchor-comparison-integrity/records/coscientist-sweep-adjudication-2026-11-29-round-s.md`,
finding S-RT-U7). This record stands unedited. Sequential
statistics across Specs 110/115 are a single evidence
family (see the identical note appended to the census
methods note in the same landing). The falsifier-force
question for this layer — whether an outside-envelope
candidate is falsified or merely outside a panel-derived
filter — is REFERRED to the owner in the Round S
adjudication record (findings S-RT-U1/U4/U5, units S-I-9
and S-M-10); the numeric PASS results are unchanged by
the referral, and the panel pass is recorded there as
in-sample construction consistency.

**AI disclosure:** appended by an AI agent (Muse, via
Muse) at the direction of Tristen Pierson, 2026-11-29.
