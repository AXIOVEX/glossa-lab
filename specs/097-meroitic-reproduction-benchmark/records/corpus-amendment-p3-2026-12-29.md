# Corpus amendment P-3, 2026-12-29: the 24 Rilly-cited REM texts

Proposal P-3 of the Rilly 2010 extraction (goal record
`rilly-extraction-phase-a-2026-12-28.md`, conflict register item C-8):
ingest the 24 REM texts that Rilly 2010 cites and that the program corpus
lacked under their REM numbers. Owner ruling: 2026-12-29, "Yes do open
items now, all of them"; the owner's yes is the corpus-governance ruling
P-3 waited for. This record is the governance act. Custody:
`glossa-custody/spec097/corpus-amendment-p3-2026-12-29/` (concordance file
`p3-concordance.jsonl`, one record per REM number).

## What the survey found

The 24 numbers are REM 0070, 0386, 0425, 0440, 0444, 0451, 0551, 0610,
0809, 0847, 1001, 1038, 1041, 1088, 1116, 1151, 1164, 1180, 1183, 1195,
1197, 1198, 1319, 1361. Phase A's join keyed on REM numbers. Six of the 24
were already in the corpus, with full text, under their original
designations; the REM's own entries (Leclant et al. 2000, "Designation
originelle") establish the identifications. The other 18 have no text in
the corpus and no held transcription at the corpus's standard.

## Ingested by concordance: 6

The amendment attaches the REM number to the existing row in the custody
copy of `data/inscriptions.jsonl` (fields `rem` and `numbers.rem`). No
text is added, removed, or altered; no other row is touched. Partition is
the freeze rule of Spec 097 freeze v2 section 1, carried by v3: held out
iff SHA-256(text) mod 10 == 0. Strata follow the mapping of
`tools/build_meroitic_dev_export.py`.

| REM | Corpus row | Identification (REM entry) | Source publication of the reading | Text SHA-256 | Partition | Stratum |
|---|---|---|---|---|---|---|
| 0386 | Sh. 19 | Tome I, REM 0386, "Sh. 19" | Griffith 1911a, Karanog: The Meroitic Inscriptions of Shablul and Karanog | ed9d7f59...3836 | development | funerary |
| 0425 | Meroe 25 | Tome II, REM 0425, "Meroe 25" | Garstang, Sayce & Griffith 1911, Meroe, the City of the Ethiopians | 81f2c234...a542 | development | funerary |
| 0440 | Meroe 40 | Tome II, REM 0440, "Meroe40" | Garstang, Sayce & Griffith 1911 | b31b07fa...c492 | held out | funerary |
| 0444 | Meroe 44 | Tome II, REM 0444, "Meroe44" | Garstang, Sayce & Griffith 1911 (partial: ll. 1-5 of 6, as printed in type) | e0ff5f8c...b7f0 | development | funerary |
| 0451 | Meroe 51 | Tome II, REM 0451, "Meroe 51" | Garstang, Sayce & Griffith 1911 | 54d57b50...e184 | development | funerary |
| 0551 | F.O. 1 | Tome II, REM 0551, "F.O. 1" | Griffith 1925, Meroitic Studies V, JEA 11, pp. 218-224, pl. XXIX,5 | 6466d093...82e | development | document |

REM 0440 lands in the held-out partition and stays there under the
corpus's own discipline; it is not keyed or exposed beyond that
discipline by this act.

## Not ingested: 18, with reasons

No text is ingested from a source the program cannot name, and none from
a facsimile, photograph, or drawing by fresh transcription in this act:
a corpus-grade transcription is a checked reading act (the Spec 103
pattern), which is separate registered work.

- REM 0070 (M.I. 70; Griffith 1911c, Meroitic Inscriptions II, pp. 84sqq,
  pl. XXXIII photo, XXXIV facsimile). The acquired corpus's Meroitic
  Inscriptions II transcription run covers nos. 75-137 only. No held
  transcription.
- REM 0610 (Kawa 10; Macadam 1949, The Temples of Kawa I, pl. 45).
  Facsimile only.
- REM 0809 (Beg. N.2 block; Dunham 1957, pl. XXX,C). Photo only;
  unpublished before 1951 (REM entry, note 1).
- REM 0847 (Beg. W. 142; Dunham 1963, pp. 224, 231-232, fig. 160,10).
  Photo only.
- REM 1001 (stela of King Amanikhabale; readings Meroitic Newsletter 6,
  1971, PDF p. 4; FHN III no. 192). The Newsletter reading is a
  cursive-type printing; the corpus carries this text as a textless index
  row because its readings are in copyright and no typed text stands in
  the pinned source. No held transliteration at the corpus standard.
- REM 1038 (Meroe Amun temple fragment; Monneret de Villard 1959, pl. XX
  copy; MNL 6, PDF p. 19). Same class as REM 1001.
- REM 1041 (Meroe Amun temple "obelisk" fragment; Sayce 1914-1916;
  Hintze 1959a, pl. IX fig. 50; MNL 6, PDF p. 21). Same class; the text
  stands on the textless row REM 1361A.
- REM 1088 (offering table ex-Karanog; Leclant 1962b; MNL 6, PDF p. 49,
  99 words; FHN III no. 270). Same class. The 9-word Griffith Karanog
  fragment on the shared index row is the REM 0321 spout text, already in
  the corpus as such; it is not the REM 1088 text.
- REM 1116 (Sed. W 7, Sedeinga; Schiff Giorgini 1966, pl. XXXIII drawing;
  Leclant 1966a). Drawing only. Its companion texts REM 1090 and REM 1091
  stand in the index as textless rows.
- REM 1151 (Giblab ram statue base; Shinnie & Bradley 1977, photo;
  Wenig 1999). Hieroglyphic remains; the literature reads the royal name
  and no more. No full text exists in the sources to ingest.
- REM 1164 (Sb. 506/1, Musawwarat es-Sufra; Hintze U. 1979, fig. 6). One
  line, facsimile only.
- REM 1180 (Meroe bronze figurine; Wenig 1978, no. 139; Torok 1989a,
  fig. 311 drawing; MNL 25, 1994, p. 5, registration notice). One line;
  no held transliteration.
- REM 1183 (Qasr Ibrim stele 192B.8.2; Millet 1982, pp. 73, 75-78,
  pl. LXXXIX,3). The edition is not held.
- REM 1195 (Meroe necropolis stele, Munich AS 2624; Heyler 1964;
  Hofmann & Tomandl 1987, pp. 143-145; MNL 25, 1994, p. 8, registration
  notice). The edition is not held.
- REM 1197 (Qasr Ibrim wooden tablet; Driskell et al. 1989, p. 20,
  pl. VII,a photo; MNL 25, 1994, p. 8, registration notice). Photo only.
- REM 1198 (Qasr Ibrim wooden tablet; Driskell et al. 1989, pl. VII,b
  photo). Photo only; the REM entry records the text as almost
  completely effaced.
- REM 1319 (Shokan ostracon; Rilly, Meroitic Newsletter 27, Nov 2000,
  p. 107). Held only as the journal PDF in context custody (Phase C1
  harvest, 2026-12-28). Corpus-grade transcription is a checked reading
  act, not performed here.
- REM 1361 (base of the Meroe "obelisk", REM 1361A-D; Rilly, Meroitic
  Newsletter 29, 2002, p. 109 and the obelisk article). Held only as the
  journal PDF; same checked-reading class as REM 1319. Its numbering is
  additionally entangled with REM 1041 by the edition's own precaution
  (MNL 29, note 12).

## Counts restated

Corpus file `data/inscriptions.jsonl` (custody copy, Kovetsky build pin
145af0836c071e7c9796d37d4b36add00d347c8a, CC BY 4.0 data):

- SHA-256 before: 1e91e3a0c52626482bc4015b597df862e7818602dab48a7e870240ab2e567bc4
- SHA-256 after: 56a615e32eaa312f90752ca50e3fedab011c5a362c5c97aa5a2838d24fa2be91
- Index rows: 652, unchanged. Distinct texts: 368, unchanged.
  Development 335, held out 33, unchanged. Strata unchanged (funerary
  223/16, royal_temple 41/10, document 42/5, graffito 22/2, other 7/0,
  development/held out).
- Rilly-cited REM coverage: of the 80 distinct REM numbers Rilly 2010
  cites, the number resolving to a corpus text rises from 56 to 62. The
  remaining 18 are the not-ingested set above.
- Per-lexeme gold counts: unchanged for every gold entry, because the six
  texts were already in the basis. For the record, the gold whole-token
  matches standing in the six texts (counted 2026-12-29 against
  `gold_lexicon.json` corpus_form and corpus_variants, E to o applied on
  the gold side, exact whole tokens): REM 0386 carries at x1; REM 0451
  carries qes x1; REM 0425, 0440, 0444, 0551 carry none. These counts
  were already included in every filed corpus figure; this act makes
  them attributable by REM number for the first time.

## Records that now carry the old pin or the old coverage figure

They stand as filed, as records of the pre-amendment corpus version; this
act supersedes the pin and the coverage figure prospectively, and no
other spec's filed record is edited by this act. The pin
1e91e3a0...c4 is cited in, among others: Spec 105 (spec.md and Stage 1/6
records), Spec 113 (spec.md), Spec 114 (spec.md, execution harness and
verify scripts, ground-truth extract), Spec 129 (spec CORPUS_PIN;
execution-2026-12-07.py; tc129-checks.py), and this spec's own dev-export
builder (`tools/build_meroitic_dev_export.py`), which refuses any bytes
but the pinned file. Tools pinning the old hash will refuse the amended
file until re-pinned by their own acts; that refusal is intended, since
landed Stage 4 numbers stand on the old version untouched. The coverage
figure "56 of 80" stands in the Phase A extraction record and in the
premise of claim C102-9 as registered; the A-4 study record filed with
this act (`specs/102-meroitic-fresh-affiliation-test/records/a4-study-p3-ingestion-2026-12-29.md`)
carries the outcome.
