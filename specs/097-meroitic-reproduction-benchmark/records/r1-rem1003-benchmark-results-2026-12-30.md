# R-1 results — REM 1003 edition-disagreement benchmark (2026-12-30)

Study R-1 (Co-scientist card 1), registered in the goal record
`coscientist-cards-dispositions-complete-2026-12-29.md` §6,
executed under the owner commission of 2026-12-30. Execution
design: `records/r1-rem1003-benchmark-design-2026-12-30.md`
(committed before any computation; not revised after results).
Analysis script: `records/r1_rem1003_analysis.py` (plain
python3, standard library only). Alignment table:
`records/r1-rem1003-alignment-2026-12-30.csv` (378 loci;
SHA-256 `1b42a2f5c7563c1718429fe6a96882924ec8e95204fc4674b01ae35fa72da50a`).

## Input verification (re-verified at execution)

Custody root
`/home/tpierson/.chronomesh/worktrees/glossa/glossa-custody/spec097/meroitic-kovetsky-src/`:

| File | Bytes | SHA-256 | Verdict |
|---|---|---|---|
| `data/expansion/jea/griffith_jea4.jsonl` | 13,639 | `da998b5333bf9381b264e20b799336b8cc94322b4f938fb2182067bd1e7e4bef` | matches pin |
| `data/expansion/jea/sayce_rem1003.json` | 39,144 | `35fab4c5efcd742c7969c7282ef4a422ce21c6be127dc66efad04539b2baaa93` | matches pin |
| `data/expansion/jea/rem1003_comparison.json` | 5,429 | `37117624678910316aeced134bcd0165315617b70934995fda4f1e489236edba` | matches pin |

No Otten corpus material was accessed. The Kovetsky corpus row
for REM 1003 (`data/inscriptions.jsonl`: preferred
`otten:narrative:hamadab`, open reading `griffith:G-jea4-1003`)
was read as context only and not computed on. The repository
comparison files were used as cross-checks only (§6).

## Tokenizer reconciliation

Griffith stream (`text_std` tokenized per design §1): **344
tokens** — 328 word, 8 numeral, 8 gap (pure lost-sign runs).
Reconciliation against the record's own counts:

- The `lines` dict holds 345 tokens. The only per-line
  difference in the whole text is line 10: the dict splits the
  printed chunk `1·2` into `1` and `2`; the design tokenizer
  keeps the printed chunk whole. 344 + 1 = 345.
- Griffith's own `words: 337` = the 336 non-gap tokens + the
  same `1·2` split; the 8 pure lost-sign tokens are not
  counted as words in his count. The reconciliation closes
  exactly, with the single named residual.
- Doubt flags under the design rule: 56 Griffith tokens
  flagged (text-internal `?`/`(?)` marks plus `doubts`-list
  matches; the list carries 55 entries). The record's
  `uncertain: 38` is Griffith's narrower count of doubted
  words; the design rule, fixed in advance, is the broader
  sign-and-word mark count, and it is the rule the D2 context
  class uses.

Sayce stream: **354 records** — 328 word, 12 numeral, 14
lost-sign gap slots (8 on line 18, 3 on line 36, 3 on line
37), 36 doubt-flagged. These match the repository's own
`sayce_comparison.json` header (328 words, 12 numerals)
exactly.

## Coverage

Lines present in either file: 42. Lines aligned (both streams
non-empty): **42. Coverage 100%**, above the falsifier leg's
90% threshold.

## R1-1 — disagreement rate and concentration

Alignment produced **378 loci**: 320 paired and 58 only-slots.

| Locus class | Count | Share of loci |
|---|---|---|
| label match | 177 | 46.8% |
| label difference | 75 | 19.8% |
| boundary + label difference | 51 | 13.5% |
| gap extent or representation | 17 | 4.5% |
| Griffith-only slot | 24 | 6.3% |
| Sayce-only slot | 34 | 9.0% |
| boundary only | 0 | 0.0% |

**Tabulated disagreement rate: 201 of 378 loci = 53.2%.**
(The *boundary only* class is empty: no replace block's two
sides concatenated to the same letter stream, so every
boundary divergence in this text co-occurs with a label
divergence — e.g. line 1, where Sayce divides Griffith's
`yitnizebḫel` into `yitne` + `zebḫel`, with a letter
difference inside the division.) Only-slots concentrate on
line 18 (9 of 58), where the two files' line assignment
diverges around the lacuna at the line 17/18 boundary.

Uniformity tests (design §5; expected counts proportional to
each class's share of all loci; α = 0.05):

| Dimension | χ² | df | p | Uniformity |
|---|---|---|---|---|
| D1 line third | 4.469 | 2 | 0.107 | not rejected |
| D2 doubt | 12.184 | 1 | 0.00048 | **rejected** |
| D3 kind | 12.110 | 2 | 0.0024 | **rejected** |
| D4 gap adjacency | 9.221 | 1 | 0.0024 | **rejected** |

Disagreement rates per class:

- **D2 doubt:** doubt-marked loci 64/82 = **78.0%** disagree,
  vs unmarked 137/296 = 46.3%.
- **D3 kind:** numeral-involved loci 12/12 = **100%**
  disagree; gap-involved 18/19 = 94.7%; word-only 171/347 =
  49.3%. (The numeral concentration is the representation
  difference the design declared openly: Griffith prints
  Arabic numerals, Sayce's file prints Roman numerals, and no
  conversion was applied.)
- **D4 gap adjacency:** gap-adjacent loci 29/32 = **90.6%**
  disagree, vs not gap-adjacent 172/346 = 49.7%.
- **D1 line third:** lines 1–14 50.7%, lines 15–28 62.5%,
  lines 29–42 42.9% — a visible gradient, but consistent with
  uniformity at α = 0.05 (p = 0.107); no concentration is
  claimed on this dimension.

**Verdict on R1-1: SUPPORTED (not falsified).** Coverage is
100%, not under 90%. The disagreement rate is tabulated at
53.2% of aligned loci, and disagreement is not distributed
uniformly: it concentrates in the doubt-marked, numeral,
gap-involved, and gap-adjacent classes, with uniformity
rejected on three of the four pre-stated dimensions. The
falsifier's uniformity condition is not met.

## R1-2 — persistent short contexts

Windows over paired loci, within lines, only-slots breaking
windows (design §6):

| Depth | Eligible windows | Label-stable windows | Distinct persistent contexts (all forms) | Label-stable, both-sides-unmarked | Distinct, both-sides-unmarked |
|---|---|---|---|---|---|
| 2 | 263 | 90 | 77 | 72 | 62 |
| 3 | 208 | 44 | 41 | 32 | 30 |
| 4 | 158 | 18 | 18 | 12 | 12 |

The persistent set at the filed threshold (union over depths
2–4) is non-empty at every depth, in both the all-forms and
the both-sides-unmarked forms. The depth-4 persistent set, in
full (18 contexts):

`abrsl yekez kzisl aresli` · `arsli tkk yemêqe qebeswi` ·
`atbe tmêt ḫrpḫl armil` · `azblelḫe enêqe sb mteybeli` ·
`krtezs ḫrpḫe wsl tkt` · `kzisl arsli tkk yemêqe` ·
`meke azblelḫe enêqe sb` · `pezekeslke ḫrpḫlke qêleb wtezete` ·
`peštêlê pqrilke mnê nli` · `pqrlê peštêlê pqrilke mnê` ·
`qê pqrlê peštêlê pqrilke` · `sb meke azblelḫe enêqe` ·
`tkt amni arress amnp` · `tkt sb krteli artḫnêkewi` ·
`wsl tkt sb krteli` · `yekez kzisl aresli tkk` ·
`ḫrpḫe wsl tkt sb` · `ḫrpḫlke qêleb wtezete mk`

**Verdict on R1-2: SUPPORTED (not falsified).** Contexts of
length 2, 3, and 4 persist identically at aligned loci in
both readings (90, 44, and 18 label-stable windows); neither
falsifier leg (no context of length ≥ 2; empty persistent set)
is met.

## Normalization audit (separate; never counted as edition disagreement)

- Griffith `text_std` vs the `lines` dict (corpus spelling):
  344 aligned pairs, of which **195 (56.7%) differ** under the
  repository normalization (ê→o, š→S, ñ→N, ḫ→x, z→d, and
  word-division adjustments). This is the size of the
  normalization the benchmark was designed to keep out of the
  edition comparison.
- Sayce: **209 of 354 records (59.0%)** have a `corpus` field
  differing from the `griffith` field.

## Cross-checks

- `rem1003_comparison.json` header (Griffith 337 words, 42
  lines, 38 doubted words) matches the custody record's own
  fields and this study's reconciliation (§ above). Its
  `against` sections compare Griffith to Otten and to MNL,
  not to Sayce, and were not used further.
- `sayce_comparison.json`, on the repository's basis (both
  readings folded into corpus spelling, letter-level difflib
  over the whole text, a Griffith word agreeing when all its
  letters lie in shared stretches): 212 of 337 Griffith words
  agree (62.9%). This study, on its stated basis (edition
  spellings as printed, per-line token alignment): 177 label
  matches among 320 paired loci (55.3%). The divergence is
  from the bases, as the design predicted: the repository
  basis first re-spells both editions into the corpus
  spelling — erasing edition-level letter differences that
  are this benchmark's object — and its letter-stretch
  criterion tolerates the boundary shifts this study counts
  as disagreements; its population is Griffith words only,
  where this study's loci also carry the 58 only-slots. No
  figure was adjusted toward the other.
- The Co-scientist's earlier run reported depth-2/3/4 eligible
  windows 302/260/218 with label-stable 89/44/18. This study:
  eligible 263/208/158, label-stable 90/44/18. The
  label-stable counts agree at depths 3 and 4 exactly and
  differ by one window at depth 2; the eligible counts
  differ because this design's windows run only within lines
  over paired loci and break at only-slots, on the edition
  tokenization stated in the design — a smaller window
  population than a continuous-stream count. The one-window
  depth-2 difference sits inside the tokenization differences
  the design states (case folding and hyphen removal in
  labels); figures were not adjusted to match.

## Boundaries

Outcomes filed only. No standing is moved on any existing
claim, nothing is adjudicated, and no inference is drawn to
any other text. R1-1 and R1-2 enter the AEE claims ledger as
draft claims through the further-bundle route (bundle
`claims-r1.json` in this spec's folder, Phase C2 pattern);
the intake cascade is recorded separately.
