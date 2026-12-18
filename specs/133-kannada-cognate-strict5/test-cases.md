# Spec 133 — Test cases

TC-133-01 the CSV carries exactly five data rows, for M017, M018, M069,
M029, and M065, no more and no fewer. Falsifier: a sixth row, a missing
sign, or a duplicated sign.

TC-133-02 every row's reading equals the reading for the same sign in
`research/indus/anchor_table.csv` on this tree (kai, nēr, nēr, yānai,
kuTam). Falsifier: one reading that differs from the anchor table.

TC-133-03 every row's DEDR number equals the DSAL-verified set
{M017: 2023, M018: 3772, M069: 3772, M029: 5161, M065: 1651} and every
row's Kittel page equals {M017: 511, M018: 963, M069: 963, M029: 161,
M065: 515}. Falsifier: one number or page that differs.

TC-133-04 the M065 Kittel entry is recorded as unnumbered (the p.515
entry, with p.514 carrying ಕೊಡ 1, 2, and 3), its Kittel gloss carries no
"water" sense, and its notes keep the two source notes separate
(Kittel tadbhava of ಕುಟ; DEDR 1651 comparing Sanskrit kūṭa-).
Falsifier: M065 labelled ಕೊಡ 4, "water" in the Kittel gloss column, or
the two notes merged into one derivation claim.

TC-133-05 no row claims that a cognate validates a sign reading: the
CSV carries no validation wording, and the M017 note records that the
sign reading stays kai while the source forms are recorded as printed
(kei, key). Falsifier: validation wording in any row, or the M017
source transliteration recorded as kai.

TC-133-06 the change against main touches no existing anchor, tier, or
verdict: `anchor_table.csv`, `anchor_table.json`, and
`backend/reports/INDUS_FINAL_ANCHORS.json` are absent from the diff,
and every other touched path is the new CSV, this bundle, the citation
and license entries, or the Spec 133 test. Falsifier: one of those
files in the diff, or an unlisted path.

TC-133-07 the citation and license entries exist and stay within
reference use: root `CITATIONS.md` entry E.6 names the Kittel revised
edition (University of Madras, 1968–1971) via DSAL, and
`research/indus/DATA_LICENSES.md` carries a DSAL Kittel row marked
reference use only with no DSAL text reproduced. Falsifier: a missing
entry, or DSAL entry text beyond headwords and short glosses anywhere
in the change.

Executable: TC-133-01 to TC-133-05 and the file-presence legs of
TC-133-06 and TC-133-07 run in
`backend/tests/test_spec133_kannada_strict5.py`. TC-133-06's diff leg
is checked by the Spec 132 change gate run against main and by the
landing record's diff listing, because an in-tree test cannot see the
base diff. The change gate also proves this bundle is present and well
formed (non-empty spec.md and test-cases.md; claims with unique ids,
falsifiers, and source_refs existing at head).
