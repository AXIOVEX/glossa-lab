# Custody amendment — gold lexicon and morphology (2026-12-05)

**Kind:** custody amendment record for the Spec 097 custody copy, filed
with the Spec 120 audit fix leg (see
`records/amendment-2026-12-05.md`, item A). The files below are a
custody copy (clone of MikeKovetsky/meroitic, custody HEAD
`145af0836c071e7c9796d37d4b36add00d347c8a`), not glossa-lab repo files;
they were corrected **in place** on tower-compute at
`~/.syncyard/worktrees/glossa/glossa-custody/spec097/meroitic-kovetsky-src/data/`
on 2026-12-05. No push to the upstream repository was made.

## Pins

| File | SHA-256 before (as filed in Spec 120) | SHA-256 after (2026-12-05) |
|---|---|---|
| `data/gold_lexicon.json` | `a7d0b0a9ea0ce0a0bdc6648025bf3661126073df252750cb72109b09b87fbb99` | `1215f194be37d3c03c22638a0710e55f4e5d80bc306b6fbd61b42ea7cc0c4055` |
| `data/gold_morphology.json` | `c5dc8f3479e81a270a3ee68a9f602c125dcc1211c5fa8b1f8091e56b4bf8a5b8` | `644a148d55adb1a72d2179cffebc9357fd14f3e750b34b5c54ce9cb5f943362d` |
| `data/inscriptions.jsonl` | `1e91e3a0c52626482bc4015b597df862e7818602dab48a7e870240ab2e567bc4` | unchanged |

## What changed

Gold lexicon (82 entries): every `corpus_token_count` set to the
registered-basis value of the Spec 120 audit census (filed sum 85,971 →
corrected sum 1,313; 66 values changed: 60 DEFECT, 6 BASIS-UNSTATED);
the registered basis statement filed beside the field in each entry
(`corpus_token_count_basis`), with the pre-audit filed value preserved
in each entry (`corpus_token_count_filed_pre_audit`); 30 `corpus_form`
spellings corrected to attested case (capital E/S/X/N lowered), with
capital-bearing `corpus_variants` corrected in the same motion and
case-collision duplicates removed; 21 `in_corpus` values corrected to
their true status (15 token-claims with zero exact-token occurrences, 2
substring-claims with zero substring occurrences, 4 false-claims that
occur as tokens), and the l- entry annotated on its face (its 19
exact-token occurrences are the homographic determiner -l; audit Leg C
C-6).

Gold morphology (26 entries): the 5 entries carrying the same capital
defect corrected (-o `E` → `e`; -lowi `lEwi` → `lewi`, variant `lE` →
`le`; qo-wi `qEwi` → `qewi`, variant `qE` → `qe`; -l variant `lE` →
`le`; ps- `pS` → `ps`, variants `piS` → `pis`, `bS` → `bs`), with
case-collision duplicates removed. After the fix, no `corpus_form` or
`corpus_variants` value in either file contains a capital letter.

**Effect:** no computed number in Spec 097, Spec 118 or Spec 120
changes; the filed counts had exactly one live consumer (Spec 120's
inventory `*_as_filed` exhibit field, annotated in the same landing).
Any future pin of the gold files must use the **after** pins above;
the before pins identify the pre-audit custody state.
