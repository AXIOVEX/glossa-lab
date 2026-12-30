# R-6 re-execution — Indus transcription priority table: GATE IDENTIFIES, QUEUE PRODUCED, R6-1 SUPPORTED, R6-2 PASS (2026-12-30)

Study R-6 (Co-scientist card 6), registered in the goal
record `coscientist-cards-dispositions-complete-2026-12-29.md`
§6. This record supersedes the gate record
`records/r6-indus-priority-results-2026-12-30.md`
(PR #954): the unblocking act that record named
(retrieval of the four source workbooks into Spec 109
custody) was executed (goal record
`r6-ledger-retrieval-2026-12-30.md`), and the study was
re-executed as the direct records join its registration
describes, over the ledgers themselves, with no
reconstruction layer. Owner commission: 2026-12-30
07:45 EST ("Do all the items we can do now"). The
owner's clearance for processing the cloned repo
content on tower stands on the record (Glossa-Lab
chat, 2026-12-30 09:09 EST: "Approve processing the
cloned glossa-lab repo content on tower") and is cited
where the gate is relevant below.

Execution: fresh standard-library-only code written for
this act (`records/stage1_gate.py`,
`records/stage2_join.py`, `records/xlsx_reader.py`),
run over local copies of the four custody workbooks
whose SHA-256 values were re-verified before computing
and match the retrieval record exactly: crosswalk
envelope `8e4cd1f7…67dd5`, extreme witnesses
`8bbf0e6c…5fba`, template dependence `551ba51f…1da`,
seal inventory `915c5183…b798`. Machine outputs:
`records/r6-reexecution-gate-2026-12-30.json` (gate),
`records/r6-reexecution-join-2026-12-30.json` (join),
`records/r6-reexecution-sign-ranking-2026-12-30.csv`,
`records/r6-reexecution-queue-2026-12-30.csv`.

## Step 0 — the two workspace memos: NOT RETRIEVED (browser act), proceeded without

The retrieval left two workspace memos undownloaded
(the crosswalk-envelope memo and the
template-dependence memo). Retrieving them requires
operating the live tower Brave browser, which the
executing subagent session cannot do; per the
commission's own terms the act proceeded without them
and says so here. The gap did not bind: the template
workbook's own Rules sheet states the RUN_NEAR
compatibility relation in full ("RUN_EXACT classes;
same length, at most one M substitution and at least
three unchanged labels when different; deterministic
complete-link partition; short length-2/3 runs merge
only exactly"), and the join below consumes the
workbook's filed RUN_NEAR template and block
assignments directly rather than re-deriving any
clustering. The memo remains one retrieval away if a
future act wants the run's own prose.

## The gate, re-run against the ledgers' own figures — IDENTIFIES EXACTLY

The gate standard applied is the commission's: each
G-figure is tested as the ledgers file it (their
summary sheets and Guides) against the ledgers' own
detail sheets, recomputed from the retrieved workbooks.

**G1 (frame) — PASS.** Filtered frame, from the seal
inventory Summary (CORE_RTL) and recomputed from the
detail sheets: 678 tokens / 130 labels / 384 pairs /
263 types / 139 pair-bearing sides — the filed figures,
exact. All-lines scenario (CORE_LINES_RTL, the
ledgers' own all-sides frame): 723 tokens / 138 labels
/ 146 sides, exact as filed; the ledgers file its pair
and type counts as 410 / 280 (see the divergence note
below). The nine frozen pair counts as the ledgers
file them are identical in three independent places —
the envelope's Exact pair bounds recorded counts, its
Possible target edges CORE edge lists, and a recount
from its Original 772 edges sheet: M336→M089 10,
M065→M067 9, M087→M059 8, M342→M001 8, M150→M123 6,
M067→M216 5, M089→M211 5, M296→M342 5, M387→M065 5;
total 61 nominated edges.

**G2 (scopes) — PASS.** Conditional scope: the
envelope's edges sheet carries exactly 772 edges over
172 single-line sides (171 sides appear in the edge
sheet; the 172nd, M-137A, is a single-token side and
contributes no neighbour slot — consistent, not a
miss). Mapped runs: the envelope's segments sheet
carries exactly 294 runs, of which 118 singletons and
176 pair-bearing — the filed figures, exact, and the
envelope Guide states the same counts in prose.

**G3 (template table) — PASS.** From the template
workbook's Run membership: 176 pair-bearing runs form
exactly **167** distinct RUN_EXACT templates and
exactly **166** distinct RUN_NEAR templates; the
Template catalogue files the same counts (RUN_EXACT
167, RUN_NEAR 166); the 139 pair-bearing sides are
139 distinct whole-side sequences. The morning
reconstruction's failure on this gate (166 exact /
127 near) is explained on the record: its near rule
was a guess (equal length, exactly one differing
position, greedy first-fit); the workbook's filed
rule (quoted under Step 0) is a different relation,
and the filed table is exact under its own rule as
filed in its own sheets. No compatibility relation
had to be reconstructed for the join, because the
workbook files every run's RUN_NEAR template and
block assignment itself.

**G4 (envelope extrema) — PASS, every figure.** Read
from the envelope's Exact pair bounds
(conditional scope): under ALL_ADMITTED, seven pairs
attain minimum 0; M067→M216 and M296→M342 are
invariant at (5, 5); every pair's maximum equals its
recorded CORE count (no alternative adds a nominated
occurrence). Under WITH_CANDIDATES, all nine minima
are 0. Under CORE, all nine counts are invariant.

**G5 (sign identification) — PASS, every figure,
including the P060 edge figure.** The one-sign-varied
construction of the design §7 was executed with the
ledgers' per-token candidate sets (the seal
inventory / envelope slots sheet's per-token
`all_admitted_candidates`, the mechanism the gate
record named but could not verify from held material
that morning). Exactly six signs have nonzero
decision impact: **P060 changes 2 pair decisions with
physical edge impact 14** (the filed figure; the
per-sign reconstruction computed 12), **P147 changes
2 with edge impact 15** (as filed), and P013, P050,
P145, P120 change 1 each (edge impacts 8, 8, 8, 6).
No other sign changes any nominated pair's count.
The two missing P060 edges of the morning's
reconstruction are per-token edges: tokens whose own
candidate sets carry alternatives their sign type's
per-sign domain did not — the named mechanism,
verified on the ledgers themselves.

**G6 (witnesses) — PASS, set-identical.** The
conditional-scope edges that can carry a nominated
pair under some ALL_ADMITTED assignment, computed
per-token from the slots sheet, number exactly
**61**, and the computed set is identical to the
template workbook's filed "Nine pair witnesses"
sheet, edge for edge, with zero difference in either
direction.

### Two divergences from the design's filed summary — stated, not adjusted

Neither is a disagreement among the ledgers; both are
divergences between the ledgers and figures the
execution design carried in from the earlier
reconstruction line, and both have the same named
cause (per-token vs per-sign CORE and candidate
assignment). No figure was adjusted toward any filed
value in either direction.

1. The design's G1 nine-count list (10, 8, 7, 9, 6,
   5, 5, 5, 4; total 59) is the reconstruction frame's
   figure. The ledgers file 10, 9, 8, 8, 6, 5, 5, 5, 5
   (total 61), consistently in every sheet that
   carries them. The gate record's "59 is exactly the
   baseline nominated-edge total" was true of the
   reconstruction's frame only.
2. The design's G1 all-sides pair/type figures (415
   pairs / 285 types) come from the 2026-12-26 object
   product; no sheet in the four ledgers files them.
   The ledgers' own all-lines scenario files 410 /
   280 (its token, label, and side figures, 723 /
   138 / 146, agree exactly). The study's scope is
   the filtered frame and the conditional scope,
   both exact; the all-sides pair/type figures enter
   no ranking input.

## The join — at-risk set, attribution, ranking

Status-forced witnesses (both endpoint tokens'
ALL_ADMITTED sets are the singletons of their CORE
labels): exactly 10 — the five M067→M216 witness
edges and the five M296→M342 witness edges, the two
invariant pairs, as the design anticipated.
**At-risk set: 61 − 10 = 51 edges.** Every at-risk
edge is attributable to at least one sign under
one-sign variation (no unattributed residue).
Attribution counts (an edge changed by two signs is
carried in both, per the design's masking rule;
impacts are never summed into a total): P147 15,
P060 14, P013 8, P050 8, P145 8, P120 6. Masking, as
filed in the design: P050 and P145 are alternative
causes of the same eight M087→M059 edges and each
carries all eight in its own impact; the union
counts them once.

Ranking (design §7 order: decision impact, then
(pair, RUN_NEAR block) units, then (pair, RUN_EXACT
template) units, then edge impact, then ascending
Parpola number):

| rank | sign | decisions | block units | template units | edge impact | at-risk attributed |
|---|---|---|---|---|---|---|
| 1 | P060 | 2 | 13 | 14 | 14 | 14 |
| 2 | P147 | 2 | 13 | 13 | 15 | 15 |
| 3 | P013 | 1 | 7 | 7 | 8 | 8 |
| 4 | P050 | 1 | 7 | 7 | 8 | 8 |
| 5 | P145 | 1 | 7 | 7 | 8 | 8 |
| 6 | P120 | 1 | 6 | 6 | 6 | 6 |

## Verdicts

**R6-1 — SUPPORTED.** The top 10 ranked signs are
the six impact signs (no other sign carries any
impact, so ranks 7–10 are empty of impact by
construction). The union share of at-risk instances
attributable to at least one of them is 51 / 51 =
**1.000**, a majority; the falsifier's flat-
distribution condition (under 25%) is not met. The
secondary measure, reported alongside per the
design: the sum of the top signs' attributable
counts over the at-risk total is 59 / 51 ≈ 1.157,
the excess over 1.0 being exactly the P050/P145
masking overlap (8 edges counted twice).

**R6-2 — PASS (not falsified).** Every one of the
13 queue token requests below was verified
mechanically against the held slots ledger: the
side exists, the token key exists on that side at
its stored position, and the sign at that position
is the request's stated P sign. 13 of 13 verify.

## The queue (deliverable)

The design §9 greedy (budget eight objects; target
two distinct RUN_NEAR dependence-block contexts per
primary sign) selected **7 objects and 13 token
requests, meeting all 12 context targets (two blocks
for each of the six primary signs)** — the design's
filed identification check for the priority run's
queue (7 objects, 13 token requests, all six signs'
targets met) reproduces exactly. Queue rows carry
the corpus provenance of the held ledgers (the seal
inventory / envelope slots sheets, Spec 109 custody)
and the side id; no image was retrieved or
authenticated, and no quality field enters the
ranking (the ledgers' slots sheet carries the
corpus's own fields; nothing was imported from
outside them).

| # | object | side | token | sign | CORE | admitted alternatives | at-risk pair(s) | RUN_NEAR block |
|---|---|---|---|---|---|---|---|---|
| 1 | M-38 | M-38A | M-38A:5 | P050 | M059 | M050, M059 | M087→M059 | RUN_NEAR_B082 |
| 2 | M-38 | M-38A | M-38A:6 | P145 | M087 | M087, M145 | M087→M059 | RUN_NEAR_B082 |
| 3 | M-38 | M-38A | M-38A:8 | P060 | M065 | M060, M065 | M065→M067 | RUN_NEAR_B082 |
| 4 | M-5 | M-5A | M-5A:4 | P060 | M065 | M060, M065 | M065→M067 | RUN_NEAR_B093 |
| 5 | M-5 | M-5A | M-5A:5 | P120 | M123 | M120, M123 | M150→M123 | RUN_NEAR_B093 |
| 6 | M-26 | M-26A | M-26A:1 | P013 | M001 | M001, M013 | M342→M001 | RUN_NEAR_B070 |
| 7 | M-26 | M-26A | M-26A:4 | P120 | M123 | M120, M123 | M150→M123 | RUN_NEAR_B070 |
| 8 | M-22 | M-22A | M-22A:4 | P050 | M059 | M050, M059 | M087→M059 | RUN_NEAR_B067 |
| 9 | M-22 | M-22A | M-22A:5 | P145 | M087 | M087, M145 | M087→M059 | RUN_NEAR_B067 |
| 10 | M-24 | M-24A | M-24A:1 | P013 | M001 | M001, M013 | M342→M001 | RUN_NEAR_B068 |
| 11 | M-24 | M-24A | M-24A:4 | P060 | M065 | M060, M065 | M065→M067 | RUN_NEAR_B068 |
| 12 | M-64 | M-64A | M-64A:2 | P147 | M089 | M089, M147 | M089→M211, M336→M089 | RUN_NEAR_B105 |
| 13 | M-86 | M-86A | M-86A:2 | P147 | M089 | M089, M147 | M089→M211, M336→M089 | RUN_NEAR_B120 |

Concordance caveat, stated on the ranking's face as
the registration requires: this queue is built
entirely inside the object product (CORE_RTL frame
over the CISI digitisation, as the ledgers file it).
The aggregate product is a different data product;
the two are discordant on the record (joint TV
0.9208 restricted / 0.9527 full, 2026-12-26;
resolution act 2026-12-30: the discordance survives
correct construction of both), and nothing in this
study pools them or cross-checks one against the
other.

## What was not done

- The two workspace memos (Step 0) were not
  retrieved; see above.
- No transcription was performed, no reader was
  engaged, no external contact was made, and
  nothing was published. No sealed or held-out
  material was involved.
- The claims-ledger intake for this execution is a
  separate landing, recorded in
  `records/r6-claims-registration-2026-12-30.md` and
  `records/r6-intake-cascade-2026-12-30.md`; the
  claims do not enter the ledger on the strength of
  this record alone.
