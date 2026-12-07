# Spec 119 — Execution Outcome Record (2026-12-07)

**Execution landing under T009, exactly as registered
(registration landed 2026-12-05, PR #897, merge
`e0d94498`). Nothing was redesigned mid-flight. The
grid ran on tower-compute on 2026-12-07; the
reproduction gate, the construction preflight, the
per-cell figures, and the two answers below are the
audit's outcome under §6's frame. The study closes
under §9 on the filing of this record.**

## 1. Gates before any replicate (KC-1 / KC-3 / KC-2)

- **Pins verified.** The pipeline of record
  (`pipeline-v2.py`, SHA-256
  `2320efb2fc79cf2fd976ebf24310555bb38c0661ae9674c8ac51add8823843fb`),
  the custody forms.csv (SHA-256
  `4ee30b771a2cba59e7e904587f7f60dc3d823824a7b9aae9dd6f73a960139321`,
  the Spec 097 custody file), and the freeze-v2 gold
  lexicon (SHA-256
  `a7d0b0a9ea0ce0a0bdc6648025bf3661126073df252750cb72109b09b87fbb99`)
  all verify at their registered values. KC-3 does
  not engage.
- **Reproduction gate passed exactly.** The frozen
  machinery on the real, uninjected pools at the
  frozen seed 20261120 returns R1 S = 4,
  p = 0.032596740325967405 and R2 S = 1,
  p = 0.824017598240176 — the filed Stage 4.2 values,
  byte for byte. KC-1 does not engage. The gate was
  run before the grid in the executing session and
  re-run at landing (driver `gate` mode, 11.3 s):
  GATE PASS, the same values.
- **Construction preflight (TC-119-03).** The
  injection construction verifies for all 12 scored
  concepts in both pools: every realised form is
  scored by the frozen `match()` against its
  concept's Meroitic form, and every unrealised form
  is scored against none. No cell is inexpressible.
  KC-2 does not engage.
- **Replicate completeness.** All 30 cells completed
  their 500 registered replicates (15,000 replicates
  in total, each filed with its (S_rep, p_rep,
  pass_rep) and its derived seeds in
  `records/execution-2026-12-07/`). KC-4 does not
  engage: no question is read off a partial cell.

Execution provenance: the delegated WS-3 worker of
the morning commission of 2026-12-07 stopped at an
execution-risk hold on its clone; the execution was
therefore run by the main session under the owner's
clearance of 2026-12-07 (02:47 ET, extended to WS-3),
the Leg B pattern. Driver of record:
`records/execution-driver-2026-12-07.py`, importing
the frozen pipeline's `build_vocab()`, `asjp_forms()`,
`gloss_score()`, and `perm_p()` unchanged; seeds
derived per §5 in every replicate.

## 2. Per-cell results

P(pass) is the fraction of the cell's 500 replicates
with p_rep < 0.01 AND S_rep ≥ 5 (the frozen bar,
unmoved). P(S ≤ S_obs) is the fraction with
S_rep ≤ the pool's filed observation (R1: 4; R2: 1).
Monte Carlo standard errors are stated beside every
proportion (registered bound: at most ≈ 0.022 at
n = 500). The full S_rep histogram of every cell is
filed in `records/execution-2026-12-07/cell-summary.json`;
every figure below recomputes from the filed
replicates (the three decision cells were
independently recomputed from the JSONL at landing
and agree exactly).

### R1 — NES pool (S_obs = 4)

| cell | k | r | P(pass) | MCSE | P(S ≤ 4) | MCSE | mean S |
|---|---|---|---|---|---|---|---|
| 0 | 0 | 0.50 | 0.000 | 0.0000 | 1.000 | 0.0000 | 4.000 |
| 1 | 0 | 0.75 | 0.000 | 0.0000 | 1.000 | 0.0000 | 4.000 |
| 2 | 0 | 1.00 | 0.000 | 0.0000 | 1.000 | 0.0000 | 4.000 |
| 3 | 3 | 0.50 | 0.712 | 0.0203 | 0.288 | 0.0203 | 5.004 |
| 4 | 3 | 0.75 | 0.894 | 0.0138 | 0.106 | 0.0138 | 5.492 |
| 5 | 3 | 1.00 | 0.984 | 0.0056 | 0.016 | 0.0056 | 6.064 |
| 6 | 6 | 0.50 | 0.922 | 0.0120 | 0.078 | 0.0120 | 6.038 |
| 7 | 6 | 0.75 | 0.986 | 0.0053 | 0.012 | 0.0049 | 7.076 |
| 8 | 6 | 1.00 | 1.000 | 0.0000 | 0.000 | 0.0000 | 7.968 |
| 9 | 9 | 0.50 | 0.954 | 0.0094 | 0.024 | 0.0068 | 7.022 |
| 10 | 9 | 0.75 | 0.996 | 0.0028 | 0.002 | 0.0020 | 8.522 |
| 11 | 9 | 1.00 | 1.000 | 0.0000 | 0.000 | 0.0000 | 9.990 |
| 12 | 12 | 0.50 | 0.978 | 0.0066 | 0.002 | 0.0020 | 8.004 |
| 13 | 12 | 0.75 | 1.000 | 0.0000 | 0.000 | 0.0000 | 10.038 |
| 14 | 12 | 1.00 | 1.000 | 0.0000 | 0.000 | 0.0000 | 12.000 |

### R2 — Afroasiatic pool (S_obs = 1)

| cell | k | r | P(pass) | MCSE | P(S ≤ 1) | MCSE | mean S |
|---|---|---|---|---|---|---|---|
| 0 | 0 | 0.50 | 0.000 | 0.0000 | 1.000 | 0.0000 | 1.000 |
| 1 | 0 | 0.75 | 0.000 | 0.0000 | 1.000 | 0.0000 | 1.000 |
| 2 | 0 | 1.00 | 0.000 | 0.0000 | 1.000 | 0.0000 | 1.000 |
| 3 | 3 | 0.50 | 0.000 | 0.0000 | 0.128 | 0.0149 | 2.374 |
| 4 | 3 | 0.75 | 0.000 | 0.0000 | 0.022 | 0.0066 | 3.068 |
| 5 | 3 | 1.00 | 0.000 | 0.0000 | 0.000 | 0.0000 | 3.728 |
| 6 | 6 | 0.50 | 0.302 | 0.0205 | 0.026 | 0.0071 | 3.840 |
| 7 | 6 | 0.75 | 0.730 | 0.0199 | 0.000 | 0.0000 | 5.140 |
| 8 | 6 | 1.00 | 1.000 | 0.0000 | 0.000 | 0.0000 | 6.536 |
| 9 | 9 | 0.50 | 0.684 | 0.0208 | 0.000 | 0.0000 | 5.148 |
| 10 | 9 | 0.75 | 0.982 | 0.0059 | 0.000 | 0.0000 | 7.232 |
| 11 | 9 | 1.00 | 1.000 | 0.0000 | 0.000 | 0.0000 | 9.268 |
| 12 | 12 | 0.50 | 0.858 | 0.0156 | 0.000 | 0.0000 | 6.472 |
| 13 | 12 | 0.75 | 1.000 | 0.0000 | 0.000 | 0.0000 | 9.240 |
| 14 | 12 | 1.00 | 1.000 | 0.0000 | 0.000 | 0.0000 | 12.000 |

## 3. Question A — exclusion of the specified strong Afroasiatic model

The specified model is the R2 cell (k = 9, r = 1.00):
an Afroasiatic affiliation carried by 9 of the 12
concepts, every true correspondence detectable by
the frozen rule. The model is excluded iff
P(S ≤ 1) < 0.05 in that cell.

**Answer: the specified model is excluded.**
P(S ≤ 1) = 0.000 in cell R2-11: 0 of its 500
replicates returned a statistic at or below the
filed observation S_obs = 1. The observation is a
result the specified model produces less than 5% of
the time — in this grid, never.

The neighbouring cells registered beside the answer
show the exclusion does not depend on the exact
strength chosen: k = 9 at r = 0.75 gives
P(S ≤ 1) = 0.000 (0 of 500); k = 12 at r = 1.00
gives 0.000; k = 12 at r = 0.75 gives 0.000. The
exclusion reaches down the grid to k = 3 at
r = 1.00 (0.000) and k = 3 at r = 0.75 (0.022), and
stops at k = 3, r = 0.50, where P(S ≤ 1) = 0.128:
a model that weak is not excluded by this test.

This exclusion is a statement about the specified
model (and the neighbouring models named), not
about Afroasiatic affiliation at any strength. It
is not an affiliation verdict in either direction,
and it does not touch Spec 097 Stage 4.2's filed
verdict, which stands exactly as filed.

## 4. Question B — compatibility of the specified moderate NES model

The specified model is the R1 cell (k = 6, r = 0.75):
a Northern East Sudanic affiliation carried by 6 of
the 12 concepts, three quarters of its true
correspondences detectable. The model is compatible —
not excluded — iff P(S ≤ 4) ≥ 0.05 in that cell.

**Answer: the specified model is not compatible.**
P(S ≤ 4) = 0.012 in cell R1-7 (6 of 500 replicates;
MCSE 0.0049), below the registered 0.05 level. The
filed observation S_obs = 4 is a result the
specified moderate model produces only 1.2% of the
time, so the model is excluded at the registered
consistency level, in the same model-bounded sense
as Question A.

The neighbouring cells registered beside the answer:
k = 6 at r = 1.00 gives P(S ≤ 4) = 0.000 (not
compatible); k = 9 at r = 0.75 gives 0.002 (not
compatible); k = 6 at r = 0.50 gives 0.078
(compatible — not excluded); k = 3 at r = 0.75 gives
0.106 (compatible — not excluded). Compatibility
survives only at the weaker settings. Where a model
is compatible, that is non-exclusion, never
affiliation: this audit supplies no positive evidence
for any NES model, and no answer here is an
affiliation verdict. Stage 4.2's UNDECIDABLE AT
THIS POWER stands exactly as filed.

## 5. What the frozen test could and could not have detected

Read off the grid, at the grid's resolution; these
are grid readings, not adopted program figures and
not a replacement bar (§7).

- **Could have detected.** In the R1 pool the test
  passes with probability 0.986 at the specified
  moderate strength (k = 6, r = 0.75) and at or
  above 0.95 for every cell at k ≥ 6 with r ≥ 0.75,
  and at k = 9, r = 0.50 (0.954). In the R2 pool it
  passes with probability 1.000 at (k = 6, r = 1.00),
  (k = 9, r = 1.00), (k = 12, r = 0.75) and
  (k = 12, r = 1.00), and 0.982 at (k = 9, r = 0.75).
  Had either pool carried correspondences at those
  strengths, the filed test would very likely have
  passed — and it did not pass.
- **Could not have detected.** In the R2 pool the
  pass probability is 0.000 at every k = 3 cell and
  only 0.302 at (k = 6, r = 0.50): a sparse or weakly
  detectable Afroasiatic signal is below this test's
  reach, and the filed R2 observation excludes only
  the models §3 names. In the R1 pool a k = 3 signal
  at r = 0.50 passes only 0.712 of the time and
  remains compatible with the observation (0.288);
  the test cannot rule a signal that size out.
- **The null cells.** At k = 0 the injection adds
  no form, and S_rep equals S_obs in all 500
  replicates of each pool (R1 mean S = 4.000; R2
  mean S = 1.000), with P(pass) = 0.000 throughout:
  on the pools as filed, the statistic itself sits
  below the bar's S ≥ 5 conjunct, so the filed test
  could not have passed on these pools under any
  permutation draw. The audit's k = 0 cells are
  that structural fact measured natively, as
  registered.

## 6. The binomial θ bounds, after this landing

Under §6's citation rule, the position is now: this
audit's native figures (§2) are the operating
characteristics of record for the frozen Stage 4.2
test. OD-15's binomial θ bounds remain what the
Round D annotation says they are — calculations
under the homogeneous-binomial model, cited only as
model-conditional. No binomial figure enters any
figure in §2. For the record, the native grid stands
against the binomial frame's rows cell by cell as
registered (§4): where OD-15's frame put the R2
exclusion boundary at θ ≈ 0.25 at d = 1.0, the
native machinery at k = 3 (θ = 0.25), r = 1.00
returns P(S ≤ 1) = 0.000, and at r = 0.50 returns
0.128 — the native boundary in the R2 pool runs
between those two strengths, a statement about the
machinery that no surrogate law is needed to make.

## 7. Non-interference and closure

This execution moves no standing, verdict, anchor,
tally, or bar anywhere in the program (C119-7).
Spec 097 Stage 4.2's verdict (UNDECIDABLE AT THIS
POWER, R3 not displaced) stands exactly as filed;
OD-15's record is unaltered; no paper text changes;
the sealed validation reserve was not touched; no
corpus file was modified — the injection operated on
in-memory copies of the pools only. The execution
intakes no claims and changes no ledger row;
C119-1..C119-7 stand as intaken at registration.

The study closes under §9 on this filing: the
reproduction gate passed, the grid ran complete,
and both registered questions are answered in their
own terms — Question A, the specified strong
Afroasiatic model is excluded; Question B, the
specified moderate NES model is not compatible.
Neither answer is an affiliation verdict.

*Executed by an AI agent (Muse, via Muse) at the
direction of Tristen Pierson, per constitution
sec. VI.*
