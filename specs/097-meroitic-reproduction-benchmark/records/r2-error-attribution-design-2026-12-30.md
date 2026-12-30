# R-2 execution design — Meroitic prediction-error attribution (2026-12-30)

Study R-2 (Co-scientist card 2), registered in the goal
record `coscientist-cards-dispositions-complete-2026-12-29.md`
section 6. This design was stated in the goal record
`r2-error-attribution-2026-12-30.md` (the blocked-outcome
record of the input-location pass) before this execution
ran, and is carried into this spec's records here unchanged
in substance. The execution ran on the custody side under
this design on 2026-12-30, after the unblocking retrieval
recorded in the goal record
`r2-frozen-outputs-retrieval-2026-12-30.md`; this repo leg
files the design, the results, and the claims intake.

## Inputs (all held, pinned, re-verified at execution)

Custody root (tower):
`glossa-custody/spec097/round-d-coscientist-retrieval-2026-12-30/`

| Artifact | SHA-256 |
|---|---|
| `co-scientist-outputs/Meroitic Decipherment Round D/meroitic-frame-out-of-unit-prediction.xlsx` | `d2ed9e80eb522423155117f09e1e8a8571c9e1ac13f72c393df8f7305bce1bb2` |
| `co-scientist-outputs/Meroitic Decipherment Round D/meroitic-frame-out-of-unit-prediction.md` | `69139e07ebde6bd87a9a638f1116e84a80f805737b105d79e7bfb92e617dc5a0` |
| `frame-source-stability-analysis/prediction_protocol.md` | `251961bce200bf3b115b6f2f4e962fac763fcde3ddf9e6981f48a3f8b7c1013c` |
| `frame-source-stability-analysis/prediction_freeze.json` | `c6da705e1a42c67604051070f91e483feaf95cfe9b0cf3380600a6b95268c561` |

The protocol hash equals the registered protocol pin from
the card capture. The freeze record's `input_sha256` is the
held development-export pin
`0366ec67070dc58d383dc4a4b7108b03919808759c51dcd45c2cc6978258860a`
(input 1, held since PR #929) and its `protocol_sha256`
matches the retrieved protocol, closing the identity chain
for inputs 1–3.

## Constraint

Frozen outputs only. No new predictions, no refits, no
re-running of any model or pipeline. Every number in the
results is arithmetic over the workbook's frozen
`Predictions`, `Opportunities`, `Per_text`, and
`Macro_scores` sheets. Any step that would require a refit
is stopped and reported, never substituted.

## Accounting (as stated in the blocked record, applied verbatim)

- The regression is contextual minus B0 text-macro log
  loss, computed per fold scheme, with LOTO and
  LOTO_PURGED kept separate. The claims are judged on
  LOTO_PURGED, as registered ("against the
  dependence-purged folds"); LOTO is reported separately
  and no verdict rests on it.
- Per-target additive contributions with the protocol's
  text-macro weights: a target in a held text with n
  scored targets carries weight 1/(37 · n), 37 being the
  evaluable (nonempty) held texts of the 78-group fold
  census. Contributions must reproduce the frozen
  `Macro_scores` deltas exactly; this is a check, not a
  target.
- Models: C1, C2, C3 each against its identical-fold B0.
  (The frozen run records that no supported three-left
  key was used, so C2 and C3 are expected to coincide;
  the execution verifies this per target rather than
  assuming it.)

## Attribution axes and subset rule (R2-1)

- Text axis: contributions summed by held text.
- Prefix axis: each target's contribution split equally
  over its matching frozen forward prefixes (the card's
  own attribution convention), summed by prefix. Nine of
  the ten frozen prefixes occur among the 49 targets
  (`mStrq` has none).
- Combined axis: greedy cover over texts and prefixes; a
  selected text captures its targets' full contributions,
  a selected prefix captures the equal-split share of each
  matching target whose text is not selected.
- On each axis the driving subset is the smallest
  top-positive subset whose cumulative contribution
  reaches at least 50% of the net regression. R2-1's cap
  is evaluated under every denominator reading: at most
  20% of 78 held texts (15), of 37 evaluable texts (7),
  of 10 frozen prefixes (2), and of the 88 combined units
  (17). A sensitivity line reports the same subsets'
  shares of the gross positive contribution mass.
- Falsifier (as registered): no subset of at most 20% of
  held texts/frames accounts for at least 50% of the
  regression.

## Carrier comparison (R2-2)

Brier improvement contributions are B0 minus contextual
per target under the same weights (positive = improvement;
the frozen macro Brier deltas are negative, i.e.
improvements, for every contextual model under both
schemes). The minimal driving subsets for the Brier
improvement are computed on the same axes with the same
rule, and compared as sets with the log-loss regression
subsets; Jaccard overlap and each subset's cross-share of
the other movement are reported. Falsifier (as
registered): the same subset drives both movements in the
attribution accounting.

## Boundaries

Post-exposure development cross-validation only; the
attribution inherits that status. No meanings, no
affiliation inference, no new-source credit. The executed
outcome is filed as evidence for the two registered
claims; adjudication is a separate act and no standing is
set by this execution or its intake.
