# R-2 results — Meroitic prediction-error attribution (2026-12-30)

Study R-2 (Co-scientist card 2), registered in the goal
record `coscientist-cards-dispositions-complete-2026-12-29.md`
section 6, executed under the owner commission of
2026-12-30. Execution design:
`records/r2-error-attribution-design-2026-12-30.md`.
Analysis script: `records/r2_attribution_analysis.py`
(plain python3, standard library only). Tables:
`records/r2-per-target-loto-purged-c1.csv`,
`records/r2-per-target-loto-purged-c3.csv`,
`records/r2-per-text-loto-purged-c1.csv`,
`records/r2-per-text-loto-purged-c3.csv`,
`records/r2-per-prefix-loto-purged-c1.csv`,
`records/r2-per-prefix-loto-purged-c3.csv`.

Frozen outputs only: no fitting, no new predictions. Every
figure below is arithmetic over the frozen workbook
(SHA-256 `d2ed9e80eb522423155117f09e1e8a8571c9e1ac13f72c393df8f7305bce1bb2`;
protocol pin `251961bce200bf3b115b6f2f4e962fac763fcde3ddf9e6981f48a3f8b7c1013c`;
freeze `c6da705e1a42c67604051070f91e483feaf95cfe9b0cf3380600a6b95268c561`;
input pin `0366ec67070dc58d383dc4a4b7108b03919808759c51dcd45c2cc6978258860a`;
all re-verified at execution).

## Checks

- Per-target contributions with text-macro weights
  1/(37 · n) reproduce the frozen `Macro_scores` deltas
  exactly (tolerance 1e-9) for all six policy × model
  cells, both metrics.
- Per-text means cross-check against the frozen
  `Per_text` sheet: passes for all cells.
- C2 and C3 are identical per target (both metrics, both
  policies), verifying the frozen run's statement that no
  supported three-left key was used. C3 below stands for
  C2 throughout.
- Population: 392 frozen prediction rows = 49 targets ×
  2 policies × 4 models; 37 evaluable held texts of the
  78-group fold census; 9 of the 10 frozen forward
  prefixes occur among the targets (`mStrq` has none).

## The frozen split (LOTO_PURGED, text-macro, vs same-fold B0)

| Model | Δ log loss | Δ Brier |
|---|---|---|
| C1 | +0.337421 | −0.059122 |
| C2 | +0.339524 | −0.083577 |
| C3 | +0.339524 | −0.083577 |

Every contextual model regresses on log loss and improves
on Brier against the dependence-purged folds — the split
the two claims are about.

## R2-1 — attribution of the log-loss regression

Driving subsets (smallest top-positive subset reaching
≥ 50% of the net regression), LOTO_PURGED:

| Axis | C1 | C2 / C3 |
|---|---|---|
| Prefix (equal-split) | {`li`} — +0.298415, **88.4%** | {`li`} — +0.261300, **77.0%** |
| Text | {REM 0124, REM 0112, REM 0065} — +0.204789, **60.7%** | same three texts — +0.204789, **60.3%** |
| Combined (greedy) | {`li`} — 88.4% | {`li`} — 77.0% |

The three texts (group ids `370c44f1f50c0ae2`,
`a5b85ae43a07132f`, `db72627365fdb946`) contribute
+0.068263 each: each is a single-target text whose one
target (continuations `woS`, `re`, `Sirlmroke` after the
prefix `qo`) carries per-target Δ log loss +2.5257 at
weight 1/37. The next five contributors are single-target
`li`-prefix texts at +0.057840 each (REM 0054, REM 0053,
F.O. 28, F.O. 21, B.O. 2; per-target Δ +2.1401). 25 of 49
targets (C1) / 26 of 49 (C3) contribute positively to the
regression; 11 of 49 targets match the prefix `li`.

Cap test (at most 20%): the found subsets are 1 prefix of
10 (cap 2), 3 texts of 78 held groups (cap 15), 3 texts of
37 evaluable (cap 7), 1 combined unit of 88 (cap 17).
Every axis passes under every denominator reading.

Sensitivity: the gross positive contribution mass is
0.997449 (C1) / 1.005224 (C3) against the net 0.337421 /
0.339524, so the net regression is the residue of larger
two-way flows. Against gross positive mass the same
subsets account for 29.9% / 26.0% (prefix `li`) and 20.5% /
20.4% (the three texts). The claim names the regression
itself — the text-macro log-loss regression, i.e. the net
macro delta — and on that quantity the majority condition
holds; the gross shares are filed here so the basis is on
the record.

Full prefix table (equal-split, LOTO_PURGED, C3; log-loss
contribution / Brier-improvement contribution): `li`
+0.261300 / +0.013707; `amni` +0.154324 / −0.018208; `qo`
+0.070560 / +0.058338; `teqride amni` +0.021749 /
−0.001587; `teqride` 0.000000 / 0.000000; `pelmoS`
−0.004947 / −0.001012; `apote` −0.031092 / −0.000022;
`pwrite` −0.046633 / +0.003603; `qo li` −0.085738 /
+0.028758. Both columns sum to the frozen macro deltas
(+0.339524 and +0.083577). Full per-target, per-text, and
per-prefix tables are in the filed CSVs.

**Verdict on R2-1: SUPPORTED (not falsified), for C1, C2,
and C3.** A named subset of frame classes and source texts
— the single forward prefix `li`, and independently the
three texts REM 0124, REM 0112, and REM 0065 — accounts
for a majority of the contextual predictors' text-macro
log-loss regression against the dependence-purged folds,
far inside the registered 20% cap. The falsifier is not
met on any axis or denominator reading.

## R2-2 — carriers of the two movements

Driving subsets for the Brier improvement (same rule),
LOTO_PURGED:

| Axis | C1 (improvement 0.059122) | C2 / C3 (improvement 0.083577) |
|---|---|---|
| Prefix | {`qo`} — +0.058338, **98.7%** | {`qo`} — +0.058338, **69.8%** |
| Text | {F.O. 18, F.O. 14, F.O. 15} — +0.038736, **65.5%** | {F.O. 10, F.O. 11, F.O. 8} — +0.053595, **64.1%** |
| Combined (greedy) | {`qo`} — 98.7% | {`qo`} — 69.8% |

Set comparison against the log-loss carriers (texts
{REM 0124, REM 0112, REM 0065}; prefix {`li`}): the two
movements' driving subsets are **disjoint on both axes**
(Jaccard 0.000, text axis and combined axis, all models).
Cross-shares are negative: the log-loss-carrying texts
contribute −51.9% (C1) / −36.7% (C3) of the Brier
improvement — on those texts the contextual models move
Brier the other way — and the Brier-carrying texts
contribute −26.7% (C1) / −43.1% (C3) of the log-loss
regression, i.e. they improve log loss. The carriers are
not merely different subsets; each movement's carriers
oppose the other movement.

**Verdict on R2-2: SUPPORTED (not falsified), for C1, C2,
and C3.** The Brier improvement and the log-loss
regression have different carriers. The falsifier — the
same subset drives both movements — is not met; the
subsets share no member on either axis.

## LOTO (ordinary folds; kept separate, no verdict rests on it)

Net regression is small because near-cancellation:
Δ log loss +0.048678 (C1) / +0.015666 (C3) against gross
positive mass 0.930121 / 0.937897. The single text
REM 0124 (+0.068263) alone exceeds half the small net on
the text axis; prefix `li` contributes the same absolute
+0.298415 (C1) / +0.261300 (C3) as under purging. Brier
improvement +0.094646 (C1) / +0.133067 (C3) is carried on
the text axis by {F.O. 18, F.O. 14, F.O. 15, F.O. 12}
(54.6%) for C1 and {F.O. 10, F.O. 11, F.O. 8, F.O. 6}
(53.7%) for C3, and on the prefix axis by {`qo`} (C1) and
{`qo`, `qo li`} (C3, 65.5%). Carriers of the two movements
are again disjoint. These figures are filed for the
contrast the card asked for; the claims are registered
against the dependence-purged folds and are judged there.

## Boundaries

Post-exposure development cross-validation only; nothing
here is a new prediction, a refit, or evidence about any
text outside the 49 frozen targets. No meanings or
affiliation inference follow. The outcomes are filed as
evidence for claims C097-14 (R2-1) and C097-15 (R2-2);
adjudication is a separate act and no standing is set by
this record.
