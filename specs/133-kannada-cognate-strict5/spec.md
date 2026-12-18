# Spec 133 — Kannada cognates for five strict-core signs (invited contribution)

**Status: PREPARED 2026-12-18, local branch only. Not pushed, no pull
request of its own, not landed.**

Base main `22dcaf87580d35b8c9ffae093efff21c94777e2f` (Spec 132 landed,
PR #924); specs through 132 in tree, so 133 is next. This spec is the
maintainer-registered governing bundle for the invited outside
contribution in pull request #925 (shivaraj-arch, head
`0ec5fddc5bdc07aeac559c2e3c0167413b60822f`), under the Spec 132
invited-contribution path in `CONTRIBUTING.md`: the contributor opens a
small sourced pull request, the maintainer registers the spec bundle and
adds it to the contributor branch before merge, and the ledger intake
stays maintainer work. The contributor's commit stays his; this bundle
is added on top of it on the local branch
`spec-133-kannada-strict5`.

Owner clearance for processing this worktree: the first prep attempt
stopped on an execution-risk check on the cloned repo content. The
owner approved processing it in the Glossa-Lab chat on 2026-12-18 at
07:14 EST, exact words: "Process the Spec 133 worktree and finish the
prep (recommended)". That clearance is per-instance, for this worktree
and this prep only.

Owner waiver: the owner ruled on 2026-12-18 that the AI disclosure for
this contribution is waived. No AI disclosure is required from the
contributor for PR #925, and none is recorded in this bundle. The
waiver is for this contribution only and changes no general rule in
`CONTRIBUTING.md`.

## What the contribution is

One new file, `research/indus/kannada_cognates_strict5.csv`: a header
plus five rows, one per strict-core sign, recording for each sign the
Kittel headword, transliteration, page, entry, and short gloss, and the
DEDR entry number and Kannada forms, each with its DSAL page URL and a
check date of 2026-12-18.

| Sign | Reading | Kittel (rev. ed.) | DEDR |
|---|---|---|---|
| M017 | kai | ಕೈ kei, p.511, ಕೈ 1 = ಕೆಯ್ 3 (full entry p.502) | 2023 |
| M018 | nēr | ನೇರ್ nēr, p.963, ನೇರ್ 3 | 3772 |
| M069 | nēr | ನೇರ್ nēr, p.963, ನೇರ್ 3 | 3772 |
| M029 | yānai | ಆನೆ āne, p.161, ಆನೆ 2 | 5161 |
| M065 | kuTam | ಕೊಡ koḍa, p.515, unnumbered entry | 1651 |

Sources are only the two dictionaries, consulted through DSAL: Kittel,
*A Kannada-English Dictionary*, revised edition, University of Madras,
1968–1971; and Burrow and Emeneau, *A Dravidian Etymological
Dictionary*, 2nd edition, 1984 (DEDR). The maintainer audit of
2026-12-14 read the DSAL primary pages (Kittel 511, 502, 963, 962,
161, 160, 515, 514; DEDR 183, 337, 468, 151), and DEDR page 151 was
re-read on 2026-12-18. Record: `records/audit-2026-12-18.md`.

## Epistemic boundaries

A dictionary attests a word, not a sign reading. A cognate that checks
out does not validate a sign reading: all five readings stay class I,
exactly as the pull request itself states. No reading, confidence
tier, anchor, or verdict changes in this change; `anchor_table.csv`
and the Spec 130 corrected register are untouched. No claim of age or
archaic status is made for any form. The CSV reproduces no DSAL entry
text beyond headword forms, short glosses, and the two M065 source
notes, which are kept separate because they are different claims:
Kittel records a tadbhava of ಕುಟ, and DEDR 1651 compares Sanskrit
kūṭa-. The "water" sense in DEDR 1651 sits on the Tamil and Malayalam
side of that entry and is not added to the Kannada gloss.

## Provenance and licensing

The root `CITATIONS.md` gains entry E.6 for the Kittel revised edition
via DSAL (section E already carried DEDR as E.1, but no Kittel entry
existed anywhere in the tree; there is no `research/indus/CITATIONS.md`).
`research/indus/DATA_LICENSES.md` gains a DSAL Kittel row beside the
existing DSAL Burrow row: no-reproduction notice, reference use only,
entry and page facts and short glosses only, no DSAL text in the tree.
The CC BY 4.0 license on `research/indus/` does not license DSAL text.

## Cascade gate

Ledger intake and the settling cascade are NOT run in this prep leg,
following the Spec 131 registration precedent: the cascade's settling
`code_version` is HEAD and its departure acts must name the
registration commit, which is this leg's local commit and cannot be
named before it exists. Intake (`tools/ledger/import_bundle.py --spec
specs/133-kannada-cognate-strict5 --date 2026-12-18`), the cascade,
census pins, and closing ledger gates are owed at the landing leg,
over the exact registration tree. The ledger itself is untouched here,
so the ledger gate is run in PR scope against main only.
