# Study record — A-2 deciding test: corpus distribution of the folded hr tokens

Phase C2 of the source-expansion program, 2026-12-28. This file is the
registered study record for the test that conflict C-1 of the Phase A
Rilly 2010 extraction named as the decider for candidate A-2 (registered
in this package as claim C102-6). Sections 1–5 were written and
committed before the computation of §6 was run; §6 records the outcome
and was appended after the run. The outcome is a study result for
adjudication through the normal path: this record changes no gold
entry, no claim standing, and no count anywhere.

## 1. Question

Do the corpus tokens folded to hr — the bare form that the gold
lexicon's two entries ḫre « meal, food (eat) » (probable) and ẖr
« north » (probable) jointly claim — distribute between directional
and food/offering contexts, as the two-lexeme claim requires, or do
they pattern on one side only?

## 2. The claim and its falsifier (fixed before the run)

Claim A-2 (Phase A §5, verbatim): hr « nord » is a lexeme distinct
from *hre « repas » (conflict C-1).

Falsifier (Phase A §5, verbatim): every corpus token folded to hr
occurs where the food/offering reading is required or the directional
reading is impossible.

## 3. Basis

The Spec 120 §3 registered basis, unchanged: the Kovetsky inscriptions
file in custody (`inscriptions.jsonl`, SHA-256
`1e91e3a0c52626482bc4015b597df862e7818602dab48a7e870240ab2e567bc4`),
exact-text deduplicated to 368 distinct texts (the Otten-derived
example phrases are not in this file); tokenisation pipeline-v2
(lowercase, split on `[\s.]+`); the frozen Stage 4.4 partition
(SHA-256 of the distinct text, mod 10 == 0 → held; 335 development /
33 held) is reported alongside every count but does not gate the
study, which is a distribution over the whole basis.

Token population: every token equal to a `norm_form` (NFD diacritic
fold + h→x, as in pipeline-v2) of any filed form of either gold entry —
ḫre {ḫre, ḫr-, hre, xre} → {xre, xr}; ẖr {ẖr, hr, ẖrw, xr} → {xr,
xrw}; union {xr, xre, xrw}. Note, on the record: the bare token xr is
a counting form of BOTH entries (via ḫre's filed variant ḫr- and via
ẖr's corpus form xr), and the two gold entries' filed corpus token
counts (5 and 5) are counts over this one shared population. That
shared fold is the concrete form conflict C-1 takes in the corpus.

## 4. Context classification (cues fixed before the run)

Each occurrence is classified by cues evaluated on its own text only:

- **FOOD-A (counted commodity).** The token is immediately preceded
  in its text by a numeral token. A cardinal-direction lexeme cannot
  be numeral-quantified; a token so preceded is a measured commodity,
  and the directional reading is impossible there.
- **FOOD-B (offering formula).** The text is funerary (the corpus
  file's kind field) and contains a counting form of an established
  food/offering lexeme from the gold lexicon's certain food set —
  at « bread », ato « water » (counting forms at, ato, ate), asr
  « meat, animal » — the offering environment of the funerary
  benedictions.
- **DIR (directional).** The text contains a counting form of an
  established directional lexeme — teneke « west », yirewke « east »,
  yireqe « south » (counting forms teneke, yirewke, yereqe, yireqe) —
  or the token is xrw (the derivative the source glosses
  « northward »), or the text is REM 1061, the Kharamadoye
  establishing passage for the directional reading.

An occurrence is FOOD if a FOOD cue fires and no DIR cue; DIRECTIONAL
if a DIR cue fires and no FOOD cue; BOTH if both fire; NEITHER if none
fires. BOTH and NEITHER occurrences are reported individually and
count for neither side automatically.

## 5. Outcome rule (fixed before the run)

The two-lexeme claim's distributional support requires at least one
DIRECTIONAL occurrence — a context where the directional reading is
live and the food/offering reading is not required. If there are zero
DIRECTIONAL occurrences and every occurrence is FOOD-classified, the
falsifier's condition is met on this basis and the outcome is reported
as: the claim is falsified as a distributional claim over the program
corpus, for adjudication. Any other configuration is reported as it
lands, occurrence by occurrence.

Registered caveat, stated before the run: the directional lexeme's
establishing passage (Griffith 1912, pp. 12–13, the Kharamadoye
inscription, REM 1061) is outside this basis — REM 1061's row in the
corpus file carries no open text (its reading is not in the file), so
its derived forms (xrw « northward », xres) contribute no tokens here.
The test therefore decides the bare-token distribution only. If the
falsifier's condition is met, the residual basis for distinctness —
the Kharamadoye derived forms alone — is named in the outcome, not
hidden; what adjudication makes of that residue is adjudication's,
not this study's.

## 6. Outcome (appended after the run, 2026-12-28)

Executed exactly as registered in §§1–5 (script
`a2_run.py`, filed with the Phase C2 working papers in the Spec 102
custody extraction tree, `checks-c2/`, with its machine-readable
result `a2_result.json`). The corpus pin verified before counting
(SHA-256 `1e91e3a0…c4`); basis 368 distinct texts.

**Population.** 5 occurrences in total, all of them the bare token
**xr**. The fully written forms occur zero times as exact tokens:
xre 0, xrw 0. All 5 occurrences sit in the development partition; the
held partition contributes none.

**Classification.** All 5 occurrences are FOOD-classified; there are
no DIRECTIONAL, BOTH, or NEITHER occurrences.

| text | site / kind | position | cues |
|---|---|---|---|
| F.O. 14 | Faras, Western Palace — document (ostracon) | token 3 of 8, preceded by the numeral "3" | FOOD-A |
| F.O. 9 | Faras, Western Palace — document (ostracon) | token 5 of 7, preceded by the numeral "7" | FOOD-A |
| REM 0508 | Faras — funerary | final token (17 of 17) | FOOD-B (ato in text) |
| REM 0536 | Faras — funerary | final token (14 of 14) | FOOD-B (ato in text) |
| Sh. 2 | Shablul — funerary | token 16 of 19 | FOOD-B (at in text) |

The two ostracon occurrences are counted commodities in account
lists ("3 xr", "7 xr" among other quantified items): the directional
reading is impossible there. The three funerary occurrences close
benediction texts in the offering environment (ato « water » / at
« bread » present in each), in the recurring closing sequence
"… mXe p. xr".

**Outcome under the §5 rule.** Zero DIRECTIONAL occurrences and every
occurrence FOOD-classified: **the falsifier's condition is met on
this basis. Candidate A-2 is falsified as a distributional claim over
the program corpus.** The corpus distribution does not separate the
folded tokens into two context classes; on the registered basis the
bare form patterns only with the food/commodity side. This outcome is
reported for adjudication of claim C102-6 through the normal path;
this record itself changes no standing, and the gold lexicon is not
modified.

**The residue, named as registered in §5.** The directional reading's
own attestation was never in this test's population: the Kharamadoye
passage (REM 1061) carries no open text in the corpus file, and its
derived forms (xrw « northward », xres) are not exact tokens anywhere
in the basis. What this outcome decides is the question C-1 named —
the bare-token distribution. What it does not decide is whether the
Kharamadoye derived forms justify two lexemes on their own; that
question, and the disposition of the shared xr fold in the two gold
entries' counting forms (each entry's filed count of 5 is this same
5-token population), are for adjudication.
