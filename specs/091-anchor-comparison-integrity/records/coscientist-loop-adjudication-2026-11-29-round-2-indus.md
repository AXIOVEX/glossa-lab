# Co-scientist loop adjudication — Indus paper, Loop Round 2 (2026-11-29)

Run under the owner's order of 2026-11-29, Indus session only
(`192b25f3-cb7b-46b4-acfa-1c1eea4e41fb`). Brief and verbatim
response at the goal's `hidden_files/coscientist-loop-2026-11-29/`
(`brief-indus-r2.txt`, 2,915 chars, FNV-1a `83e8797c`;
`resp-indus-r2.txt`, with the session's `round-2-review.md` and
`round-2-evidence.json` in its files panel). The brief pinned
main at `0985bbd3`, the ledger at 236 rows, and the deposited
v13 (Zenodo record 24650129, DOI 10.5281/zenodo.24650129, PDF
SHA-256
`1f8021b12d9f885f818b60d278e3227c324ef42755fc4c74c12f6866e5c79ee2`),
and stated that L-I-1 and L-I-2 are held for the owner and are
not to be re-recommended.

The session re-read all 50 pages of v13, verified the Round 1
state (L-I-3's implementation confirmed in the deposited text;
L-I-1/L-I-2 still held, not re-recommended), and returned three
new units (its IP2-1 to IP2-3), all flagged OWNER-HELD. Each was
red-teamed against the record before adjudication (§§1–3). All
three are sustained; all three are held for the owner; nothing
is implemented, and no version is deposited from this round.

## §1 L-I-4 (session IP2-1) — "three largest sites", §2.3

The paper's §2.3 describes the falsification suite's held-out
training set as "the three largest sites (Mohenjo-daro 606,
Harappa 492, Chanhu-daro 78 — 1,176 seals in total)" and later
as classes "fitted at the large sites". Red-team verification,
first-hand: the paper's own §2.1 site counts are Mohenjo-daro
606, Harappa 492, Lothal 124, Kalibangan 110, Dholavira 106,
Chanhu-daro 78, Surkotada 61, Banawali 60, Rakhigarhi 33, so
Chanhu-daro ranks sixth, not third; a recount of site labels in
the public derived file (`outputs/phase100_full_corpus.json`)
reproduces every §2.1 count exactly and gives 1,176 training /
494 held-out records for the named selection. The split, sample
sizes, and 97.7% agreement are untouched; only the ranking
description is wrong. SUSTAINED. **Accepted, HELD FOR OWNER**
(session-flagged: methods-description claim text; proposed
replacement in `resp-indus-r2.txt`, Unit 1).

## §2 L-I-5 (session IP2-2) — "this version's predecessor", §5

§5's sentence "in November 2026, after this version's
predecessor was deposited, the 94 were audited again
externally" was correct in v12, whose predecessor v11 was
deposited 18–19 November 2026, before the 21 November audit. In
v13 the predecessor is v12, deposited 22 November 2026, after
the audit; the version advance changed the phrase's referent
and made the chronology false. The abstract's "After the v11
deposit" and Appendix D's dated account are correct and
unchanged. SUSTAINED. **Accepted, HELD FOR OWNER**
(session-flagged: historical/chronological assertion text;
proposed replacement naming v11 in `resp-indus-r2.txt`,
Unit 2). The defect was introduced by the v13 version advance
carrying the sentence unchanged; it is recorded here as such.

## §3 L-I-6 (session IP2-3) — the §6 freeze-commit pointer

§6 states the version's text is identified by its version note
"and by the revision commit at which the version's text was
frozen, which that note records." Red-team verification,
first-hand: the deposited `v13_version_note_DEPOSIT.md` records
the branch name and SHA-256 hashes of the deposited source, the
frozen source, and the PDF, and contains no commit identifier
at all (the word does not occur in it). The promised pointer is
absent; the hash-based identification itself is intact and the
deposited bytes are authenticated. SUSTAINED. **Accepted, HELD
FOR OWNER** (session-flagged: document-identification assertion
text; proposed replacement describing the note's hash-based
identification in `resp-indus-r2.txt`, Unit 3; the session
authorizes no deposit replacement). The gap is in the v13
note's drafting, which dropped the freeze-commit element the
v12 note carried; recorded here as such.

## §4 Round outcome

Three new suggestions: 0 done, 3 accepted and held for the
owner (L-I-4, L-I-5, L-I-6). This is not a no-new-suggestions
round; the loop continues to Round 3, briefed against the same
v13 state with these items named as held and not to be
re-recommended. No verdict, standing, bar, floor, gate, or
claim text moved.

**AI disclosure:** this record was compiled by an AI agent
(Muse, via Muse) at the direction of Tristen Pierson,
per constitution sec. VI. It compiles dispositions of record;
it adjudicates nothing beyond the round it documents and
changes no standing, class, verdict, or tally.
