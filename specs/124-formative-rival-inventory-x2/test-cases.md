# Spec 124 — Test Cases

**TC-124-01 (package form).** The claims bundle's ids
and order equal claims.md C124-1..C124-6; every claim
carries a falsifier and a does-not-establish line in
both files; spec.md states the objective and the
registration-only boundary, the inventory and clauses
E-1..E-7, gap G-124-1 with its closers, the
measurement basis, the competing-model test, the
self-check and validated-template rule, the reporting
duties RD-1..RD-6, the sequencing and consequence
path, the non-interference, and the kill criteria
KC-1..KC-5.

**TC-124-02 (inventory reproduction).** Re-running
records/build_inventory.py against the pinned custody
files (gold_lexicon.json SHA-256 `1215f194…4055`,
gold_morphology.json `644a148d…362d`, inscriptions.jsonl
`1e91e3a0…c4`) reproduces the filed
control-inventory-2026-12-07.json in parsed content:
368 distinct texts (335 development / 33 held); 15
counted lexical controls with pooled development 643
and pooled held 40; 8 counted formative controls with
pooled development 177 and pooled held 30; 3 tier-2
filings; 13 name template controls with pooled
development 200 and pooled held 25; 3 formula
template controls with pooled development 6 and
pooled held 0; 49 lexicon and 14 morphology
registered exclusions, every gold entry accounted
for; and the six candidates' profiles as filed
(soreyi 137/10, asoreyi 23/2, xolkete 23/1,
pxolkete 20/0, xolkte 16/2, wisi 10/0).

**TC-124-03 (estimator correctness; the F-4 answer
made executable).** The registered nearest-rank
percentile estimator, implemented as the execution
will implement it, is executed over synthetic null
distributions with known 99th percentiles: over the
integers 1..999 it returns 990 (rank ⌈0.99 × 999⌉ =
990, the 990th smallest); over a constant distribution
it returns that constant; over 1..100 it returns 99
(⌈0.99 × 100⌉). A check that merely inspects the
spec's text does not satisfy this test case: the
estimator itself runs.

**TC-124-04 (decision-point completeness; the
no-gap claim made testable).** The audit's six
findings each name a decision point an execution
could otherwise fill by choice. This check enumerates
the registered decision points — remainder basis
(F-1), reporting duties and overlap verification
(F-2), counting-form exclusion set (F-3), percentile
estimator and RNG stream (F-4), decomposition
priority order (F-5), self-check comparison set
(F-6), zero-occurrence artefact rule (F-7),
norm_form definition (F-8), validated-template rule
(F-9), bar legs, self-check applicability threshold,
smoothing basis — and verifies, for each, that
spec.md pins exactly one value or rule for it, by
reading the registration's own decision table in
records/tc124-checks.py against spec.md's text and
the inventory JSON's basis block. A decision point
found unpinned, or pinned twice with different
values, fails this test case.

**TC-124-05 (execution reproduction; execution
landing only).** Re-running the filed execution over
the amended inventory (after KC-1 clears) and the
pinned objects reproduces the filed outcome record:
templates as fitted; self-check results as filed;
per candidate, best and second rivals, penalized
margin, null percentile by the registered estimator,
and the outcome the bar produces — or the registered
insufficient-data or unvalidated-best-rival outcome;
and the outcome record's RD-1..RD-6 discharge, item
by item, complete.
