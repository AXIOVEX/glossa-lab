# Spec 096 Corpus — Amendment of the ICS 196 Entry (2026-12-04)

This record executes the corpus amendment named in Spec
117's execution outcome record
(`specs/117-ics196-edition-check/records/execution-outcome-2026-12-04.md`,
§6) and adopted by the owner's adjudication of
2026-12-04 in the Glossa-Lab chat ("Adopt the edition's
segmentation"). Spec 117 filed Outcome B and stopped;
this amendment is the separate work its §6 named, under
its own landing, and it is the only change this record
makes.

## 1. The change

The ICS 196 entry of `corpus/corpus.json` is amended to
the edition of record (Masson, *Les inscriptions
chypriotes syllabiques*, no. 196, 2nd ed. 1983) exactly
as the proposal stated it:

- (i) Line 1's segments 3–5 are merged into the
  edition's single segment
  *u-mi-e-sa-i-mu-ku-la-i-la-sa-na* (12 signs), removing
  the boundaries after positions 10 and 14. The entry's
  segment-length vector becomes
  [2, 3, 12, 6, 10, 7, 7, 2, 5]: 9 segments, 54 signs
  unchanged.
- (ii) Position 9's *sa* is carried as printed plain,
  without the frozen entry's brackets: `[sa]` → `sa`.

Mechanical consequences inside the object, stated so
the diff is fully accounted for: the two ground-truth
correspondences' `eteocypriot_segment_index` values are
renumbered 6 → 4 and 7 → 5, following the amended
segmentation (the correspondence segment strings
*a-ri-si-to-no-se* and *a-ra-to-wa-na-ka-so-ko-o-se*
are unchanged, and the renumbered locators resolve to
them); the corpus `version` advances 1.1.1 → 1.2.0; and
this amendment is entered in the file's `corrected`
field in that field's established form. No other byte
of the object changes.

## 2. Pins

- Pre-amendment object: SHA-256
  `2954283d6250803d25c98679174e2e534cb7a2c11e57b10711f9873198d23597`.
  It is preserved: it is the `corpus.json` of the tree
  through merge commit `13c9d10e` (PR #893, Spec 117's
  execution landing) and stands retrievable
  byte-identical from git history at that pin.
- Amended object: SHA-256
  `130f5d3a7a3a0ca1b4f6e52be4730f1aee27f5b830b83e1461583e334a44aff8`.

## 3. Verification

Executed mechanically by
`records/ics196-amendment-verification-2026-12-04.py`
(the pre-amendment object taken from git at the pin in
§2; payload exit 0, all checks pass): the amended
profile is 9 segments with vector
[2, 3, 12, 6, 10, 7, 7, 2, 5] and 54 signs; the
flattened sign sequence is identical to the
pre-amendment sequence at every position except
position 9 (`[sa]` → `sa`); no boundary stands after
positions 10 or 14 and both *-i* signs are internal to
the merged segment; *se* remains segment-final at
positions 23, 33, and 40 in both objects; the
correspondences resolve as stated in §1; the other five
records are unchanged (parsed equality); the header
carries version 1.2.0 and the dated amendment entry.

## 4. Consequences, as the C-4 record states them

Stated with the scope Spec 117's outcome record §6
delimited, and carried here so the amendment's face
bears them: adopting the amendment changes the frozen
segmentation on which Spec 101's candidate frequencies,
denominator, and floors depend, and any dependence of
Spec 109 Stage 4 or Spec 116 on the frozen segmentation.
The *-se* side of the consequence does not arise: *se*
stands at positions 23, 33, and 40 in both texts,
segment-final in both. The *-i* side does: the *-i*
signs at positions 10 and 14 cease to be segment-final
in this text, and every count taken over segment-final
*-i* in ICS 196 moves accordingly.

Nothing filed moves with the corpus: Spec 101's
candidates, frequencies, denominator, and floors stand
as filed on the pre-amendment segmentation (a note is
filed in Spec 101's records,
`specs/101-eteocypriot-next-claim/records/corpus-amendment-note-2026-12-04.md`);
Spec 109 Stage 4's RANKING NULL and Spec 116's Part E
candidate stand as filed; Spec 101's own corpus file
(its ICS 194/195 intake) is untouched. Any future work
that consumes ICS 196 segmentation takes it from the
amended object at the pin in §2.

## 5. What this amendment does not do

- **C-E-19.** The annotation of the ICS 196 half of
  recommendations-ledger row C-E-19 as discharged by
  verification was an Outcome A consequence under
  Spec 117's spec.md §5. Outcome B was filed, so that
  annotation does not arise, and this amendment — the
  Outcome B path executed — makes no such annotation.
  Row C-E-19 stands as its own record leaves it.
- **Custody status.** The ICS 196 custody status in
  this package is not restated; that too was an
  Outcome A consequence.
- **Claims.** No claim's standing moves: claims
  C117-1..C117-6 stand as intaken, and no claims-ledger
  or recommendations-ledger entry is changed by this
  landing.
- The sealed validation reserve was not touched; the
  other five corpus records are unchanged (§3).

*Executed by an AI agent (Muse, via Muse) at the
direction of Tristen Pierson, per constitution sec. VI.*
