# Spec 117 — Registration (2026-12-01)

This record files the registration of Spec 117, the ICS 196
Edition Check: a two-pass, position-by-position comparison of
the frozen ICS 196 transcription against the Masson edition
of record, under a consequence map fixed in advance. It
registers the study and executes no comparison: at
registration, no pass has been made and no position has been
compared. No standing, verdict, anchor, tally, frequency,
denominator, or floor in any program is moved by this
registration.

## 1. The commission

The owner, Tristen Pierson, commissioned this registration
in the Glossa-Lab chat on 2026-12-01 (19:19 ET), tapping
"Commission the ICS 196 edition-check registration
(recommended)" and confirming it in words.

The commission exercises the route fixed by his ruling of
2026-11-29 (personalized-tasks triage item C-4). The
task-39 concordance had found that IG XV 1,7 prints
underdotted *ro* at all three frozen *-se* positions of
ICS 196 (positions 23, 33, 40), prints *we* for frozen
*ko* at position 31, and joins frozen segments 3–5
hyphenated so the two *-i* signs (positions 10 and 14)
become internal; adopting that reading would change Spec
101's candidate frequencies, denominator, and floors. The
owner ruled HOLD: the frozen transcription stands, the
divergence stays open, and it is revisited only when one
of two outstanding external items lands — the Masson
portion copy on interlibrary loan, or a reply to the
Steele second-reader letter (sent 2026-11-23 08:45 ET) —
and then only through a fresh registration.

The Masson copy landed on 2026-12-01 (see §3). The Steele
letter remains unanswered; under spec.md §5 it is a
parallel input, not a dependency, and this check proceeds
on the edition alone. This spec is the fresh registration
the C-4 ruling requires.

## 2. What is registered

- **The frozen object** (spec.md §2): the ICS 196 entry
  of the Spec 096 frozen corpus, pinned by file hash,
  with its segment profile and named positions
  re-derived and asserted by TC-117-02.
- **The witness** (spec.md §2): the Masson portion copy
  in tower custody, pinned by custody path and SHA-256,
  with its limit stated on its face — the photographic
  plate Pl. XXIX, 2 was not supplied, so the check runs
  against Masson's printed transliteration (pp. 206–207)
  and the Fig. 57 facsimile (p. 208), not the Sittig
  photograph.
- **The named positions** (spec.md §3), fixed in
  advance: positions 23, 33, 40; the boundaries after
  positions 10 and 14 with the *-i* signs at 10 and 14;
  position 31. Outcomes at these positions are reported
  individually, never folded into an aggregate alone.
- **The protocol** (spec.md §4): two independent passes
  over the witness's page images, pass disagreements
  adjudicated with reasons, then a comparison over all
  54 positions and all 10 boundaries under the classes
  AGREE / SIGN / CERTAINTY / SEGMENTATION, with
  UNRESOLVED AT THIS WITNESS as the form for positions
  the witness cannot settle. OCR is a finding aid only.
- **The consequence map** (spec.md §5), fixed in
  advance: the study files the comparison and changes
  nothing by itself under any outcome; Outcome A
  permits the C-E-19 ICS 196 annotation; Outcome B
  files the disagreement and stops, naming a
  corpus-amendment proposal for the owner's
  adjudication that this study does not execute; mixed
  outcomes are reported as mixed.
- **The kill criteria** (spec.md §8): KC-1 (illegible
  witness), KC-2 (pass disagreement), KC-3 (witness pin
  mismatch).

## 3. Pins

- Frozen corpus: `specs/096-eteocypriot-program/corpus/
  corpus.json`, corpus_id `eteocypriot-pilot-corpus`,
  version 1.1.1, SHA-256
  `2954283d6250803d25c98679174e2e534cb7a2c11e57b10711f9873198d23597`.
  The ICS 196 entry's stated edition of record is Masson
  no. 196 (2nd ed. 1983, pp. 206–209); its custody status
  per the correction of 2026-11-21 is held from secondary
  reproductions of that edition, the edition itself not
  held as text until the witness below arrived.
- Witness: tower custody
  `glossa-custody/spec096/ics196-masson-ill-2026-12-01/
  masson-ics-pp206-209.pdf`, SHA-256
  `629d6829234b6c3b2bc0ef28c30e63e0515147275f3e401866389cd24809d72f`,
  PROVENANCE.md in the same folder. ILL request sent
  2026-11-22 (Gmail `1a2022e5a497971f`); fulfilled by
  Natalie Smith, Oakland University ILL, 2026-12-01
  17:43 ET (Gmail `1a233c7119ade1a2`); no fee charged.
  Contents: printed pp. 206, 207, 208 (Fig. 57), 209,
  plus the title page; Pl. XXIX, 2 not supplied. Terms:
  private study only; never redistributed; never
  committed to this repository; cited by path and hash
  only (TC-117-03 verifies no copy stands in the tree).
- Claims ledger at intake: the grown ledger's figures
  are carried in the registration-cascade record.

## 4. Determinations made at registration

- **Registration only.** No pass is made, no position is
  compared, and no transcription, frequency, denominator,
  floor, or standing is changed by this landing. The
  comparison runs under a follow-up execution landing
  (tasks T009) on this registration's terms.
- **The Greek side is out of scope.** The divergence and
  the frozen object concern the Eteocypriot text; the
  bilingual's Greek lines are not re-checked.
- **The Steele letter neither gates nor is gated.** It
  is watched by the hourly reply watch on its own
  record; a reply is handled there, independently of
  this study's execution.
- **Taxonomy placement.** Spec 117 is placed in
  `program-map-taxonomy.json` under Program
  infrastructure / Governance, lifecycle & generated
  layers, alongside Specs 096, 109, 110, 111–116 — the
  taxonomy's standing placement for the program's
  registered studies, the Eteocypriot line included.

## 5. Execution order

Registration landing first (this PR: package, AEE
assessment, TC-117 checks, claims intake, cascade,
history-ledger entry). Execution landing second (T009),
in a follow-up worktree off the merged registration.
Nothing in the execution landing may widen the protocol,
the named positions, or the consequence map; a defect in
this registration is corrected by amendment, on the
record, before execution — never silently at execution.

## 6. Terms of this filing

The claims (C117-1..C117-6) enter the ledger at stage
`created`, status `draft`. The cascade figures measured
at execution — intake counts, the canonical verification,
the T405 pair, the pin refresh as re_derivations[42], the
regenerated layers, the census pins, and the ledger gate
— are filed in
`records/registration-cascade-2026-12-01.md`.

*Filed by an AI agent (Muse, via Muse) at the direction
of Tristen Pierson, per constitution sec. VI.*
