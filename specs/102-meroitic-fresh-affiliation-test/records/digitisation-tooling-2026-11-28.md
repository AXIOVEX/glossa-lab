# Spec 102 — Digitisation Tooling: Built and Fixture-Proven Ahead of the Book (2026-11-28)

**Label: AHEAD-OF-THE-BOOK, PRE-FREEZE.** This record files tooling built
before Rilly 2010 arrives. It runs no gate: G-1 and G-2 were not computed
on any real data, nothing was frozen, nothing was scored, and the book's
arrival remains the trigger for the registered sequence. The fixture
suite re-run filed here is the ahead-of-the-book run; the registration's
freeze-time precondition (re-run filed with the freeze) still stands and
is not discharged by this record.

## 1. What was built

In `specs/102-meroitic-fresh-affiliation-test/tools/`:

- `transcription_workbook_schema.json` — the entry-by-entry transcription
  workbook schema (schema id `spec102-transcription-workbook-v1`)
  covering all three in-scope sections of the execution registration
  section 5: lexique pp. 114–147, NES apparatus pp. 420–529, Chapter III
  pp. 59–156 (page-range validation enforces the section ranges).
- `digitisation_tools.py` — the check-pass harness and the
  vocabulary-file builder (see sections 2–3).
- `test_digitisation_tools.py` — synthetic fixture tests for both.

## 2. Workbook schema (field list)

entry_id; meroitic_form; gloss; asjp_concept_id; asjp_concept_gloss;
page; entry_position; source_section (lexique | nes_apparatus |
chapter_iii); source_author; source_year; first_pass_state;
first_pass_transcriber; first_pass_date; check_pass_state;
check_pass_checker; check_pass_date; same_pass_flag (registration
section 5.3: a form transcribed and checked in the same pass is marked
as such); transcription_flag (checked | unresolved |
partial_unchecked); discrepancy_notes; adjudication_state;
adjudicated_form.

Schema choices: the registration specifies, for the vocabulary file,
per-entry Meroitic form(s), gloss, source apparatus (page, entry
position) and transcription flag, and for the digitisation record the
transcriber/checker naming and the error state. It does not prescribe
workbook column names; the field names, section enum, page-range
validation and adjudication fields are this tooling's documented
choices implementing those requirements, stated on the schema file's
face.

Checked rule: a form is CHECKED only when the two passes agree exactly
or a discrepancy is adjudicated in the workbook
(adjudication_state = adjudicated with an adjudicated_form).

## 3. Check-pass harness and fixture proof

`check_pass` diffs two independent transcription passes
character-by-character over every Meroitic form and reports gloss and
ASJP-concept disagreements separately from form disagreements.
Fixture proof on synthetic pass pairs with planted discrepancies
(8 planted, 2 per class):

| Planted class | Planted | Caught | Catch rate |
|---|---|---|---|
| substitution | 2 | 2 | 1.00 |
| dropped diacritic | 2 | 2 | 1.00 |
| dropped transliteration character | 2 | 2 | 1.00 |
| transposition | 2 | 2 | 1.00 |
| **total** | **8** | **8** | **1.00** |

Digitisation fixture tests: 7 of 7 PASS on tower-compute (workbook
page-range validation, clean-pair checked state, gloss/concept
separation, checked-only builder, builder edge cases, partial-mode
labelling, planted-class catches).

## 4. Vocabulary-file builder and fixture outcomes

The builder turns a CHECKED transcription into the gold-lexicon-form
vocabulary file (format `spec102-gold-lexicon-form-v1`): per entry,
Meroitic form(s), gloss, ASJP concept id/gloss, source apparatus
(author, year, page, entry position, section, detail) and
transcription flag. Unchecked or unadjudicated-discrepant rows are
excluded and listed with reasons.

Synthetic edge cases exercised (all PASS): multiword form; duplicate
form kept per-entry; entry with no ASJP concept (concept null); empty
concept string; diacritic-bearing form with transcription_flag
unresolved (flag carried into the output; whether a flagged form
enters the scored vocabulary remains a freeze decision, per the
registration).

PARTIAL real run (labelled PARTIAL, not S-1, not the scored
vocabulary): the custody extraction of 2026-11-28
(`glossa-custody/spec102/custody-extraction-2026-11-28/`, 141 rows) was
converted and built in the builder's partial mode. Output held in
custody only, never committed:
`glossa-custody/spec102/digitisation-tooling-2026-11-28/partial-custody-vocabulary-2026-11-28.json`,
SHA-256 `f7b2ee9a845f7d7b74f508e1925869c6272d79c7d961296d00cd38e996262941`.
Counts: 141 entries in, 141 entries out, 111 single-token entries
(token basis: the extraction's form_norm tokenisation, matching the
extraction's own count exactly), 21 ASJP concepts covered, file status
PARTIAL with not_s1 and not_scored_vocabulary flags set. This run
proves the builder on real-shaped input only; it does not feed G-1.

## 5. Spec 102 fixture suite re-run (ahead-of-the-book, pre-freeze)

`tools/test_execution_machinery.py` re-run on tower-compute
2026-11-28: **13 of 13 fixture tests PASS** ("ALL 13 FIXTURE TESTS
PASS"). Labelled as the ahead-of-the-book run; the freeze-time re-run
required by the execution registration remains owed at the freeze.

## 6. File hashes at filing

- `digitisation_tools.py` SHA-256 `a1c83328cb76500d1d26ca8b4bb3e9cc09511076bcb6d3ff6b62d77f3c2b980e`
- `test_digitisation_tools.py` SHA-256 `1341b5218d2988815b7deb389ff0f9bed81b79d52c6d6cdf626313eb12debc70`
- `transcription_workbook_schema.json` SHA-256 `6b8a924dd68bc57e0a89b11da70ea2dd5f0adc2c8716e47e544e95e9e2278931`

## 7. Hard limits observed

No gate ran on real data; nothing was frozen; no Meroitic form was
scored; the registration text, gates and tasks are untouched; no
claims-ledger movement. The Otten corpus was not used as a vocabulary
source (the custody extraction's rows enter here only as the labelled
partial builder input the commission specified, as the digitisation's
check-pass head start).

**AI disclosure:** executed by an AI agent (Muse, via Muse) at the
direction of Tristen Pierson, per constitution sec. VI.
