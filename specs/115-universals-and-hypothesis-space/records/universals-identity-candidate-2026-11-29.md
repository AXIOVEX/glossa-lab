# Spec 115 Part 1 — Round S item U6: the identity-candidate computation (2026-11-29)

**Kind:** execution record for a queued act. Filed under the Round S
adjudication
(`specs/091-anchor-comparison-integrity/records/coscientist-sweep-adjudication-2026-11-29-round-s.md`,
finding S-RT-U6, §12 item 9), which queued this computation in the
forward plan as a named act, not executed by the round. Executed
2026-11-29 on the owner's commission in the Glossa-Lab chat
("Execute the identity computation now"). No verdict, standing, bar,
floor, gate, or claim text moves on this act.

## 1. The candidate and the question

The layer (records/universals-layer-2026-11-28.md §2) scores candidate
objects, and its definition of a candidate object includes a candidate
reading scored on the statistics of the corpus as read under that
candidate. The **identity reading** — signs taken at face value, the
corpus as segmented in the derivation build — is a candidate object
under that definition: it is the null candidate every decipherment
claim departs from. No record had computed the Part 1 statistics on it.
Finding S-RT-U6's remedy: file the identity-reading computation once,
labelled as a candidate-object scoring with its non-exclusion meaning
stated, so the record answers the obvious question itself.

This filing is that computation. It is a scoring of the identity
candidate object. It is not a re-judging of the Indus corpus as a
whole under any claimed reading, and the layer's misuse clause stands:
nothing here pronounces on the raw corpus itself.

## 2. Inputs, pins, method

- **Corpus:** custody `spec105/indus-derivation.json`, SHA-256
  `84476daa3a1d9ded33ee7c3eeaffb29fac0290ecf3507873206d4d60ac8b948b`
  (the pin of record in the layer record §6; verified before the run —
  a mismatch would have stopped it).
- **Extraction:** the same traversal the registered harness itself
  uses for the Indus length profile (entry → lines → sequences),
  keeping the sign tokens: **1,336 sequences, 5,611 tokens**.
- **Harness:** `universals-harness.py` imported unmodified
  (SHA-256 `07e903382a628ab94e95a5442b8dc22ffa6b7c57f7df72b622fcc5c5706a3adb`);
  statistics computed by its `compute_stats` at the sign stratum
  (top-K = 50, as registered). The computation is deterministic; no
  seed is consumed.
- **Bounds:** the filed sign-stratum bounds in
  `universals-validation-output.json` (SHA-256
  `976a34c9ef22d3c012261a4194e68410842fa56d263e2c5947338f2aa6220e50`,
  panel seed 115001), read and scored against, **never re-derived**.
- **Runner:** `universals-identity-candidate.py`, filed beside this
  record; full output at `universals-identity-candidate-output.json`.
- **Applicability floors:** 5,611 tokens ≥ 1,000 and 1,336 sequences
  ≥ 50 — the candidate is scoreable (not NOT TESTABLE).

## 3. Result

**11 of the 12 statistics fall inside their filed bounds. One falls
outside: T11, positional confinement.**

| # | Statistic | Value | Filed bound | Inside |
|---|---|---|---|---|
| T1 | V | 372 | [14, 2012] | yes |
| T2 | top1_share | 0.0841 | [0.011, 0.2083] | yes |
| T3 | tail50_mass | 0.2197 | [0.0, 0.4999] | yes |
| T4 | hapax_share | 0.2231 | [0.0, 0.4527] | yes |
| T5 | ttr | 0.0663 | [0.0, 0.1937] | yes |
| T6 | zipf_alpha | 1.1232 | [0.6809, 2.3071] | yes |
| T7 | H1_bits | 6.2651 | [3.2341, 8.7437] | yes |
| T8 | cond_ratio | 0.8711 | [0.6281, 0.9433] | yes |
| T9 | MI_bits | 0.2983 | [0.2207, 1.8563] | yes |
| T10 | heaps_beta | 0.4684 | [−0.20, 0.812] | yes |
| T11 | pos_confined_share | **0.8986** | [0.0, 0.5441] | **no** |
| T12 | dup_rate | 0.0090 | [0.0, 0.7459] | yes |

T11 detail (independent reimplementation from the statistic's filed
definition, agreeing with the harness to all four decimals): of the
217 types with count ≥ 3, **195 are confined to a single position
class** — 117 medial-only, 77 initial-only, 1 final-only — giving
195/217 = 0.8986, against a bound whose panel observed range was
0.0–0.4941 (widened to 0.5441 under rule W).

The red team's expectation, from the filed figures it could check
(V and TTR), was that the layer would exclude nothing about the
identity reading. That expectation holds for the eleven statistics
above, including both sequential statistics. It does not hold for
T11, which the red team's partial check did not cover: positional
confinement is the one statistic on which the identity candidate
sits outside the panel-derived envelope, and it sits far outside.

## 4. What the result means, under the owner's ruling of 2026-11-29

The owner ruled tonight that this layer is **a panel-derived filter,
not a falsifier**, until the held-out validation remedy runs.
Accordingly this filing does **not** record a falsification of the
identity candidate. It records:

- on T11, the identity candidate is **outside the panel-derived
  filter** — the strongest statement the ruled wording licenses; and
- on the other eleven statistics, **non-exclusion on cognitive
  grounds only**. Inside the envelope is not evidence that the corpus
  is writing, is language, or is correctly segmented; it is not a
  decipherment result and not a pass of any "universals test".

Construction caveats that bound the T11 result's weight, stated on
this record's face:

- T11's bound is panel-derived with **no published census** behind
  the statistic (statistics-and-envelopes record, T11 row) — of the
  twelve bounds it is the one that rests on the panel alone.
- The panel's sign-stratum sequences are, for the alphabetic members,
  letters within words, so their position classes are word-internal;
  the identity candidate's sequences are whole inscriptions. The
  statistic therefore compares positional confinement across
  different observation units, and the outside result is filed with
  that difference attached.
- Cross-instrument scope (Round S finding S-RT-U7, noted on the
  layer record): the layer's sequential statistics and the Spec
  110 / Spec 115 Part 3 A3 family are a single evidence family.
  Nothing in this filing corroborates, or is corroborated by, any
  other instrument's result; T11 is not a sequential statistic, and
  no cross-instrument claim is made in either direction.

## 5. Standing effects

None. The layer's registered scope, bounds, and text are unchanged;
no candidate in any program gate is scored, excluded, or cleared by
this filing; the identity candidate's status in every other record
is untouched. The forward plan's queued U6 act is discharged by this
execution.

**AI disclosure:** compiled by an AI agent (Muse, via Muse) at
the direction of Tristen Pierson, 2026-11-29. Every figure above was
computed in the run recorded here or re-derived independently from
the statistic's filed definition, as noted.
