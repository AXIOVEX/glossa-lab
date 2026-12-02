# Spec 117 — ICS 196 Edition Check: the frozen Amathus
bilingual transcription against the Masson edition of
record

**Status: REGISTERED 2026-12-01. Registration only: this
landing fixes the study's objects, protocol, named
positions, and consequence map in advance. The comparison
itself is not executed here; it runs under a follow-up
execution landing on this registration's terms, and no
transcription, frequency, denominator, floor, or standing
is changed by this registration.**

## 1. Objective and commission

The owner's commission of 2026-12-01 (19:19 ET) in the
Glossa-Lab chat: register the edition check of the frozen
ICS 196 transcription against the Masson edition copy
that arrived in program custody the same day.

The commission exercises the route the owner fixed on
2026-11-29 (personalized-tasks triage item C-4): the
divergence between IG XV 1,7 and the frozen ICS 196
transcription was ruled HOLD — the frozen transcription
stands, the divergence stays open, and it is revisited
only when one of two outstanding external items lands
(the Masson portion copy on interlibrary loan, or a
reply to the Steele second-reader letter), and then only
through a fresh registration. The Masson copy landed on
2026-12-01. The Steele letter (sent 2026-11-23 08:45 ET)
remains unanswered. This spec is that fresh registration.

The divergence, as the task-39 concordance found it and
the C-4 record states it: IG XV 1,7 prints underdotted
*ro* at all three frozen *-se* positions of ICS 196;
prints *we* for frozen *ko* at position 31; and joins
frozen segments 3–5 hyphenated, so the two *-i* signs
become internal. Adopting the IG reading and segmentation
would drop *-se* to 0 in this text and *-i* to 0 under
IG segmentation, and would change Spec 101's candidate
frequencies, denominator, and floors. Nothing in this
registration adopts or rejects the IG reading; the study
registered here compares the frozen transcription against
the edition of record the frozen entry itself names, and
reports what it finds under the consequence map of §5.

## 2. The objects and the pins

**The frozen object.** The ICS 196 entry of the frozen
Eteocypriot corpus: `specs/096-eteocypriot-program/corpus/
corpus.json` (corpus_id `eteocypriot-pilot-corpus`,
version 1.1.1), file SHA-256
`2954283d6250803d25c98679174e2e534cb7a2c11e57b10711f9873198d23597`.
The entry carries 11 segments with length vector
[2, 3, 5, 4, 3, 6, 10, 7, 7, 2, 5], 54 signs in all.
Positions in this spec are numbered on the entry's
flattened sign sequence: line 1 is positions 1–33, line 2
is positions 34–54; the 10 segment boundaries are numbered
by the position they follow. The entry's own stated
edition of record is Masson, *Les inscriptions chypriotes
syllabiques*, no. 196 (2nd ed. 1983, pp. 206–209). Its
custody status, per the custody correction of 2026-11-21
(`specs/096-eteocypriot-program/records/
ics196-custody-correction-2026-11-21.md`), is that the
transcription was held from secondary reproductions of
that edition, the edition itself not held as text. The
frozen entry's own certainty features are in scope like
every other position: the bracketed `[sa]` at position 9
and the two unread signs at positions 44–45.

**The witness.** The Masson portion copy in program
custody on tower-compute:
`glossa-custody/spec096/ics196-masson-ill-2026-12-01/
masson-ics-pp206-209.pdf`, SHA-256
`629d6829234b6c3b2bc0ef28c30e63e0515147275f3e401866389cd24809d72f`,
with PROVENANCE.md in the same folder. Obtained by
interlibrary-loan portion copy: request sent 2026-11-22
(Gmail `1a2022e5a497971f`; record
`specs/096-eteocypriot-program/records/
ics196-ill-request-2026-11-22.md`), fulfilled by Natalie
Smith, Oakland University ILL, on 2026-12-01 17:43 ET
(Gmail `1a233c7119ade1a2`); no fee was charged. Contents:
printed pp. 206, 207, 208, and 209, plus the volume's
title page. Terms: supplied for private study only;
**never redistributed, and never committed to this
repository** — this spec cites the witness by custody
path and hash only.

**The limit, stated on its face.** The photographic
plate Pl. XXIX, 2 (the Sittig 1914 photograph of the
stone) was **not** supplied. Page 208 carries Fig. 57,
the facsimile (décalque) of the bilingual after Sittig.
The check therefore runs against Masson's printed
transliteration (pp. 206–207) and the Fig. 57 facsimile
(p. 208), **not** against the Sittig photograph itself.
Any position the printed text and the facsimile cannot
settle is filed UNRESOLVED AT THIS WITNESS under §4; the
photograph, if it is ever obtained, is a further witness
under its own record, not a silent substitute.

**The diverging edition.** IG XV 1,7, whose readings
define the named positions of interest in §3, as carried
in the task-39 record and the C-4 adjudication. IG XV 1,7
is not a witness of this check; it is the source of the
questions the check answers against the edition of
record.

## 3. The named positions of interest (fixed in advance)

Outcomes at these positions are reported individually,
on their own lines, whatever the whole-text aggregate
says. They are never folded into an aggregate alone.

- **Positions 23, 33, 40** — the three frozen *-se*
  positions. IG XV 1,7 prints underdotted *ro* at all
  three. The question at each: does the edition of
  record print *se*, *ro*, an underdotted form of
  either, or something else?
- **The boundaries after positions 10 and 14, with the
  *-i* signs at positions 10 and 14** — frozen segment
  boundaries make both *-i* signs segment-final. IG
  XV 1,7 joins frozen segments 3–5 hyphenated, making
  both internal. The question: does the edition of
  record segment so that these signs are final, or
  internal, or otherwise?
- **Position 31** — frozen *ko*. IG XV 1,7 prints *we*.
  The question: which sign does the edition of record
  print?

## 4. The comparison protocol (frozen at registration)

The execution landing performs exactly this protocol;
no step of it is performed by this registration.

1. **Two independent passes.** Each pass is a fresh,
   sign-by-sign transcription of the Eteocypriot text
   of ICS 196 made from the page images of the custody
   copy: Masson's printed transliteration on pp. 206–207
   is the primary source; Fig. 57 (p. 208) is the
   facsimile witness for sign forms. The second pass is
   made without sight of the first pass's output, under
   the program's digitisation discipline (the Spec 102
   check_pass discipline: the two passes must not be
   the same list presented twice; every disagreement
   between the passes is adjudicated with its reason
   recorded, and an unresolvable disagreement is filed
   as one, under KC-2). OCR, if used at all, is a
   finding aid only and is never the transcription of
   record.
2. **What each pass records.** For every sign: its
   identity in the frozen corpus's transliteration
   scheme; its certainty status (plain, underdotted,
   bracketed/restored, or unread); and the segment
   boundaries the pass reads.
3. **The comparison.** Position by position over all
   54 positions and all 10 boundaries of the frozen
   entry — every position, no subsetting and no
   cherry-picking. Each position is classified:
   **AGREE**; **SIGN** (sign identity differs);
   **CERTAINTY** (certainty status differs, identity
   the same); **SEGMENTATION** (boundary placement
   differs). A position may carry SIGN and CERTAINTY
   together. The named positions of §3 are reported
   individually from this table.
4. **Scope.** The Eteocypriot text only. The Greek
   side of the bilingual is not re-checked by this
   study; no divergence is registered against it.
5. **Unresolved positions.** Where Masson's printed
   text and Fig. 57 disagree with each other, or a
   sign is not legible in the copy as supplied, the
   position is filed **UNRESOLVED AT THIS WITNESS**,
   never forced to a reading in either direction.

## 5. The consequence map (fixed in advance)

The study reports the comparison and files it. It
changes no standing, verdict, frequency, denominator,
floor, anchor, or tally by itself, under any outcome.
The frozen corpus file is not edited by this study
under any outcome.

- **Outcome A — the edition of record agrees with the
  frozen transcription at every named position.** The
  divergence is resolved on the record against
  IG XV 1,7 at those positions. The execution landing
  may then annotate the ICS 196 half of
  recommendations-ledger row C-E-19 as discharged by
  verification, and the ICS 196 custody status may be
  restated by a further record in Spec 096's package
  (held from the edition itself, verified). Nothing
  else moves.
- **Outcome B — the edition of record agrees with
  IG XV 1,7 at any named position, or otherwise
  disagrees with the frozen transcription at a named
  position.** The execution files the disagreement
  position by position and stops. The downstream path
  is named here in advance and is **not** executed by
  this study: a corpus-amendment proposal laid before
  the owner for adjudication, stating the consequences
  exactly as the C-4 record states them (Spec 101's
  candidate frequencies, denominator, and floors, and
  any dependence of Spec 109 Stage 4 or Spec 116 on
  the frozen segmentation). No amendment is made
  without the owner's adjudication.
- **Mixed outcomes** are reported as mixed, position by
  position. No aggregate verdict absorbs a
  named-position disagreement.
- **UNRESOLVED AT THIS WITNESS** positions carry no
  consequence in either direction.
- **The Steele second-reader letter is a parallel
  input, not a dependency.** This check proceeds on
  the edition alone. A reply from Professor Steele, if
  it arrives, is handled on its own record and neither
  gates nor is gated by this study.

## 6. Sequencing and closure

- **Registration landing (this PR).** The package
  (spec.md, claims.md, plan.md, tasks.md, test-cases.md,
  aee-claims.json), the AEE assessment, the TC-117
  checks executed over the package and the pins, the
  claims intake (C117-1..C117-6) and the full
  registration cascade, the history-ledger entry.
- **Execution landing (a follow-up PR).** The two
  passes, the adjudication of pass disagreements, the
  comparison table over all 54 positions and 10
  boundaries, the outcome record under §5's map, and
  the history-ledger completion. Only the execution
  landing files comparison results; this registration
  files none.
- **Closure.** The study closes when its outcome
  record is filed under §5. An Outcome B filing closes
  this study with the disagreement on the record; the
  corpus-amendment proposal it names is separate work
  under the owner's adjudication, not this study's
  continuation.

## 7. Non-interference

This registration moves no standing, verdict, anchor,
tally, frequency, denominator, or floor anywhere in
the program. The frozen ICS 196 transcription stands
exactly as filed; Spec 101's C101-1 stands as filed;
Spec 109 Stage 4's RANKING NULL stands; Spec 116's
Part E candidate, filed below its admission line,
stands as filed; the sealed validation reserve (REM
1327–1379) is not touched; the custody copy is cited,
never copied into the tree.

## 8. Kill criteria

- **KC-1 (illegible witness).** If the custody copy
  proves illegible at any named position in both
  passes, the study closes for that position as
  UNRESOLVED AT THIS WITNESS. It does not guess, and
  it does not substitute another witness; the Sittig
  photograph by another route would need its own
  registration or an owner commission.
- **KC-2 (pass disagreement).** If the two passes
  disagree at a position and adjudication cannot
  settle the disagreement from the page images, the
  position is filed PASS-DISAGREEMENT with both
  readings carried, and the comparison at that
  position is reported against both — never resolved
  by vote, and never resolved by appeal to the frozen
  text (which is the object under check, not a
  witness).
- **KC-3 (witness pin mismatch).** If the custody
  copy's hash at execution differs from the pin in
  §2, the study does not run. The mismatch is
  reported, and the witness is re-pinned by amendment
  before any pass is made.

*Registered by an AI agent (Muse, via Muse) at the
direction of Tristen Pierson, per constitution sec. VI.*
