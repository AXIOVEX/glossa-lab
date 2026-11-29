# Co-scientist loop adjudication — Indus paper, Loop Round 1 (2026-11-29)

Run under the owner's order of 2026-11-29 (iterate the
Co-scientist loop per paper until a complete round returns no
new suggestions), Indus session only
(`192b25f3-cb7b-46b4-acfa-1c1eea4e41fb`). Brief and verbatim
response at the goal's `hidden_files/coscientist-loop-2026-11-29/`
(`brief-indus-r1.txt`, 4,495 chars, FNV-1a `9f9c250e`;
`resp-indus-r1.txt`, with the session's `round-1-review.md` and
`round-1-evidence.json` in its files panel). The brief pinned
main at `d7e92477` and the deposited v12 (Zenodo record
24441587, DOI 10.5281/zenodo.24441587, PDF SHA-256
`f9f5d8038ef9272dfbb68f563cdb8365f51fdbb4b915286109574b088a797934`),
and carried the post-deposit record: the Round Q entropy
correction (Q-I-1), the structure-candidate outcome AS RESTATED
by the owner's rulings of 2026-11-29 (B2-b VOID, B2's EXPLAINS
fallen, EXPLAINED BY observation-unit mismatch on B1 alone,
length removed, B3 INDETERMINATE on the residual construction,
V-ORD ratified narrowly for that leg only), the universals
layer's status as a panel-derived filter, and Indus in
maintenance.

The session read all 50 pages of the deposited v12 and screened
all 231 ledger rows. It returned three new units (its IP1-1 to
IP1-3), plus a section-C assessment that the post-deposit record
requires no new mandatory addition to the paper (the entropy
correction, the restated outcome, and the filter status are
already settled by Q-I-1 and S-I-3 to S-I-10 with the owner's
rulings; a future author-elected update belongs in a dated
post-deposit note), and a section-D screen of settled items not
re-recommended. Each unit was red-teamed against the record
before adjudication (§§1–3).

## §1 L-I-1 (session IP1-1) — reproducibility statement scope

The session's claim: §6's bounded statement is correct, but the
abstract (§1) and §5 carry the blanket form "corpus-level counts
cannot be re-run until the Holdat corpus is released", while the
publicly reachable derived file `outputs/phase100_full_corpus.json`
contains sign sequences for all 1,670 records from which the
listed counts reproduce.

Red-team verification, first-hand at adjudication: the derived
file's SHA-256 is
`c2b14e94971f438cfd25f24123db975de6c02980e0e425cffb91fbc4de4d578c`
(the same file whose hash chain S-I-2 completed). Counting its
sequences directly gives: records 1,670; sign tokens 7,002;
attested types 390; within-inscription bigram tokens 5,332;
distinct bigrams 2,647; M342 584 tokens / 70 terminal; M176 356
/ 68; M342·M176 occurrences 122 — every figure in the session's
table reproduced exactly. The blanket sentences stand at source
lines 61 and 973 of the deposited v12 source. The finding is
SUSTAINED: the blanket form overstates the limit the paper's own
§6 states in bounded form; the derived sequences support count
checks (not source-fidelity audit, not the missing motif join,
not full-analysis reproduction — A-13/B-I-21 and S-I-2 are not
disturbed).

Disposition: **accepted, HELD FOR OWNER.** The session itself
flags the unit OWNER-HELD (reproducibility/availability claim
text, with suggested §6 wording "for owner approval"). Correcting
a claim's text is the owner's; nothing is implemented in v13.
The held text is the session's suggested wording in
`resp-indus-r1.txt` (Unit 1, "Concrete fix").

## §2 L-I-2 (session IP1-2) — threshold-overlap caveat, §3.31

The session's claim: the sentence "it does not state what
happens when a sign's rates satisfy more than one threshold, and
that tie/overlap handling is not on record" (deposited source
line 822) raises an ambiguity the stated thresholds cannot
produce.

Red-team verification, first-hand: the thresholds as printed are
TERMINAL if T>=0.60, INITIAL if I>=0.50, MEDIAL if M>=0.65, and a
sign's three positional fractions sum to 1, so the smallest sum
of two cut-offs is 0.50 + 0.60 = 1.10 > 1; no sign can satisfy
two thresholds. The arithmetic is correct and the caveat is
unsatisfiable as stated. SUSTAINED as a methods-description
error; no number, classification, or result changes (137/147 =
93.2% untouched).

Disposition: **accepted, HELD FOR OWNER.** The session flags the
unit OWNER-HELD (correction to a methods-description assertion;
its proposed replacement "is not implemented"). Held text: the
session's replacement sentence in `resp-indus-r1.txt` (Unit 2,
"Concrete fix").

## §3 L-I-3 (session IP1-3) — correspondent's medical circumstances, Appendix D.11

The session's claim: Appendix D.11 prints two details of a
correspondent's personal medical circumstances (that he was
short on time because of a cancer examination; that he was being
hospitalized) which carry no evidential weight for the
engagement account's purpose.

Red-team verification, first-hand: both details stand in the
deposited v12 source (the Kobayashi paragraph, source lines
1886–1898). SUSTAINED. The session flags the unit
exposition/privacy only, no scientific claim, verdict, standing,
or gate change.

Disposition: **done.** APPLY, in the minimal form: both medical
clauses removed, the surrounding chronology and status text
otherwise byte-identical. Implemented in preprint v13 (Zenodo
record 24650129, DOI 10.5281/zenodo.24650129, published
2026-11-29): source SHA-256
`e54d0d5ee046972adfd292094a1408503fd74c26e9455f4dcda0120e7c875442`,
PDF SHA-256
`1f8021b12d9f885f818b60d278e3227c324ef42755fc4c74c12f6866e5c79ee2`,
50 pages, printed word count 29,101 = measured fixed point on
the deposited build (toolchain note in CHANGELOG-v13.md). The
full diff against v12 is confined to the version mechanics and
the two removals (CHANGELOG-v13.md,
`v13_version_note_DEPOSIT.md`, both in `glossa-corpus/indus/`).

## §4 Round outcome

Three new suggestions: 1 done (L-I-3), 2 accepted and held for
the owner (L-I-1, L-I-2). This is not a no-new-suggestions round;
the loop continues to Round 2, briefed against the v13 state.
No verdict, standing, bar, floor, gate, or claim text moved by
this round's own acts; the two held items move nothing unless
the owner rules.

**AI disclosure:** this record was compiled by an AI agent
(Muse, via Muse) at the direction of Tristen Pierson,
per constitution sec. VI. It compiles dispositions of record;
it adjudicates nothing beyond the round it documents and
changes no standing, class, verdict, or tally.
