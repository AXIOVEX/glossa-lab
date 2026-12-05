# Spec 119 — Permutation-Native Power Audit of the
Spec 097 Stage 4.2 Affiliation Test (RT-M2)

**Status: REGISTERED 2026-12-04. Registration only:
this landing fixes the audit's question, its (k, r)
injection parameterisation, its grid, its frozen
machinery, its outputs, and its two-question decision
frame in advance. No replicate is run by this
registration; the execution runs under a follow-up
execution landing on this registration's terms, and
no verdict, standing, bar, or Stage 4.2 number is
changed by this registration.**

## 1. Objective and commission

The owner's commission of 2026-12-04 (23:42 ET) in the
Glossa-Lab chat: register and then execute RT-M2, the
permutation-native power audit, as Phase 2 item 1 of
the program's rolling forward plan.

The audit exists because of red-team finding M-10
(2026-12-04). The filed power audit of the Stage 4.2
affiliation test (Spec 097 record OD-15,
`power-simulation-audit-2026-11-22.md`) states its
minimum detectable effects and its θ exclusion bounds
under a homogeneous-binomial law for the statistic S.
That record's own Round D annotation (2026-11-23)
withdraws the claim that the permutation null confirms
that law: the deposited 100,000-draw null histograms
are underdispersed against the same-mean binomial
(R1 variance 1.038 against 1.317), and the binomial
P(S ≥ 5) overstates the histogram tail by 2.50× (R1)
and 2.96× (R2). The θ bounds therefore stand only as
model-conditional calculations. This audit settles
what the frozen permutation test itself can and
cannot detect, by measuring its operating
characteristics on the frozen machinery itself —
never on a surrogate law for S.

**The question.** Over synthetic worlds in which a
specified number of the test's 12 concepts truly
correspond, at a specified correspondence strength,
injected into the real ASJP comparator pools: with
what probability does the frozen Stage 4.2 test pass,
and with what probability does it return a statistic
at or below the one it actually returned?

## 2. The frozen machinery and the pins

The machinery under audit is Spec 097's Stage 4.2
vocabulary test exactly as frozen in freeze v2
(`specs/097-meroitic-reproduction-benchmark/records/
campaign-freeze-v2-2026-11-20.md` §4) and executed in
Stage 4.2:

- **Vocabulary.** The frozen 182-form vocabulary
  (freeze v2 companion JSON), built by the pipeline's
  `build_vocab()` from the gold lexicon (82 entries;
  file SHA-256
  `a7d0b0a9ea0ce0a0bdc6648025bf3661126073df252750cb72109b09b87fbb99`)
  and the Wiktionary lemmas, under the registered
  concept map in the pipeline code.
- **Concepts.** The 12 scored concepts: 12 two,
  15 small, 16 woman, 17 man, 21 dog, 46 foot, 55 eat,
  62 kill, 70 give, 72 sun, 75 water, 97 good.
- **Comparator pools.** ASJP CLDF (Wichmann et al.,
  CC BY 4.0), pinned at lexibank/asjp commit
  `cf4bf0d13c95256b1b48f440d07c5c098500a770`; custody
  forms.csv SHA-256
  `4ee30b771a2cba59e7e904587f7f60dc3d823824a7b9aae9dd6f73a960139321`.
  R1 pool (NES): OLD_NUBIAN, NOBIIN, DONGOLESE_NUBIAN,
  KUNUZ_NUBIAN, MEIDOB_NUBIAN, NARA — 374 forms over
  100 concepts. R2 pool (Afroasiatic): COPTIC,
  LATE_EGYPTIAN, MIDDLE_EGYPTIAN, AKKADIAN,
  BIBLICAL_HEBREW, AMHARIC, HAUSA — 496 forms over
  100 concepts.
- **The statistic and the test.** S is the number of
  the 12 concepts for which at least one Meroitic form
  matches at least one comparator form of that concept
  under the frozen skeleton rule (consonant skeletons;
  a pair matches iff the first skeleton consonants are
  equal AND either skeleton has length 1 OR the second
  skeleton consonants are equal), computed by the
  pipeline's `gloss_score()`. The permutation p is
  computed by the pipeline's `perm_p()`: comparator
  forms shuffled across **all** concepts present in
  the pool extract (100 concepts, per-concept form
  counts preserved — the scope choice recorded in
  red-team finding M-5), S recomputed per draw,
  p = (1 + #{S_perm ≥ S}) / (1 + B), B = 10,000.
- **The bar.** A test passes iff p < 0.01 AND S ≥ 5.
  No bar is moved, loosened, or re-derived by this
  audit, at registration or at execution.
- **The pipeline of record.** The published CODECHECK
  package's `pipeline-v2.py`, SHA-256
  `2320efb2fc79cf2fd976ebf24310555bb38c0661ae9674c8ac51add8823843fb`
  (the package copy; its four changed header/path
  lines against the frozen campaign copy are
  documented in that package's conformance record, and
  the package reproduces every filed Stage 4.2 output
  exactly — red-team M-verification base, 2026-12-04).
  The execution imports this file's `build_vocab()`,
  `asjp_forms()`, `gloss_score()`, and `perm_p()`
  unchanged; no component is reimplemented.
- **The filed observations under audit.** Stage 4.2
  as filed: R1 (NES) S_obs = 4, p = 0.032596740325967405;
  R2 (Afroasiatic) S_obs = 1, p = 0.824017598240176
  (frozen seed 20261120, B = 10,000). The execution's
  first act is the reproduction gate of §6: both
  values must reproduce exactly before any replicate
  runs (KC-1).

## 3. The (k, r) injection parameterisation

Injection is through the matching machinery, into
the comparator pools — never into the statistic.
S is never set, offset, or adjusted by the injection
code; it is whatever `gloss_score()` returns over the
injected pool, and p is whatever `perm_p()` returns.

For one replicate, in one pool:

1. **Designation.** k of the 12 scored concepts are
   drawn uniformly without replacement (the
   replicate's injection RNG, §5). k is the
   injected-concept count: the number of concepts
   designated as truly corresponding in the synthetic
   world. θ = k/12 is the grid's correspondence share.
2. **Realisation.** For each designated concept, with
   probability r (one Bernoulli draw per designated
   concept from the injection RNG), the correspondence
   is realised; with probability 1 − r it is not.
   r is the correspondence strength: the probability
   that a true correspondence survives as a match
   under the frozen skeleton rule (the role d played
   in OD-15's binomial frame, here measured on the
   machinery instead of assumed into a law).
3. **Construction.** Exactly one synthetic comparator
   form is added to the designated concept's pool —
   the OD-15 §4 prototype's shape (one added form per
   designated concept), made prospective: the OD-15
   injection conditioned on the executed lists and
   flattered R1 by its own statement; this audit's
   designation is drawn fresh per replicate and
   conditions on nothing observed.
   - A **realised** correspondence's form is the
     normalised form of the first Meroitic vocabulary
     form of that concept (in `build_vocab()` order),
     entered as a comparator form under the pool's
     first-listed language (R1: OLD_NUBIAN; R2:
     COPTIC). By construction its ASJP skeleton equals
     that Meroitic form's skeleton, so the frozen
     `match()` scores it — and the execution driver
     verifies this with the frozen `match()` for every
     concept before the grid runs (TC-119-03); a
     concept for which no matching form can be
     constructed is an inexpressible cell under KC-2.
   - An **unrealised** correspondence's form is a
     non-matching form for that concept: the realised
     form's skeleton with its first consonant replaced
     by the first consonant of the registered
     replacement list [z, b, q, g, d, s, n, l, r, m,
     p, k, t, w, x] whose resulting form the frozen
     `match()` scores against **no** Meroitic form of
     that concept (verified by the driver per concept
     before the grid runs, TC-119-03).
   Adding exactly one form per designated concept —
   matching or not — holds the injection's footprint
   constant across realisation outcomes: a replicate's
   pool differs from the real pool by exactly k added
   forms, one per designated concept, and by nothing
   else.

## 4. The grid

Derived from the record, and stated here in full:

- **n = 12** is the filed test's concept count (§2).
  k therefore runs over shares of 12. The grid takes
  k ∈ {0, 3, 6, 9, 12} — θ ∈ {0, 0.25, 0.50, 0.75,
  1.00}, the quarter shares. k = 0 is the null cell
  (the test's own α, measured natively). k = 3 is the
  share OD-15's binomial frame put at the R2 exclusion
  boundary (θ ≈ 0.25 at d = 1.0). k = 6 is the
  moderate share the decision frame's Question B
  specifies. k = 9 is the strong share Question A
  specifies. k = 12 is saturation.
- **r ∈ {0.50, 0.75, 1.00}** — the three detection
  strengths OD-15's prospective frame tabulated
  (d = 0.5, 0.75, 1.0), so the native results stand
  cell-by-cell against the binomial frame's rows.
- **Both pools** (R1 NES, R2 Afroasiatic), because
  S_obs, the null, and the questions differ by pool.
- **Replicates: 500 per cell**, the registered floor
  of the RT-M2 design (census §12). At 500 replicates
  the Monte Carlo standard error of a proportion is
  at most √(0.25/500) ≈ 0.022, stated on the outcome
  record beside every estimate.

The grid is 2 pools × 5 k-values × 3 r-values =
**30 cells, 15,000 replicates**. At k = 0 the
injection adds no form, so the three r-cells of a
pool are the same synthetic world under different
replicate seeds; they are run and reported as three
cells, as registered, not collapsed.

## 5. The replicate protocol (frozen at registration)

For each cell (pool, k, r) and each replicate
j ∈ {0, …, 499}:

1. Seeds are derived, never chosen at execution.
   With pool index π (R1 = 0, R2 = 1) and cell serial
   c (the cell's index within its pool, k-major then
   r, 0–14): the injection RNG seed is
   119000000 + π·1000000 + c·1000 + j, and the
   `perm_p` seed is 219000000 + π·1000000 + c·1000 + j.
   (The frozen seed 20261120 belongs to the filed
   test and to the §6 reproduction gate only; a
   per-replicate seed is the audit's registered
   extension, of the same kind OD-15 registered for
   its permutation extension.)
2. Build the injected pool per §3 from the real pool.
3. S_rep = `gloss_score(vocab, injected_pool)`.
4. p_rep = `perm_p(vocab, injected_pool, S_rep,
   nperm = 10000, seed = the derived perm seed)` —
   the frozen machinery at its frozen B.
5. pass_rep = (p_rep < 0.01 AND S_rep ≥ 5), the
   frozen bar of §2.

**Outputs per cell**, read from the replicates
directly (the permutation distribution's own
behaviour, no fitted law): P(pass) = the fraction of
replicates with pass_rep true; P(S ≤ S_obs) = the
fraction of replicates with S_rep ≤ the pool's filed
S_obs (4 for R1, 1 for R2); the mean and the full
histogram of S_rep; the Monte Carlo standard error of
each proportion. Every replicate's (S_rep, p_rep,
pass_rep) is filed in the execution's machine-readable
outcome, so every cell figure is recomputable from
the filed replicates.

## 6. The reproduction gate and the decision frame

**Reproduction gate (before any replicate).** The
execution first runs the frozen machinery on the
real, uninjected pools at the frozen seed: R1 must
return S = 4 and p = 0.032596740325967405, R2 must
return S = 1 and p = 0.824017598240176, and the
custody pins of §2 must verify (forms.csv and the
gold lexicon at their registered SHA-256). Any
failure is KC-1 / KC-3: the audit does not run.

**The two questions** (the decision frame as
adjudicated 2026-12-04, attached to RT-M2), answered
in their own terms from the grid, at the 5%
consistency level the filed audit used:

- **Question A — exclusion of a specified strong
  Afroasiatic model.** The specified model is the R2
  cell (k = 9, r = 1.00): an Afroasiatic affiliation
  carried by 9 of the 12 concepts, every true
  correspondence detectable by the frozen rule. The
  model is **excluded** iff P(S ≤ 1) < 0.05 in that
  cell — the filed observation S_obs = 1 would then
  be a result the model produces less than 5% of the
  time. The neighbouring cells (k = 9 at r = 0.75;
  k = 12 at r = 1.00 and 0.75) are reported beside the
  answer, so the exclusion's dependence on the
  specified strength is on the record. Exclusion is a
  statement about the specified model, not about
  Afroasiatic affiliation at any strength.
- **Question B — compatibility of a specified
  moderate NES model.** The specified model is the R1
  cell (k = 6, r = 0.75): a Northern East Sudanic
  affiliation carried by 6 of the 12 concepts, three
  quarters of its true correspondences detectable.
  The model is **compatible** — not excluded — iff
  P(S ≤ 4) ≥ 0.05 in that cell: the filed observation
  S_obs = 4 is then a result the model produces at
  least 5% of the time. The neighbouring cells
  (k = 6 at r = 1.00 and r = 0.50; k = 3 and k = 9 at
  r = 0.75) are reported beside the answer.
  Compatibility is **non-exclusion, never
  affiliation**: a compatible moderate model is one
  the frozen test cannot rule out, and this audit
  supplies no positive evidence for it.

**Citation rule (registered).** Until this audit's
execution lands, the binomial θ bounds of OD-15 are
cited only as model-conditional. After it lands, the
audit's native figures are the operating
characteristics of record for the frozen test, and
the binomial figures remain what the Round D
annotation says they are: calculations under the
homogeneous-binomial model.

## 7. Falsifiers and what the audit may claim

The audit measures a test, not a language. Its
outcome record may state: the frozen test's P(pass)
and P(S ≤ S_obs) at each grid cell; the two answers
of §6 in their own terms; and the verdict on what
the frozen test could and could not have detected,
in those terms. It may not state: any affiliation
verdict (Stage 4.2's UNDECIDABLE AT THIS POWER stands
exactly as filed); any new bar, threshold, or MDE as
a program figure (a native MDE read off the grid is
reported as a grid reading, at the grid's resolution,
not adopted as a replacement bar); or any claim about
a model the grid does not contain.

## 8. Kill criteria

- **KC-1 (machinery reproduction failure).** If the
  §6 reproduction gate fails — the frozen machinery
  on the real pools does not return the filed S and
  p exactly — the audit does not run. The outcome is
  filed as killed under KC-1 with the mismatched
  values, and the defect is reported as a defect in
  the frozen machinery or its custody, not repaired
  under this spec.
- **KC-2 (inexpressible cell).** If any registered
  cell cannot be expressed through §3's injection —
  a scored concept with no Meroitic vocabulary form
  to construct from, a realised form the frozen
  `match()` does not score, or an unrealised form
  that cannot be made non-matching from the
  registered replacement list — the audit stops and
  files the outcome as killed under KC-2, naming the
  cell and the concept. An inexpressible cell is a
  finding about the machinery, never a redesign to
  improvise mid-flight.
- **KC-3 (pin mismatch).** If the custody forms.csv
  or the gold lexicon hash differs from §2's pins at
  execution, the audit does not run; the mismatch is
  reported and the pins are re-established by
  amendment before any replicate.
- **KC-4 (replicate shortfall).** If any cell
  completes fewer than 500 replicates, that cell is
  reported as not run, and a question whose specified
  cell is not run is filed as unanswered. No answer
  is read off a partial cell.

## 9. Sequencing and closure

- **Registration landing (this PR).** The package
  (spec.md, claims.md, plan.md, tasks.md,
  test-cases.md, aee-claims.json), the AEE assessment,
  the TC-119 checks executed over the package and the
  pins, the claims intake (C119-1..C119-7) and the
  full registration cascade, the history-ledger entry.
- **Execution landing (a follow-up PR, exactly as
  registered, nothing redesigned mid-flight).** The
  reproduction gate, the grid run on tower-compute,
  the per-replicate outcome file, the outcome record
  with per-cell results and the two answers in their
  own terms, and the history-ledger completion.
- **Closure.** The study closes when its outcome
  record is filed under §6's frame. A killed filing
  under §8 closes the study as killed, with the
  engaging criterion named.

## 10. Non-interference

This registration moves no standing, verdict, anchor,
tally, or bar anywhere in the program. Spec 097's
Stage 4.2 verdict (UNDECIDABLE AT THIS POWER, R3 not
displaced) stands as filed; OD-15's record is
unaltered (this audit is a new record, not an
amendment to it); no paper text changes; the sealed
validation reserve is not touched; no corpus file is
modified by the injection, which operates on in-memory
copies of the pools only.

*Registered by an AI agent (Muse, via Muse) at the
direction of Tristen Pierson, per constitution sec. VI.*
