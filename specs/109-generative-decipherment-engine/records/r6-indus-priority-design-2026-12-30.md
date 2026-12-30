# R-6 execution design — Indus transcription priority table (2026-12-30)

Study R-6 (Co-scientist card 6), registered in the goal
record `coscientist-cards-dispositions-complete-2026-12-29.md`
§6, executed under the owner commission of 2026-12-30
07:45 EST ("Do all the items we can do now"). This is a
re-dispatch: the first execution (2026-12-30 morning)
stopped at the platform execution-risk check on the cloned
repo content before any computation, with nothing computed
and no figure claimed. The gate was cleared by the owner
himself in the Glossa-Lab chat (chat id
e58ca634-981e-4599-8733-a55423a8cb69) at 2026-12-30
09:09 EST: "Approve processing the cloned glossa-lab repo
content on tower". This design is committed before any
computation and is not revised after results; divergences
between this design and the filed products are reported
as found, never adjusted toward the filed figures.

## 1. Registration (verbatim substance)

Data of record: the crosswalk-extrema ledger (2026-12-24),
the nine-pair template table, and the token witnesses, as
held; the 2026-12-26 concordance caveat stated on the
ranking's face. Constraint: a queue and a reader packet
only; no transcription is performed and no reader is
engaged by the study.

- R6-1: *Ranking signs by the number of pair labels their
  re-transcription could change, discounted by template
  repetition, concentrates the risk: the top 10 signs
  account for a majority of at-risk pair-label instances.*
  Falsifier: the top 10 signs account for under 25% of
  at-risk instances (the impact distribution is flat).
- R6-2: *Every queued item is source-linked to its object
  witnesses in the held ledgers.* Falsifier: any queued
  item lacks a witness link in the held records.

The nine pairs, in the fixed inherited order (Card 5 card
text, as filed in the 2026-12-30 concordance-resolution
record): M336→M089; M065→M067; M087→M059; M342→M001;
M150→M123; M067→M216; M089→M211; M296→M342; M387→M065.

## 2. What "as held" means here (input census)

The three named ledgers are Co-scientist workspace
products of 2026-12-24 (crosswalk envelope; template
dependence) and 2026-12-27 (priority run). Their
workbooks are not held program-side; the program holds
(a) the page captures of record for all three runs (goal
`hidden_files/nightly-research-check/outputs/`:
`coscientist-indus-crosswalk-bounds-2026-12-24.txt`,
`coscientist-indus-template-recurrence-2026-12-24.txt`,
`coscientist-indus-priority-2026-12-27.txt`), which carry
the runs' Guides, declared constructions, and headline
figures, and (b) every underlying input the ledgers were
computed from, in this repository:

- `data/indus_cisi_corpus.json` — 179 inscriptions (seal
  sides), 1,003 sign tokens, 182 distinct Parpola signs;
  the token witnesses of record. Tokens are stored in
  sealing (LTR) order; a token key is
  `<side id>:<1-based stored position>`.
- `data/crosswalks/canonical_sign_registry_v2.csv` — the
  CORE candidate sets (372 P→M pairs over the registry).
- `data/crosswalks/parpola_mahadevan_crosswalk_v1.csv` —
  766 evidence rows (parpola_id, mahadevan_id,
  relation_type, confidence, sources, conflict,
  candidate_only): the envelope's "766 crosswalk rows".
  All 372 registry pairs occur as rows; 219 rows are
  candidate_only, 383 carry conflict=True.
- `specs/105-elsewhere-sandbox/records/stage-3-output-2026-11-25.json`
  — the aggregate product; the union of its pair labels
  is the 372-mark inventory (its shape field states
  inventory_size 372 and marks_no_neighbour 0, so the
  union is the inventory), as in the 2026-12-26 and
  2026-12-30 recomputations.

The study therefore executes as a records join over the
held inputs, rebuilt under the ledgers' own declared
constructions, and the rebuild must first IDENTIFY
against the ledgers' filed figures (§5). This is the
identification gate: if the rebuilt inputs do not
reproduce the filed figures exactly at the hard gates,
the study stops at the gate, files the mismatch, and
produces no queue and no claim verdicts. The 2026-12-26
concordance record and the 2026-12-30 concordance-
resolution record are the construction of record for the
object frame and are followed exactly.

## 3. Frame and scopes

CORE reference assignment: a Parpola sign's CORE label is
its registry-v2 singleton Mahadevan label if the registry
set is a singleton, else the sign is unmapped. A token is
CORE-eligible iff its sign has a CORE label in the
372-mark inventory.

Object frame (identification target of the 2026-12-26
record): pairs counted right-to-left over adjacent
eligible tokens within a side (stored positions i, i+1
both eligible; pair = (label at i+1, label at i)); gaps
not bridged. All-sides frame: every side. Filtered frame:
the seven multiline sides named in the record excluded —
M-23A, M-38A, M-10A, M-67A, M-79A, M-95A, M-142A (59 raw
tokens, 45 eligible tokens).

Conditional scope (the envelope's scope): all physical
adjacent stored-position slots on the 172 single-line
sides: 944 slots − 172 sides = 772 slots. Under an
assignment (one label per sign, global), a slot's edge
carries pair (label at i+1, label at i) iff both labels
are in the inventory; otherwise it carries no pair.

Mapped runs: maximal runs of CORE-eligible tokens within
a single-line side, in stored order. Pair-bearing runs:
mapped runs of length ≥ 2.

## 4. Policy domains

From the 766-row evidence table plus the registry:

- CORE domain of P = the registry-v2 candidate set for P
  (empty if P is absent from the registry).
- ALL_ADMITTED domain of P = CORE domain ∪ {M : row (P,M)
  with candidate_only = False}. This is the primary
  policy (the priority run's primary: it includes
  low-confidence conflicting noncandidate rows).
- WITH_CANDIDATES domain of P = ALL_ADMITTED domain ∪
  {M : row (P,M) with candidate_only = True}. Held tier,
  diagnostic only; it enters no ranking.
- A domain label outside the 372-mark inventory is a
  legal choice whose effect is eligibility loss (the
  P147→M147 case of record). An empty domain fixes the
  sign to unmapped under that policy. No free unmapped
  option is added to a nonempty domain.

Per-pair extrema under a policy are computed exactly by
the envelope's quotient method: for pair (A,B), only
signs whose domain contains A or B vary, each collapsed
to the options {A, B, other} its domain realizes ("other"
= any domain label distinct from A and B, in or out of
inventory); every edge's pair status is a function of its
two endpoint signs' collapsed choices, and the count is
minimized/maximized by exhaustive enumeration over the
relevant signs' collapsed options. Signs outside the
relevant set cannot carry A or B at either endpoint, so
no edge's status depends on them.

## 5. Identification gate (hard gates; all must pass)

- G1 (frame): all-sides totals 723 tokens / 138 labels /
  415 pairs / 285 types / 146 sides with pairs;
  filtered totals 678 / 130 / 384 / 263 / 139; nine
  filtered pair counts in inherited order exactly
  10, 8, 7, 9, 6, 5, 5, 5, 4.
- G2 (scopes): conditional scope = 772 slots on 172
  sides; CORE-assignment counts of the nine pairs over
  the conditional scope equal the filtered frozen counts
  of G1; mapped runs = 294, of which 118 singletons and
  176 pair-bearing.
- G3 (templates): the 176 pair-bearing runs form 167
  distinct exact templates (identical M-label tuples);
  the near-template clustering of §6 forms 166 clusters;
  the 139 pair-bearing sides are 139 distinct whole-side
  sequences.
- G4 (envelope extrema): under ALL_ADMITTED, seven of the
  nine pairs have minimum 0; M067→M216 and M296→M342 are
  invariant (min = max = frozen count); every pair's
  maximum equals its frozen count (no alternative adds a
  nominated occurrence). Under WITH_CANDIDATES, all nine
  pairs have minimum 0. Under CORE domains, all nine
  counts are invariant (min = max = frozen).
- G5 (sign identification): under the one-sign-varied
  construction of §7, exactly six signs have nonzero
  decision impact; P060 and P147 each change 2 pair
  decisions, with physical edge impacts 14 and 15
  respectively; P013, P050, P145, P120 each change 1 pair
  decision.
- G6 (witnesses): the number of conditional-scope edges
  that can carry a nominated pair under some ALL_ADMITTED
  assignment is exactly 61.

Any hard-gate miss stops the study at the gate: the
record files the computed figures against the filed
figures, no queue is produced, and R6-1/R6-2 are reported
UNTESTED with the gate outcome. Figures are never
adjusted toward the filed values.

## 6. Template construction

Exact run template: the CORE M-label tuple of a mapped
run. Exact classes group the 176 pair-bearing runs by
tuple. Near clustering (the template run's declared
rule): exact classes sorted by tuple; each class is
placed greedily in the first existing cluster with which
it is compatible with every member class, where two
classes are compatible iff their tuples have equal length
and differ in exactly one position; a class compatible
with no existing cluster starts a new one. Dependence
blocks: sides are linked when they share a near cluster
(a cluster holding runs of both sides); blocks are the
connected components of that graph over sides. A
(pair, block) unit for an edge is the pair it carries or
could carry (§8) together with the block of its side.

## 7. Sign impact (one-sign-varied, ALL_ADMITTED)

Reference: the CORE assignment of §3. For each Parpola
sign S whose ALL_ADMITTED domain contains a label other
than its CORE reference (a different label, or an
out-of-inventory label where the reference is mapped, or
any label where the reference is unmapped), and for each
such alternative c: set S's label to c at every
occurrence, all other signs at CORE reference, and
recompute the nine pair counts over the conditional
scope. A pair decision changes under c iff its count
differs from the CORE count. Sign S's:

- decision impact = number of pairs whose count changes
  under at least one alternative (union over c);
- edge impact = number of conditional-scope edges whose
  nominated-pair status (which of the nine pairs it
  carries, or none) changes under at least one
  alternative (union over c);
- (pair, RUN_NEAR block) units and (pair, RUN_EXACT
  template) units = the distinct units among S's changed
  edges, the pair being the edge's status under CORE or
  under the alternative, whichever is a nominated pair
  (an edge that changes from pair p to pair q contributes
  units for both p and q; an edge that gains or loses a
  nomination contributes its one nominated pair).

Masking is reported, not hidden: where two signs are
alternative causes of the same edge change (the P050 /
P145 case of record), each carries the edge in its own
impact and the union counts it once; sign impacts are
never summed into a total.

Ranking (the priority run's declared criterion, adopted
as the registration's "discounted by template
repetition"): descending decision impact; descending
(pair, RUN_NEAR block) units; descending (pair, RUN_EXACT
template) units; descending edge impact; ascending
Parpola number.

## 8. At-risk instances and the R6-1 test

An edge in the conditional scope is at-risk iff its
nominated-pair status under some ALL_ADMITTED assignment
differs from its CORE status: it carries a nominated pair
under CORE and some assignment changes or removes that
label, or it carries none under CORE and some assignment
gives it one. (Per-edge test from the domains: edge
(u,v), stored positions i+1 and i, can carry (A,B) iff
A ∈ ALL_ADMITTED domain of sign(u) and B ∈
ALL_ADMITTED domain of sign(v), with the same-sign
caveat; it is status-forced iff both endpoint domains are
the singletons of its CORE labels.) The 61 G6 witnesses
are the edges that can carry a nominated pair at all; the
at-risk set is the witnesses that are not status-forced.

Attribution: an at-risk edge is attributable to sign S
iff S's one-sign variation (§7) changes that edge's
status. R6-1's primary measure: the share of at-risk
instances attributable to at least one of the top 10
ranked signs (union share). Secondary measure, reported
alongside: the sum of the top 10 signs' attributable
counts over the at-risk total (overlaps counted per
sign). Verdict: SUPPORTED iff the union share is a
majority (> 50%); FALSIFIED iff the union share is under
25% (the falsifier's flat-distribution condition);
between the two, the claim is reported NOT SUPPORTED and
NOT FALSIFIED, with both shares stated. Signs ranked
below the impact set carry zero impact; the top 10 are
the ranked list's first 10 regardless.

## 9. The queue (deliverable)

Primary signs: the signs with nonzero decision impact
under §7 (six, if G5 passes). A nominee token is a token
of a primary sign that is an endpoint of at least one
at-risk edge. The bounded queue follows the priority
run's declared greedy: budget eight objects; target two
distinct RUN_NEAR dependence-block contexts per primary
sign (a context = a (sign, block) pair, filled by
selecting an object in that block carrying a nominee
token of the sign). At each step select the object
maximizing, in order: unfilled sign/block contexts it
fills (cap two per sign), new global (pair, near-block)
units it covers, global changed decisions it touches,
fewer nominee tokens, natural catalogue order of side id.
Stop when all targets are met or the budget is
exhausted. Each selected object contributes all its
nominee tokens as token requests. Identification check
(reported, not a hard gate): the filed queue is 7
objects, 13 token requests, 6/6 context targets; a
divergence is explained from the stated rules or the
record says it is unexplained.

Queue rows carry: rank, side id (object), token key,
source P sign, CORE label, the sign's admitted
alternatives, the at-risk pair(s) the token is an endpoint
of, the token's run and block, and the corpus provenance
(the held corpus file and side id). No image is retrieved
or authenticated; no quality filter enters the ranking;
stored quality fields, where the corpus carries them,
are not used (the held corpus JSON carries no per-token
quality field, and the record says so rather than
importing the workspace's).

## 10. R6-2 test and boundaries

R6-2 is tested mechanically over the produced queue:
every token request's side id exists in the held corpus,
its stored position exists on that side, and the sign at
that position is the request's stated P sign. PASS iff
every row verifies; any failure falsifies R6-2 as filed.

Boundaries: no transcription is performed, no reader is
engaged, no reading is proposed, no p-value or
significance enters the ranking (the inherited 72 tests
are context only, never rerun), template membership is
frozen under all alternatives (no post-mapping
reclustering), and the 2026-12-26 concordance caveat is
stated on the ranking's face: the queue is built entirely
inside the object product (CORE_RTL frame over the CISI
digitisation); the aggregate product is a different data
product, the two are discordant on the record (joint TV
0.9208 restricted / 0.9527 full, 2026-12-26; resolution
act 2026-12-30: discordance survives correct construction
of both), and nothing in this study pools them or
cross-checks one against the other. The executed outcome
is filed as evidence; the claims enter the ledger as
drafts through the further-bundle route and set no
standing.
