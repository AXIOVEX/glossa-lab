# Battery C results — Spec 135 (2027-01-01)

Execution of Battery C (EXTERNAL comparators) under the landed
freeze, `records/battery-freeze-2027-01-01.md` (registration PR #960,
merge e5bc0b06). Owner commission: Glossa-Lab chat, 2027-01-01 07:07
EST. Execution code: `records/execution-c/run_battery_c.py`,
SHA-256 `0467cbaf65aa5c25a29d26b60beb83345c086ee73203f32706134f569ca5b3cc`.
Machine-readable output: `records/execution-c/battery-c-results.json`,
SHA-256 `a50b8ff18e7c30572153857367d0e2844e3ee99b42bef064bc39690d3dc3a17f`.
No result claim is intaken by this record; it is an intake source for
the closing-phase claims act (T135-10).

## Clearance and venue

Preparation of this leg halted at a platform execution-risk check on
the fresh clone `~/glossa-work/spec135-battery-c-2027-01-01` on
mini-server; nothing was run from the clone at that point. The halt
was cleared by the owner's own word in the Glossa-Lab chat,
2027-01-01 08:53 EST: "Approve processing the cloned glossa-lab repo
content in ~/glossa-work/spec135-battery-c-2027-01-01 on the
mini-server (recommended)". This run is that approval's execution,
scoped to that one clone.

Run venue: mini-server, transient systemd unit under MemoryMax=2G /
CPUQuota=200%. A first launch failed in 19 ms having computed
nothing (the unit did not inherit a working directory, so the script
path did not resolve); the second launch, with the working directory
set explicitly, ran to completion: 12 min 25 s CPU, 1.0 GiB memory
peak, results file written, exit clean. Every number below was
recomputed from held data at run time; every input pin below was
recomputed at run time and matched the record pin.

## Uniformity statement (C135-1)

This script re-implements no A-measure. It imports the landed Battery
A/B execution script (`records/execution-ab/run_battery_ab.py`,
SHA-256 `3526cc173ffe1050097aa0e903dc69ae950695efdfa3b58a579aea683590a5c6`)
as a module and calls its measures, vector, permutation, and program
loaders unchanged. Program-corpus A-measure vectors are taken from
the landed machine-readable results
(`records/execution-ab/battery-ab-results.json`, SHA-256
`91768e07339aa19f3365a5b3b803df3a17481c4fc8fb0ea5284c56b7b7141729`),
never recomputed. Master seed 1352027; permutation reps 1000;
p = (1 + exceedances) / (1 + 1000). Bars: p < 0.01 two-sided,
Bonferroni within each administered sub-family — A2/A3 family here =
6 tests (2 x 3 comparators), bar 0.001667; B1-style family = 9 tests
(3 comparators x 3 program corpora), bar 0.001111.

Execution parameters fixed in the script before the run: descriptive
A1–A6 measures and observed statistics on the FULL comparator
surface; permutation procedures on a deterministic test subsample per
comparator (eligible texts shuffled with
Random("1352027-subsample-<comparator>"), accumulated until the
cumulative token count first reaches 20,000, crossing text included).
Subsamples as run: cuneiform 411 texts / 20,080 tokens; Egyptian
2,768 texts / 20,004 tokens; Greek 2,799 texts / 20,003 tokens.
Subsampled nulls are never presented as full-corpus numbers.

## Surfaces actually used

| Comparator | Surface | Pin (SHA-256, recomputed at run) | Texts | Tokens | Types |
|---|---|---|---|---|---|
| Egyptian | HF `axiovex/glossa-egyptian-comparison` at head `6e29639e94e2200ac513aa1bb41546ae83695302`, `data/tla-sentences-comparison.jsonl` + `data/aes-sentences-comparison.jsonl`, held in custody | TLA `dc92142ffd856cdb812222a499ad660f668ad61ea2610b64d4f90be3dfefea78`; AES `5ed45678774e408d6a8c5573c9806008c299bbdfd1afd75ba6dfd66340a0a4a2` | 56,235 | 394,635 | 20,516 |
| Cuneiform | CDLI ATF bulk, custody `glossa-custody/spec135-census-2027-01-01/cdliatf_unblocked.atf` | `2896ec253767fa07fcaa5424af6fc25d6a047dc30b99c95f99d57ce75384d836` | 125,262 | 5,860,111 | 493,834 |
| Greek (Iliad) | Perseus canonical Greek TEI, same custody, `perseus-iliad-grc.xml` | `16c9c6cf77748fc6a1cf7fa97fce788d1c71a61642271de02aaca7dadaa8f2bd` | 15,687 | 111,895 | 26,823 |

Token rules (as fixed in the script before the run):

- Egyptian: token = one whitespace-separated entry of the row's
  `lemmatization` field, verbatim; a text = one sentence row with at
  least one token. All 29,762 TLA rows and all 26,473 AES rows
  carried at least one token (56,235 texts = every row), and every
  row asserted `split = comparison` (checked at run time). BINDING:
  cultural-contact / genre channel only, never a genetic-family
  prior; no distance below is framed as kinship evidence.
- Cuneiform: a text = one &P record (135,254 records); its sequence
  is the concatenation, in file order, of the whitespace-separated
  tokens of its numbered transliteration lines, verbatim; the broken
  placeholders "[...]" and "..." excluded and counted (127,349
  excluded). Records with no such tokens are not texts (125,262
  texts stand).
- Greek: unit = WORD tokens; a text = one TEI <l> line (15,687
  lines); sequence = whitespace-separated words of the line's full
  text content (itertext), verbatim, no normalisation. Scope on its
  face: a literary text (Homer, Iliad), NOT Cyprus epigraphy; every
  Greek result carries that scope.

## Battery C — per-comparator A measures (full surface)

Descriptive measures (A1, A4, A5, A6) carry no frozen null or bar:
as hypothesis tests they are NOT ADMINISTERED, with the numbers
reported in full, exactly as Batteries A/B treated them.

### Egyptian (56,235 texts / 394,635 tokens / 20,516 types)

- A1: H1 = 10.4611 bits; H2 = 4.7659 bits; H2/H1 = 0.4556.
- A2: start_share 0.3178 (6,519 types), end_share 0.4665 (9,570
  types), asymmetry 0.1896.
- A3: bigram type ratio 0.3233 (109,388 types / 338,400 tokens).
- A4: types at 25/50/75/100% = 10,818 / 15,090 / 18,158 / 20,516;
  top-10 coverage 0.1678; top-20 coverage 0.2320.
- A5: mean 7.0176, median 5, IQR 6.0, length-1 share 0.0921.
- A6: repeated-sign text share 0.3036; adjacent-repeat share 0.0026;
  exact-duplicate text share 0.2318.

### Cuneiform (125,262 texts / 5,860,111 tokens / 493,834 types)

- A1: H1 = 12.1517 bits; H2 = 5.3876 bits; H2/H1 = 0.4434.
- A2: start_share 0.0239 (11,783 types), end_share 0.0565 (27,892
  types), asymmetry 0.4060.
- A3: bigram type ratio 0.3312 (1,899,486 types / 5,734,849 tokens).
- A4: types at 25/50/75/100% = 186,019 / 304,946 / 404,948 /
  493,834; top-10 coverage 0.1277; top-20 coverage 0.1996.
- A5: mean 46.7828, median 25, IQR 30.0, length-1 share 0.0047.
- A6: repeated-sign text share 0.7395; adjacent-repeat share 0.0059;
  exact-duplicate text share 0.0491.

### Greek, Iliad (15,687 texts / 111,895 tokens / 26,823 types)

- A1: H1 = 12.0729 bits; H2 = 3.8105 bits; H2/H1 = 0.3156.
- A2: start_share 0.1776 (4,765 types), end_share 0.2806 (7,527
  types), asymmetry 0.2247.
- A3: bigram type ratio 0.6493 (62,469 types / 96,208 tokens).
- A4: types at 25/50/75/100% = 10,543 / 17,144 / 22,422 / 26,823;
  top-10 coverage 0.1249; top-20 coverage 0.1634.
- A5: mean 7.1330, median 7, IQR 2.0, length-1 share 0.0000.
- A6: repeated-sign text share 0.0524; adjacent-repeat share 0.0000;
  exact-duplicate text share 0.0546.

## A2 / A3 permutation tests (observed full corpus; null from the disclosed subsample)

All six administered tests clear the corrected bar. p = 0.0010 is
the floor of the frozen p-form at 1000 reps (zero exceedances).

| Test | Observed | Null mean | Null SD | p | Bar | Verdict |
|---|---|---|---|---|---|---|
| A2 Egyptian | 0.1896 | 0.0000 | 0.0110 | 0.0010 | 0.001667 | SUPPORTED |
| A2 Cuneiform | 0.4060 | -0.0011 | 0.0196 | 0.0010 | 0.001667 | SUPPORTED |
| A2 Greek | 0.2247 | 0.0000 | 0.0092 | 0.0010 | 0.001667 | SUPPORTED |
| A3 Egyptian | 0.3233 | 0.8092 | 0.0018 | 0.0010 | 0.001667 | SUPPORTED |
| A3 Cuneiform | 0.3312 | 0.8678 | 0.0016 | 0.0010 | 0.001667 | SUPPORTED |
| A3 Greek | 0.6493 | 0.9597 | 0.0013 | 0.0010 | 0.001667 | SUPPORTED |

## B1-style profile distances to the program corpora

Observed distance: full comparator vector against the landed program
vectors, z-standardised with the landed Battery A/B three-program
means and SDs held fixed. Null: text-label permutation over the
comparator test subsample pooled with the FULL program-corpus texts,
group sizes preserved, 1000 reps. "SUPPORTED" means the observed
distance beats the label-permutation bar as frozen (the profiles are
separated beyond label exchangeability); it asserts no decipherment,
reading, or affiliation, and for Egyptian it is a contact/genre
channel measurement only.

| Pair | Distance | Null mean | p | Bar | Verdict |
|---|---|---|---|---|---|
| Cuneiform — Indus | 10.2742 | 2.2119 | 0.0010 | 0.001111 | SUPPORTED |
| Cuneiform — Meroitic-dev | 11.0659 | 2.1314 | 0.0010 | 0.001111 | SUPPORTED |
| Cuneiform — Eteocypriot-dev | 10.3371 | 10.3576 | 0.1908 | 0.001111 | NOT SUPPORTED |
| Egyptian — Indus | 6.1704 | 0.3940 | 0.0010 | 0.001111 | SUPPORTED |
| Egyptian — Meroitic-dev | 10.5887 | 3.4927 | 0.0010 | 0.001111 | SUPPORTED |
| Egyptian — Eteocypriot-dev | 9.8964 | 12.1742 | 0.6354 | 0.001111 | NOT SUPPORTED |
| Greek — Indus | 7.7685 | 0.3029 | 0.0010 | 0.001111 | SUPPORTED |
| Greek — Meroitic-dev | 11.3436 | 3.3237 | 0.0010 | 0.001111 | SUPPORTED |
| Greek — Eteocypriot-dev | 9.2669 | 9.7206 | 0.8322 | 0.001111 | NOT SUPPORTED |

The three NOT SUPPORTED results are exactly the three pairs pooling
Eteocypriot-dev: with 2 program texts in the pool, the label
permutation null is dominated by which group those 2 texts land in,
and each observed distance falls at or below its null mean — the
same artefact Battery B recorded for its Eteocypriot pairs. These
are the frozen test's outcomes on the held surfaces, reported as
computed; they are not evidence about the underlying scripts, and
they are not evidence that any comparator resembles Eteocypriot.

## Named gaps — NOT ADMINISTERED, nothing substituted

The census's named gaps stand as gaps and were not tested: Linear A
(census item 7), Proto-Elamite (item 9), Cypriot beyond SilCoinCy
(item 10), Brahmi and Kharoshthi (item 11), Old Nubian (item 12).
No unverified source was substituted for any of them.

## Consequences for the comparator expansion analysis (its Section 6)

The expansion analysis (goal record
`spec135-comparator-expansion-analysis-2027-01-01.md`) was written
before these results and named three dependencies:

1. Greek separation: Greek separates from Indus and from
   Meroitic-dev under B1 (both SUPPORTED) but does NOT separate from
   Eteocypriot-dev (NOT SUPPORTED). The analysis's condition for the
   ranking to stand — separation from all three program corpora — is
   therefore NOT met, and its stated consequence applies: Linear B
   is promoted to priority 1 in the Wave 2 registration. The cause
   is on this record's face: the failing leg is the 2-text
   Eteocypriot pooling artefact, not a measured resemblance between
   Greek and Eteocypriot.
2. Cuneiform genre mix: Battery C administered the CDLI bulk
   undifferentiated, as designed; no genre split was run, so no
   genre-dominance verdict arises from Battery C and no Section 6.2
   consequence is drawn either way.
3. Egyptian: its distances carry no ranking consequence, per the
   binding contact/genre rule, as the analysis itself states.

No bar was moved, no measure added post hoc, no tuning was
performed. Held-out, sealed, and reserve material was never opened.
