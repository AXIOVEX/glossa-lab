# Spec 120 — Amendment 2026-12-05 (audit remediation)

**Kind:** amendment to the filed Spec 120 record (registration PR #896,
merge `84770956`; execution PR #898, merge `5e6dd4fd`). Filed by the
Spec 120 audit fix leg, 2026-12-05, on the audit records in the program's
audit dossier (Leg A requirement fidelity, Leg C construction and null,
gold census). **No filed number in Spec 120 is silently rewritten.** Every
correction below states the filed value and the corrected value on its
face. **Spec 120's filed outcome stands: all six candidates UNRESOLVED.**
The only filed number corrected anywhere in this amendment is the soreyi
null p99 (item B-2: filed 8.5057, corrected 8.5148); no outcome changes.

## A. Gold lexicon and morphology (custody correction)

The lexicon of record is a custody copy, not a glossa-lab repo file:
`glossa-custody/spec097/meroitic-kovetsky-src/data/gold_lexicon.json`
(clone of MikeKovetsky/meroitic, custody HEAD
`145af0836c071e7c9796d37d4b36add00d347c8a`). It was therefore fixed
**in place** in the custody copy, and the custody amendment record with
old and new pins is filed beside this amendment
(`records/custody-amendment-2026-12-05.md`).

- **A-1 `corpus_token_count` (60 DEFECT, 6 BASIS-UNSTATED of 82).**
  Every entry's count is set to the registered-basis value (Spec 120
  spec.md §3 basis: 368 distinct texts, example phrases excluded,
  exact-token matching against `norm_form` of headword, filed variants
  and filed `corpus_form`), per the census table
  (`census-gold-lexicon-82.csv`, Reg column). Filed sum 85,971;
  corrected sum **1,313**. The basis statement is filed in the lexicon
  beside the field (each entry now carries `corpus_token_count_basis`),
  and each entry preserves its pre-audit filed value in
  `corpus_token_count_filed_pre_audit`.
- **A-2 `corpus_form` spelling (30 DEFECT).** The 18 capital-E forms and
  the 12 internal/final capital S/X/N forms are corrected to their
  attested case (capitals lowered; no capital E occurs in any corpus
  token, and attested S/X/N are word-initial only). Capital-bearing
  `corpus_variants` in the same entries are corrected in the same
  motion, with duplicates created by the case correction removed.
- **A-3 `in_corpus` cross-field (22 flagged).** The 15 entries claiming
  `token` with zero exact-token occurrences are corrected to their true
  status (`substring` where the form occurs as a substring: st, tre-,
  dime, tke-, ms, npte, pedeme, tkk, ḫlbi, adb; `false` where it does
  not occur at all: mkdi, yireqe, akine, arome, kisri). The 2 entries
  claiming `substring` with zero substring occurrences (aroẖe-, pete)
  are corrected to `false`. Of the 5 entries claiming `false` while
  occurring, 4 are corrected to `token` (ḫre, pwrite, sḫi, apedemk);
  **l- is annotated, not corrected**: its 19 exact-token occurrences are
  the determiner -l, homographic with the verbal-stem entry (Leg C
  C-6), and the entry now carries an `in_corpus_note` stating this on
  its face.
- **A-4 Morphology appendix (26 entries).** The 5 entries carrying the
  same capital defect are fixed in the same motion: -o `E` → `e`;
  -lowi `lEwi` → `lewi` (variant `lE` → `le`); qo-wi `qEwi` → `qewi`
  (variant `qE` → `qe`); -l variant `lE` → `le`; ps- `pS` → `ps`
  (variants `piS` → `pis`, `bS` → `bs`).
- **A-5 Inventory cascade.** `records/control-inventory-2026-12-04.json`
  republishes the filed lexicon counts as
  `lexicon_corpus_token_count_as_filed` for 23 controls in the JSON. That field is
  **retained as filed** (it is labelled as-filed and D-10a discloses the
  defect) and each of the 23 entries now also carries
  `lexicon_corpus_token_count_registered_basis` with the corrected
  value, so the two records do not diverge. No Spec 120 computation
  consumes either field; no computed number in Spec 097, 118 or 120
  changes.

## B. Registration and record corrections

### B-1 (C-1) — Lexical control eligibility, registered here

Filed defect: spec.md §2 states the two-pass rule but never states the
eligibility filters that select the 12 lexical controls. The eligibility
rule as executed, now registered: **certain entries only; noun,
adjective and kinship categories only; no titles; no verbs; no deity or
place entries (those feed the auxiliary name template); one control per
distinct headword; no candidate form among the controls.** Under that
rule the qualifying forms **abr, asr, tewiseti, kdite, mkdi** were
omitted unregistered, and the verb **ked** (a referential content gloss,
a content lexeme under Pass B's own rule) was likewise omitted
unregistered. The completed inventory is the filed 12 plus those six;
completed pooled lexical development mass would be **643, not the filed
631** (abr 2 + asr 4 + tewiseti 6; kdite, mkdi, ked add 0).
**Sensitivity result, on its face (Leg C rerun):** with the completed
set, soreyi's penalised margin is 4.457 and its null p99 is 8.506 —
identical to the filed run; the only change anywhere is xolkete's
margin 0.448 → 0.414; **all six candidates remain UNRESOLVED — outcome
unchanged.** The same under-specification pattern in the auxiliary name
set is also registered here: the filed 8 omit the certain place entries
akine, arome, atiye, npte, pilqe with no registered reason; all five
have 0 development occurrences, templates are fitted on development
only, so the omission changes no template, score or null value.

### B-2 (C-2 / F-4) — Percentile computation corrected

Filed defect: the execution's p99 used sorted index
`int(0.99*999)-1` = index 988, the 989th smallest of 999 (approximately
the 98.9th percentile), instead of the nearest-rank 99th percentile
(index 989, the 990th smallest). The bar was therefore biased slightly
**easier** than registered. **Filed soreyi p99: 8.5057. Corrected
soreyi p99: 8.5148** (recomputed from the execution's own captured null
distribution; for asoreyi, xolkete and xolkte the neighbouring ranks
are tied at the filed value, so the correction changes nothing there).
soreyi's margin (4.46) fails the ≥10-nat leg independently and sits
about 4 nats below the p99 under either index: **outcome unchanged.**
The record copy of the execution artefact
(`records/execution-2026-12-04.py`) is corrected to the nearest-rank
computation in this same landing, with the filed and corrected values
annotated at the corrected line; `records/execution-results-2026-12-04.json`
carries an annotation stating the filed value, the corrected value and
that the filed outcome stands. TC-120-04's claim that §4 leaves "no
gap an execution could fill by choice" is **corrected**: the claim is
false (see B-1, B-5, B-7 and this item), and TC-120-04's own
implementation in `records/tc120-checks.py` — substring checks on the
spec text — cannot detect such gaps, so the no-gap claim was never
actually tested. TC-120-04 is to be read as corrected by this item.

### B-3 (F-1) — R-SEG remainder basis, §4 amended to the as-executed basis

Filed defect: §4 defines the R-SEG remainder as attested at ≥10
development occurrences "on this basis" (§3's union/`norm_form` basis);
the execution counted the remainder as a single raw token. **§4 is
amended to state the as-executed basis** (single raw development
token). Leg A's recount shows both bases force the identical R-SEG
model for every candidate:

| Candidate | Remainder(s) | Raw-token dev | §3-basis dev | R-SEG model (both bases) |
|---|---|---|---|---|
| soreyi | sorey | 0 | 4 | uniform |
| asoreyi | soreyi / asorey | 137 / 0 | 137 / 0 | soreyi profile |
| xolkete | xol / xolke | 7 / 0 | 7 / 0 | uniform |
| pxolkete | xolkete / pxol / pxolke | 23 / 2 / 1 | 23 / 2 / 1 | xolkete profile |
| xolkte | xolk | 2 | 2 | uniform |
| wisi | wis | 1 | 1 | uniform |

Every remainder that fails the ≥10 test fails it on both bases, and
every remainder that passes passes identically. The misread was inert
for every candidate.

### B-4 (F-2) — Missing sorey-variant report, filed here with corrected premise

Filed defect: inventory §5 mandated reporting the name template's
sorey-variant mass beside any soreyi outcome; the outcome record omits
it, and §5's premise was wrong. **The missing report:** the candidate
is **asoreyi**; sorey's counting forms are {asorey, asori, sere, sorey,
sori}, **none of which is a candidate form**; sorey's development mass
in the name template is **4** (tokens `sori` 3, `asori` 1) and its held
mass is **0**. There is no exact-token path by which a candidate
occurrence enters the name template. Sensitivity (Leg C): deleting
sorey from the name set entirely (pooled name dev 200 → 196) leaves
soreyi's margin (4.457) and p99 (8.506) unchanged and every outcome
UNRESOLVED. Inventory §5's premise ("sorey's filed variants include
asorey, a candidate") is corrected on the record by this item: asorey
is a variant of sorey, not a candidate.

### B-5 (F-7) — Results JSON tie-break artefact annotated

For the zero-occurrence candidates pxolkete and wisi,
`records/execution-results-2026-12-04.json` reports
`best_rival: R-LEX`: all four template scores are 0 on an empty
occurrence set, R-SEG scores −2.0 (the charge applied to nothing), and
the "best rival" is a dictionary-order tie-break over empty scores.
The outcome record already corrects this to "—". The JSON artefact is
annotated accordingly in this landing (annotation field added; no filed
value changed).

### B-6 (F-8) — §3 `norm_form` wording corrected

§3's "as in pipeline-v2" wording is imprecise: pipeline-v2's
`norm_form` additionally strips every non-[a-z] character, which would
reduce the hyphenated control qo-wi to `qowi`, a form that occurs
nowhere in the corpus. **The operative definition is §3's own**: NFD
diacritic fold + h→x (the execution additionally strips a leading/
trailing hyphen from the form side). The cross-reference to
pipeline-v2 is corrected on the record by this item; the execution
followed the operative definition and the inventory counts reproduce
exactly under it.

### B-7 (C-3, C-4, C-5) — Wording and pinning corrections

- **C-3:** "10 independent formative controls" (spec.md §2, KC-1)
  overstates the inventory's own flags: -lowi and qo-wi are registered
  composites and -b- is bound-internal, so **at most 7** of the 10 are
  independent in the strong sense. The wording is corrected on the
  record to "10 formative controls, of which at most 7 are strongly
  independent (see inventory D-3/D-4 flags)".
- **C-4:** Inventory D-9's "no template mass beyond smoothing"
  misdescribes the code: add-1 smoothing is per feature **category**
  (5/3/3), not over controls, so a zero-occurrence control contributes
  literally nothing — no mass and no smoothing. D-9's mechanism
  statement is corrected accordingly; no numeric effect.
- **C-5:** The following execution disciplines, unpinned in §4, are
  pinned here as executed: (i) the null uses **one sequential
  `random.Random(12001)` stream** serving all six candidates in
  candidate-list order, with no per-candidate reseeding (soreyi, first
  in the list, has the identical null under either reading); (ii) the
  R-SEG decomposition priority order is prefixes **ps, a, p**, then
  suffixes **kete, te, se, wi, l, o, i**, first qualifying remainder
  taken — verified never to bind on this data (each candidate has at
  most one qualifying decomposition). Also recorded: F-3 (the
  execution's `EXCLUDE` map additionally excludes -lowi's variant
  `l-o-wi` beyond §3's three named exclusions — inert, proven by the
  exact reproduction of the pooled formative masses 158 dev / 26 held)
  and F-6 (§5's self-check comparison set as executed is the four
  pooled templates only, R-SEG having no pooled template).

### B-8 — spec.md §3 `-l` figure: basis stated

Filed statement: "-l: 249, endswith, freeze basis" is BASIS-UNSTATED.
Corrected statement: a plain endswith-`l` count on the development
partition gives **261**; **249** reproduces only as endswith-`l`
**excluding the standalone token `l` itself**. The filed 438 is the
Spec 097 filed figure and is not reproducible from the pinned corpus
(it was taken over development texts plus example phrases that are not
in the custody file). This study's exact-token development count for
-l, **37**, reproduces exactly and is unaffected. The inventory unions'
31 dead counting forms (the hyphenated form qo-wi itself, which can
never match a corpus token, plus 30 variant counting forms with zero
exact-token occurrences) are noted here as **harmless but previously
unstated**: union semantics mean they contribute nothing, and they are
retained as filed rather than cleaned, so no filed result is touched.

### B-9 — Inventory builder filed

The inventory builder, previously only in the run directory
(`spec120-run/build_inventory.py`), is filed with the record it
produced as `records/build_inventory.py` in this landing. Re-running it
against the pinned custody files reproduces the filed
`control-inventory-2026-12-04.json` byte-for-byte in parsed content
(census-verified), excepting only the A-5/B-5 annotations added by this
amendment.

## C. Verdict carried forward

M-1 is confirmed. Requirement fidelity is substantially faithful. The
outcome stands: **all six candidates UNRESOLVED**, soreyi failing the
≥10-nat margin leg (4.46) and the null leg (4.46 < 8.5148 corrected
p99) independently, the other five failing the ≥3-held-occurrences leg.
The interaction with the big-run commission's claims-ledger discrepancy
is flagged only: that reconciliation belongs to that commission's red
team and is not touched by this amendment beyond the history-ledger
entry recording this landing.
