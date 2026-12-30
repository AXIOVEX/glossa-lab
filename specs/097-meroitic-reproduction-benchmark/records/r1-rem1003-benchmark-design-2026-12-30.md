# R-1 execution design — REM 1003 edition-disagreement benchmark (2026-12-30)

Study R-1 (Co-scientist card 1), registered in
`coscientist-cards-dispositions-complete-2026-12-29.md` §6 (goal
record) under the owner commission of 2026-12-30. This design is
written and committed before any computation. It is not revised
after results are seen; any deviation forced by the data is
reported as a deviation in the results record, with its cause.

## Registered claims under execution

- **R1-1:** At aligned loci, the Griffith and Sayce readings of
  REM 1003 disagree on token identity or boundary at a tabulated
  rate, and the disagreements concentrate in identifiable context
  classes rather than distributing uniformly. *Falsifier:* the
  aligned table shows disagreement distributed uniformly across
  the table's context classes, or alignment completes for under
  90% of the two files' lines.
- **R1-2:** A stated set of short contexts (4 signs or fewer)
  persists identically at aligned loci in both readings.
  *Falsifier:* no context of length 2 or more persists
  identically, or the persistent set is empty at the filed
  threshold.

## Data of record (verified 2026-12-30, before design)

Custody root:
`/home/tpierson/.chronomesh/worktrees/glossa/glossa-custody/spec097/meroitic-kovetsky-src/`
(the Kovetsky repository copy held under CC BY 4.0).

| File | Bytes | SHA-256 |
|---|---|---|
| `data/expansion/jea/griffith_jea4.jsonl` | 13,639 | `da998b5333bf9381b264e20b799336b8cc94322b4f938fb2182067bd1e7e4bef` |
| `data/expansion/jea/sayce_rem1003.json` | 39,144 | `35fab4c5efcd742c7969c7282ef4a422ce21c6be127dc66efad04539b2baaa93` |
| `data/expansion/jea/rem1003_comparison.json` | 5,429 | `37117624678910316aeced134bcd0165315617b70934995fda4f1e489236edba` |

Constraints of record: no Otten corpus access; no inference to
any other text; `rem1003_comparison.json` (and the sibling
`sayce_comparison.json`) are cross-checks, never sources. The
Kovetsky corpus row for REM 1003 in `data/inscriptions.jsonl`
(preferred reading `otten:narrative:hamadab`, open reading
`griffith:G-jea4-1003`) is context only and is not computed on.

The two readings compared are the two *edition* streams only:

- **Griffith stream:** the single record's `text_std` field of
  `griffith_jea4.jsonl` (Griffith, JEA 4, 1917, §§1–21 over
  stela lines 1–42).
- **Sayce stream:** the 354 records of `sayce_rem1003.json`;
  the token of record is each record's `griffith` field (Sayce's
  reading transliterated into Griffith's alphabet — explicitly
  *not* the Griffith edition), with `printed`, `doubt`, and
  `kind` carried alongside.

Repository normalizations (`text_corpus`, the `lines` dict,
Sayce `corpus` fields) are never sources for the edition
comparison; they are tabulated separately as a normalization
audit (§7).

## 1. Griffith tokenization (of `text_std`)

1. Scan `text_std` character by character. A marker `(N)`
   (parenthesised integer) sets the current line to N and is
   removed from the token text. A token is assigned to the line
   on which its first character falls (so a word a line marker
   interrupts mid-word, e.g. `Aki(2)nizz`, belongs whole to the
   line where it starts — the same assignment Griffith's own
   `lines` dict uses).
2. Token boundaries are whitespace and the printed word
   divider `:`. A chunk is the maximal run of characters
   between boundaries.
3. A chunk consisting solely of `(?)` and/or `?` is not a
   token: it marks doubt on the preceding token.
4. **Printed form** = the chunk as printed, line markers
   removed, brackets and marks intact.
5. **Label** (the compared form) = printed form lowercased,
   with `(?)`, `?`, `(`, `)`, `[`, `]`, and `-` removed. Dots
   (lost signs), letters, digits, and `·` are retained: they
   are part of the reading, not editorial furniture. Case is
   folded because Griffith capitalises section-initial words
   where Sayce's file does not; hyphenation in Griffith
   (`qêre-yi`, `teñ-kelḫe`) is a print convention Sayce's file
   does not carry.
6. **Doubt flag** (Griffith side): the printed form contains
   `?` or `(?)`, or a `(?)` chunk attached under rule 3, or
   the token's label equals the label-normalised `word` of a
   `doubts`-list entry for the same line.
7. **Kind**: *numeral* if the label matches `^[0-9·]+$`;
   *gap* if the label is one or more `.` and nothing else;
   else *word*. Numeral labels are compared as printed
   (Griffith prints Arabic numerals; Sayce's file prints Roman
   numerals — no conversion is applied, so numeral loci will
   register their representation difference openly, inside the
   numeral context class, rather than being normalised away).

Reconciliation requirement: the tokenizer's output is checked
against the record's own counts (337 `words`, 38 `uncertain`,
42 lines) and against the `lines` dict's token count (345).
Every residual difference is enumerated by line in the results
record; the tokenizer is not tuned to force a match.

## 2. Sayce tokenization

1. One record = one token, in file order, on the record's
   `line`. Printed form = the `printed` field.
2. Label = the `griffith` field passed through the same label
   rule as §1.5.
3. **Lost-sign records** (`kind: "lost"`, `griffith` field
   empty, printed `.`): the token is a *gap slot* with label
   `.` (one lost sign, as its own `corpus` field prints). Gap
   slots are never dropped, so no false adjacency is created
   by normalisation. There are 14: 8 on line 18, 3 on line 36,
   3 on line 37.
4. **Doubt flag** (Sayce side): the `doubt` field is non-empty.
5. **Kind**: the record's `kind` (`word` / `numeral` / `lost`);
   `lost` is treated as *gap* in all classifications.

## 3. Line alignment and coverage

Lines align by line number. A line is *aligned* if both
streams yield at least one token on it. The coverage
denominator for the R1-1 falsifier leg is the number of lines
present in either file (union); coverage = aligned lines /
denominator. Both files span lines 1–42, so the denominator is
expected to be 42; the computed value is what is reported.

## 4. Token alignment within a line and locus classes

Within each aligned line, the two label sequences are aligned
with `difflib.SequenceMatcher` (autojunk off) over labels.
Opcodes become loci:

- `equal` blocks: one locus per pair.
- `replace` blocks: pairs in order up to the shorter side;
  leftover tokens become only-slot loci.
- `delete` / `insert` blocks: one only-slot locus per token.

Each locus receives exactly one class, by this precedence:

1. **label match** — paired, labels identical.
2. **gap extent or representation** — paired, labels differ,
   and either side is a gap token or either label contains a
   `.` (a lost sign is involved in the difference).
3. **boundary only** — paired inside a `replace` block whose
   concatenated Griffith labels equal its concatenated Sayce
   labels, while the paired labels themselves differ (the two
   editions divide the same letter stream differently).
4. **boundary + label difference** — paired inside a `replace`
   block with unequal side counts whose concatenations differ.
5. **label difference** — paired, labels differ, none of the
   above.
6. **Griffith-only slot** / **Sayce-only slot** — unpaired
   tokens (including gap slots left unpaired).

A **disagreement locus** is any locus not of class 1. The
R1-1 tabulated rate is disagreement loci / all loci, reported
overall and per class.

## 5. Context classes for R1-1 (fixed in advance)

Every locus is classified on four dimensions, fixed here and
not revised after results:

- **D1, line third:** lines 1–14 / 15–28 / 29–42, by the
  locus's line.
- **D2, doubt:** *doubt-marked* if either side's token carries
  its side's doubt flag (an only-slot: its own token's flag);
  else *unmarked*.
- **D3, kind:** *numeral-involved* if either side's token is a
  numeral; else *gap-involved* if either side's token is a gap
  token; else *word-only*. (Precedence numeral > gap > word.)
- **D4, gap adjacency:** *gap-adjacent* if the locus is
  gap-involved (D3 rule) or immediately precedes or follows a
  gap-involved locus in its line's locus sequence; else *not
  gap-adjacent*.

**Uniformity test.** For each dimension separately: a
chi-square goodness-of-fit test of the observed disagreement
counts per class against expected counts proportional to each
class's share of *all* loci, significance level α = 0.05.
Per-class disagreement rates are reported alongside.

**R1-1 verdict rule.** R1-1 is *supported* iff coverage ≥ 90%,
at least one disagreement locus exists, and at least one
dimension rejects uniformity at α = 0.05. R1-1 is *falsified*
iff coverage < 90% or every dimension is consistent with
uniformity. (A tabulated disagreement rate of zero would leave
nothing to concentrate and is reported as falsified on the
uniformity leg, there being no non-uniform distribution.)

## 6. R1-2 persistent contexts (filed threshold)

Windows run over **paired loci only**, in locus order, never
crossing a line boundary; an only-slot locus breaks a window.

- An *eligible window* of depth d ∈ {2, 3, 4} is d consecutive
  paired loci in one line.
- A window is *label-stable* if every locus in it is a label
  match.
- The *persistent set at depth d* is the set of distinct label
  sequences of label-stable windows of depth d (at a match
  locus both sides' labels are identical, so one sequence
  serves both readings).
- **Filed threshold:** the claim's persistent set is the union
  over depths 2–4. R1-2 is *falsified* iff the depth-2
  label-stable count is 0 (no context of length 2 or more
  persists identically) or the union set is empty; otherwise
  *supported*, with the sets as filed here.
- Reported per depth: eligible windows, label-stable windows,
  distinct persistent contexts — each in two forms: **all
  forms**, and the **both-sides-unmarked subset** (no token in
  the window doubt-flagged on either side). The depth-4
  persistent set is listed in full in the results record.

## 7. Normalization audit (separate; never edition disagreement)

- **Griffith:** per line, the `text_std` labels are
  sequence-aligned (same aligner) against the `lines` dict's
  tokens for that line (Griffith's word division in corpus
  spelling). Aligned pairs whose strings differ (compared
  case-folded, as printed) are counted as normalization
  differences; per-line token-count differences are reported.
- **Sayce:** records whose `corpus` field differs from the
  `griffith` field are counted, overall and per line.
- Neither count enters the R1-1 disagreement rate or any
  locus class.

## 8. Cross-checks (never sources)

- `rem1003_comparison.json`: Griffith 337 words, 42 lines, 38
  doubted words (its `against` sections compare Griffith to
  Otten and to MNL, not to Sayce; only its Griffith header
  figures cross-check this study).
- `sayce_comparison.json`: on the repository's own basis
  (corpus spelling, letter-level difflib over the whole text),
  212 of 337 Griffith words agree with Sayce (folded). This
  study's basis differs (edition spellings as printed, token
  alignment per line), so its agreement count is expected to
  differ; the results record explains the divergence from the
  stated bases rather than adjusting toward either figure.
- The Co-scientist's earlier run reported depth-2/3/4 eligible
  windows 302/260/218 with label-stable 89/44/18. If this
  study's window counts differ, the results record explains
  the difference from this design's stated tokenization and
  window rules rather than adjusting to match.

## 9. Outputs

- The alignment table (one row per locus) as CSV, with printed
  forms, labels, locus class, both doubt flags, both kinds,
  and the four context-class assignments per locus.
- A results record carrying: input verification, tokenizer
  reconciliation, coverage, the tabulated disagreement rate
  overall and per locus class, the four uniformity tests, the
  R1-2 window tables and persistent sets, the normalization
  audit, the cross-check comparison, and the two verdicts
  stated strictly against the registered falsifiers.
- The analysis script, deterministic, plain python3, standard
  library only, re-runnable against the custody files.
