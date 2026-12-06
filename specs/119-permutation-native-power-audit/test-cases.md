# Spec 119 — Test Cases

**TC-119-01 (package form).** The claims bundle's ids
and order equal claims.md C119-1..C119-7; every claim
carries a falsifier and a does-not-establish line in
both files; spec.md states the question and the M-10
ground, the frozen machinery and pins, the (k, r)
parameterisation with injection through the matching
machinery and never into the statistic, the grid and
its derivation, the replicate protocol with derived
seeds, the outputs, the reproduction gate, the
two-question decision frame with the model-conditional
citation rule, the claim discipline, the kill
criteria, the sequencing, and the non-interference.

**TC-119-02 (machinery and pins form).** spec.md pins
the pipeline of record at SHA-256 2320efb2…, the gold
lexicon at a7d0b0a9…, and custody forms.csv at
4ee30b77…; states the 12 scored concepts, the two
pools with their form counts (374 and 496, each over
100 concepts), the statistic and the permutation
design (all-100-concept shuffle scope stated), the
unmoved bar (p < 0.01 AND S ≥ 5), and the filed
observations (R1 S = 4, p = 0.032596740325967405;
R2 S = 1, p = 0.824017598240176). On tower-compute,
the custody files hash to the stated pins.

**TC-119-03 (injection construction).** Run on
tower-compute against the frozen machinery imported
from the pipeline of record: for every one of the 12
scored concepts, in each pool, the realised
construction of §3 produces a form the frozen
`match()` scores against that concept's first
Meroitic vocabulary form, and the unrealised
construction produces a form the frozen `match()`
scores against no Meroitic form of that concept; the
uninjected pools reproduce the filed S values (4 and
1) under `gloss_score()`. Payload verdict = exit code.

**TC-119-04 (grid and decision-frame form).** spec.md
and the registration together state, with no gap an
execution could fill by choice: the grid (2 pools ×
k ∈ {0, 3, 6, 9, 12} × r ∈ {0.50, 0.75, 1.00}, 30
cells, 500 replicates per cell) and its derivation
from n = 12 and the filed S values; the seed formula
of §5; the frozen B = 10,000 per replicate; the
per-cell outputs (P(pass), P(S ≤ S_obs), the mean and
histogram of S_rep, the Monte Carlo errors, the filed
per-replicate records); the reproduction gate;
Question A's specified model (R2, k = 9, r = 1.00)
and exclusion rule (P(S ≤ 1) < 0.05); Question B's
specified model (R1, k = 6, r = 0.75) and
compatibility rule (P(S ≤ 4) ≥ 0.05), with
compatibility stated as non-exclusion, never
affiliation; the four kill criteria. At registration,
no replicate has been run and no question has been
answered.

**TC-119-05 (non-interference).** The registration
moves no standing, verdict, anchor, tally, or bar;
Spec 097's Stage 4.2 verdict and OD-15's record stand
byte-identical to their filed forms; no paper text
changes; the sealed validation reserve is not
reached; no corpus or pool file's bytes change. The
tree diff over every other spec against origin/main
is confined to the cascade surfaces named in the
registration record.
