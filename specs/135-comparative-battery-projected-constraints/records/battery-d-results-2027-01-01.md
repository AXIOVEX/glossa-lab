# Battery D results — Spec 135 (2027-01-01)

Execution of Battery D (CONTEXT sub-studies D1, D2, D3) under the landed
freeze: `records/battery-freeze-2027-01-01.md` (registration PR #960, merge
`e5bc0b06`). Owner commission: Glossa-Lab chat, 2027-01-01 07:07 EST.
Execution code: `records/execution-d/run_battery_d.py`. Machine-readable
output: `records/execution-d/battery-d-results.json`. Every number below was
recomputed at run time from the pinned surfaces listed. No result claims are
intaken in this record's landing PR.

Frozen parameters used throughout: master seed 1352027; permutation reps
1000; significance bar p < 0.01; Bonferroni correction within each sub-study
family across the tests actually administered (D3: across corpora and across
the two distributions, per the freeze's "Bonferroni across corpora").
Meroitic held-out, sealed, and reserve material was never opened; the only
Meroitic input is the Spec 097 development-only export, whose 271 rows all
carry `partition=development` on their face (recomputed at run time).

## Surfaces and pins (SHA-256, recomputed at run time)

| Surface | Pin |
|---|---|
| Indus canonical `glossa-corpus/indus/canonical/objects.jsonl` (repo) | `e24f42a95ee4cc1fdb16c789c3edfb937993ed7c82223d6daa96d66895174ae5` |
| Indus canonical `glossa-corpus/indus/canonical/sign_instances.jsonl` (repo) | `6af8629b23607c058ff19537017fb952ecace1f1651cc8ef9aa749f6addadfa5` |
| Indus canonical `glossa-corpus/indus/canonical/sign_crosswalk.json` (repo) | `68cf6b5869b2781e582f10f03519c6521c4d5542859064f5163ba0331fcdd87c` |
| Eteocypriot Spec 096 frozen corpus `specs/096-eteocypriot-program/corpus/corpus.json` (repo) | `130f5d3a7a3a0ca1b4f6e52be4730f1aee27f5b830b83e1461583e334a44aff8` |
| Meroitic development export `specs/097-meroitic-reproduction-benchmark/records/meroitic-dev-frame-occurrences-v1.csv` (repo) | `0366ec67070dc58d383dc4a4b7108b03919808759c51dcd45c2cc6978258860a` |
| Holdat seal join, tower custody `glossa-custody/expansion-phase-c1-2026-12-28/holdat-iconography/holdat_per_seal_iconography.jsonl` | `b4c1927b10117cf0963cff5f3a922dff9dd342826cd1b6ea15269c65d5c48a69` |
| SilCoinCy syllabic records, tower custody `glossa-custody/expansion-phase-c1-2026-12-28/silcoincy/silcoincy_cypriot_syllabic.jsonl` | `c256cc033b12f69255e14bf6a390e359cdb6d321f3e1bfa8bad6a0ff601b74c9` |
| SilCoinCy all-coins audit file, same custody directory, `all_coins_parsed.jsonl` | `76b33a3e183acc3c8e13ce755dc1f8388519adfedfd277e7143788dd65e3c138` |

All pins match the comparator census record of 2027-01-01. Run venue:
mini-server, under a systemd-run user scope (MemoryMax=2G, CPUQuota=150%),
detached and polled.

## D1 — Cultural context

### D1(i) Indus per-site sign diversity vs object counts — NOT SUPPORTED

Surface: Indus canonical objects carrying both a non-null `site_name` and a
sign-instance sequence: 966 of 3,085 sequenced objects, across 6 sites.
Statistic: Spearman rho between per-site object count and per-site distinct
sign count. Null: site labels permuted among the sequenced objects (site
sizes preserved), 1000 reps, seed 1352027.

| Site | Objects | Tokens | Distinct signs |
|---|---:|---:|---:|
| Mohenjo-daro | 839 | 3,918 | 350 |
| Harappa | 110 | 504 | 133 |
| Chanhu-Daro | 7 | 32 | 21 |
| Sutkagen-Dor | 6 | 31 | 24 |
| Lothal | 3 | 9 | 8 |
| Kalibangan | 1 | 1 | 1 |

Observed rho = 0.9429. Permutation-null mean rho = 0.9828. Raw p = 0.9890
(two-sided, (1 + #{|null| >= |observed|})/(1 + 1000)). One D1 test was
administered, so the Bonferroni factor is 1 and the corrected p is 0.9890,
which does not meet the frozen bar p < 0.01. Verdict: **NOT SUPPORTED**.
The observed diversity-by-site pattern is what the size-preserving
permutation null itself produces; it does not beat that null.

### D1(ii) Positional profiles by artifact type — NOT ADMINISTERED (gate named)

Fields that existed, recomputed at run time:

- Indus canonical `objects.artifact_type` exists. On the 3,085 sequenced
  objects its only value is `seal` (the remaining canonical objects carry
  `unknown`, which is the absence of a type, not a type, and carry no
  sign-instance sequences).
- Holdat join `form` exists (1,670 rows), but it takes 1,670 distinct
  values, one per seal: it is a per-seal identifier, not an artifact-type
  category. The join carries no sign sequences (fields: `seal_id, form,
  cisi_number, site, iconography, n_tokens`).

Gate: the frozen test requires positional profiles compared across
artifact types; fewer than 2 artifact types carry sequenced texts on any
held surface, so the permutation test cannot be administered. Verdict:
**NOT ADMINISTERED**, gate as stated. No substitute grouping was used.

### D1(iii) SilCoinCy vs a Cypriot comparator — NOT ADMINISTERED (gate named); within-SilCoinCy profile reported as measurement only

Gate: no external Cypriot comparator was admitted by the census (census
item 10 is a named GAP; SilCoinCy is the only held Cypriot surface), so the
frozen comparative leg ("vs the Cypriot comparator if admitted") is
**NOT ADMINISTERED**.

Within-SilCoinCy profile (measurement only, no test, no verdict), verbatim
legend strings as held, no normalisation; legend length = Unicode
character count of the held legend string:

- 776 coins enumerated (all-coins file); 228 syllabic records; 271 Unicode
  legends (obverse + reverse).
- Legend length: mean 6.43, median 5, min 1, max 23 characters.
  Distribution: 1:57, 2:1, 3:49, 5:40, 6:4, 7:25, 8:4, 9:35, 10:1, 11:15,
  12:4, 13:15, 14:4, 15:4, 17:4, 19:2, 20:1, 21:3, 22:1, 23:2.
- 143 distinct legend strings; 73 distinct Unicode characters across all
  legends.

## D2 — Atmosphere / climate — NOT ADMINISTERED in all three spheres (gate named)

Recomputed bin counts at run time (the census numbers were not carried):

- **Indus sphere: 0 usable century bins.** The canonical objects were
  scanned field by field at run time; no per-object date, century, or year
  field exists on the held surface (25 fields scanned, none date-like), so
  no dated text counts can be binned.
- **Meroitic sphere: 0 usable century bins.** The development export was
  scanned field by field at run time (25 fields); it carries genre,
  stratum, and site fields but no date, century, or year field.
- **Cyprus / E. Mediterranean sphere: 2 usable century bins** over all
  held dated texts (4th and 5th centuries BCE), recomputed by parsing the
  held prose `date` field of each of the 6 Spec 096 inscriptions: ICS 196,
  Androkles A, Androkles B, ICS 194-195, and ICS 193 fall in the 4th
  century BCE; ICS 217 falls in the 5th century BCE. On
  development-labelled texts alone the count is 1 bin.

Gate: the freeze requires at least 8 usable century bins per sphere;
every sphere falls below it. The frozen Spearman / block time-shuffle
test was therefore not run for any sphere. Verdict per sphere:
**NOT ADMINISTERED**, gate as stated. This leg records temporal
correlation only in its registered form; no causal claim is registered,
made, or permitted for D2. (The census's paleoclimate proxy admissions
and the named Nile / NE Africa proxy gap stand as recorded there; the
gate that stops this leg is the dated-text bin count, in every sphere.)

## D3 — Astronomy

### D3(i) Calendrical counts — NOT SUPPORTED in every corpus and distribution administered

Frozen target set {7, 12, 13, 27, 28, 29, 30, 354, 365}. Statistic: mass
(count of texts) whose length falls in the target set. Null: the smoothed
permutation null as implemented in the execution code — replicate corpora
of the same n drawn iid from the Gaussian-kernel-smoothed (bandwidth 1.0
length unit) empirical length distribution over integer lengths >= 1,
1000 reps, seed 1352027; p = (1 + #{replicate mass >= observed mass}) /
(1 + 1000). Bonferroni factor 6 (3 corpora x 2 distributions actually
administered); bar p < 0.01 on the corrected p.

| Corpus (lawful surface) | Distribution | n texts | Target mass | Share | Raw p | Corrected p | Verdict |
|---|---|---:|---:|---:|---:|---:|---|
| Indus canonical (sign-instance sequences) | sequence length | 3,085 | 234 | 0.0759 | 0.8951 | 1.0 | NOT SUPPORTED |
| Indus canonical | per-object sign count (coincides with sequence length on this surface) | 3,085 | 234 | 0.0759 | 0.9201 | 1.0 | NOT SUPPORTED |
| Eteocypriot, development-labelled only (ICS 196, the only development text with a segmented surface; length 54) | sequence length | 1 | 0 | 0.0 | 1.0 | 1.0 | NOT SUPPORTED |
| Eteocypriot, development-labelled only | per-object sign count (same surface) | 1 | 0 | 0.0 | 1.0 | 1.0 | NOT SUPPORTED |
| Meroitic development export (83 distinct inscription texts from 271 development rows) | sequence length (word-token count of `original_text_std`) | 83 | 13 | 0.1566 | 0.6783 | 1.0 | NOT SUPPORTED |
| Meroitic development export | per-object sign count (letter-character count of `original_text_std`) | 83 | 18 | 0.2169 | 0.3367 | 1.0 | NOT SUPPORTED |

Indus length distribution (for the record): lengths 1-14 only; the mass
at targets comes from length 7 (230 texts), 12 (1), and 13 (3); no text
reaches any target above 13. No corpus's target mass beats its smoothed
null at the frozen bar. Verdict for D3(i), every administered leg:
**NOT SUPPORTED**.

### D3(ii) Asterism claims — NOT ADMINISTERED (shape gate named)

At run time the held Indus sign crosswalk and the canonical objects were
scanned for any geometric or vector shape representation (shape, vector,
coordinate, geometry, polygon, or outline fields): none exists. The
crosswalk carries scheme IDs and short iconic glosses only, and no stated
matching tolerance is held. The one claim family on record, the Parpola
fish/star (min) family (AEE claims ledger `glossa-indus/ledger/claims.jsonl`
line 13; fish battery at
`research/indus/phase_reports/phase185_fish_sign_battery.json`, per census
item 15), therefore cannot be tested against the frozen chance-match
baseline. No Meroitic or Eteocypriot astral claims were found in the
census. Verdict: **NOT ADMINISTERED**, gate as stated. The Parpola claim
family is recorded as untested-at-the-gate: it is neither supported nor
refuted by this leg.

## Verdict summary

| Leg | Verdict |
|---|---|
| D1(i) per-site diversity vs object counts (Indus) | NOT SUPPORTED |
| D1(ii) positional profiles by artifact type | NOT ADMINISTERED (fewer than 2 artifact types with sequenced texts; Holdat `form` is a per-seal identifier) |
| D1(iii) SilCoinCy vs Cypriot comparator | NOT ADMINISTERED (no Cypriot comparator admitted); within-SilCoinCy profile is measurement only |
| D2 Indus sphere | NOT ADMINISTERED (0 usable century bins vs the frozen 8-bin gate) |
| D2 Meroitic sphere | NOT ADMINISTERED (0 usable century bins vs the frozen 8-bin gate) |
| D2 Cyprus / E. Mediterranean sphere | NOT ADMINISTERED (2 usable century bins, 1 on development texts alone, vs the frozen 8-bin gate) |
| D3(i) calendrical counts, all corpora and distributions | NOT SUPPORTED |
| D3(ii) asterism claims | NOT ADMINISTERED (no held shape representation or stated matching tolerance for the claimed signs) |
