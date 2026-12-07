# Spec 126 — Test Cases

**TC-126-01 (package form).** The claims bundle's
ids and order equal claims.md C126-1..C126-7; every
claim carries a falsifier and a does-not-establish
line in both files; spec.md states the objective and
the commission (the owner's commission of 2026-12-07
as the new commission C114-5 requires), the corpus
pins and seal discipline, the design at both levels
with its priors and constants, the partial and
slot constructions, the numerical target and its
license, the complexity control, the evaluation
separation, the Q-M-1 dependence, the fixture
proofs, the P-0 control with its construction and
floors, the preflight with Spec 112's floors carried
unchanged, the relations to Specs 102, 109, and
113, the execution sequence, and the kill criteria.

**TC-126-02 (corpus pins and ground-truth
re-extraction).** The inscriptions source hash, the
gold morphology hash (post-audit pin), the Otten
corpus pin, the join artifact pins, and the Latin
control hash recompute to the values spec.md §2
registers, from the custody objects themselves,
before any other execution test case runs (the
harness's `pins` subcommand). The ground-truth sets
extracted by the harness's `extract` subcommand at
the execution freeze are compared against Spec
112's filed sets (1,719 forms, file SHA-256
`a9e30b54a6f477683e9ac9dc352b7c51390803b536fbbb91a3b2620f67a0149a`):
the delta is computed form by form and stated in
the freeze record with its cause before the
preflight runs (the delta of record, measured at
drafting: 1,917 forms, 465 added, 267 removed, 141
changed, caused by the post-audit corpus_form
corrections of spec.md §2; the re-extracted set is
the preflight's reference, and the floors are
unchanged).

**TC-126-03 (design and gate form).** spec.md and
the registration together state, with no gap an
execution could fill by choice: the three excluded
statistic families named as excluded; every design
constant of §3 (α, q, smoothing, sweeps, burn-in,
the 0.5 filing threshold, the clustering threshold
and order, the FILLER share, the merge rule, every
seed); the P-0 control's profiling procedure, its
registered Latin ending list, its labeled-form
rule, and its floors; the carried P-1/P-2/P-3
floors at Spec 112's values; the gate order
(fixtures, then P-0, then the preflight, then the
induction); and kill criteria KC-1..KC-6. At
registration, nothing has been executed and no
output has been scored.

**TC-126-04 (fixture proofs; execution).** The
fixture proofs of spec.md §4 run at the execution
freeze, before P-0, over the carried fixtures: the
gated proofs (a) one-part filed-segmentation rate
at most 5% on both form fixtures, (b) median
boundary F1 at least 0.80 on both form fixtures,
(c) median boundary F1 at least 0.80 on the
ambiguous fixture's suffixed forms — all pass; the
filed measurements (the bare-form isolation rate
and the hard-fixture P-3 analogue with its shuffle
legs) are present in the filed output. Any gated
failure closes the study at the fixture gate
without a control or preflight run.

**TC-126-05 (two-implementation agreement;
execution).** The P-0 figures (median boundary F1
with its per-form agreements, partial precision and
shuffle ratio, the numeral-class measurement) and
the preflight figures (P-1 median boundary F1 with
its per-form agreements, P-2 match rate, name-slot
variance rank, and slot-yield inputs, P-3 precision
and both shuffle ratios) are recomputed by an
independent implementation
(records/execution-verify.py) from the filed
outputs and agree exactly (rational figures) or to
the carried tolerance (entropies).

**TC-126-06 (induction gating; execution).** The
harness's `induce` subcommand refuses to run
without a filed full-pass preflight verdict (with
P-0 passed in the same record chain), and the
study's record tree contains no corpus-output file
before that verdict; the check runs over the tree
at the execution freeze and again at any corpus
run.
