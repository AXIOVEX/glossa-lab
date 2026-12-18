# Spec 133 — Claims

**C133-1.** The five rows of `research/indus/kannada_cognates_strict5.csv` record the source forms, Kittel pages and entries, and DEDR numbers exactly as the DSAL primary pages show them: M017 kai, Kittel ಕೈ kei p.511 (ಕೈ 1, cross-reference to ಕೆಯ್ key 3, full entry p.502), DEDR 2023 with Kannada kay, kayi, kayyi, key; M018 and M069 nēr, Kittel ನೇರ್ 3 p.963, DEDR 3772; M029 yānai, Kittel ಆನೆ āne 2 p.161, DEDR 5161; M065 kuTam, Kittel ಕೊಡ koḍa p.515 in the unnumbered entry (p.514 carries ಕೊಡ 1, 2, and 3), DEDR 1651. Verified in the maintainer audit of 2026-12-14 (DSAL Kittel 511, 502, 963, 962, 161, 160, 515, 514 and DEDR 183, 337, 468, 151) with DEDR page 151 re-read on 2026-12-18.

*Falsifier:* One row whose headword form, transliteration, Kittel page or entry, or DEDR number differs from the DSAL page it cites.

*Does not establish:* That any Kannada form is the source of a sign reading, or that the DEDR Kannada forms listed for an entry are exhaustive for that entry.

**C133-2.** Every reading in the CSV equals the reading for the same sign in `research/indus/anchor_table.csv` (M017 kai HIGH, M018 nēr HIGH, M069 nēr MEDIUM, M029 yānai MEDIUM, M065 kuTam MEDIUM), all five stay class I, and nothing in the change presents a checked cognate as validating a sign reading.

*Falsifier:* One CSV reading that differs from the anchor table, one of the five signs promoted out of class I by this change, or validation wording in the CSV or this bundle.

*Does not establish:* That any of the five readings is correct; class I stands for indeterminate, and a dictionary attests a word, not a reading.

**C133-3.** The CSV reproduces no DSAL entry text beyond headword forms, short glosses, and the two M065 source notes, and those two notes are kept separate: Kittel records a tadbhava of ಕುಟ, and DEDR 1651 compares Sanskrit kūṭa- (Turner, CDIAL 3227); the "water" sense in DEDR 1651 is not added to the Kannada gloss, which is Kittel's only (an earthen pitcher or pot, also one of metal).

*Falsifier:* DSAL entry text beyond headwords and short glosses in the CSV, "water" in the M065 Kittel gloss, or the two M065 notes merged into a single derivation claim.

*Does not establish:* A licence to reproduce DSAL text, or that either source note is the correct etymology of the Kannada word.

**C133-4.** This change alters no existing anchor, tier, or verdict: against main `22dcaf87580d35b8c9ffae093efff21c94777e2f` the touched paths are only the contributor's new CSV, this Spec 133 bundle, the `CITATIONS.md` and `research/indus/DATA_LICENSES.md` entries, and the Spec 133 backend test; `anchor_table.csv`, `anchor_table.json`, and `backend/reports/INDUS_FINAL_ANCHORS.json` are untouched, and the ledger is untouched in this prep leg.

*Falsifier:* One of the named register files in the diff against main, a ledger change in this leg, or a touched path outside the listed set.

*Does not establish:* That the register the change leaves untouched is itself correct; Spec 130's correction stands as it was.

**C133-5.** Provenance for the new file is recorded in the tree: root `CITATIONS.md` entry E.6 cites Kittel, *A Kannada-English Dictionary*, revised edition, University of Madras, 1968–1971, as consulted through DSAL, and `research/indus/DATA_LICENSES.md` carries a DSAL Kittel row (no-reproduction notice, reference use only, entry and page facts and short glosses only), beside the existing DEDR entry E.1 and DSAL Burrow row. The owner's 2026-12-18 waiver of the AI disclosure for this contribution is recorded in spec.md; no disclosure is required or recorded for PR #925.

*Falsifier:* A missing E.6 entry or DSAL Kittel row, a Kittel citation naming a different edition, or a record in this bundle requiring an AI disclosure from the contributor for this contribution.

*Does not establish:* That the CC BY 4.0 license on `research/indus/` licenses any DSAL or dictionary text, or that the waiver changes the general disclosure rule for other contributions.
