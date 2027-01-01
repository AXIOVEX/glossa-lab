# Spec 135 — Standard Comparative Battery: Projected-Constraint Tests Across the Glossa Corpora

**Status: REGISTERED 2027-01-01** — commissioned by the owner in the
Glossa-Lab chat, 2027-01-01 07:07 EST ("Run a standard set of experiments
across all corpus... These should all tie into the RCPH research (ladder
as well) somehow"). This registration lands the battery freeze, the
claims intake, and the test cases only. No experiment in this battery
has been executed under this spec, and no result is registered here.

## Face statement (binding)

Every experiment is a projected-constraint test in the RCPH sense — a
stated constraint, the surface it projects onto, a frozen null model, a
pre-fixed bar, and a falsifier, registered before any confirmatory run;
generation and adjudication stay separate; results enter the claims
ledger as DRAFT claims only; nothing in this battery asserts a
decipherment, a reading, or a genetic affiliation; shape similarity is
never identity; correlation in the context legs is never causation.

## What this spec registers

A standard comparative experiment battery, administered under one code
path, one set of nulls, one master seed, and one set of bars to every
corpus a test touches: the three program corpora (Indus, Eteocypriot,
Meroitic), the Egyptian comparison corpus in its registered channel,
and every external comparator admitted by the comparator census
(Battery C). The battery is organised in four families:

- Battery A (SELF): per-corpus structural measures, one corpus at a time.
- Battery B (CROSS): pairwise comparisons between program corpora.
- Battery C (EXTERNAL): the A core measures and B1-style profile
  distances for census-admitted external comparators.
- Battery D (CONTEXT): three separate sub-studies (D1 cultural
  context, D2 atmosphere/climate, D3 astronomy), each with its own
  falsifier and its own gates. D2 registers temporal correlation only;
  no causal claim form is registered or permitted for D2.

Execution, results, and any atlas or Ladder consequences are later
legs under this spec's plan and tasks. Result claims are NOT intaken
at registration; they are appended at execution under their own
record. The Ladder itself is NOT edited by this spec.

## The battery freeze (binding summary)

The full freeze is filed at
`records/battery-freeze-2027-01-01.md` and is part of this
registration. The numbers below are frozen by the registration and are
not softened at execution.

### Global

- Master seed 1352027 for every stochastic procedure.
- Permutation reps 1000 unless a test states otherwise.
- Significance bar p < 0.01 (two-sided unless a directional
  alternative is pre-stated in the test).
- Bonferroni correction within each battery family across the tests
  actually administered in that family.
- The same code, nulls, seeds, and bars for every corpus a test
  touches.

### Data surfaces (frozen)

- Indus = development corpus only (canonical objects / sign
  instances).
- Eteocypriot = the Spec 096 frozen corpus.
- Meroitic = development side only (held-out, sealed, and reserve
  material never opened — any test whose input would require them is
  NOT ADMINISTERED with that gate named).
- Egyptian = comparison corpus only, cultural-contact / genre channel,
  never a genetic-family prior (binding design fact from the
  2026-12-04 Egyptian corpus record).

### Battery A (SELF, per program corpus)

- A1 unigram entropy H1 and bigram conditional entropy H2 (bits);
  report H1, H2, H2/H1.
- A2 positional concentration: start-share and end-share of tokens,
  asymmetry index (end-start)/(end+start), against within-text
  permutation null (1000 reps).
- A3 bigram structure: bigram type ratio against within-text
  permutation null (1000 reps).
- A4 inventory growth / coverage: types at 25/50/75/100% of tokens
  (fixed subsample order by the master seed), token coverage of
  top-10 and top-20 types.
- A5 sequence-length distribution: mean, median, IQR, share of
  length-1 texts.
- A6 repetition: share of texts containing a repeated sign; share of
  adjacent same-sign pairs; exact-duplicate text share.

### Battery B (CROSS, program corpora pairwise)

- B1 profile distance over the frozen A-measure vector, significance
  by text-label permutation over pooled texts (1000 reps).
- B2 sign-shape similarity census between inventories under a stated
  shape metric with a chance-match baseline — REGISTERED WITH AN
  EXPLICIT DATA GATE: administered only for a corpus pair where a
  held shape representation with a stated metric exists in custody;
  otherwise NOT ADMINISTERED with the gate named (do not invent a
  shape metric at execution).
- B3 positional-profile comparison: A2 vectors compared pairwise by
  permutation test.
- B4 scaling: rarefaction of every corpus to the smallest corpus's
  token count (1000 reps), rarefied inventory reported with its
  permutation interval.

### Battery C (EXTERNAL)

Each comparator admitted by the comparator census (a separate record;
admission requires a concrete file URL returning HTTP 200 with
document content, or held custody with a pin — an aggregator OA flag
is never proof) receives A1–A6 core measures under the identical
code / nulls / seeds, plus B1-style profile distances to each program
corpus. Comparators not verified are named gaps, never substituted.

### Battery D (CONTEXT, separate sub-studies, each with its own falsifier)

- D1 cultural context — (i) Indus per-site sign diversity vs object
  counts against a permutation null (the atlas lead L-DLA-02 test);
  (ii) positional profiles by artifact type (permutation test) where
  held records carry an artifact-type field; (iii) SilCoinCy
  legend-length and legend-diversity profile vs the Cypriot
  comparator if admitted.
- D2 atmosphere / climate — TEMPORAL CORRELATION ONLY: century-binned
  dated text counts per sphere (Indus, Meroitic/Nile, Cyprus/E
  Mediterranean) against published paleoclimate proxy series admitted
  by the census, Spearman correlation against a block time-shuffle
  null (1000 reps); registered claim form is correlation-with-stated-
  null only, NO causal claim registered or permitted; GATE: fewer
  than 8 usable century bins for a sphere = NOT ADMINISTERED with the
  gate named.
- D3 astronomy — (i) calendrical counts: mass of the sequence-length
  and per-object sign-count distributions at the frozen target set
  {7, 12, 13, 27, 28, 29, 30, 354, 365} against a smoothed permutation
  null, Bonferroni across corpora; (ii) asterism claims: a census of
  claimed sign-to-asterism identifications in held records and the
  cited literature, each tested against a chance-match baseline
  computed from inventory size and the stated matching tolerance —
  GATE: no held shape representation for a claimed sign = NOT
  ADMINISTERED for that claim with the gate named; a claim that
  cannot beat its baseline is recorded NOT SUPPORTED, plainly.

## Integrity rules (hard)

1. Battery integrity: the same code, nulls, seeds, and bars apply to
   every corpus a test touches (claim C135-1).
2. Custody integrity: no held-out, sealed, or reserve Meroitic
   material is opened by any leg (claim C135-2).
3. Registration precedence: the freeze precedes every confirmatory
   run; a result whose measure, null, seed, or bar differs from the
   freeze is not a battery result (claim C135-3).
4. A test that cannot be administered under its registered gate is
   recorded NOT ADMINISTERED with the gate named. It is never
   administered on substitute data, a substitute metric, or a
   softened bar.
5. Generation and adjudication stay separate. Results enter the
   claims ledger as DRAFT claims only, under their own execution
   record.
