# Spec 120 — Execution outcome (2026-12-04)

The X2 competing-model test of spec.md §4, executed
exactly as registered, on tower-compute (run directory
`~/.syncyard/worktrees/glossa/spec120-run/`, execution
script `records/execution-2026-12-04.py`, payload exit
0, results `records/execution-results-2026-12-04.json`).
Fitting used the development partition only; scoring
used the held partition only; no example phrase and no
reserve text was touched (KC-3 not engaged).

## 1. The control self-check (spec.md §5) — passed

| Template | Pooled held occ. | Best under | Result |
|---|---|---|---|
| R-LEX | 40 | R-LEX | PASS |
| R-FORM | 26 | R-FORM | PASS |
| R-NAME | 19 | R-NAME | PASS |
| R-FORMULA | 2 | — | not applicable (§5: below 10 pooled held occurrences) |

Every applicable self-check passed, so KC-2 did not
engage and candidate scoring proceeded. The formula
template's self-check is not applicable on this
partition — its pooled held mass is 2 occurrences —
and that thinness is part of this outcome's record:
the formula template is the weakest of the four, as
the inventory registered in advance.

## 2. Per-candidate outcomes (the registered bar of §4)

A candidate is supported under a rival only if it has
≥ 3 held occurrences, a penalized margin ≥ 10 nats,
and a margin above the permutation null's 99th
percentile (B = 999, seed 12001). **No candidate meets
the bar. All six file UNRESOLVED.**

| Form | Held occ. | Best rival | Margin (nats) | Null p99 | Outcome |
|---|---|---|---|---|---|
| soreyi | 10 | R-FORMULA | 4.46 | 8.51 | UNRESOLVED |
| asoreyi | 2 | R-SEG | 4.61 | 10.71 | UNRESOLVED (insufficient held data) |
| xolkete | 1 | R-LEX | 0.45 | 5.03 | UNRESOLVED (insufficient held data) |
| pxolkete | 0 | — | 0.00 | 0.00 | UNRESOLVED (insufficient held data) |
| xolkte | 2 | R-FORMULA | 0.40 | 8.07 | UNRESOLVED (insufficient held data) |
| wisi | 0 | — | 0.00 | 0.00 | UNRESOLVED (insufficient held data) |

Per-candidate detail, from the results JSON:

- **soreyi** (the only candidate with enough held data
  to be scoreable at all): scores R-FORMULA −35.61,
  R-SEG −40.07, R-FORM −55.84, R-LEX −65.34, R-NAME
  −68.16. The formula-fragment rival fits best, and it
  separates from the lexical, formative and name rivals
  pairwise by 20.2–32.6 nats — but it does **not**
  separate from the unresolved-segmentation rival
  (margin 4.46 nats; the R-SEG model here is the
  uniform model, because no decomposition of soreyi
  yields a remainder attested at ≥ 10 development
  occurrences — sorey itself is unattested as a token),
  and the margin does not reach the null's 99th
  percentile (8.51). UNRESOLVED between the formula
  rival and unresolved segmentation, at this bar, on
  this partition.
- **asoreyi**: R-SEG best (remainder soreyi, attested
  137 development occurrences), margin 4.61 against a
  null p99 of 10.71, and only 2 held occurrences.
  UNRESOLVED.
- **xolkete**: 1 held occurrence. UNRESOLVED.
- **pxolkete**: 0 held occurrences (R-SEG remainder
  xolkete exists, but there is nothing to score).
  UNRESOLVED.
- **xolkte**: 2 held occurrences; R-FORMULA best by
  0.40 nats over R-FORM — the formula and formative
  rivals are indistinguishable for this form on this
  evidence. UNRESOLVED.
- **wisi**: 0 held occurrences. UNRESOLVED.

## 3. What this establishes, and what it does not

The grammatical-formative rival has now been tested,
which is what M-1 required: it was never the best fit
for any candidate, and for the one scoreable candidate
(soreyi) it trails the best rival by 20.2 nats. But at
the registered bar the test **supports no rival for
any candidate**: five of the six forms have too few
held occurrences to discriminate anything (a property
of the 33-text historical partition, registered in
advance as the known-partition limitation), and
soreyi's best rival cannot clear the segmentation
rival or the permutation null. The honest summary is:
**the Stage 4.3 candidates are not shown to be content
lexemes, and are not shown to be formatives; on this
test they are unresolved between the formula-fragment
and segmentation rivals, with the formative rival
disfavoured but the bar unmet.** Any citation of the
Stage 4.3 screen that describes its candidates as
having passed a formative-rival test must accompany
that description with this outcome: the test now
exists, it ran, and its outcome is UNRESOLVED for all
six forms.

## 4. Consequence (spec.md §7 — the only consequence)

No standing in Spec 097 changes. The Stage 4.3 screen's
filed standing remains exactly as filed there and is
cited only in its corrected form (min-count +
filiation-adjacency name-rival test, thresholds fixed
at execution). Stage 4.4's standings are untouched.
soreyi's standing continues to rest on OD-20 §4's
bounded sentence with its citation caution — this
test's soreyi result (formula-fragment best fit,
unresolved) is consistent with OD-20's genre-recurrence
account and adds no independent corroboration to any
reading. This record is the dated Spec 120 rival
statement that §7 provides for; any change to a
Spec 097 standing would require its own registered
route, and none is taken here.

## 5. Kill criteria and defects

KC-1 not engaged (inventory stood at 12 + 10). KC-2
not engaged (§1). KC-3 not engaged (no leakage; the
script reads only the inscriptions file and fits only
on the development partition — verifiable in the filed
script). KC-4 observed (no bar was moved; the
unresolved outcomes are filed as findings about the
test's power on this partition, and under the kill
discipline any successor revises the search design —
more held material, e.g. from the corpus join — never
the bar). Defects found in the Stage 4.3 artefacts
themselves: none beyond those the red team already
filed (M-1's missing formative test, answered here;
M-6/M-7's basis divergences, answered by §3's basis,
which reproduced the filed candidate counts exactly).
The two source-apparatus defects found while building
the inventory (the gold lexicon's unstated
corpus_token_count basis; the corpus_form transcription
that never occurs in the inscriptions text) are filed
in the inventory at D-10.

*Filed by an AI agent (Muse, via Muse) at the
direction of Tristen Pierson, per constitution sec. VI.*
