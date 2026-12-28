# Spec 124 — Execution outcome (2026-12-28)

The X2 competing-model test of spec.md §4, executed
exactly as registered (task T011), on tower-compute,
over the amended inventory of T010
(`records/control-inventory-amendment-2026-12-28.json`;
counted formatives 11, gap G-124-1 closed, KC-1
cleared). Execution script
`records/execution-2026-12-28.py`; results
`records/execution-results-2026-12-28.json`. The
custody objects were consumed at their pins, asserted
by SHA-256 in the script before any counting: corpus
`1e91e3a0…c4`, gold lexicon `783273c3…2835` and gold
morphology `a9759ef2…7af7` (the T010 amended pins).
Fitting used the development partition only; scoring
used the held partition only; no example phrase exists
in the corpus file and no reserve text was touched
(KC-3 not engaged). The 33 held texts are the
historical Stage 4.4 partition, whose outcomes are
already published: this is a re-test on a known
partition, held-out relative to its own fitting, not
a blind test (spec.md §3).

## 1. The control self-check (spec.md §5) — passed

| Template | Pooled held occ. | Best under | Result |
|---|---|---|---|
| R-LEX | 40 | R-LEX | PASS |
| R-FORM | 33 | R-FORM | PASS |
| R-NAME | 25 | R-NAME | PASS |
| R-FORMULA | 0 | — | not applicable (§5: below 10 pooled held occurrences) |

Every applicable self-check passed, so KC-2 did not
engage and candidate scoring proceeded. R-FORMULA,
with pooled held 0, is not a validated template under
the §5 rule (audit F-9): no candidate can be filed
supported under it in this execution, whatever its
margin.

## 2. Per-candidate outcomes (the registered bar of §4)

A candidate is supported under a rival only if it has
≥ 3 held occurrences, a penalized margin ≥ 10 nats,
and a margin above the permutation null's 99th
percentile (nearest-rank, the 990th smallest of 999;
B = 999, one sequential `Random(12401)` stream in
measurement-set order). **No candidate meets the bar.
All six file UNRESOLVED.**

| Form | Held occ. | Best rival | Second | Margin (nats) | Null p99 | Outcome |
|---|---|---|---|---|---|---|
| soreyi | 10 | R-FORMULA | R-SEG | 9.52 | 10.38 | UNRESOLVED |
| asoreyi | 2 | R-SEG | R-FORMULA | 3.59 | 8.15 | UNRESOLVED (insufficient held data) |
| xolkete | 1 | R-LEX | R-FORM | 0.69 | 4.07 | UNRESOLVED (insufficient held data) |
| pxolkete | 0 | none | none | — | — | UNRESOLVED (insufficient held data) |
| xolkte | 2 | R-FORMULA | R-FORM | 0.82 | 8.07 | UNRESOLVED (insufficient held data) |
| wisi | 0 | none | none | — | — | UNRESOLVED (insufficient held data) |

Per-candidate detail, from the results JSON:

- **soreyi** (the only candidate with enough held data
  to reach the bar's scoring legs): scores R-FORMULA
  −30.55, R-SEG −40.07, R-FORM −60.21, R-LEX −65.77,
  R-NAME −68.16. The best-scoring rival is the formula
  template, which is not a validated template on this
  inventory (pooled held 0, §1 above); under the
  registered validated-template rule the candidate
  files UNRESOLVED with that cause, whatever its
  margin. The margin in any case fails the bar twice
  more on its face: 9.52 nats is below the 10-nat leg
  (ii), and it does not exceed the null's 99th
  percentile of 10.38 (leg (iii)). The R-SEG model
  here is the uniform model: the single decomposition
  the priority order reaches, suffix -i → sorey,
  yields a remainder attested at 4 development
  occurrences on the §3 basis (sorey's full
  counting-form union), below the ≥ 10 floor, so no
  decomposition qualifies. R-FORM is neither best nor
  within the bar of best (29.66 nats below the best
  score), so the §4 falsifier for the
  discriminable-from-the-formative-rival claim does
  not fire for soreyi; equally, no rival is supported
  for it.
- **asoreyi**: R-SEG best (remainder soreyi, attested
  137 development occurrences), margin 3.59 against a
  null p99 of 8.15, and only 2 held occurrences.
  UNRESOLVED (insufficient held data, bar leg (i)).
  Its R-FORM score stands 9.53 nats below the best
  score — within the bar of best, so the §4 falsifier
  for the discriminable-from-the-formative-rival
  claim fires for asoreyi (see §4 below).
- **xolkete**: 1 held occurrence. R-LEX best by 0.69
  nats; R-SEG uniform (suffix -kete → xol attested 7
  development occurrences, below the floor; suffix
  -te → xolke attested 0). UNRESOLVED (insufficient
  held data). R-FORM stands 0.69 nats below the best
  score — within the bar of best; the §4 falsifier
  fires for xolkete.
- **pxolkete**: 0 held occurrences; best and second
  rivals are filed as none under the F-7
  zero-occurrence artefact rule, and no margin or
  percentile exists. (An R-SEG remainder exists —
  prefix p- → xolkete, attested 23 development
  occurrences — but there is nothing to score.)
  UNRESOLVED (insufficient held data).
- **xolkte**: 2 held occurrences; R-FORMULA best by
  0.82 nats over R-FORM — and the best rival is in
  any case the unvalidated template — but the filed
  cause is bar leg (i): UNRESOLVED (insufficient held
  data). R-FORM stands 0.82 nats below the best
  score — within the bar of best; the §4 falsifier
  fires for xolkte.
- **wisi**: 0 held occurrences; best and second
  rivals none (F-7). (Decomposition attempt: suffix
  -i → wis, attested 1 development occurrence; R-SEG
  would be the uniform model.) UNRESOLVED
  (insufficient held data).

## 3. Reporting duties (spec.md §6) — discharged item by item

- **RD-1 — discharged.** The name template's
  sorey-variant mass, as filed in the inventory:
  sorey's counting forms {asorey, asori, sere, sorey,
  sori} carry development 4, held 0. Reported beside
  the soreyi outcome (§2): the name rival's sorey
  mass on this basis is 4 development occurrences
  with no held mass at all, and soreyi's held profile
  scores lowest of the five rivals under R-NAME
  (−68.16). D-124-11 stands as verified at
  registration: none of sorey's counting forms is a
  candidate form, so no exact-token path runs from
  the name template to any candidate.
- **RD-2 — discharged.** The formative template as
  fitted is the pooled development profile of the 11
  counted formatives of the amended inventory, with
  counting forms and development masses: -l
  {l, le, li} 37; -leb {lb, leb} 3; -se {s, se} 23;
  -te {te} 30; -i {i, yi} 21; -o {e, o} 14; -kwi
  {kwi, lebkwi} 1; -ḫ(e) {kx(e), x, x(e), xe} 13;
  -kete {kes, kese, kete} 8; qo {qe, qo} 48; kelw
  {kelw, kelwe} 1 — pooled development 199, pooled
  held 33. The -leb composition question (D-124-9)
  is stated, not suppressed: -leb's internal
  structure is plausibly -l with the plural element,
  but the source of record does not state the
  composition — contrast -lowi, qo-wi and ps-, whose
  function texts state theirs. Under E-4 as
  registered (source-stated composition), -leb is
  counted, with this note on its face, and it is
  fitted in the R-FORM template exactly as filed.
- **RD-3 — discharged.** Each template's pooled
  masses as fitted, beside the amended inventory's
  filed figures: R-LEX development 643 / held 40
  (filed 643 / 40); R-FORM development 199 / held 33
  (filed 199 / 33); R-NAME development 200 / held 25
  (filed 200 / 25); R-FORMULA development 6 / held 0
  (filed 6 / 0). No divergence: the execution
  script's extraction over the custody corpus
  reproduced every filed profile of every control and
  every candidate, in both partitions, exactly (the
  script asserts this before fitting and would have
  stopped on any mismatch).
- **RD-4 — discharged.** §1 of this record: R-LEX,
  R-FORM and R-NAME applicable (pooled held 40, 33,
  25 — each ≥ 10) and each passed, its pooled held
  score highest under its own rival among the four
  pooled templates; R-FORMULA not applicable (pooled
  held 0) and therefore not a validated template.
- **RD-5 — discharged.** §2 of this record: for each
  candidate, best rival, second rival, penalized
  margin, null 99th percentile by the registered
  nearest-rank estimator, and the outcome the bar
  produces — or the registered insufficient-data or
  unvalidated-best-rival outcome, with its cause.
  The two zero-held candidates file best and second
  rivals as none (F-7).
- **RD-6 — discharged: no deviation.** No bar,
  estimator, order, stream or rule was adjusted, and
  no tier-2 or excluded entry was fitted, under any
  outcome (KC-4, KC-5). Two implementation notes,
  neither a deviation: (a) custody was consumed from
  the ChronoMesh custody tree — the path the T010
  amendment record restated after the Syncyard
  retirement — with all three pins asserted by
  SHA-256 in the script, so the objects consumed are
  the pinned objects whatever path serves them;
  (b) the R-SEG remainder basis of §3 (audit F-1)
  was implemented as: a gold headword remainder takes
  the union of its entry's filed counting forms; a
  candidate-form remainder takes its own counting
  form; a remainder in exactly one entry's counting
  forms takes that entry's union; any other remainder
  takes its own norm_form alone. On this measurement
  set the rule fired as: sorey by headword union
  (4 development occurrences), soreyi and xolkete as
  candidate forms (137 and 23), xol, xolke, xolk and
  wis as bare forms (7, 0, 2 and 1). Every
  decomposition attempt, in the registered priority
  order, is recorded in the results JSON.

## 4. The falsifiers of §4, evaluated as registered

- *“The Stage 4.3 candidates are discriminable from
  the grammatical-formative rival”* — falsified for
  any candidate whose R-FORM score is best or within
  the bar of best. It fires for **asoreyi** (R-FORM
  9.53 nats below best), **xolkete** (0.69) and
  **xolkte** (0.82); it does not fire for **soreyi**
  (29.66 nats below best); for **pxolkete** and
  **wisi** it cannot be evaluated — no held
  occurrences, no scores, no best rival exists.
- *“Candidate X is a content lexeme”* — falsified
  for X if any other rival beats R-LEX for X at the
  bar, or if X files UNRESOLVED. All six file
  UNRESOLVED; the content-lexeme claim is therefore
  falsified for all six on this test's evidence.
- *The test itself as a discriminator* — falsified
  if the §5 self-check fails. It passed (§1); the
  test is not falsified as a discriminator. Its
  outcome is instead the registered one: on this
  basis and this partition, the evidence does not
  carry any candidate over the frozen bar.

## 5. Consequence path (spec.md §8) — what moves, and what does not

These outcomes are Spec 124 findings. For each
candidate, on this test's evidence, no rival —
formative or any other — is supported; every rival
stands unresolved for every candidate, with the
causes filed in §2. Nothing else moves: Spec 097's
Stage 4.3 and Stage 4.4 standings stand exactly as
filed there (and the Stage 4.3 screen is cited only
in the corrected form of spec.md §1 — min-count +
filiation-adjacency name-rival test only, thresholds
fixed at execution; this study's execution is the
two-rival evidence that must accompany that citation
when the screen's rivals are described, it does not
rewrite the screen's standing). Spec 120's filed
outcome (all six candidates UNRESOLVED) stands
exactly as filed; this study is its successor test,
not its correction — the successor reaches the same
headline on the corrected basis, with the formative
inventory at the registered floor, the self-check
passed, and the one configuration Spec 120 left
undecided (a best-scoring unvalidated formula
template, for soreyi) decided in advance by this
registration's F-9 rule and filed under it. No claim
standing changes by this landing, and no AEE ledger
entry is made.

## 6. Kill criteria — review at execution

- **KC-1** — cleared before execution by T010
  (counted formatives 11 ≥ 10; counted lexicals
  15 ≥ 10; TC-124-02 re-executed against the amended
  inventory at the amendment landing).
- **KC-2** — not engaged: every applicable self-check
  passed (§1).
- **KC-3** — not engaged: no held text in fitting, no
  example phrase in any count (the corpus file
  contains none), no reserve text anywhere.
- **KC-4** — observed: the bar was applied exactly as
  registered; the negative result revises nothing.
- **KC-5** — observed: the fitted sets are exactly
  the amended inventory's counted and template
  sections (the tier-2 section is empty after T010);
  the only counting-form exclusions in force are
  §3's registered four.

## 7. Reproduction (TC-124-05)

`records/tc124-05-check.py` re-executes
`records/execution-2026-12-28.py` against the amended
inventory and the pinned custody objects and verifies
that the filed results reproduce in parsed content,
and that this outcome record discharges RD-1..RD-6
item by item with figures matching the results JSON.
Executed at this landing: ALL PASS (21 checks,
including the parsed-content reproduction of the
filed results from a clean re-execution).

*Executed by an AI agent (Muse, via Muse) at the
direction of Tristen Pierson, per constitution
sec. VI, under the owner's commission of 2026-12-28
and the owner's processing approval of the same day
for the custody trees and this spec's tooling.*
