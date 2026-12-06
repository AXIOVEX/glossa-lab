# Spec 119 — Claims

Seven claims, C119-1..C119-7, each with its falsifier
and its does-not-establish line, in the program's
claim form. All seven are intaken at registration
through the sanctioned importer (spec.md, tasks T005)
from aee-claims.json. Intake sets no standing. The
claims are the program's design and discipline
claims — that the audit as filed is the audit the
registration specifies, that its machinery and pins
are the frozen ones, that its injection acts through
the matching machinery and never on the statistic,
and that its two questions are answered in their own
terms — not claims that any model is excluded or
compatible, which only the execution can file.

**C119-1 — The program as filed is the program the
registration specifies.** The objective of spec.md
§1, the frozen machinery and pins of §2, the (k, r)
injection parameterisation of §3, the grid of §4,
the replicate protocol of §5, the reproduction gate
and decision frame of §6, the claim discipline of
§7, the kill criteria of §8, the sequencing of §9,
and the non-interference of §10 are the
Permutation-Native Power Audit of this spec, and no
work under it runs under any other design.

*Falsifier:* work executed under a design other than
its registration; a replicate run off the registered
grid, seeds, or protocol; an outcome filed that is
not the mechanical consequence of a registered act
over its filed pins.

*Does not establish:* that any cell will return any
particular value, or that either question will be
answered either way.

**C119-2 — The machinery and the pins are the frozen
ones.** The audit runs Spec 097's Stage 4.2 vocabulary
test exactly as frozen in freeze v2 §4: the 182-form
vocabulary from the gold lexicon at SHA-256
`a7d0b0a9ea0ce0a0bdc6648025bf3661126073df252750cb72109b09b87fbb99`,
the 12 scored concepts (12, 15, 16, 17, 21, 46, 55,
62, 70, 72, 75, 97), the ASJP comparator pools from
custody forms.csv at SHA-256
`4ee30b771a2cba59e7e904587f7f60dc3d823824a7b9aae9dd6f73a960139321`
(R1 NES 374 forms, R2 Afroasiatic 496 forms, each
over 100 concepts), the skeleton match rule, the
statistic S, and `perm_p` at B = 10,000 shuffling
across all 100 pool concepts, imported unchanged
from the published pipeline of record (SHA-256
`2320efb2fc79cf2fd976ebf24310555bb38c0661ae9674c8ac51add8823843fb`);
the bar is p < 0.01 AND S ≥ 5, unmoved.

*Falsifier:* the execution importing any other
implementation of the vocabulary builder, the pool
extractor, the statistic, or the permutation test;
a pin failing to verify at execution; a bar other
than p < 0.01 AND S ≥ 5 applied to any replicate.

*Does not establish:* that the frozen test is a good
test — measuring what it can detect is the audit's
whole object.

**C119-3 — Injection acts through the matching
machinery, never on the statistic.** Every synthetic
world is built by adding exactly one synthetic
comparator form per designated concept to an
in-memory copy of the real pool (a realised
correspondence's form constructed so the frozen
`match()` scores it against that concept's Meroitic
form; an unrealised correspondence's form verified
non-matching against every Meroitic form of that
concept), and S and p are then whatever the frozen
`gloss_score()` and `perm_p()` return over the
injected pool. No code path sets, offsets, or
adjusts S.

*Falsifier:* an injected pool differing from the
real pool by anything other than the k added forms;
a realised form the frozen `match()` does not score;
an unrealised form it does; any execution code that
writes to S other than through `gloss_score()`.

*Does not establish:* that the constructed forms are
plausible historical forms — they are instruments
for measuring the test, not linguistic proposals.

**C119-4 — The grid, the replicates, and the seeds
are frozen.** The grid is 2 pools × k ∈ {0, 3, 6, 9,
12} × r ∈ {0.50, 0.75, 1.00} = 30 cells, 500
replicates per cell, with per-replicate seeds
derived by §5's formula (injection seed
119000000 + π·1000000 + c·1000 + j; perm seed
219000000 + π·1000000 + c·1000 + j) and the frozen
B = 10,000 in every `perm_p` call.

*Falsifier:* a cell run at any other (k, r), a cell
filed on fewer than 500 replicates without the
KC-4 not-run filing, a seed used that §5's formula
does not produce, or a `perm_p` call at any other B.

*Does not establish:* that 500 replicates settle a
proportion beyond its stated Monte Carlo error
(at most ≈ 0.022), which the outcome record carries
beside every estimate.

**C119-5 — The outputs are read from the
permutation distribution directly.** Per cell, the
filed outputs are P(pass) and P(S ≤ S_obs) as
fractions of the cell's own 500 replicates (pass
under the frozen bar; S_rep against the pool's filed
S_obs, 4 for R1 and 1 for R2), with the mean and the
full histogram of S_rep and every replicate's
(S_rep, p_rep, pass_rep) filed machine-readably. No
fitted law — binomial or other — enters any filed
figure.

*Falsifier:* a filed cell figure that does not
recompute from the filed replicates; a figure
derived from a binomial or other surrogate law
presented as a cell result.

*Does not establish:* the operating characteristics
of any test other than the frozen one, or of this
test off the registered grid.

**C119-6 — The two questions are answered in their
own terms.** Question A asks whether the specified
strong Afroasiatic model (R2, k = 9, r = 1.00) is
excluded, exclusion iff P(S ≤ 1) < 0.05 in that
cell, a statement about the specified model only.
Question B asks whether the specified moderate NES
model (R1, k = 6, r = 0.75) is compatible,
compatibility iff P(S ≤ 4) ≥ 0.05 in that cell, and
compatibility is non-exclusion, never affiliation.
Until the execution lands, the binomial θ bounds of
OD-15 are cited only as model-conditional.

*Falsifier:* an outcome record answering either
question from any other cell, at any other level,
or in any other terms; a compatibility answer
stated as evidence for affiliation; a binomial θ
bound cited without its model condition while this
audit is unlanded.

*Does not establish:* any affiliation verdict —
Spec 097's Stage 4.2 UNDECIDABLE AT THIS POWER
stands as filed whatever the answers are.

**C119-7 — Non-interference.** This registration
moves no standing, verdict, anchor, tally, or bar
anywhere in the program: Stage 4.2's verdict stands
as filed, OD-15's record is unaltered, no paper text
changes, the sealed validation reserve is not
touched, and no corpus file is modified (the
injection operates on in-memory pool copies only).

*Falsifier:* a diff attributable to this registration
in any other spec's standings, records of outcome, or
frozen objects, beyond the cascade surfaces the
registration record names (the claims ledger, the
canonical pin, the settling run store, the generated
layers, and the census pins); a corpus or pool file
whose bytes change under colour of this study.

*Does not establish:* that the program's other
standings are correct — only that this registration
does not move them.
