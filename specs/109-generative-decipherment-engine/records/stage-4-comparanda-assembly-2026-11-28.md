# Spec 109 — Stage 4 Cypro-Minoan Comparanda Assembly Record

**Date:** 2026-11-28. **Scope:** Workstream 2 of the
Eteocypriot parallel front's first package (front
reopened by the owner 2026-11-28 as a secondary front;
Meroitic remains the main effort; Indus in
maintenance, expressly excluded). This is an assembly
act only: material was gathered into custody and
filed. Nothing was scored, ranked, or generated; no
standing, verdict, tally, gate, or ledger row in any
program is moved by this record.

**Custody:** tower-compute,
`glossa-custody/spec109/cypro-minoan-comparanda-2026-11-28/`,
manifest `CUSTODY.md` in that directory (SHA-256
`26d54c2cd46b25bfb249388931d5456119c0ee1468de8b37c056d88b6465b0d6`).
Custody material is never committed to the repo and
never redistributed; this record is the repo filing.

## 1. What was assembled

- **Unicode sign inventories for both scripts.**
  The Unicode 18.0 code charts for the Cypro-Minoan
  block and the Cypriot Syllabary block, and
  `UnicodeData.txt`, were already in custody from the
  first run. The derived machine-readable sign lists
  were built from `UnicodeData.txt` in custody this
  run, and the count verification was performed and
  filed (method and figures in the custody manifest):
  **Cypro-Minoan — 99 assigned characters**
  (U+12F90 CYPRO-MINOAN SIGN CM001 through U+12FF2
  CYPRO-MINOAN SIGN CM302), `derived-sign-list-
  cypro-minoan-U12F90.csv`, SHA-256 `1afcc6f8…`;
  **Cypriot syllabary — 55 assigned characters**
  (U+10800 CYPRIOT SYLLABLE A through U+1083F
  CYPRIOT SYLLABLE ZO), `derived-sign-list-cypriot-
  U10800.csv`, SHA-256 `914761d3…`. Both counts match
  the expected repertoires (99 / 55) exactly.
- **The current IG edition's syllabic corpus**
  (the substitute harvest, §3): the complete IG XV 1
  sequence of the Inscriptiones Graecae digital
  scholarly edition (BBAW), **593 EpiDoc XML
  entries**, 1,732,259 bytes, in custody at
  `ig-xv-1-bbaw-dse/` with a per-file hash index
  (`harvest-index.csv`, SHA-256 `ffe657af…`).
  Verification: 593 of 593 entries downloaded; every
  file's TEI localId was checked against the
  requested entry; **592 parse as well-formed XML**.
  One file is malformed at source — `IG XV 1, 150`
  (mismatched tag at line 46 of the served file); a
  second fetch returned byte-identical bytes
  (SHA-256 `9cc28904…`), so the defect is the
  publisher's as served, not a harvest defect. The
  file is held as served and the defect is recorded
  in the custody manifest and here.
- **The Cambridge index of inscriptions.** The Index
  (including the Index of Inscriptions Cited, with
  the Cypro-Minoan inscriptions listed by HoChyMin
  number) of Philippa M. Steele (ed.), *Syllabic
  Writing on Cyprus and its Context*, Cambridge
  University Press, ISBN 978-1-107-02671-1 —
  publisher-open PDF, in custody (SHA-256
  `ba444f68…`).
- **The SMEA article page** (title, authors,
  abstract) for the signary paper at §4, in custody
  (SHA-256 `b3be9a25…`); the page itself records the
  full text as subscribers only.

## 2. Delegated rulings (recorded as ruled)

Two rulings were made by the coordinator under the
owner's recommended-answer delegation (2026-11-28)
and are recorded here as delegated rulings:

- **Ruling 1 (the flagged pyaegean wheel).** The
  first run had downloaded the pyaegean wheel
  (`pyaegean-0.74.0-py3-none-any.whl`, 1,789,034
  bytes, from PyPI) as its route to the CC BY 4.0
  IG XV 1 Cypriot corpus data, and the file was
  flagged by the runtime execution-risk check.
  Ruled: the flag's prohibition stands in full — the
  wheel is **not** to be extracted, unpacked,
  installed, imported, read as data, or otherwise
  processed; it is to be **deleted as disposal
  only**, and a lawful substitute source for the
  corpus data is to be sought in the edition's own
  digital publications, other published corpora or
  sign lists, or the Unicode material in custody,
  with the assembly not blocking on the item.
  **Executed:** the wheel was deleted 2026-11-28
  21:40 EST and its directory removed; no copy
  survives in custody; no SHA-256 was computed for
  it (computing one would have required reading the
  flagged file). The substitute was found and
  harvested (§3).
- **Ruling 2 (the SMEA signary paper).** Ruled: the
  paper's full text is login/subscription-gated as
  served; the verified bibliographic record and
  abstract are filed (§4), with the access state
  recorded; **no purchase, no interlibrary loan, no
  login attempt** for this item. **Executed** as
  ruled.

## 3. Substitute source for the IG XV 1 corpus data

The substitute is the edition's own digital
publication: the **Inscriptiones Graecae digital
scholarly edition** (Berlin-Brandenburgische
Akademie der Wissenschaften, telota.bbaw.de/ig).
Its IG XV 1 sequence ("Zypern: Syllabarinschriften")
is published in full as EpiDoc XML through the
edition's API, and every harvested file carries the
edition's licence in its own header: Creative
Commons Attribution 4.0 International. The harvest
took the sequence exactly as the edition's index
published it on 2026-11-28 (base numbers 1–385 with
suffixed sub-entries; 593 entries). Each file's
source description cites the print fascicle line:
"Fasc. 1. Inscriptiones Amathuntis, Curii, Marii.
Edid. Artemis Karnava et Massimo Perna adiuvante
Markus Egetmeyer. – Berlin 2020."

This replaces what the wheel was meant to supply —
machine-readable access to the current edition's
syllabic corpus — from the rights holder's own
publication, under the same CC BY 4.0 licence.
Deriving a corpus file from the EpiDoc (sign
sequences in the Cypriot Unicode repertoire, with
metadata) is future design work for a candidate-
ranking registration; it was not done here, and no
text was scored against anything.

## 4. Bibliographic records, with verified access states

Access states verified 2026-11-28 from the sources
named; "not in custody" means the program holds no
copy.

| Item | Record | Access state |
|---|---|---|
| HoChyMin | Jean-Pierre Olivier (avec la collaboration de Frieda Vandenabeele), *Édition holistique des textes chypro-minoens*, Biblioteca di «Pasiphae» 6, Pisa–Roma: Fabrizio Serra Editore, 2007. The corpus of record for the Cypro-Minoan inscriptions (## numbering). | Print. No lawful open full text located. Not in custody. |
| Ferrara, Vol. 1 | Silvia Ferrara, *Cypro-Minoan Inscriptions. Vol. 1: Analysis*, Oxford University Press, 2012. | Print / publisher digital (paywalled). Not in custody. |
| Ferrara, Vol. 2 | Silvia Ferrara, *Cypro-Minoan Inscriptions. Vol. 2: Corpus*, Oxford University Press, 2013. | Print / publisher digital (paywalled). Not in custody. |
| Masson ICS | Olivier Masson, *Les inscriptions chypriotes syllabiques. Recueil critique et commenté*, Études chypriotes 1, Paris: E. de Boccard; 1st ed. 1961 (École française d'Athènes); 2nd ed. 1983 (réimpression augmentée; Addenda pp. 393–406, Addenda nova pp. 407–424). ICS 196, the Amathus bilingual, is the Stage 4 freeze's anchor text. | Print. No lawful open full text located. Not in custody. (A portion copy of pp. 206–209 is a separate watched ILL item, not part of this assembly.) |
| IG XV 1 | Artemis Karnava et Massimo Perna, adiuvante Markus Egetmeyer, *Inscriptiones Graecae XV 1,1. Inscriptiones Cypri Syllabicae. Fasciculus I: Inscriptiones Amathuntis, Curii, Marii*, Berlin: De Gruyter, 2020. | Print, **and** the BBAW digital scholarly edition, open under CC BY 4.0; the digital IG XV 1 sequence harvested in full into custody (§1, §3). |
| Steele 2013 | Philippa M. Steele, *A Linguistic History of Ancient Cyprus*, Cambridge University Press, 2013. | Print / publisher digital. Not in custody. The companion edited volume, Steele (ed.), *Syllabic Writing on Cyprus and its Context* (CUP, ISBN 978-1-107-02671-1), is represented in custody by its publisher-open Index (§1). |
| SMEA signary paper and its sign database | Martina Polig & Cassandra M. Donnelly, "Between Frustration and Progress: An Integrated Cypro-Minoan Signary and Its Paleographic Diversity", *Studi Micenei ed Egeo-Anatolici*, Nuova Serie 8 (2022), pp. 41–62 (see the correction at §5). Abstract, as published: the hundred-year history of the contested Cypro-Minoan signary is reviewed; the CM1/CM2/CM3 subdivision is reassessed with the conclusion that Cypro-Minoan should be considered a single script; a new integrated signary is presented — 88 unique signs comprising 278 sign variants, built exclusively from reliable data recorded in a comprehensive digital sign database, with sign shapes schematized and analyzed through computer-aided technologies including submillimetre 3D models. | Paper: full text **subscribers only** at the journal site (verified from the article page in custody); bibliographic record and abstract filed under Ruling 2; no purchase, ILL, or login attempted. The underlying digital sign database: no public access point verified in this run; access state recorded as **not established**. |

## 5. Correction of record — the SMEA paper's authorship and date

The signary paper is by **Martina Polig and
Cassandra M. Donnelly** (two authors, in that
order), *Studi Micenei ed Egeo-Anatolici*, Nuova
Serie **8 (2022)**, pp. 41–62, under the title
"Between Frustration and **Progress**" — verified
against the journal's own article page (in custody)
and both authors' publication lists. Any earlier
working reference in this program to a single
author, to a different year, or to the "Progression"
title variant that circulates in some secondary
citations is superseded by this record.

## 6. What the enlarged comparanda base does and does not license

Stage 4's freeze closed its comparanda at one
source alone — the two ICS 196 name anchors — and
its close record states that any further ranking
requires a new freeze. This assembly changes the
material position, and only the material position:

- **What it does:** it prepares a future
  candidate-ranking design. A future registration
  can now draw comparanda from (i) machine-readable
  Unicode sign inventories for both the Cypro-Minoan
  and Cypriot repertoires, with verified counts;
  (ii) the current IG edition's complete syllabic
  corpus in EpiDoc, lawfully held under CC BY 4.0;
  and (iii) the HoChyMin-keyed index of inscriptions
  — instead of the single closed source the Stage 4
  freeze was limited to. The bibliographic records
  at §4 fix where the drawn signaries of record
  live and what their access states are.
- **What it does not do:** it changes **no
  standing**, reopens **no closed verdict**, and
  scores **nothing**. Stage 4's verdict **RANKING
  NULL** stands exactly as filed; the corrected
  preflight's **PASS in full** (PR #830) stands;
  no candidate was generated, ranked, or scored
  under this assembly; no claim, ledger row, gate,
  or floor moved. Any future ranking requires a new
  freeze under a new registration.
- **A stated limit:** the Unicode repertoire is not
  a drawn signary. Unicode encodes 99 Cypro-Minoan
  characters; the field's signaries differ (the
  integrated signary at §4 counts 88 unique signs
  with 278 variants, against HoChyMin's and
  Ferrara's differing inventories). A future design
  must state which signary it scores against; this
  assembly does not choose one.

## 7. Trace

Landing diff: this record only. Custody acts
(derived lists, the IG harvest, the wheel's
deletion, the custody manifest) are tower-side and
are described here and in the manifest; no custody
bytes are in the repo. The front's other leg, the
corrected Stage 4 preflight, landed separately
(PR #830, merge `4dc35ef1`) and is untouched by
this filing.

---

## Round S dated correction — harvest scope (2026-11-29)

Appended 2026-11-29 under the Round S adjudication
(`specs/091-anchor-comparison-integrity/records/coscientist-sweep-adjudication-2026-11-29-round-s.md`,
finding S-RT-R13, unit S-E-2). The original record stands
unedited.

1. **The Fascicle-I limit is restored to the framing.**
   The harvested inscription corpus is IG XV 1,1,
   **Fasciculus I** (Amathus, Kourion and Marion), as §3
   and the bibliography state. The title/framing and §6
   descriptions of a "complete" IG sequence / the current
   edition's syllabic corpus are broader than the material
   assembled and are corrected by this note wherever they
   are quoted.
2. **What the 593 texts are.** The 593 objects are
   harvested EpiDoc entries in a **Cypriot-syllabary**
   edition. They are not Cypro-Minoan texts, not an
   established count of unique artifacts, and not 593
   newly usable Eteocypriot inscriptions.
3. **HoChyMin is not in custody, stated plainly.** The
   standard Cypro-Minoan corpus (HoChyMin; Ferrara's
   corpus likewise) is **not in custody**. A HoChyMin-keyed
   citation index is not that corpus.
4. **What the enlarged base licenses.** Preparation of a
   future design only: extracting and normalising a
   bounded Cypriot-syllabary comparative dataset, with
   language, object/edition identity and transcription
   uncertainty specified, under its own registered
   input/partition and selection rules. It does not supply
   drawn Cypro-Minoan sign-shape data, a Cypro-Minoan text
   corpus, a cross-script correspondence table, or
   phonetic values for Cypro-Minoan. The existing §6
   Unicode caveat stands as filed (99 encoded characters
   are not the drawn signary; the integrated signary
   stands at 88 signs and 278 variants) — the attack on
   that point failed (S-RT-R14) and no correction is made
   to it.

**AI disclosure:** appended by an AI agent (Muse, via
Muse) at the direction of Tristen Pierson, 2026-11-29.
