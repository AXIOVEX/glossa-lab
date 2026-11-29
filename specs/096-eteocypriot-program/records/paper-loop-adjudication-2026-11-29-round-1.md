# Paper loop adjudication — Eteocypriot paper, Loop Round 1 (2026-11-29)

**Kind:** CO-SCIENTIST LOOP ROUND + RED-TEAM ADJUDICATION.
**Actor:** the Glossa-Lab chat's loop worker, under the owner's
order of 2026-11-29: iterate the Co-scientist loop for each
paper until a complete round returns no new suggestions.
Claim-changing items are held for the owner, not applied.
This round returned none.

## 1. Material and route

Paper: "Too Thin to Test: A Preregistered Pilot Study of
Eteocypriot Bilingual Alignment, Its Registered Verdicts,
and the Corrections They Required", preprint v5 as
deposited (Zenodo record 24590530, DOI
10.5281/zenodo.24590530, concept DOI 10.5281/zenodo.24449059;
10 pages; SHA-256
`61240b582f5e93a7eb5e55d83d0034f87e500e4656e26671b58b03aca89cba39`;
Academia work 181628208 serving v5 byte-identical).

Route: the tower-compute automation Brave (Academia
Co-scientist), the Eteocypriot session
`1828e4db-cc7b-434a-891a-12aca9ad1b8a` only, identified by
its URL after tab indices shifted under concurrent use.
Brief pinned at repository head `d7e92477` and ledger state
231 rows (178 done / 31 accepted / 0 open / 22 rejected).
Composer discipline: single fill invocation; fill verified
in-page by length and FNV-1a (4,606 chars / 4,611 UTF-8
bytes / `006567a8`); the send button stayed disabled until
real key input registered the text (a type-and-delete of
one space, after which the composer still hashed
identically); guarded send re-checked the session URL,
length, and FNV-1a in the same invocation before clicking.
Brief and verbatim response at the goal's
`hidden_files/coscientist-loop-2026-11-29/`
(`brief-eteocypriot-r1.txt`, `resp-eteocypriot-r1.txt`;
the session's output file is
`eteocypriot-paper-loop-round-1/review.md`).

The brief flagged the paper's date-bound (abstract and
§7 bound to the 23 November 2026 reporting cutoff) and
asked explicitly whether the paper should carry a dated
post-cutoff update, and summarised what has landed since:
the corrected Stage 4 preflight's full PASS (PR #830) with
RANKING NULL standing; the Cypro-Minoan comparanda assembly
(593 IG XV 1 texts in custody, CC BY 4.0; Unicode sign
lists 99/55; the correction that the 593 are
Cypriot-syllabary texts, not Cypro-Minoan; Polig &
Donnelly's integrated signary, 88 signs / 278 variants,
against the 99-codepoint repertoire); the Round Q
dispositions (OD-O-2's third qualification, answered in
its derangement limb by the corrected preflight; the P4
leg NOT SUPPORTED under its bounded meaning); and the
Round S Eteocypriot findings (the census "11 texts"
phrasing corrected — ICS 196 is one inscription in 11
segments; comparanda record corrections).

## 2. The date-bound ruling (ledger row L-E-2)

The session's disposition: retain the 23 November 2026
reporting cutoff; do not add a post-cutoff results note.
Its reasons: the later preflight concerns a different
control construction and neither repairs nor reclassifies
the pilot's A2 execution; the comparanda harvest changes
later holdings, not the pilot's frozen input; the P4
disposition belongs to a different evaluation; the Round S
observation-unit correction is already consistent with
the paper's "eleven segments" and Table 1's "one
inscription"; and no present-tense claim in the paper is
made false by the later work. The deposited text already
implements the owner's OD-P-4 resolution (the dated
addendum to the v5 adjudication records the choice,
specifically without importing the later outcome).

**Adjudication: adopted, ledger status accepted.** No text
change arises. The post-cutoff results stand in their own
records (the Stage 4 addenda, the comparanda assembly
record, the Round Q and Round S adjudications), not in
this paper.

## 3. The one new item (ledger row L-E-1; session ID EPR1-1)

The session recommended replacing two descriptive
reference placeholders on p. 10 with source-identifying
entries:

- [4] as deposited: "Hermary, A., & Hellmann, M.-C.
  (1980). First publication of Androkles dedication B,
  p. 262." Replacement: "Hermary, A., & Hellmann, M.-C.
  (1980). Inscriptions d'Amathonte, III. BCH 104(1),
  259–275. DOI: 10.3406/bch.1980.1967. (First publication
  of Androkles dedication B, p. 262.)"
- [12] as deposited: "Chadwick, J. (1987). Source of the
  ICS 217 excerpt as held (face A, lines 3–4)."
  Replacement: "Chadwick, J. (1987). Linear B and Related
  Scripts. Trustees of the British Museum. (ICS 217,
  face A, lines 3–4, p. 56; excerpt held as reproduced in
  Wikipedia, 'Idalion Tablet'.)"

**Red-team verification, all checks run at adjudication.**
(1) The deposited v5 TeX carries both placeholders
verbatim (bibitems `hermaryhellmann1980` and
`chadwick1987`, rendering as [4] and [12] in the
bibliography's order). (2) Persée's record for the
Hermary & Hellmann article (doc
bch_0007-4217_1980_num_104_1_1967, fetched 2026-11-29)
confirms the title "Inscriptions d'Amathonte, III",
BCH 104 (1980), first page 259, and its §63 as the
Androkles dedication — consistent with the dedication B
first publication at p. 262 and with the DOI
10.3406/bch.1980.1967 carried in the record's identifier.
(3) The program corpus (`specs/096-eteocypriot-program/corpus/corpus.json`,
ICS 217 entry) identifies "Chadwick 1987, Linear B and
Related Scripts, p. 56" and the Wikipedia "Idalion
Tablet" reproduction of face A, lines 3–4 — the
replacement's content exactly. (4) No settled ledger item
directs these replacements: the only neighbouring row,
P-E-3, concerns reference [3] (Hermary & Masson 1982) and
a different correction. (5) The item is bibliographic
only: no number, result, verdict, standing, bar, floor,
gate, or claim text is touched, so it is not in the
held-for-owner class.

**Adjudication: APPLY, ledger status done** on the v6
landing recorded in §4.

The session also confirmed, as settled and not
re-recommended: the §5.2 stem count (N-E-3), the §4.2
distinctions (P-E-1/P-E-2), the §3.3 apparatus pages
(P-E-3), the OD-P-4 cutoff, the C-E-1 wording decisions,
and the Round Q/S corrections as carrying no retroactive
paper change. The four verdicts stand: NOT SUPPORTED;
TOO THIN; NOT ENGAGED; SUPPORTED in its narrowed,
self-assessed process sense.

## 4. Implementation (v6)

Preprint v6 built on tower-compute from the v5 TeX
(TeX Live 2026, three pdflatex passes, all exit 0):
`pierson_2026_eteocypriot_program_preprint_v6.tex` in the
paper build directory, output `eteocypriot-alignment-v6.pdf`,
10 pages, 197,767 bytes, SHA-256
`d0cde2963a500e2a34a5412c78de31838a0665a5c065149f9f036098c7503f3e`.
The extracted-text diff against v5 is confined to: the
DOI line (10.5281/zenodo.24649862), the version line
(Preprint v6), reference [4], reference [12], and the
closing version line. One build defect was caught and
repaired before this record: a string-escape fault in the
first edit pass had mangled the two italic commands and
dropped the opening quotation marks in [12]; the repair
was verified by the same confined diff. Deposit and
Academia acts are recorded in the deposit addendum to
this record; the loop's next round for this paper is
briefed against v6 as deposited.

**AI disclosure:** this record was compiled by an AI agent
(Muse, via Muse) at the direction of Tristen Pierson,
per constitution sec. VI. It compiles dispositions of
record; it adjudicates nothing beyond the round it
documents and changes no standing, class, verdict, or
tally.

## 5. Deposit addendum (2026-11-29)

**Correction to §4.** The byte count in §4 (197,767) is
the size of the first, defective build, whose text-escape
fault §4 records. The final v6 build is 198,078 bytes.
Its SHA-256, as printed in §4, is unchanged and correct:
`d0cde2963a500e2a34a5412c78de31838a0665a5c065149f9f036098c7503f3e`.
The extracted-text diff confinement recorded in §4 was
re-verified on the final build.

**Repo landing.** Ledger rows L-E-1/L-E-2 and this record
landed as PR #851 (CI 10/10, all jobs pass on their own
runs, no reruns), merged at `f8835dce`; branch deleted on
merge; read-back of the ledger rows on main passed.

**Zenodo (first, per the venue order).** New version of
record 24590530 created through the deposit API:
record 24649862, DOI 10.5281/zenodo.24649862 (concept DOI
10.5281/zenodo.24449059 unchanged), version "v6",
published 2026-11-29T11:06:37Z. The draft's carried-over
v5 file was deleted and `eteocypriot-alignment-v6.pdf`
uploaded in its place. The served file was downloaded
back and verified byte-identical: 198,078 bytes, SHA-256
`d0cde2963a500e2a34a5412c78de31838a0665a5c065149f9f036098c7503f3e`.
No ResearchGate edit was made.

**Academia.** Work 181628208 updated in the
tower-compute automation Brave: the v6 file
(`eteocypriot_alignment_v6_final.pdf`, staged bytes
hash-verified to the same digest before upload) was
uploaded, the v5 attachment removed, and the edit saved;
a fresh load of the edit form lists the v6 attachment
with no pending changes, confirming the save persisted.
Verification boundary: Academia's signed download URL is
session-bound and refused both direct and in-page
retrieval from this route, so the served-file hash was
not independently re-read; byte identity rests on the
hash-verified upload and the persisted attachment record.

**Loop timing.** This round's publication timestamp is
2026-11-29T11:06:37Z. Under the loop rule, the next
publication for this paper waits at least one hour after
it (not before 2026-11-29T12:06:37Z); briefing for the
next round may proceed.

## 6. Loop Round 2 and loop closure (2026-11-29)

Round 2 was briefed against v6 as deposited (brief
`brief-eteocypriot-r2.txt`, 2,751 chars / 2,765 UTF-8
bytes, FNV-1a `4321d56b`; guarded send re-checked the
session URL, length, and hash in the same invocation).
The session read the Round 1 adjudication and the ledger
closure, verified the deposited v6, and replied in full:

"I'll verify the deposited v6 file, read all ten pages
afresh, and check any potential findings against the
pinned ledger. The Round 1 citation repair and cutoff
decision remain closed. … After a full review of
deposited v6, I have no new suggestions."

(Verbatim capture: `resp-eteocypriot-r2.txt` in the same
hidden_files directory.)

A complete round has returned no new suggestions, so the
loop's exit condition under the owner's 2026-11-29 order
is met and the loop for this paper is closed. No ledger
row arises from Round 2 (the Round F precedent), no paper
text changed in Round 2, and nothing further was
published; the one-hour publication gate recorded in §5
is moot. Final state of the paper: preprint v6, Zenodo
record 24649862, DOI 10.5281/zenodo.24649862, Academia
work 181628208 serving the v6 file; the four verdicts
stand exactly as registered.

## 7. Academia verification closure (2026-11-29)

Section 5 left two verification gaps open: the served
file's hash had not been independently re-read, and the
listing's DOI field and description state were not on
record. Both were closed on 2026-11-29 through the
tower-compute automation Brave (the standing Academia
route), with the following outcomes.

**Served file (gap closed; byte identity does not hold
through Academia's serving path).** The served file was
downloaded through the profile session by a CDP-directed
browser download from Academia's own CDN (attachment
136002495, `eteocypriot_alignment_v6_final.pdf`):
131,444 bytes, SHA-256
`e87d5ba01b8dfe0b7ba24325c4df79fe2e009f0e7596d48a3cea48b2b8f7b7e6`.
That is NOT byte-identical to the deposited v6
(198,078 bytes, SHA-256 `d0cde296...` in full in §5).
The served bytes are Academia's re-rendered rendition:
the CDN serves the file under a "-libre" name and the
served PDF's producer stamp reads GPL Ghostscript
10.02.1, rendered 2026-11-29 06:22 EST, shortly after
the §5 update. Content fidelity was verified against
the deposited v6: 10 pages in both, 5,354 words in
both, and a full extracted-text diff with exactly one
difference, a glyph-codepoint variant (φ/ϕ) introduced
by the re-render. The attachment of record remains the
hash-verified v6 file (§5); the difference is the
platform's serving transformation, not a wrong file,
and no re-upload was made, because a re-upload cannot
change the serving transformation.

**Listing fields (one defect found and repaired).**
Read from the work's public page before any repair:
the description stands as the deposited v6's abstract
verbatim (the abstract is unchanged between v5 and
v6), which needed no repair; but the DOI field read
10.5281/zenodo.24590530, the v5 DOI, carried over
stale through the §5 update. The DOI field was set to
10.5281/zenodo.24649862 in the edit form and saved.
Verified from the public page after the save: Paper
details now read "DOI: 10.5281/ZENODO.24649862"
(Academia's uppercase rendering, as with the Meroitic
listing), the v5 DOI no longer appears anywhere on the
page, and the attachment and abstract are unchanged.

No deposit was made and no other listing was touched.

**AI disclosure:** this section was compiled by an AI
agent (Muse, via Muse) at the direction of Tristen
Pierson, per constitution sec. VI. It records a
verification and a listing-field repair; it changes no
standing, class, verdict, or tally.
