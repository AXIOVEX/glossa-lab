# R-2 claims registration — Spec 097 (2026-12-30)

Registration of the two claims of study R-2 (the Meroitic
prediction-error attribution, Co-scientist card 2) into the
AEE claims ledger as draft claims, through the sanctioned
further-bundle route (the Phase C2 pattern of Spec 102, PR
#939; instanced for study R-1 by PR #952): a new bundle
file, `claims-r2.json` in this spec's folder; the intaken
bundle `aee-claims.json` is not amended.

Owner basis: the R-2 execution commission of 2026-12-30
(the owner's "Do all the items we can do now", 2026-12-30
07:45 EST), following the unblocking retrieval of the
Round D frozen outputs into Spec 097 custody.
Registration of record: the goal record
`coscientist-cards-dispositions-complete-2026-12-29.md` §6.
Execution: design
`records/r2-error-attribution-design-2026-12-30.md`
(design of record stated in the goal blocked record of
2026-12-30 before the execution ran), results
`records/r2-error-attribution-results-2026-12-30.md`,
tables `records/r2-per-*-loto-purged-c1.csv` and
`records/r2-per-*-loto-purged-c3.csv`, script
`records/r2_attribution_analysis.py`.

- **C097-14** — registered claim R2-1: the contextual
  predictors' text-macro log-loss regression against the
  dependence-purged folds is attributable: a named subset
  of frame classes and source texts accounts for a
  majority of it. Falsifier as registered. Executed
  outcome filed as evidence (regression +0.337421 C1 /
  +0.339524 C2/C3 under LOTO_PURGED; the prefix `li`
  accounts for 88.4% / 77.0%; the texts REM 0124,
  REM 0112, REM 0065 for 60.7% / 60.3%; both subsets far
  inside the 20% cap on every denominator reading): the
  claim stands **not falsified** on the executed test. No
  standing is set by this registration; adjudication is a
  separate act.
- **C097-15** — registered claim R2-2: the Brier
  improvement and the log-loss regression have different
  carriers. Falsifier as registered. Executed outcome
  filed as evidence (Brier improvement carried by the
  prefix `qo` and F.O. texts; log-loss regression carried
  by the prefix `li` and REM texts; driving subsets
  disjoint on both axes, Jaccard 0.000, cross-shares
  negative): the claim stands **not falsified** on the
  executed test. No standing is set by this registration;
  adjudication is a separate act.

Test case TC-097-R2-01 (in `test-cases.md`) carries the
reproduction check for the filed outcome. The intake and
gate cascade for this registration is recorded in
`records/r2-intake-cascade-2026-12-30.md`.
