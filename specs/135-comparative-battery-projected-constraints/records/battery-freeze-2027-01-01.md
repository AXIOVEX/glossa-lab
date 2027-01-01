# Battery freeze — Spec 135 (2027-01-01)

Frozen by the Spec 135 registration, 2027-01-01. Owner commission:
Glossa-Lab chat, 2027-01-01 07:07 EST. This freeze precedes every
confirmatory run in the battery. A result whose measure, null, seed,
or bar differs from this freeze is not a battery result (claim
C135-3). Registration only: no experiment has been executed and no
result is recorded here.

## Global (frozen)

- Master seed: 1352027, for every stochastic procedure.
- Permutation reps: 1000, unless a test states otherwise.
- Significance bar: p < 0.01, two-sided unless a directional
  alternative is pre-stated in the test.
- Multiplicity: Bonferroni correction within each battery family
  across the tests actually administered in that family.
- Uniformity: the same code, nulls, seeds, and bars for every corpus
  a test touches.

## Data surfaces (frozen)

- Indus: development corpus only (canonical objects / sign
  instances).
- Eteocypriot: the Spec 096 frozen corpus.
- Meroitic: development side only. Held-out, sealed, and reserve
  material is never opened; any test whose input would require them
  is NOT ADMINISTERED with that gate named.
- Egyptian: comparison corpus only, cultural-contact / genre channel,
  never a genetic-family prior (binding design fact from the
  2026-12-04 Egyptian corpus record).

## Battery A (SELF, per program corpus)

- A1: unigram entropy H1 and bigram conditional entropy H2 (bits);
  report H1, H2, H2/H1.
- A2: positional concentration — start-share and end-share of tokens;
  asymmetry index (end-start)/(end+start); within-text permutation
  null, 1000 reps.
- A3: bigram structure — bigram type ratio; within-text permutation
  null, 1000 reps.
- A4: inventory growth / coverage — types at 25/50/75/100% of tokens
  (fixed subsample order by the master seed); token coverage of
  top-10 and top-20 types.
- A5: sequence-length distribution — mean, median, IQR, share of
  length-1 texts.
- A6: repetition — share of texts containing a repeated sign; share
  of adjacent same-sign pairs; exact-duplicate text share.

## Battery B (CROSS, program corpora pairwise)

- B1: profile distance over the frozen A-measure vector; significance
  by text-label permutation over pooled texts, 1000 reps.
- B2: sign-shape similarity census between inventories under a stated
  shape metric with a chance-match baseline. DATA GATE: administered
  only for a corpus pair where a held shape representation with a
  stated metric exists in custody; otherwise NOT ADMINISTERED with
  the gate named. No shape metric is invented at execution. Shape
  similarity is never identity.
- B3: positional-profile comparison — A2 vectors compared pairwise by
  permutation test.
- B4: scaling — rarefaction of every corpus to the smallest corpus's
  token count, 1000 reps; rarefied inventory reported with its
  permutation interval.

## Battery C (EXTERNAL)

- Admission: by the comparator census (separate record). Admission
  requires a concrete file URL returning HTTP 200 with document
  content, or held custody with a pin. An aggregator OA flag is never
  proof of admission.
- Each admitted comparator receives A1–A6 core measures under the
  identical code / nulls / seeds, plus B1-style profile distances to
  each program corpus.
- Comparators not verified are named gaps, never substituted.

## Battery D (CONTEXT)

### D1 cultural context

- (i) Indus per-site sign diversity vs object counts against a
  permutation null (the atlas lead L-DLA-02 test).
- (ii) Positional profiles by artifact type (permutation test) where
  held records carry an artifact-type field.
- (iii) SilCoinCy legend-length and legend-diversity profile vs the
  Cypriot comparator if admitted.

### D2 atmosphere / climate — TEMPORAL CORRELATION ONLY

- Century-binned dated text counts per sphere (Indus, Meroitic/Nile,
  Cyprus/E Mediterranean) against published paleoclimate proxy series
  admitted by the census.
- Statistic: Spearman correlation against a block time-shuffle null,
  1000 reps.
- Registered claim form: correlation-with-stated-null only. NO causal
  claim is registered or permitted for D2.
- GATE: fewer than 8 usable century bins for a sphere = NOT
  ADMINISTERED with the gate named.

### D3 astronomy

- (i) Calendrical counts: mass of the sequence-length and per-object
  sign-count distributions at the frozen target set
  {7, 12, 13, 27, 28, 29, 30, 354, 365} against a smoothed
  permutation null; Bonferroni across corpora.
- (ii) Asterism claims: a census of claimed sign-to-asterism
  identifications in held records and the cited literature, each
  tested against a chance-match baseline computed from inventory size
  and the stated matching tolerance. GATE: no held shape
  representation for a claimed sign = NOT ADMINISTERED for that claim
  with the gate named. A claim that cannot beat its baseline is
  recorded NOT SUPPORTED, plainly.
