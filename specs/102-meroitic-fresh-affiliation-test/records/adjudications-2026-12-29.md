# Adjudication record — C102-6 falsified; the yirege/yireqe candidate closed, reading retained (2026-12-29)

**Spec:** 102-meroitic-fresh-affiliation-test
**Date:** 2026-12-29
**Act recorded:** the adjudication of claim C102-6 on the
registered A-2 study outcome, and the adjudication of the
yirege/yireqe reading-correction candidate filed by the
Phase C2 P-1 triage — the two items the Rilly 2010
source-expansion left for adjudication.

## 1. The owner's act

On 2026-12-29 the owner, Tristen Pierson, directed in the
Glossa-Lab chat (07:46 ET): "Yes do open items now, all of
them." Both adjudications were named open follow-ons in the
program status he approved that morning: C102-6's verdict on
the A-2 study outcome (Phase C2 record, §2: "reported for
adjudication of C102-6 through the normal path") and the
yirege/yireqe correction candidate (Phase C2 record, §3:
"That is a correction candidate for adjudication, not an
addition"). The decisions below are taken on the records as
filed, under the program's normal AEE adjudication path.

## 2. Item 1 — C102-6 (candidate A-2; conflict C-1)

### 2.1 The claim and the outcome it rests on

C102-6 states that hr « nord » (north) is a Meroitic lexeme
distinct from *hre « repas / nourriture » (meal, food) —
Rilly 2010, §3.3 fiche 14 (p. 126) against fiche 13 (p. 125).
Its registered falsifier: "Every corpus token folded to hr
occurs where the food/offering reading is required or the
directional reading is impossible."

The deciding test named in conflict C-1 was executed under a
study record registered in advance
(`records/a2-hr-distribution-study-2026-12-28.md`; §§1–5
committed before the run, outcome appended after; test case
TC-102-08, executed after landing, reproduced the filed
outcome exactly). Basis: the Spec 120 §3 corpus,
`inscriptions.jsonl` SHA-256 `1e91e3a0…c4`, 368 distinct
texts after exact-text deduplication. Outcome: the
population folded to hr is **5 occurrences, all the bare
token xr** (xre 0, xrw 0), all in the development partition,
and **all 5 are food contexts** — F.O. 14 ("3 xr") and F.O. 9
("7 xr"), Faras Western Palace ostracon accounts,
numeral-preceded counted commodities, where a directional
reading is impossible; and REM 0508, REM 0536 (Faras
funerary) and Sh. 2 (Shablul funerary), benediction closings
with ato/at in the text. DIRECTIONAL 0, BOTH 0, NEITHER 0.
**The falsifier's condition is met.**

### 2.2 Verdict

**C102-6 is adjudicated FALSIFIED — as a distributional
claim over the program corpus on the Spec 120 §3 basis.**
The scope is the claim's own: its filed boundary limits it
to distinctness as a distributional claim over that basis,
and the verdict travels with that boundary on its face.

The residue is carried on the verdict's face, as the study
record names it. The directional lexeme's establishing
passage (Griffith 1912, pp. 12–13, the Kharamadoye
inscription, REM 1061) lies outside the basis: REM 1061's
corpus row carries text=null, its only reading is not open
(Meroitic Newsletter 6, in copyright), and the derived
forms (xrw « northward », xres) contribute no tokens. The
claim is therefore **not tested against that passage**, and
this verdict does not decide it. If the corpus ever lawfully
absorbs REM 1061 into the basis, the question may be re-put.
The verdict also does not state which gold entry, if either,
the bare form belongs to — the claim's own does-not-establish
— and it moves no gold entry: each gold entry's filed corpus
count of 5 is this same shared 5-token population, and both
entries stand exactly as filed.

### 2.3 The standing change

The claims ledger (`glossa-indus/ledger/claims.jsonl`) is
append-only: a standing change is a new line, never an edit.
The change was made through the ledger's own standing-change
discipline — a `reclassification` entry appended through
`glossa_lab.ledger_intake.append_entry` on 2026-12-29:

- entry id
  `102-meroitic-fresh-affiliation-test/C102-6/reclassification-2026-12-29`,
  kind `reclassification`, superseding
  `102-meroitic-fresh-affiliation-test/C102-6`;
- the field it moves is `status`: **draft → contradicted**.
  `contradicted` is the registered vocabulary value whose
  ground is "the record states the claim is contradicted"
  (program-map-defs v1, section 4.2; class **negative**) —
  the ledger's form for a claim whose registered falsifier
  condition is met on the registered test, as the E6
  falsifier amendments of 2026-11-27 record for the claims
  already standing `contradicted`. The program map's
  governing resolution now carries C102-6 at status
  `contradicted`, class negative.

The settling cascade that follows any ledger growth was run
in full; its figures are filed in the companion record
`records/adjudication-cascade-2026-12-29.md`.

## 3. Item 2 — the yirege/yireqe correction candidate

### 3.1 The candidate as filed

The Phase C2 P-1 triage (Phase C2 record, §3) found: gold
holds the lexeme as **yireqe « south »** (probable; variants
yereqe; corpus form yereqe; corpus variants yireqw; **0
corpus tokens in any spelling**), its Rilly 2010 source
cited as "pages as reported in Lipiński 2011" (p. 147 via
Lipiński 2011, p. 102) — secondhand — while the book itself
prints **yirege** consistently. The triage filed the
discrepancy as a correction candidate for adjudication.

### 3.2 The evidence assembled for adjudication

1. **The book's printing.** Fiche 42 (p. 147) headword is
   yirege « sud », and the fiche's discussion states the
   Meroitic directive suffix -ke has here "sans doute … une
   variante -ge" (voir teneke « ouest »). Phase A extraction
   verified; the Phase A verification sample covered fiche
   headwords against the page images with no contradiction.
2. **The transmission.** Lipiński 2011, p. 102, prints "No.
   42, **yireqe**, 'south' (p. 147)". Read for this
   adjudication (the review's publisher PDF, the very file
   gold's source entry cites), the same comments print "No.
   26, **qore**" for fiche 26 — whose headword the book
   prints **gore** — and "No. 43, yirewke" exactly as the
   book prints it. Lipiński renders Rilly's **g** as **q**
   where the sign is the velar the standard transliteration
   writes q, and leaves k-forms untouched: a transliteration
   convention, applied uniformly, not a misreport of this
   lexeme.
3. **The book's own restitution.** Fiche 42's restituted
   pronunciation is [irok*(o)] — the same consonant written
   **k** in Rilly's restitution, **g** in his headword
   orthography, **q** in Lipiński's and gold's
   transliteration. One reading, three renderings.
4. **Gold's convention.** It is file-wide and exceptionless:
   no headword in `gold_lexicon.json` or
   `gold_morphology.json` contains the letter g; the velar
   is q in every entry (lexicon: qore, qoreti, qo, qes,
   pilqe, pqr, yireqe). Decisively, **qore** — gold's entry
   for this same book's fiche 26, whose printed headword is
   gore — already stands on the q-form sourced to the book
   itself. Gold's yireqe is the same convention applied to
   fiche 42.

### 3.3 Decision

**The reading yireqe is RETAINED. The correction candidate
is closed.** There is no misreading to correct: yirege and
yireqe are one reading in two transliteration systems,
exactly as gore/qore, a pair in which gold already stands
on the q-form from the book itself. Changing this single
entry to the g-form would not repair an error; it would
break the gold files' uniform transliteration convention
for one entry and desynchronize it from its own paradigm
and file (qore, qes, pilqe; teneke and yirewke keep their
forms). The zero-token fact — the ground on which a
correction would have been costless — also means no corpus
evidence prefers either spelling, and the triage's
source-hierarchy argument dissolves once the discrepancy is
shown to be orthographic system rather than transmission
fidelity: both citations transmit the same form. The entry
keeps its probable rating; the correction's premise (a
secondhand misreading) is not sustained.

Named residue, not executed by this act: the entry's Rilly
source line still reads "pages as reported in Lipiński
2011" although the program now holds the book at first hand
(the kelw entry, certified 2026-12-28, shows the firsthand
citation form). Refreshing that provenance note is an
enrichment of the kind the Phase C2 record (§4) already
files as follow-up work; it is not a correction of the
reading and is not landed here.

**No gold file is modified by this landing.** Gold pins
stand unchanged: lexicon `783273c3…2835`, morphology
`a9759ef2…7af7`, corpus `1e91e3a0…c4`. No count moves —
the entry's token count is 0 under every spelling, before
and after. yirewke and every other gold entry stand exactly
as filed; yirewke's parallel secondhand provenance was not
before this adjudication and is not decided here.

## 4. Scope — what does not change

This landing moves exactly one standing (C102-6, draft →
contradicted) and closes exactly one candidate (yirege/
yireqe, reading retained). No other claim's standing moves:
C102-7, C102-8 and C102-9 stand as registered, and no other
gold entry, no count in any store, and no anchor changes.
No baseline or pin outside the ledger cascade's own required
updates changed.

*This record was executed by an AI agent (Muse, via Muse)
at the direction of Tristen Pierson, per constitution
sec. VI. The adjudications it records rest on the owner's
order named in section 1.*

## 5. Correction note (2026-12-29)

Correction note (2026-12-29; red-team record
`redteam-disagreement-2-corpus-pins-2026-12-29.md`): the corpus pin
stated above, `1e91e3a0…c4`, is the SHA-256 of
`data/inscriptions.jsonl` as it stood at this act's execution
(cascade settling runs 2026-12-29T12:57Z). The P-3 concordance
amendment (PR #941, governance act
`specs/097-meroitic-reproduction-benchmark/records/corpus-amendment-p3-2026-12-29.md`)
was applied to the custody file at 2026-12-29T13:00:55Z, after this
act's verification and before its merge; the operative custody
corpus (`glossa-custody/spec097/meroitic-kovetsky-src/data/inscriptions.jsonl`)
now stands at SHA-256 `56a615e3…91`. `1e91e3a0…c4` remains the
basis pin of every pre-amendment frozen basis. This act modified no
gold file and no corpus file; "unchanged" in this record means
unchanged by this act and matching at its execution time. The gold
lexicon (`783273c3…2835`) and morphology (`a9759ef2…7af7`) pins are
unaffected and still match the custody files.
