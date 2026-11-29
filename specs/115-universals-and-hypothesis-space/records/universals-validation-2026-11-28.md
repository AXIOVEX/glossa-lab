# Spec 115 Part 1 — Deliverable C (validation): Conformance Preflight Results

Harness: `harness.py` (this directory, self-contained, seed 115001).
Raw output: `validation-output.json` (this directory). Panel provenance:
`panel.md`. Statistics and envelope definitions:
`statistics-and-envelopes.md`. All numbers below are read from
`validation-output.json` as produced by the run of 2026-11-28 21:31 ET
on tower-compute (`/tmp/glossa-venv-113/bin/python harness.py`).

## 1. Method in one paragraph

Bounds were derived from the panel only, under widening rule W, which
was fixed in the harness code before panel values were read and before
any violation was scored. The panel was measured at full size and at
the 5,611-token prefix, and the bounds derive from the union of the two
sizes. The preflight then asks two things: (a) every panel member
inside every bound, at BOTH sizes — the non-trivial half is the prefix
check, since a statistic that drifts with N could pass at the size that
set the bound and fail at the other; (b) every constructed violation
rejected on at least the bound it was built to break.

## 2. Panel results (full size)

All 11 panel members are inside all 12 bounds of their stratum at full
size. No exceptions.

| Member | N | V | top1 | zipf α | H1 | cond_ratio | MI | verdict |
|---|---|---|---|---|---|---|---|---|
| latin-sign | 30,000 | 24 | 0.1224 | 1.8205 | 3.9978 | 0.7841 | 0.7428 | PASS all |
| greek-sign | 30,000 | 25 | 0.1192 | 1.1745 | 4.1552 | 0.8119 | 0.7100 | PASS all |
| hebrew-sign | 30,000 | 22 | 0.1102 | 1.1112 | 4.0192 | 0.8933 | 0.4413 | PASS all |
| arabic-sign | 30,004 | 36 | 0.1354 | 1.2906 | 4.3589 | 0.8244 | 0.7047 | PASS all |
| japanese-kana-sign | 30,005 | 139 | 0.0657 | 1.7147 | 5.4683 | 0.8070 | 0.9993 | PASS all |
| chinese-char-sign | 15,917 | 1,341 | 0.0610 | 0.8809 | 7.9937 | 0.8433 | 0.5951 | PASS all |
| meroitic-sign | 28,734 | 31 | 0.1561 | 2.1071 | 4.0577 | 0.6781 | 1.0610 | PASS all |
| latin-word | 15,010 | 4,640 | 0.0247 | 0.7328 | 10.5574 | 0.7967 | 0.7967 | PASS all |
| english-word | 15,027 | 3,226 | 0.0525 | 0.9797 | 9.0899 | 0.7349 | 1.2569 | PASS all |
| german-word | 15,028 | 3,059 | 0.0288 | 0.7750 | 9.3420 | 0.7451 | 1.3184 | PASS all |
| meroitic-word | 5,517 | 2,402 | 0.0462 | 0.9285 | 9.5864 | 0.6161 | 1.5858 | PASS all |

(Full 12-statistic rows for every member, and the prefix rows, are in
`validation-output.json` under `panel` and `panel_prefix5611`; the
per-bound pass/fail maps are under `panel_check` and
`panel_prefix_check` and contain no `false` entries.)

## 3. Panel results at the 5,611-token prefix

All 11 members are again inside all 12 bounds at the prefix size. The
prefix measurements are the size-matched comparison for Indus-profile
candidates (5,611 tokens). Two prefix values worth naming:

- chinese-char-sign at 5,615 tokens: V = 807, ttr = 0.1437,
  hapax_share = 0.4027 — the values that set the sign envelope's ttr
  and hapax ceilings. Even the most inventory-rich attested system, at
  exactly the Indus corpus size, uses 807 types for 5,615 tokens.
- meroitic-sign at 5,615 tokens: V = 24 of its 31 types seen,
  hapax_share = 0.125 (the full corpus has 0.0; at prefix size some
  signs have appeared once). This is why bounds derive from the union
  of sizes rather than full size alone.

## 4. Constructed violations (all at the Indus profile unless stated)

Lengths for violations (i), (ii), (iv), (v) are the pinned Indus
build's own sequence-length multiset (1,336 sequences, 5,611 tokens,
mean 4.2) — lengths only, no Indus sign identities. Violation (iii) is
built from the panel's Latin sign corpus at its full 30,000 tokens.

| Violation | Built to break | Result: bounds violated (measured vs bound) |
|---|---|---|
| (i) uniform-random stream, 40 signs iid uniform | frequency structure | **REJECTED.** zipf_alpha 0.0825 vs [0.6809, 2.3071]; cond_ratio 0.9477 vs upper 0.9433. The cond_ratio rejection is marginal (0.0044 over the bound); the zipf rejection is decisive. Its MI (0.2783) passes the MI bound [0.2207, …] — plug-in MI bias at 4,275 pairs over 40 signs is ≈0.26 bits, which is why MI alone is not the sequential falsifier at this size; cond_ratio and zipf carry it. Filed, not hidden. |
| (ii) one-sign-per-word logography: Frankenstein word stream, each distinct word mapped to a unique sign, Indus lengths | duality of patterning / inventory explosion | **REJECTED.** ttr 0.2958 vs upper 0.1937; hapax_share 0.6741 vs upper 0.4527; tail50_mass 0.5183 vs upper 0.4999. Honest nuance: its raw V (1,660) is INSIDE the V bound [14, 2012] — at 5,611 tokens a word-logography's inventory does not yet exceed the Chinese-anchored ceiling. What falsifies it is that its inventory is nearly all tail: two-thirds of its types occur once, where no attested sign system at this size exceeds 0.4027. A pure logography is excluded by the joint shape, not by V alone. |
| (iii) bigram-shuffled Latin: panel Latin sign sequences, tokens permuted within each sequence (unigrams exactly preserved) | sequential dependence | **REJECTED.** MI_bits 0.0797 vs lower 0.2207; cond_ratio 0.9807 vs upper 0.9433. Every unigram statistic is identical to the Latin panel member's (top1 0.1224, H1 3.9978, zipf 1.8205) — the rejection comes only from the sequential statistics, which is the design intent. |
| (iv) over-large inventory: 2,000 signs iid uniform, Indus lengths | inventory + frequency structure | **REJECTED on 7 bounds.** top1_share 0.0018 vs lower 0.011; tail50_mass 0.9342 vs upper 0.4999; ttr 0.3351 vs upper 0.1937; zipf_alpha 0.135 vs lower 0.6809; H1_bits 10.6879 vs upper 8.7437; MI_bits 0.0401 vs lower 0.2207; cond_ratio 0.9476 vs upper 0.9433. (Observed V = 1,880 of the 2,000 signs; V itself is inside its bound — the shape statistics reject it.) |
| (v) two-sign system: signs {A, B} iid p=0.5, Indus lengths | entropy floor / minimum inventory | **REJECTED on 7 bounds.** V 2 vs lower 14; top1_share 0.507 vs upper 0.2083; zipf_alpha 0.0406 vs lower 0.6809; H1_bits 0.9999 vs lower 3.2341; MI_bits 0.0005 vs lower 0.2207; cond_ratio 0.9996 vs upper 0.9433; dup_rate 0.8383 vs upper 0.7459. |

Every violation is rejected, each on at least the bound family it was
built to break, with the numbers above read from the raw output.

## 5. Findings about the bounds themselves (filed, not silently widened)

1. **No bound failed its own panel.** All 11 members pass all bounds
   at both measured sizes. No bound revision was needed or made after
   the panel was computed; rule W was not re-opened.
2. **Word-level Heaps β at panel sizes (0.658–0.8034) exceeds the
   textbook range (0.4–0.6, sources.md S14).** The textbook range comes
   from much larger corpora; β fitted over ≤15k-token prefixes is
   inflated. The envelope uses the panel range at matched sizes. Any
   future use of this layer on much larger corpora must re-derive the
   β bound at that size or score a capped prefix — stated in
   statistics-and-envelopes.md §0.
3. **cond_ratio support correction.** The first harness run divided
   H(Y|X) (computed on the top-K reduced support) by the full-support
   H1, which mixed supports and produced misleading ratios (Chinese
   0.3993). The filed harness defines cond_ratio = H(Y|X)/H1_reduced
   on the same reduced support throughout. The first run's output was
   discarded in full; all numbers in this file are from the corrected
   run. This is exactly the mislabelling failure mode the layer exists
   to avoid, so it is recorded rather than edited away.
4. **Weak/vacuous bounds** (also in statistics-and-envelopes.md §4):
   sign heaps_beta lower bound −0.20 (vacuous; closed inventories
   saturate), sign dup_rate upper 0.7459 (weak; word-form sequences
   repeat), word top1_share lower bound 0.0 (vacuous). The layer's
   falsifying power at sign level rests mainly on V, ttr, hapax_share,
   tail50_mass, zipf_alpha, H1_bits, cond_ratio and MI_bits; at word
   level on V, tail50_mass, hapax_share, ttr, H1_bits, cond_ratio,
   MI_bits, heaps_beta and pos_confined_share.
5. **Plug-in MI bias at small N.** At the Indus profile (≈4,275 pairs),
   a structureless 40-sign stream shows MI ≈ 0.28 bits from estimator
   bias alone. The MI lower bound (0.2207) sits below that bias level,
   so at this corpus size MI cannot by itself falsify a
   moderate-inventory structureless candidate; cond_ratio (upper
   0.9433) and zipf_alpha do. Users of the layer at small N should
   treat MI as corroborating, never as the sole sequential test.
6. **Meroitic-word widens the word envelope** (hapax ceiling 0.8185,
   ttr ceiling 0.4854 derive from it). It is the program's own control
   system measured honestly; excluding it would tighten the envelope
   at the cost of excluding the one word-level system the program
   actually holds ground truth for. Kept, and flagged here.

## 6. Reproduction

```
cd ~/.syncyard/worktrees/glossa/s115-drafts/part1
/tmp/glossa-venv-113/bin/python harness.py   # writes validation-output.json, seed 115001
```
Inputs: `panel_raw/` (hashes in panel.md), custody
`spec107/de-bello-gallico-gutenberg-218.txt`,
`spec105/meroitic.json`, `spec105/indus-derivation.json` (lengths
only), `kovetsky-src/data/inscriptions.jsonl`. The harness reads the
clone spec113-reg-20261128 nowhere; nothing in it was written to.
