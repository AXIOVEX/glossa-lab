# Spec 102 — Source-Basis Freeze: the Rilly 2010 Capture Basis of Record (2026-12-28)

## 1. What this record is

This record freezes the **capture basis of record** for source S-1,
book 1: Claude Rilly, *Le méroïtique et sa famille linguistique*
(Peeters, 2010, ISBN 978-90-429-2237-2). From this act, every
downstream use of the book in this study — the transcription workbook
of the intake runbook §4, the vocabulary build, and any certification
that cites the book — works from the captures named in the merged
manifest filed with this record, at the hashes pinned here, and from
no other capture.

This is a Stage 1 act. It is **not** the Stage 3 freeze of spec §3.8
(task T301): no mapping table is filed by it, no denominators are
computed, no seed is registered, neither gate is computed, and
nothing is scored. Section 6 states in full what remains open.

## 2. Commission and provenance

- The study stands commissioned and ARMED under the owner's
  commission of 2026-11-27 (execution registration,
  `records/execution-registration-2026-11-27.md`); the S-1
  acquisition was executed under the owner's acts of 2026-11-26
  (acquisition record). Book 1 arrived 2026-12-16 and its identity
  and completeness were verified on arrival (goal-side arrival
  record of 2026-12-16: title, publisher, year, both ISBN forms as
  printed, erratum present, last numbered page 556).
- The capture was completed in two sets: the phone set (scanner-app
  session of 2026-12-23; completion QA of 2026-12-26) and the HP set
  (feeder scan, page audit, gap-rescan closure, and 600 dpi retakes,
  all 2026-12-27), from which the French digital edition v1 was
  assembled (562 pages; SHA-256
  `e4b0e8f9cab0af343b57a55c905f3cc9f1453cae466f1c11df84b9610f7ae888`,
  independently reproduced by the manifest builder on 2026-12-28).
- This freeze act was commissioned by the owner on 2026-12-28
  13:52 ET ("Start the Spec 102 freeze chain now").

## 3. The frozen basis

**The merged capture manifest** —
`records/capture-manifest-2026-12-28.csv`, built by
`records/build_capture_manifest.py` (filed alongside; the mapping
rules it encodes are stated in its docstring and in §4 below).
SHA-256 of the manifest file itself:
`c9d3283fa4def031bdb38aed9a112dbac91465518930014f4106ffa3791289a8`.

The manifest carries **567 rows**: one per book unit — front cover,
back cover, spine, 2 unnumbered front leaves, printed pages 1–556,
and 2 unnumbered post-556 leaves (562 book units) — plus 4 phone
front-matter slot rows and the spine row's phone basis (see §5,
R-12). Each row names the capture of record (set, file, SHA-256,
quality standing) and, where one exists, the fallback capture.

- **The HP set is of record for every unit it covers** (all 562 book
  units). Its files live in custody on tower-compute at
  `glossa-run/rilly-hp-2026-12-27/` (`audit/`, `gaps/`, `quality/`).
- **The phone set is the fallback record**: 210 manifest rows carry
  a phone fallback (printed 59–156 and 420–529, front and back
  covers), each with its SHA-256 and checker confidence; its files
  live in custody at `glossa-run/live-scan-2026-12-23/raw/`.
- **The spine** has no HP capture; the phone capture is of record.
- The 8 superseded feeder images behind the 600 dpi retakes are
  named in the manifest with their hashes (`superseded_file`,
  `superseded_sha256`); the retake files are of record.

**Custody.** The manifest carries file names, hashes, and quality
figures only. No page image and no book text is committed to this
repository by this act or any act of this study; the captures and
every product derived from them remain in custody, for
scoring/aggregate use only, under the OD-14 Element 7 basis of
claim C102-5.

## 4. The printed-page mapping (HP feeder set)

PDF page = the audit's row (`audit/audit.csv`, 556 rows); image
index = PDF page − 1. PDF p.1 = front cover; p.2 = back cover;
pp.3–4 = unnumbered front leaves; printed = pdf−4 for pdf 5–97
(printed 1–93); the gap-rescans g-001/g-002 are printed 94/95;
printed = pdf−2 for pdf 98–258 (printed 96–256); g-004/g-005 are
printed 257/258; printed = pdf for pdf 259–407; g-007/g-008 are
printed 408/409; printed = pdf+2 for pdf 408–554 (printed 410–556);
pdf 555–556 are the post-556 leaves. The three offset steps are the
three feeder double-feeds; the mapping is the audit's folio
reconstruction as encoded in the edition assembly scripts
(`assemble_fr.py`, `assemble_fr_v2.py`, custody), and the assembled
edition's extracted text verified the inserted gap pages' positions
(edition p.100 reads printed 97).

## 5. Page-log reconciliation

The program page-log (goal-side Spec 102 arrival folder,
`page-log.csv`) was reconciled against the merged manifest. Every
discrepancy found is named here with its resolution or its carried
exception.

- **R-1 — The program page-log is an arrival-stage log, not the
  capture log.** It carries 9 rows (front matter: cover, title,
  copyright, contents; printed 59–63) under the arrival photographs'
  file names. It was never extended past printed 63. *Resolved:*
  every unit it names is covered by the manifest; from this freeze
  the manifest is the page log of record, and the arrival log stands
  as the arrival-stage record it always was.
- **R-2 — The scanner-app session page-log on the VM is partial.**
  The session folder's `page-log.csv` carries 27 rows (through
  printed 78). The complete phone log — 215 rows, capture orders
  1–215 continuous — is the tower copy filed with the completion QA
  of 2026-12-26, there reconciled file-for-file against the tower
  verdicts (215) and the phone files (215). *Resolved:* the tower
  copy is the phone log of record and is the one the manifest was
  built from.
- **R-3 — The two phone-log copies differ on one defect mark.**
  For `front:title-page` the VM session copy records
  `half-title-not-title-page`; the tower QA copy records
  `confirmed`. *Carried as an exception:* the phone title-page slot
  may picture the half-title rather than the title page. It is
  immaterial to the basis — the HP front leaves are of record for
  the front matter and the manifest asserts no per-leaf assignment
  of any phone front-matter slot — and it is recorded so no later
  stage mistakes the phone slot for a verified title-page capture.
- **R-4 — The phone set never captured Chapter 4.** The phone plan
  of record (owner decision 2026-12-24) covered printed 59–350 and
  420–529, but the app's configured ranges were never updated, so
  the filed phone set covers 59–156 and 420–529 only: printed
  157–350 (194 pages) have no phone capture (completion QA,
  2026-12-26). *Resolved:* the HP set covers the whole book and is
  of record for those pages; the phone set stands as fallback only
  inside its filed ranges.
- **R-5 — The phone retake list was never executed on the phone
  route.** The completion QA listed 7 sub-70-confidence phone pages
  for retake (printed 521, 84, 489, 439, 524, 519, 529; phone
  confidences 66.5–69.9). *Resolved as superseded:* the HP captures
  of record for the same pages read 82.8, 90.2, 83.1, 78.7, 83.4,
  83.8, and 81.5 respectively in the audit. No phone retake is owed.
- **R-6 — Feeder double-feeds.** The HP feeder set lost printed
  94–95, 257–258, and 408–409 to three double-feeds. *Resolved:*
  all six pages were recovered by the owner's gap rescans of
  2026-12-27 (g-001, g-002, g-004, g-005, g-007, g-008), are of
  record in the manifest, and now carry measured confidences
  (tesseract fra, the audit's method): 92.2, 91.5, 90.0, 83.3,
  93.8, 94.5. Continuity at each join was verified at capture.
- **R-7 — Gap-set boundary duplicates.** g-000 (printed 93), g-003
  (printed 96), g-006 (printed 407), and g-009 (printed 410)
  duplicate pages the feeder set already holds; they are not
  additional pages and are not of record. Their SHA-256s, for the
  accounting: g-000 `8f412a6c9de075448e140d2263a6afdc07d6426e8a10bd4c1b8ba55eaa00f26f`;
  g-003 `86a4c002d514cd85375f976cbefc7baf30a8fa648d223f155f2f738e3bf71a87`;
  g-006 `442609fce355752ab1fe54e639d2841a159e1bbb562e3165cc8c4208458a5274`;
  g-009 `36a47277283944dd56ff4203b447f07f14f26d828e933337f54f749a3d1d4c2d`.
- **R-8 — Rotated retakes.** The 600 dpi retakes for printed 148
  and 160 arrived rotated 180° and were rotated back;
  `quality/q-003_r.jpg` and `quality/q-004_r.jpg` are of record.
  The unrotated files remain in custody and are named nowhere in
  the manifest.
- **R-9 — Verified blanks are not missing pages.** Printed 9, 412,
  530, and 544 are present as images and read no text (audit: 0
  words). They are verified blank pages of the book, carried in the
  manifest with that standing.
- **R-10 — Page-count arithmetic closes.** The source PDF's 556
  pages = 2 covers + 2 front leaves + 550 of the 556 printed pages
  + 2 post-556 leaves; the 6 double-feed losses are supplied by the
  gap set; the edition and the manifest therefore carry 562 book
  units. With the spine row and the 4 phone front-matter slot rows,
  the manifest totals 567 rows. No page is unaccounted for, and no
  page is accounted twice.
- **R-11 — Phone folio-mismatch pages.** Printed 493 and 505 carry
  `mismatch-accepted` in the phone log (owner-accepted at capture).
  *Resolved:* the HP captures are of record for both pages (audit
  confidences 80.5 and 81.7); the phone flags are moot for the
  basis and stand in the phone log as its own history.
- **R-12 — Phone front-matter slots.** The phone set's title-page,
  copyright-page, table-of-contents, and erratum slots are filed in
  the manifest as slot rows with their hashes, retained as fallback
  records. No per-leaf assignment of a slot to an HP front leaf is
  asserted, because none was verified; the HP leaves are of record
  for the front matter and the post-556 leaves.

## 6. What this freeze does not do

- **T101 is advanced, not completed.** Acquisition is complete and
  the capture basis is frozen by this act. The digitisation proper —
  the transcription workbook under the runbook §4 two-pass protocol
  (named transcriber, independent named checker, adjudication),
  the vocabulary build, and the book 2 joins — has not been
  performed, and no part of it is simulated by the OCR text layer,
  which the runbook §3 fixes as a sight aid only.
- **Stage 2 (T201) is not begun:** no gloss→ASJP-concept mapping
  table exists, no attestation filter has run, no §3.6 salt is
  registered.
- **Stage 3 (T301) is not filed:** the §3.8 freeze (complete mapping
  table, per-concept denominators with labels verified against
  `parameters.csv` under its pinned hash, the registered seed) and
  the G-1/G-2 computations remain owed in full, as does the C-M-14
  freeze-stage power-calibration addendum (heterogeneous detection
  rates and a stated missingness pattern, filed with the power
  statement) and the freeze-time fixture-suite re-run of the
  runbook §5. Running the suites on this landing's tree (§7) does
  not discharge that precondition, which binds the Stage 3 freeze
  on the tooling as it then stands.
- **No claim standing changes.** C102-1..C102-5 stand exactly as
  intaken; `aee-claims.json` is unchanged by this act. Co-scientist
  ledger rows B-M-18 and C-M-14 keep their `accepted` standing: this
  act removes the capture-stage blocker in B-M-18's execution
  chain, and C-M-14's addendum runs remain owed at the Stage 3
  freeze, as its row states.
- **Downstream waits are unchanged in kind.** Spec 113's gloss work
  waits on the Stage 3 frozen vocabulary, not on this basis. The
  G-124-1 reassessment that this freeze unblocks was performed the
  same day and is filed in Spec 124
  (`specs/124-formative-rival-inventory-x2/records/g124-1-reassessment-2026-12-28.md`);
  its outcome — no closer landed, the count stands at 8, KC-1
  remains closed — is stated there in full.

## 7. Verification

- The manifest builder ran on tower-compute on 2026-12-28 over the
  custody sets exactly as filed; its printed totals (567 rows, 556
  printed, 210 phone fallbacks) match §3, and its independent hash
  of the assembled edition PDF reproduced the edition's recorded
  SHA-256 (§2).
- The change this act lands is records-only (this record, the
  manifest, its builder, and the history-ledger entry). Scoped
  verification on the landed tree, per the owner's test-scoping
  rule: the Spec 102 digitisation fixture suite and the execution
  machinery fixture suite were re-run on tower-compute on the
  landed tree; results are stated in the landing's pull request.
- Hosted CI is dark for billing under the owner's standing waiver;
  the CI case set for this change is the local run above, recorded
  as a waiver-exception green. No billing blocker is claimed.

**AI disclosure:** executed by an AI agent (Muse, via Muse)
at the direction of Tristen Pierson, per constitution sec. VI.
