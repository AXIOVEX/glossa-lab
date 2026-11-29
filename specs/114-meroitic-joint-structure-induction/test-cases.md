# Spec 114 — Test Cases

**TC-114-01 (package form).** The claims bundle's
ids and order equal claims.md C114-1..C114-7; every
claim carries a falsifier and a does-not-establish
line in both files; spec.md states the objective,
the corpus pins, the joint design at both levels
with its priors and constants, the actual path
statistic, the fixture and null contrasts, the
complexity control, the evaluation separation, the
Q-M-1 dependence, the preflight with Spec 112's
floors carried unchanged, the relations to Specs
102, 109, and 113, the execution sequence, and the
kill criteria.

**TC-114-02 (corpus pin verification).** The
Kovetsky build's commit and inscriptions source
hash, the gold morphology hash, and the Otten
corpus pin recompute to the values spec.md §2
registers, from the custody objects themselves,
before any other test case runs (the harness's
`pins` subcommand).

**TC-114-03 (ground-truth byte-identity).** The
ground-truth sets extracted by the harness's
`extract` subcommand recompute byte-identically to
Spec 112's filed sets (1,719 forms, file SHA-256
`a9e30b54a6f477683e9ac9dc352b7c51390803b536fbbb91a3b2620f67a0149a`).

**TC-114-04 (fixture proofs).** The fixture proofs
of spec.md §4 run at the execution freeze, before
the preflight, over the registered fixtures: the
gated proofs (a) one-span top-1 rate at most 5% on
both form fixtures, (b) the planted segmentation
outscoring the all-single-character parse on at
least 95% of the easy fixture's planted forms,
(c) median boundary F1 at least 0.80 on both form
fixtures, (d) median boundary F1 at least 0.80 on
the ambiguous fixture's suffixed forms, and
(e) the path contrasts at their registered rates —
all pass; the filed contrasts (the bare-form
isolation rates for both arms, the P-3 fixture
analogue, and the ablation arm's fixture figures)
are present in the filed output. Any gated failure
closes the study at the fixture gate without a
preflight run.

**TC-114-05 (two-implementation agreement).** The
preflight figures (P-1 median boundary F1 with its
per-form agreements, P-2 match rate, name-slot
variance rank, and slot yield ratio inputs, P-3
precision and both shuffle ratios) are recomputed
by an independent implementation
(records/execution-verify.py) from the filed
outputs and agree exactly (rational figures) or to
the carried tolerance (entropies).

**TC-114-06 (induction gating).** The harness's
`induce` subcommand refuses to run without a filed
full-pass preflight verdict, and the study's record
tree contains no corpus-output file before that
verdict; the check runs over the tree at the
execution freeze and again at any corpus run.
