# Spec 122 — Eteocypriot 224-Record Stratification: per-row
script and language verdicts over the HF package's Tier A
rows, the Androkles name-bearing adjudication (E-9), and
the Spec 101 §2 correction note

**Status: REGISTERED 2026-12-04. Registration only: this
landing fixes the pass's objects, field definitions, rule
table, consequence map, and kill criteria in advance. The
stratification itself is not executed here; it runs under
a follow-up execution landing on this registration's
terms, and no census statement, standing, verdict, or
dataset field is changed by this registration.**

## 1. Objective and commission

The owner's commission of 2026-12-04 23:42 ET (Glossa-Lab
commission leg 5, RT-E2): run the stratification pass over
the 224-record Eteocypriot package that the red team
(census §12 entry RT-E2; findings E-4 and E-11 of
`leg-eteocypriot.md`, 2026-12-04) found uncountable as
filed. The package's witness rows carry no per-row
language verdict: every one of the 224 rows carries the
blanket field `language: eteocypriot`, while the package
README itself concedes that many records are Greek-language
syllabic inscriptions and uninscribed associated objects,
and no holding institution identifies its material as
Eteocypriot in the form the blanket field asserts. Until
this pass runs, no statement of the form "we now hold N
Eteocypriot witnesses" is grounded in either direction
(ROLLING FORWARD PLAN, Phase 4 item 1).

The same pass adjudicates the Androkles name-bearing
question (finding E-9) on the record, and files the
correction note for Spec 101 §2's contradiction of the
executed Androkles intake (§6).

**Boundary, stated on the face.** Spec 101's successor
execution (RT-E7) is owner-gated and is NOT part of this
study. This study does not execute Spec 101, does not
execute Spec 117 T009 (executed separately, PR #893),
makes no corpus-membership claim beyond its own per-row
evidence, and does not modify the published Hugging Face
dataset: a dataset change is an owner-gate item, and if
this pass shows the dataset needs a correction, the
execution landing reports it as a gate with the exact
change proposed.

## 2. The objects and the pins

**The package.** The Tier A rows of the Eteocypriot
package built 2026-12-03 and published to
`axiovex/glossa-eteocypriot` (head `777fe33d`), as staged
at `hf-stage-2026-12-04/eteocypriot/`:

- `data/witnesses-dev.jsonl` — 78 rows; file SHA-256
  `2cfe5caa97ede56d9c67573e4d92f4c4d4a56d58e514f9c27aecc692f206b9bb`;
  split pin of record (SHA-256 of the sorted record_id
  list) `9a4988e15f10b530600897a0af1144aedf273555de5c104aec59e36e675f2c31`.
- `data/witnesses-generation.jsonl` — 146 rows; file
  SHA-256
  `028a6fca55b9f8b1c2fdfe58b02dee3164561670250850c11d5571601a3315a9`;
  split pin of record
  `c31fde53426fdc96945cdc2f4f6ca5c2dfc28a7a20b9868916278c6d850fe560`.

224 rows in all, 224 distinct record_ids: 137 rows of
record_class `witness`, 87 of record_class `context`;
venues Met 78, Wikimedia Commons 112, Cleveland Museum
of Art 34. Verified on this registration's leg from the
staged files themselves: every row carries
`language: eteocypriot`; every row carries
`sign_id_sequence: null`; `transcription_status` is
"not started" on all 137 witness rows and "n/a — context
material" on all 87 context rows.

**The per-row evidence of record.** For each row, the
holding institution's own record as captured in the
program's custody dossier for that row (tower custody
`glossa-custody/context-sweep-2026-12/eteocypriot/dossiers/`,
224 dossier files, one per record_id): the dossier's
title, its material / object-type line, its find-context
line, and its source record URL (the Met Collection API
record, the Wikimedia Commons file page, or the Cleveland
Open Access API record, each fetched 2026-12-03). A
verdict in this pass cites the institution and the
record identifier (Met object / accession number,
Commons file name, Cleveland accession number) and the
dossier text it rests on. No verdict rests on the
package's own `language` field, which is the defect
under examination.

**The delimitation of record.** Perna 2015's
delimitation, as carried on the frozen corpus's face
(`specs/096-eteocypriot-program/corpus/corpus.json`,
`delimitation_of_record`): the primary stratum is the
Eteocypriot-defining inscriptions of Amathus; the
reference corpus behind it (Egetmeyer's Wörterbuch, as
counted by Duhoux 2009) holds 23 records, 585
syllabograms, 540 identified, 49 distinct signs. Golgoi
is a separate stratum and is never merged into the
primary stratum. Merely-uninterpreted syllabic texts are
not Eteocypriot by default.

**The Androkles evidence of record.** The executed
intake record
(`specs/096-eteocypriot-program/records/androkles-intake-record-2026-11-22.md`):
dedication A's syllabic side transcribed from the
editors' sign-by-sign apparatus (Hermary & Masson 1982,
pp. 238–239) at 15 signs in 3 segments under the
editors' own groupings — signs 1–4 *ro-ko-ra-?*, signs
5–11 *a-to-ro-ke-le-we-se*, signs 12–15 *e-ro-ko-ro* —
into corpus state `corpus-androkles-intake-2026-11-22.json`
(SHA-256
`8ca9b23c2f455e1e2cd0dbfecebf844f3d904fe95c33a346b2edb38ded139e5a`);
the frozen `corpus.json` byte-untouched by the intake.

## 3. The fields (independent, per row)

For each of the 224 records the execution records, as
INDEPENDENT fields:

- **(i) script** — one of: `Cypriot syllabic`,
  `other syllabic` (e.g. Cypro-Minoan), `alphabetic`
  (e.g. Phoenician, Greek alphabetic), `non-script`
  (no inscription in the institution's record), or
  `UNDETERMINED` (the institution's record states no
  script). A bilingual or mixed object carries each of
  its scripts, named per side.
- **(ii) language class** — one of: `Eteocypriot`,
  `Greek`, `other` (named, e.g. Phoenician), or
  `UNDETERMINED`. Script and language are recorded
  independently: a Cypriot-syllabic inscription is not
  Eteocypriot by default, and an Eteocypriot verdict
  requires evidence of language, not of script alone.
- **(iii) ICS / IG XV number** — where the record
  carries one, or where a unique-referent identity in
  the record fixes one (the assignment and its basis
  are stated on the row); otherwise `none established`.
- **(iv) Perna 2015 delimitation** — `inside` where the
  row's evidence places the object among the
  Eteocypriot-defining inscriptions of Amathus (by ICS
  identity in the delimited corpus, or by the
  institution's own Eteocypriot identification of an
  Amathus inscription, the specific delimited
  inscription then recorded as identified or not);
  otherwise `not established`.

Each row also carries: the institution, the record
identifier, the evidence text relied on, the rule of
§4 that produced the verdict, and an evidence grade
(`record-stated`, `identity-assigned`, or
`category-grade`) naming how directly the institution's
record states the verdict.

## 4. The rule table (frozen at registration)

Verdicts are produced by the following rules, applied
in order, and by no other inference. The execution's
classifier implements exactly this table; a verdict the
table cannot produce from the cited evidence is a
breach (KC-3).

- **R1 (context class).** A row of record_class
  `context` — the package's own class note states it is
  not an inscription witness — takes script and
  language from its institution record where stated,
  and otherwise `non-script` / `UNDETERMINED`; it falls
  in stratum (c) in every case.
- **R2 (institution-stated Eteocypriot).** Where the
  institution's record itself identifies the inscription
  as Eteocypriot in the Cypriot syllabary: script
  `Cypriot syllabic`, language `Eteocypriot`. Where the
  site is Amathus, field (iv) is `inside` at class
  level (the specific delimited inscription identified
  only where an identity is established).
- **R3 (Phoenician).** Where the record identifies the
  inscription as Phoenician (including the Corpus
  Inscriptionum Semiticarum plates): script
  `alphabetic (Phoenician)`, language `other
  (Phoenician)`; stratum (c).
- **R4 (Cypro-Minoan).** Where the record identifies
  the inscription as Cypro-Minoan: script
  `other syllabic (Cypro-Minoan)`, language
  `UNDETERMINED`; stratum (b).
- **R5 (Greek name legends and name-bearing syllabic
  texts).** Where the record presents a Cypriot-syllabic
  text whose content it gives as a Greek royal or
  personal name (the coin legends of named Cypriot
  kings; a stele whose syllabic name the record
  transliterates): script `Cypriot syllabic`, language
  `Greek`; stratum (b). The coin rows' script verdict
  rests on the record's own placement of the file among
  Cypriot inscriptions on coins and is graded
  `category-grade` where no stronger statement exists.
- **R6 (unique-referent identities).** The Amathus
  bilingual is ICS 196 / IG XV 1,7; the Stasicypros
  decree plaque is the Idalion tablet, ICS 217. Where a
  row's record names one of these unique referents, the
  identity is assigned with its basis stated, and the
  language follows the identity of record (ICS 196:
  Eteocypriot syllabic side with a Greek alphabetic
  side; ICS 217: Greek in the Cypriot syllabary).
- **R7 (bilinguals, other).** The Tamassos bilinguals
  (BM 125321, KAI 41, and its companion): script
  `alphabetic (Phoenician) + Cypriot syllabic` as the
  record names them; the language of the syllabic side
  is recorded as the record states it — the record
  names Phoenician and Cypriot without assigning a
  language to the syllabic side, so that side's
  language is `UNDETERMINED` and the Phoenician side's
  is `other (Phoenician)`; stratum (b) for the syllabic
  side's presence, field (iv) `not established`
  (Tamassos is not Amathus).
- **R8 (signary reproductions).** A row whose record
  presents a syllabary chart, a sign extract, or a
  single-sign image: script `Cypriot syllabic`
  (reproduction, not an inscription), language
  `UNDETERMINED`; stratum (b), flagged not-an-inscription.
- **R9 (syllabic stated, language not stated).** Where
  the record states a Cypriot-syllabic inscription but
  no language: script `Cypriot syllabic`, language
  `UNDETERMINED`; stratum (b).
- **R10 (neither stated).** Where the institution's
  record states neither script nor language — an
  inscribed object whose inscription the record does
  not characterise, or an object the record does not
  present as inscribed at all: script and language
  `UNDETERMINED` (or `non-script` where the record
  affirmatively presents an uninscribed object);
  stratum (c). Never guessed, in either direction
  (KC-1).

**Strata (mechanical, from the fields).** (a)
**primary-stratum Eteocypriot witnesses**: language
`Eteocypriot` under R2 or R6 with field (iv) `inside`.
(b) **other syllabic**: script syllabic (Cypriot or
other) and not in (a). (c) **non-syllabic / context**:
every remaining row. The unit of every count is the
**record** (one package row); duplicate photographs of
one object are separate records and are also reported
as a distinct-object note where the records themselves
show the duplication (obverse/reverse and multi-view
file groups).

## 5. The consequence map (fixed in advance)

The execution files the per-row table, the strata
counts with their units named, the E-9 adjudication,
and the Spec 101 §2 correction note (§6). It changes
no standing, verdict, frequency, denominator, floor,
or corpus state by itself, under any outcome.

- **The honest count statement.** The execution states,
  in place of any "we hold N Eteocypriot witnesses"
  form: the count of stratum (a) records with its grade
  (image witnesses, transcription not started on any
  row, zero transcribed signs added), the counts of
  strata (b) and (c), and the number of rows whose
  language verdict is UNDETERMINED. No stratum (a) row
  is a corpus intake: corpus membership remains what
  the frozen corpus and its registered intakes say it
  is, and this pass neither adds nor removes a corpus
  member.
- **The dataset gate.** The blanket `language:
  eteocypriot` field on all 224 rows, and any dataset
  card text the per-row verdicts contradict, are
  reported as an owner-gated dataset-correction
  proposal with the exact change specified. The dataset
  is not modified by this study.
- **Floors.** No outcome of this pass moves Spec 096's
  frozen floors or verdicts (E-4: the package adds zero
  corpus-eligible signs, and this pass does not change
  that arithmetic; it replaces an ungrounded count with
  a grounded one).

## 6. The E-9 adjudication and the Spec 101 §2 correction note

**The question.** Spec 096's floor F-E1b required a
legible Eteocypriot **name-bearing segment** held for
the Androkles dedications. At freeze the census was 0
signs. The executed intake (2026-11-22) holds 15 signs
in 3 segments for dedication A. Whether any of the 3
segments is name-bearing was not established on any
record the red team read. This pass adjudicates that
question on the record, from the intake evidence alone:
the editors' sign-by-sign apparatus and their own
segmentation and summary statements in Hermary &
Masson 1982 as transcribed by the intake record.

**The correction note.** Spec 101 §2 (registered
2026-11-22) states the Androkles dedications stand "at
zero Eteocypriot signs (the OD-10 intake was not
executed — route barrier)", citing the intake record —
which is titled EXECUTED and records the opposite.
The execution landing files a one-paragraph correction
note in Spec 101's package pointing its §2 at the
executed intake (dedication A intaken at 15 signs in 3
segments; dedication B's side null on the stated ground
that the edition contains no sign-level transcription
of it). The note corrects the citation; it does not
amend Spec 101's claim, preconditions, or design, and
it does not execute any part of Spec 101.

## 7. Sequencing and closure

- **Registration landing (this PR).** The package
  (spec.md, claims.md, plan.md, tasks.md, test-cases.md,
  aee-claims.json), the AEE assessment, the TC-122
  checks executed over the package and the pins, the
  claims intake (C122-1..C122-7) and the full
  registration cascade, the history-ledger entry.
- **Execution landing (a follow-up PR).** The
  classifier implementing §4 exactly, run on
  tower-compute over the pinned package rows and the
  custody dossiers; the per-row stratification table
  (224 rows, all fields of §3, evidence cited per row);
  the strata counts and the honest count statement of
  §5; the dataset-correction gate proposal; the E-9
  adjudication record; the Spec 101 §2 correction note
  filed in Spec 101's package; the history-ledger
  completion. PROGRAM-STATE is not edited by either
  landing (owner instruction for this leg); the parent
  record carries the synthesis.
- **Closure.** The study closes when the execution
  landing files the table, the counts, the
  adjudication, and the correction note. Any dataset
  correction the gate proposes is separate work under
  the owner's decision.

## 8. Non-interference

This registration moves no standing, verdict, anchor,
tally, frequency, denominator, or floor anywhere in
the program. The frozen corpus file is not edited;
Spec 101 is not executed and its claim stands as
filed; Spec 117's Outcome B filing and the Spec 096
corpus amendment of 2026-12-04 stand as filed; the
sealed validation reserve (REM 1327–1379) is not
touched; the published Hugging Face dataset is not
modified; PROGRAM-STATE.md is not edited by this leg.

## 9. Kill criteria

- **KC-1 (undetermined discipline).** A record whose
  institution record states neither script nor language
  is filed UNDETERMINED, never guessed. A verdict shown
  to rest on a guess, on the package's own blanket
  `language` field, or on any source other than the
  institution's record and the identities of §4 kills
  the pass: the row reverts to UNDETERMINED and the
  counts are restated, and if the breach is systematic
  the pass closes as failed.
- **KC-2 (package pin mismatch).** If either package
  file's SHA-256 at execution differs from the pins in
  §2, the pass does not run. The mismatch is reported,
  and the package is re-pinned by amendment before any
  classification is made.
- **KC-3 (rule-table breach).** If a filed verdict
  cannot be re-derived from the rule table of §4 over
  its cited evidence, the verdict is void: the row is
  re-filed UNDETERMINED, the counts restated, and the
  breach recorded. The rule table is not amended
  mid-pass to fit a row; a rule the table lacks is a
  finding, filed as such, with the affected rows
  UNDETERMINED.

*Registered by an AI agent (Muse, via Muse) at the
direction of Tristen Pierson, per constitution sec. VI.*
