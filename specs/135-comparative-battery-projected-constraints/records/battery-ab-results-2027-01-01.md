# Battery A + B results — Spec 135 (2027-01-01)

Execution of Battery A (SELF) and Battery B (CROSS) under the landed
freeze, `records/battery-freeze-2027-01-01.md` (registration PR #960,
merge e5bc0b06). Owner commission: Glossa-Lab chat, 2027-01-01 07:07
EST. Where the execution brief and the freeze differed, the freeze
governed. No result claim is intaken by this record; it is the intake
source for a later claims phase.

## Uniformity statement (C135-1)

One script, one code path, for every corpus:
`records/execution-ab/run_battery_ab.py`, SHA-256
`3526cc173ffe1050097aa0e903dc69ae950695efdfa3b58a579aea683590a5c6`.
Each corpus loader returns texts as lists of sign tokens in that
corpus's own held sign representation; every measure, null, seed rule,
and bar below is the same function for every corpus. Master seed
1352027; permutation reps 1000; bar p < 0.01 two-sided; Bonferroni
within family across administered tests: Battery A administered 6
tests (A2, A3 x 3 corpora), corrected bar 0.001667; Battery B
administered 6 tests (B1, B3 x 3 pairs), corrected bar 0.001667.
p = (1 + exceedances) / (1 + 1000). Machine-readable results:
`records/execution-ab/battery-ab-results.json`, SHA-256
`91768e07339aa19f3365a5b3b803df3a17481c4fc8fb0ea5284c56b7b7141729`.
Run venue: mini-server, transient systemd unit under MemoryMax=2G /
CPUQuota=200%, detached; exit 0. Every number below was recomputed
from held data at run time; every input pin below was recomputed at
run time and matched the record pin.

## Surfaces actually used

| Corpus | Surface | Pin (SHA-256, recomputed at run) | Texts | Tokens | Types |
|---|---|---|---|---|---|
| Indus | `glossa-corpus/indus/canonical/objects.jsonl` + `sign_instances.jsonl` | objects `e24f42a95ee4cc1fdb16c789c3edfb937993ed7c82223d6daa96d66895174ae5`; instances `6af8629b23607c058ff19537017fb952ecace1f1651cc8ef9aa749f6addadfa5` | 3,033 | 12,877 | 553 |
| Eteocypriot-dev | `specs/096-eteocypriot-program/corpus/corpus.json`, development-labelled records only | `130f5d3a7a3a0ca1b4f6e52be4730f1aee27f5b830b83e1461583e334a44aff8` | 2 lines (1 inscription, ICS 196) | 52 | 30 |
| Meroitic-dev | `specs/097-meroitic-reproduction-benchmark/records/meroitic-dev-frame-occurrences-v1.csv` (PR #929 dev export) | `0366ec67070dc58d383dc4a4b7108b03919808759c51dcd45c2cc6978258860a` | 78 | 3,178 | 31 |

Token rules (one rule form, per-corpus held representation):

- Indus: token = `canonical_sign_id` of a sign instance, ordered by
  `reading_order_index`, grouped by object. 765 of 13,642 instances
  carry a null canonical id and no canonical token; excluding them
  reproduces the atlas sequenced subset exactly (3,033 texts /
  12,877 tokens).
- Eteocypriot: token = one syllabogram string from the segment
  surface; a text = one line. 2 unreadable-sign placeholders (`?`)
  excluded and counted.
- Meroitic: token = one character of `open_text` for each distinct
  `group_id` text (whitespace removed); 157 unreadable placeholders
  (`.`) excluded and counted. Every row of the export asserts
  `partition = development` (checked at run time). The Spec 097
  custody index (652 lines, pin
  `56a615e32eaa312f90752ca50e3fedab011c5a362c5c97aa5a2838d24fa2be91`)
  defines the split; its content was not opened.

### Surface conflicts and limits, stated plainly

1. Eteocypriot size. The census headline surface is 104 signs over 3
   texts, but 50 of those signs sit in heldout-labelled records
   (ICS 194-195: 45; ICS 193: 5). Under the development-only battery
   rule, heldout records were never battery input, so the administered
   Eteocypriot surface is ICS 196 only: 54 signs as held, 52 tokens
   after placeholder exclusion, 2 line-texts. The freeze's own surface
   line ("the Spec 096 frozen corpus") does not state a split; the
   brief's development-only rule was applied and the difference is
   recorded here. Every Eteocypriot number below is a 52-token /
   2-text number and must be read as such.
2. Meroitic scope. The full development corpus (335 texts per the
   custody index split) exists as running text only in custody. The
   lawful, pin-verified development sequence surface held in the repo
   is the PR #929 frame-occurrence export: 78 texts, nonfunerary scope
   on its face (the funerary rows are excluded by the export's scope,
   not by this run). Meroitic results describe those 78 texts, not
   the full 335-text development corpus. Token grain also differs by
   held representation: Meroitic tokens are transliteration
   characters of the open reading, Indus tokens are canonical
   graphemes, Eteocypriot tokens are syllabograms. Cross-corpus
   comparisons (Battery B) inherit that grain difference; it is a
   property of the held surfaces, stated here, not hidden.

## Execution definitions (freeze names the measures; formulas fixed before the run)

- A2: start_share = distinct types attested in initial position / V;
  end_share likewise; asymmetry = (end-start)/(end+start) on the
  shares. Null: within-text token shuffle, 1000 reps; two-sided p on
  |asymmetry|.
- A3: bigram type ratio = distinct within-text bigram types / bigram
  tokens. Null: within-text shuffle, 1000 reps; two-sided p on
  absolute deviation from the null mean.
- A4: pooled tokens shuffled once under the master seed; types at the
  first 25/50/75/100% of tokens. Top-k coverage: token share of the
  k most frequent types, ties broken by token string.
- A5: IQR from `statistics.quantiles` (n=4, inclusive).
- A6: duplicate share = (texts - distinct exact sequences) / texts.
- B1/B3: profile vector = the 19 components in the results JSON
  (`vector_keys`), z-standardised across the three observed corpus
  vectors (no component had zero cross-corpus SD; none dropped).
  Distance = Euclidean over z components; B3 uses only the A2
  sub-vector (start_share, end_share, asymmetry). Significance:
  text-label permutation over the pair's pooled texts, group sizes
  preserved, 1000 reps, observed standardisation held fixed.
- B4: rarefaction without replacement from each corpus's pooled token
  multiset to the smallest corpus's token count, 1000 reps; interval
  = 2.5th-97.5th percentiles of rarefied type counts.

## Battery A — per-corpus measures

Descriptive measures (A1, A4, A5, A6) carry no frozen null or bar in
the freeze, so no SUPPORTED / NOT SUPPORTED verdict is registered for
them: as hypothesis tests they are NOT ADMINISTERED, with the numbers
reported in full.

### Indus (3,033 texts / 12,877 tokens / 553 types)

- A1: H1 = 6.8093 bits; H2 = 3.3538 bits; H2/H1 = 0.4925.
- A2: start_share 0.6799 (376 types), end_share 0.4286 (237 types),
  asymmetry -0.2268; null mean -0.0004, SD 0.0189; p = 0.0010 <
  0.001667 — **SUPPORTED**.
- A3: bigram type ratio 0.3303 (3,251 types / 9,844 tokens); null
  mean 0.4904, SD 0.0027; p = 0.0010 < 0.001667 — **SUPPORTED**.
- A4: types at 25/50/75/100% = 345 / 429 / 502 / 553; top-10 coverage
  0.3517; top-20 coverage 0.4926.
- A5: mean 4.2456, median 4, IQR 2.0, length-1 share 0.0455.
- A6: repeated-sign text share 0.0976; adjacent-repeat share 0.0185;
  exact-duplicate text share 0.2206.

### Eteocypriot-dev (2 texts / 52 tokens / 30 types — ICS 196 only)

- A1: H1 = 4.7193 bits; H2 = 0.9253 bits; H2/H1 = 0.1961.
- A2: start_share 0.0667 (2 types), end_share 0.0667 (2 types),
  asymmetry 0.0000; null mean -0.0010, SD 0.0723; p = 1.0000 —
  **NOT SUPPORTED**.
- A3: bigram type ratio 1.0000 (50 types / 50 tokens); null mean
  0.9864, SD 0.0160; p = 0.6414 — **NOT SUPPORTED**.
- A4: types at 25/50/75/100% = 9 / 18 / 23 / 30; top-10 coverage
  0.5385; top-20 coverage 0.8077.
- A5: mean 26.0, median 26.0, IQR 7.0, length-1 share 0.0000.
- A6: repeated-sign text share 1.0000; adjacent-repeat share 0.0000;
  exact-duplicate text share 0.0000.

### Meroitic-dev (78 texts / 3,178 tokens / 31 types)

- A1: H1 = 4.2395 bits; H2 = 3.3895 bits; H2/H1 = 0.7995.
- A2: start_share 0.6129 (19 types), end_share 0.7097 (22 types),
  asymmetry 0.0732; null mean -0.0004, SD 0.0561; p = 0.1668 —
  **NOT SUPPORTED**.
- A3: bigram type ratio 0.1484 (460 types / 3,100 tokens); null mean
  0.1778, SD 0.0021; p = 0.0010 < 0.001667 — **SUPPORTED**.
- A4: types at 25/50/75/100% = 31 / 31 / 31 / 31; top-10 coverage
  0.7017; top-20 coverage 0.9503.
- A5: mean 40.7436, median 26.5, IQR 18.5, length-1 share 0.0000.
- A6: repeated-sign text share 0.9872; adjacent-repeat share 0.0110;
  exact-duplicate text share 0.0000.

## Battery B — pairwise

"SUPPORTED" for B1/B3 means the observed profile distance beats the
text-label permutation bar as frozen (the pair's profiles are
separated beyond label exchangeability at the corrected bar). It
asserts no decipherment, reading, or affiliation.

| Pair | B1 distance | B1 null mean | B1 p | B1 verdict | B3 distance | B3 null mean | B3 p | B3 verdict |
|---|---|---|---|---|---|---|---|---|
| Indus — Eteocypriot-dev | 7.6359 | 11.7955 | 1.0000 | NOT SUPPORTED | 3.1670 | 2.3383 | 0.0270 | NOT SUPPORTED |
| Indus — Meroitic-dev | 7.7924 | 4.0236 | 0.0010 | SUPPORTED | 2.5919 | 1.5066 | 0.0010 | SUPPORTED |
| Eteocypriot-dev — Meroitic-dev | 7.2091 | 6.0317 | 0.1399 | NOT SUPPORTED | 3.2019 | 1.9822 | 0.1399 | NOT SUPPORTED |

Pairs involving Eteocypriot-dev pool 2 texts against 3,033 or 78;
with 2 texts the label-permutation null is dominated by which group
the 2 texts land in, and the Indus-Eteocypriot B1 observed distance
falls *below* its null mean. These are the frozen test's outcomes on
the held surfaces, reported as computed, not evidence about the
underlying scripts.

### B2 — NOT ADMINISTERED (all 3 pairs)

Gate: the freeze administers B2 only where a held shape
representation with a stated metric exists in custody. The census
found none for any program inventory: crosswalks carry sign IDs and
short iconic glosses only, no geometric or vector shape data, and no
stated shape metric. No metric was invented at execution. B2 closes
NOT ADMINISTERED for Indus-Eteocypriot-dev, Indus-Meroitic-dev, and
Eteocypriot-dev-Meroitic-dev, with that gate.

### B4 — rarefaction to 52 tokens (the smallest corpus)

| Corpus | Mean rarefied types at 52 tokens | 2.5-97.5% interval | Types at full corpus |
|---|---|---|---|
| Indus | 36.439 | [30, 42] | 553 |
| Eteocypriot-dev | 30.000 | [30, 30] | 30 |
| Meroitic-dev | 18.712 | [15, 22] | 31 |

Honest reading: the smallest surface is 52 tokens, so B4 compares
only the first 52 tokens of inventory growth; it says nothing about
full inventories. The Eteocypriot interval is degenerate by
construction (rarefying a 52-token corpus to 52 tokens returns its
full inventory every rep). The freeze states no bar for B4, so B4 is
reported with its interval and no SUPPORTED / NOT SUPPORTED verdict
(NOT ADMINISTERED as a hypothesis test).

## NOT ADMINISTERED summary

- A1, A4, A5, A6 (each corpus): descriptive measures; the freeze
  states no null or bar for them. Numbers reported in full above.
- B2 (each pair): no held shape representation with a stated metric
  (freeze B2 data gate; census item 15).
- B4 (as a hypothesis test): no frozen bar; interval reported.

No bar was moved, no measure added post hoc, no tuning was performed.
Held-out, sealed, and reserve material was never opened.
