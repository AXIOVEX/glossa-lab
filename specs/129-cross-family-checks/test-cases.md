# Spec 129 — Test Cases

**TC-129-01 (package form).** The claims bundle's
ids and order equal claims.md C129-1..C129-7; every
claim carries a falsifier and a does-not-establish
line in both files; spec.md states the objective and
the registration-only boundary, the objects and pins
with the quarantine state and the family supply
asymmetry, the priors and their derivation rule,
rules Q, A, L, B, and N, methods M-1, M-2, and M-3
with both directions of each, the preflights
PF-0..PF-3, the thresholds TH-1..TH-6, the
sequencing and closure, the non-interference, and
the kill criteria KC-1..KC-7.

**TC-129-02 (object pin and quarantine
reproduction).** Recomputing SHA-256 over the
custody objects named in spec.md §2 reproduces
every filed pin: the gold lexicon
`1215f194be37d3c03c22638a0710e55f4e5d80bc306b6fbd61b42ea7cc0c4055`,
on which the freeze rule (entries rated *certain*
whose apparatus cites Rilly 2016 or Rilly & de Voogt
2012) returns exactly the 40 anchors; the corpus
`1e91e3a0c52626482bc4015b597df862e7818602dab48a7e870240ab2e567bc4`;
the four pool files at their §2 pins, parsing to
141 entries in total with exactly 55 `quarantine:
true` flags (all 50 contact entries; 5 comparative
entries) and exactly 86 unquarantined comparative
entries over exactly the 9 anchors abr, asr, ato,
kdi, ked, l-, mlo, qo, st, with apedemk and kdite
carrying no unquarantined entry; the pipeline
`2320efb2fc79cf2fd976ebf24310555bb38c0661ae9674c8ac51add8823843fb`;
and the Spec 119 grid
`b9bfe8788a8abab9e9a8d77e65fc71f4d621ac299702850d971c0e7cd4bdb381`.

**TC-129-03 (prior derivation reproduction).**
Re-deriving the §3 bounds from the pinned
cell-summary.json by the registered rule — over each
pool's cells with k ≥ 3, a cell not excluded iff its
filed P(S ≤ S_obs) ≥ 0.05 (S_obs = 4 for R1, 1 for
R2), the bound the largest k·r over the not-excluded
cells — returns exactly NES 3.0 and Afroasiatic 1.5.
A check that merely inspects the spec's text does
not satisfy this test case: the derivation runs over
the pinned grid.

**TC-129-04 (decision-point completeness).** The
registered decision points — populations per method;
the concept-to-anchor mapping rule; the three
statistics' definitions; the three null
constructions; B = 999; the nearest-rank estimator
(the 990th smallest); Δ ≥ 0.05 and its normalization;
the three RNG streams and their consumption order;
the population floors; the attribution rule and the
ambiguity rule; the propagation rule and its
adjacent-supply leg; the disagreement numbering and
filing rule; the prior-consistency rule; the
asymmetry rule's binding on outcome wording — are
enumerated in the decision table inside
records/tc129-checks.py, and each is verified pinned
exactly once in spec.md, by reading the table against
the spec's text. A decision point found unpinned, or
pinned twice with different values, fails this test
case.

**TC-129-05 (execution reproduction; execution
landing only).** Re-running the filed execution
script over the pinned objects of spec.md §2
reproduces the filed execution results JSON in
parsed content exactly: the preflight outputs, the
per-family hit maps and concentration statistics
with their null summaries, the propagation results,
the entry hit rate with its null summary, the
per-anchor and per-language profiles, the
attribution table and ambiguity tally, the class and
stratum statistics with their null summaries, and
the disagreement register — and the outcome record's
every figure is the mechanical reading of that JSON
under the §9 bars.
