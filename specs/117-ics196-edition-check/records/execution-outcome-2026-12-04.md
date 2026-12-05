# Spec 117 — Execution Outcome (2026-12-04)

This record files the execution of Spec 117, the ICS 196
Edition Check, under its registration (PR #887, merged
2026-12-01) and the consequence map of spec.md §5. The
execution is task T009, commissioned by the owner's tap of
2026-12-04 in the Glossa-Lab chat ("Commission T009 now").

**The outcome, in one paragraph.** The two independent
passes agree with each other at every sign, every certainty
status, and every printed word division. Compared against
the frozen ICS 196 entry over all 54 positions and all 10
boundaries: 53 positions AGREE; one position differs in
CERTAINTY (position 9); no position differs in sign
identity; 8 boundaries AGREE and 2 differ in SEGMENTATION
(the boundaries after positions 10 and 14). At the named
positions of spec.md §3 the result is mixed, and it is
reported mixed, position by position, in §4 below: the
edition of record agrees with the frozen transcription at
all four named sign positions (23, 33, 40, and 31), and
disagrees with it at the two named boundaries (after 10
and after 14), where the edition prints no boundary and
the *-i* signs are internal. A disagreement at a named
position files under **Outcome B**: this record files the
disagreement and stops. The corpus-amendment proposal it
names is stated in §6 for the owner's adjudication and is
**not executed** by this study. No standing, verdict,
frequency, denominator, floor, anchor, or tally is changed
by this filing, and the frozen corpus file is not edited.

## 1. Pins re-verified at execution (KC-3 first)

- Witness: tower custody `glossa-custody/spec096/
  ics196-masson-ill-2026-12-01/masson-ics-pp206-209.pdf`
  re-hashed before any pass was made: SHA-256
  `629d6829234b6c3b2bc0ef28c30e63e0515147275f3e401866389cd24809d72f`,
  equal to the pin of spec.md §2. KC-3 satisfied; the
  study ran. The witness is cited by path and hash only
  and is not copied into this tree; the page images the
  passes were made from are working copies held outside
  the repository (tower `glossa-run/spec117-execution-
  2026-12-04/pages/`, rendered at 300 and 600 dpi from
  the custody PDF), to be destroyed after this landing.
- Frozen object: `specs/096-eteocypriot-program/corpus/
  corpus.json` SHA-256
  `2954283d6250803d25c98679174e2e534cb7a2c11e57b10711f9873198d23597`,
  asserted by the comparison script before comparing
  (payload exit 0); the ICS 196 entry reproduces its
  registered profile (11 segments, length vector
  [2, 3, 5, 4, 3, 6, 10, 7, 7, 2, 5], 54 signs).

## 2. The passes

Two independent passes were made over the witness's page
images under spec.md §4, each a fresh sign-by-sign
transcription of the Eteocypriot text of ICS 196 from
Masson's printed transliteration (pp. 206–207, the primary
source), with Fig. 57 (p. 208) consulted as the facsimile
witness for sign forms. Neither pass was made with sight
of the other pass's output, of the frozen entry, or of
any other reading of the inscription. OCR was not used.
The passes are filed at records/pass-a-2026-12-04.md and
records/pass-b-2026-12-04.md.

Both passes read the printed text identically:

```
line 1: a-na · ma-to-ri · u-mi-e-sa- : i-mu-ku-la-i-la-sa-na ·
        a-ri-si-to-no-se · a-ra-to-wa-na-ka-so-ko-o-se
line 2: ke-ra-ke-re-tu-lo-se ·? ta-ka- : na-?-?-so-ti · a-lo ·
        ka-i-li-po-ti
```

Every sign is printed plain except the two unread signs
of line 2, printed `?`. No sign is printed underdotted;
no sign is printed bracketed — in particular *sa* at the
break in line 1 is printed plain and unbracketed. Fig. 57
was consulted: Pass A confirmed its Greek lines and
caption against the print; the syllabic décalque's
divider grouping is not legible enough in the copy as
supplied to rest a classification on, and no
classification in this record rests on Fig. 57. Every
classification rests on the printed transliteration, the
protocol's primary source.

## 3. Adjudication of the passes

The passes do not disagree at any sign, any certainty
status, or any word division, so no position is filed
PASS-DISAGREEMENT and KC-2 is not engaged. Three print
features required adjudication, recorded here with their
reasons:

1. **The `- :` construction is not a word division.** In
   line 1 the printed text runs `u-mi-e-sa- :
   i-mu-ku-la-i-la-sa-na` with no word divider between
   the parts; in line 2, `ta-ka- : na-?-?-so-ti`. The
   edition's own footnote (p. 207 n. 1) states the `:`
   indicates the break between the stone's fragments, and
   the edition's commentary (p. 207) speaks of "le
   troisième mot, l. 1" — the third word of line 1 — as
   one long word that others have tried to split into
   several elements. The construction is a word
   continuing across the break. The edition therefore
   prints positions 6–17 of line 1 as ONE segment, and
   positions 41–47 of line 2 as one segment (the frozen
   entry also carries the line-2 sequence as one
   segment). This adjudication is what the boundary
   comparison of §4 measures.
2. **The `·?` after `ke-ra-ke-re-tu-lo-se` (line 2) is a
   mark on a boundary, not a sign.** Both passes read the
   printed sequence identically (divider dot, then `?`,
   standing outside the following word's sign string).
   It carries no syllabic value in either pass; counting
   it as a sign would break the 54-sign alignment both
   passes and the frozen entry share. The boundary after
   position 40 stands in both texts and classifies AGREE
   on placement (§4); the edition's queried status of
   that divider is recorded here, the frozen entry
   carrying no certainty grade for its boundaries.
3. **Pass B's summary count is a slip, settled
   mechanically.** Pass B's prose summary counted line
   1's last word at 9 signs against the 10 signs of its
   own transcription string (`a-ra-to-wa-na-ka-so-ko-o-
   se`). The comparison script flattens both texts
   mechanically and asserts 54 signs on each side before
   comparing; the transcription strings, not the summary,
   are the passes of record.

## 4. The comparison (all 54 positions, all 10 boundaries)

Executed mechanically by
records/execution-comparison-2026-12-04.py (payload
exit 0; the script asserts the frozen object's pin and
profile before comparing).

Positions: **53 AGREE, 0 SIGN, 1 CERTAINTY.**

- Position 9 — frozen `[sa]` (bracketed, restored) vs
  edition *sa* printed plain: **CERTAINTY**. Every other
  position agrees in identity and certainty, including
  the unread signs at positions 44–45, printed `?` in
  the edition as they stand unread in the frozen entry.

Boundaries: **8 AGREE, 2 SEGMENTATION.**

- AGREE: the boundaries after positions 2, 5, 17, 23,
  33, 40, 47, 49 stand in both texts (the edition's
  divider after 40 is printed queried, §3 item 2).
- SEGMENTATION: the boundary after position 10 (frozen
  boundary; none in the edition) and the boundary after
  position 14 (frozen boundary; none in the edition).

**The named positions of spec.md §3, reported
individually:**

- **Position 23** (frozen *-se*): the edition prints
  *se*, plain. **AGREE** — against IG XV 1,7's underdotted
  *ro*.
- **Position 33** (frozen *-se*): the edition prints
  *se*, plain. **AGREE** — against IG XV 1,7's underdotted
  *ro*.
- **Position 40** (frozen *-se*): the edition prints
  *se*, plain. **AGREE** — against IG XV 1,7's underdotted
  *ro*.
- **Position 31** (frozen *ko*): the edition prints *ko*.
  **AGREE** — against IG XV 1,7's *we*.
- **The boundary after position 10, with the *-i* sign
  at position 10**: the frozen entry makes the *-i*
  segment-final; the edition prints no boundary there —
  the *-i* is the fifth sign of the single word
  *u-mi-e-sa-i-mu-ku-la-i-la-sa-na*, standing first after
  the stone's break. **SEGMENTATION** — the sign is
  internal in the edition, not final.
- **The boundary after position 14, with the *-i* sign
  at position 14**: the frozen entry makes the *-i*
  segment-final; the edition prints no boundary there —
  the *-i* is internal to the same single word.
  **SEGMENTATION**.

At the two boundaries the edition's segmentation has the
same effect as IG XV 1,7's (the *-i* signs internal),
reached by a different division: the edition prints one
undivided word where IG joins the frozen segments
hyphenated. At the four named sign positions the edition
stands with the frozen transcription against IG.

## 5. Outcome under the consequence map (spec.md §5)

The named-position result is mixed and is filed as
mixed. Because the edition of record disagrees with the
frozen transcription at named positions (the boundaries
after 10 and 14), the filing follows **Outcome B**: the
disagreement is filed position by position above, and
the study stops here.

Consequences that do **not** arise, stated so the record
is complete: Outcome A was not reached, so the ICS 196
half of recommendations-ledger row C-E-19 is **not**
annotated as discharged by verification, and the ICS 196
custody status is **not** restated in Spec 096's package.
The divergence at the four named sign positions is
resolved on the record against IG XV 1,7 by this filing;
the divergence at the two named boundaries, and the
certainty difference at position 9, stand open on the
record pending the owner's adjudication of §6. The
Steele second-reader letter remains a parallel input,
unanswered at this filing; it neither gated nor is gated
by this study. No position is filed UNRESOLVED AT THIS
WITNESS: the witness was legible at every position in
both passes (the signs at 44–45 are unread in the
edition itself and agree with the frozen entry), so
KC-1 is not engaged.

## 6. The corpus-amendment proposal (named, not executed)

Under spec.md §5, the downstream path from an Outcome B
filing is a corpus-amendment proposal laid before the
owner for adjudication. It is named here and **not
executed** by this study:

**Proposal.** Amend the frozen ICS 196 entry of the
Spec 096 corpus to the edition of record as filed in
§4: (i) segment positions 6–17 of line 1 as the single
segment *u-mi-e-sa-i-mu-ku-la-i-la-sa-na*, removing the
boundaries after positions 10 and 14 (the segment-length
vector becomes [2, 3, 12, 6, 10, 7, 7, 2, 5], 9 segments,
54 signs unchanged); (ii) carry position 9's *sa* as
printed plain, without the frozen entry's brackets.

**Consequences, stated as the C-4 record states them.**
Adopting the amendment changes the frozen segmentation
on which Spec 101's candidate frequencies, denominator,
and floors depend, and any dependence of Spec 109
Stage 4 or Spec 116 on the frozen segmentation. On this
study's evidence the scope is delimited as follows: the
*-se* side of the C-4 consequence does not arise — *se*
stands at positions 23, 33, and 40 in both texts,
segment-final in both — while the *-i* side does: the
*-i* signs at positions 10 and 14 cease to be
segment-final in this text, and every count taken over
segment-final *-i* in ICS 196 moves accordingly. The
amendment, if the owner adjudicates it, is separate
work under its own landing; nothing in this record
pre-executes any part of it.

## 7. Kill criteria, closure, non-interference

- KC-1 (illegible witness): not engaged (§5).
- KC-2 (pass disagreement): not engaged (§3).
- KC-3 (witness pin mismatch): checked first and
  satisfied (§1).
- Closure: the study closes with this filing under
  spec.md §6. The corpus-amendment proposal of §6 is
  separate work under the owner's adjudication, not
  this study's continuation.
- Non-interference: the frozen corpus file is
  byte-identical to its pin after this execution;
  Spec 101's C101-1, Spec 109 Stage 4's RANKING NULL,
  and Spec 116's Part E candidate stand as filed; the
  sealed validation reserve was not touched; claims
  C117-1..C117-6 stand as intaken at registration, this
  execution moving none of them.

*Executed by an AI agent (Muse, via Muse) at the
direction of Tristen Pierson, per constitution sec. VI.*
