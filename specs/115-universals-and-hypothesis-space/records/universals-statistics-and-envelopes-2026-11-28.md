# Spec 115 Part 1 — Deliverable B: Statistics and Envelopes

## 0. Objects and strata

A **corpus** is a list of sequences; a **sequence** is a list of discrete
tokens (signs or words). Every statistic is computable mechanically from
the sequence list alone. Statistics are computed in one of two **strata**,
and every bound is per-stratum:

- **sign stratum** — tokens are the writing system's signs (letters,
  syllabary signs, characters, Meroitic signs). Bigram support K = 50.
- **word stratum** — tokens are word forms. Bigram support K = 200.

A candidate is scored in the stratum of the object it claims: a claimed
sign inventory / sign-level reading against the sign envelope, a claimed
gloss set / word-level segmentation against the word envelope.

**Applicability floors.** A corpus is scoreable under this layer only if
it has ≥ 1,000 tokens and ≥ 50 sequences. Below the floors the layer
returns NOT TESTABLE (it does not pass or fail the candidate).

**Corpus-size matching.** Several statistics are N-dependent (ttr,
hapax_share, heaps_beta, V at word level). The panel was therefore
measured at two sizes: full size (sign cap 30,000 tokens; word cap
15,000 tokens) and the **5,611-token prefix** (the Indus profile token
count, Spec 110 revision record). Bounds derive from the UNION of the
two sizes, so a candidate at any N in [5,611, 30,000] (sign) or
[5,517, 15,028] (word) is compared against known systems measured at
comparable sizes. Candidates with N above the panel range should be
scored on a 30,000/15,000-token prefix as well as in full.

## 1. The widening rule W (fixed before any program corpus was scored)

Bounds are the panel's observed [min, max] over the union of sizes,
widened mechanically per statistic family:

| Family | Rule |
|---|---|
| proportions in [0,1] (top1_share, tail50_mass, hapax_share, ttr, pos_confined_share, dup_rate, cond_ratio) | [min − 0.05, max + 0.05], clipped to [0,1] |
| V (count) | [floor(min / 1.5), ceil(max × 1.5)] |
| H1_bits | [min − 0.75, max + 0.75] |
| MI_bits | [min × 0.5, max × 1.5] |
| exponents (zipf_alpha, heaps_beta) | [min − 0.20, max + 0.20] |

This rule was fixed in the harness before the panel values were read off
and before any violation was scored. No bound was hand-adjusted after
the fact; where a bound is vacuous or weak, validation.md says so.

## 2. Statistics: definitions, universals, envelopes

Entropy definitions (the layer's naming discipline, stated once and used
everywhere): with adjacent within-sequence pairs (X, Y) — never pairs
across a sequence boundary —

- H1 = −Σ p(x) log2 p(x), the unigram entropy (full support).
- HX, HY = entropies of the first / second elements of the pairs;
  HXY = joint entropy of the pairs.
- **H(Y|X) = HXY − HX** (proper conditional entropy).
- **I(X;Y) = HY − H(Y|X) = HX + HY − HXY** (proper bigram mutual
  information).
- Bigram statistics are computed on a reduced support: the top-K types
  (K = 50 sign, 200 word) are kept and every other type is mapped to a
  single symbol OTHER, because plug-in entropy estimators on unbounded
  support are dominated by finite-sample bias. H1_reduced is the unigram
  entropy of that same reduced stream, and **cond_ratio =
  H(Y|X) / H1_reduced** — numerator and denominator on the same support.
  (An earlier draft of this harness divided by the full-support H1; that
  mixed supports and was corrected before filing. The correction is
  recorded in validation.md.)

| # | Statistic | Definition | Universal operationalized (source) |
|---|---|---|---|
| T1 | V | number of distinct types | Bounded sign inventory (S1, S2, S16–S18) |
| T2 | top1_share | token share of the most frequent type | Frequency concentration (S7, S8) |
| T3 | tail50_mass | token share of types with rank > 50 | Rank-frequency tail shape (S7, S9) |
| T4 | hapax_share | share of types occurring exactly once | Type-token structure (S9, S14) |
| T5 | ttr | V / N | Duality of patterning: recombination keeps V/N low (S13) |
| T6 | zipf_alpha | −(OLS slope of log10 freq vs log10 rank), ranks 1..min(V,100) | Zipf's law, α ≈ 1 at word level (S7) |
| T7 | H1_bits | unigram entropy, full support | Per-unit information band (S10, S12) |
| T8 | cond_ratio | H(Y|X)/H1_reduced, bigrams within sequences | Sequential dependence: entropy rate ≪ first-order entropy (S10, S11) |
| T9 | MI_bits | I(X;Y), bigrams within sequences | Sequential dependence (S10, S11) |
| T10 | heaps_beta | OLS slope of log V(prefix) vs log N(prefix) at prefix fractions 1/16…1 | Heaps/Herdan growth, sublinear (S14, S15) |
| T11 | pos_confined_share | among types with count ≥ 3, share whose occurrences fall in a single position class (initial / final / medial / only-in-length-1-sequence) | Positional patterning of real scripts (panel-derived; no published census — sources.md §8) |
| T12 | dup_rate | 1 − (distinct sequences / total sequences) | Formulaic vs free composition balance (panel-derived) |

## 3. The envelopes (panel-derived under rule W)

### Sign stratum (panel: Latin, Greek, Hebrew, Arabic, Japanese kana,
Chinese characters, Meroitic signs; full + 5,611-token prefix)

| Statistic | Bound | Panel observed range |
|---|---|---|
| V | [14, 2012] | 22 – 1,341 |
| top1_share | [0.011, 0.2083] | 0.061 – 0.1583 |
| tail50_mass | [0.0, 0.4999] | 0.0 – 0.4499 |
| hapax_share | [0.0, 0.4527] | 0.0 – 0.4027 |
| ttr | [0.0, 0.1937] | 0.0007 – 0.1437 |
| zipf_alpha | [0.6809, 2.3071] | 0.8809 – 2.1071 |
| H1_bits | [3.2341, 8.7437] | 3.9841 – 7.9937 |
| cond_ratio | [0.6281, 0.9433] | 0.6781 – 0.8933 |
| MI_bits | [0.2207, 1.8563] | 0.4413 – 1.2375 |
| heaps_beta | [−0.20, 0.812] | 0.0 – 0.612 |
| pos_confined_share | [0.0, 0.5441] | 0.0 – 0.4941 |
| dup_rate | [0.0, 0.7459] | 0.0034 – 0.6959 |

### Word stratum (panel: Latin, English, German, Meroitic words;
full + 5,611-token prefix)

| Statistic | Bound | Panel observed range |
|---|---|---|
| V | [1072, 6960] | 1,608 – 4,640 |
| top1_share | [0.0, 0.1025] | 0.0247 – 0.0525 |
| tail50_mass | [0.4687, 0.7744] | 0.5187 – 0.7244 |
| hapax_share | [0.5387, 0.8185] | 0.5887 – 0.7685 |
| ttr | [0.1536, 0.4854] | 0.2036 – 0.4354 |
| zipf_alpha | [0.4869, 1.1797] | 0.6869 – 0.9797 |
| H1_bits | [7.9952, 11.3074] | 8.7452 – 10.5574 |
| cond_ratio | [0.5661, 0.8467] | 0.6161 – 0.7967 |
| MI_bits | [0.3983, 2.5577] | 0.7967 – 1.7051 |
| heaps_beta | [0.458, 1.0034] | 0.658 – 0.8034 |
| pos_confined_share | [0.5354, 0.7661] | 0.5854 – 0.7161 |
| dup_rate | [0.0, 0.0783] | 0.0 – 0.0283 |

## 4. Reading the envelopes honestly

- Several bounds are one-sided in effect. Sign-stratum heaps_beta has a
  vacuous lower bound (−0.20) because closed sign inventories saturate
  (Latin reaches all 24 letters within the first prefix point, β ≈ 0):
  at sign level Heaps growth carries no falsifying power downward, and
  the layer does not pretend otherwise. Its upper bound (0.812) still
  falsifies inventories that keep growing like word vocabularies.
- Sign-stratum dup_rate's upper bound (0.7459) is weak because the
  alphabetic panel members take word-forms as sequences, and short word
  forms repeat heavily in real text (Hebrew 0.6959). It falsifies only
  extreme templating (the two-sign violation, 0.8383).
- Word-stratum top1_share's lower bound is 0.0 (the smallest panel value,
  Latin full-size 0.0247, minus the 0.05 margin clips at 0): the word
  envelope does not falsify on low top-share. Filed as a known gap.
- The sign V upper bound (2,012) is set by Chinese (1,341 × 1.5). It is
  consistent with the learnability region of sources.md §6 (jōyō 2,136;
  Chinese common-use 3,500 at the level of the full script, of which a
  16k-token classical corpus shows 1,341). A candidate sign inventory
  above 2,012 at panel corpus sizes is outside every measured known
  system AND above the largest inventory any schooling system requires
  adults to learn.
