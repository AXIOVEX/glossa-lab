# R-6 gate record — Indus transcription priority table: STOPPED AT THE IDENTIFICATION GATE (2026-12-30)

Study R-6 (Co-scientist card 6), registered in the goal
record `coscientist-cards-dispositions-complete-2026-12-29.md`
§6, executed under the owner commission of 2026-12-30
07:45 EST ("Do all the items we can do now"). Execution
design: `records/r6-indus-priority-design-2026-12-30.md`
(committed before any computation, commit 5de3353d; not
revised after results). Analysis script:
`records/r6_indus_priority_analysis.py` (plain python3,
standard library only). Machine output:
`records/r6-results-2026-12-30.json`; gate-stage tables:
`records/r6-sign-ranking-2026-12-30.csv`,
`records/r6-queue-2026-12-30.csv` (header only — no queue
was produced).

**Outcome: the study stops at its identification gate.
R6-1 and R6-2 are UNTESTED. No queue is produced, no
reader packet exists, and no claim enters the ledger.
The gate-stage computations in the machine output are
evidence for this record only; they are not the study's
ranking and must not be cited as one.**

## Why a gate, and what it required

The registration's data of record — the crosswalk-extrema
ledger (2026-12-24), the nine-pair template table, and
the token witnesses — are Co-scientist workspace
products. Their workbooks are not held program-side; the
program holds the runs' captures of record (Guides,
declared constructions, headline figures) and every
underlying input in this repository (corpus, registry,
766-row crosswalk evidence table, aggregate inventory).
The design therefore executed the join as a rebuild under
the ledgers' declared constructions, gated on exact
identification against the filed figures (design §5,
gates G1–G6) before any claim test. That is the program's
standing identification discipline, the same one the
2026-12-26 concordance reconstruction and this morning's
concordance-resolution act applied to the same products.

## Gate results — figure by figure

**G1 (frame) — PASS, exact.** All-sides 723 tokens / 138
labels / 415 pairs / 285 types / 146 sides with pairs;
filtered 678 / 130 / 384 / 263 / 139; the nine filtered
pair counts in inherited order 10, 8, 7, 9, 6, 5, 5, 5, 4.

**G2 (scopes) — PASS, exact.** Conditional scope 772
slots on 172 single-line sides; CORE counts over the
conditional scope equal the frozen counts pair by pair;
mapped runs 294, of which 118 singletons and 176
pair-bearing.

**G3 (template table) — FAIL.** The 176 pair-bearing runs
form **166** distinct exact templates under the design's
construction; the filed table has **167**. The near
clustering under the design's stated rule (equal length,
exactly one differing position, greedy complete-link in
tuple order) forms **127** clusters; the filed table has
**166**. The 139 pair-bearing sides are 139 distinct
whole-side recorded sequences, as filed. The template
run's Guide, as captured, declares the clustering
procedure but not the compatibility relation in terms
recoverable from held material — its defining memo is a
workspace file — and the exact-class count is itself off
by one run, so the design's template construction does
not identify the filed template table.

**G4 (envelope extrema) — PASS, exact, every figure.**
Under ALL_ADMITTED: seven pairs attain minimum 0;
M067→M216 and M296→M342 are invariant at (5, 5); every
pair's maximum equals its frozen count (no alternative
adds a nominated occurrence). Under WITH_CANDIDATES: all
nine minima are 0. Under CORE domains: all nine counts
invariant. The crosswalk-extrema ledger's arithmetic is
fully identified from the held inputs.

**G5 (sign identification) — PASS on decisions, FAIL on
one edge figure.** Exactly six signs have nonzero
decision impact, as filed: P060 and P147 change 2 pair
decisions each; P013, P050, P145, P120 change 1 each.
P147's physical edge impact is **15**, as filed. P060's
physical edge impact computes to **12**; the filed
figure is **14**.

**G6 (witnesses) — FAIL.** The conditional-scope edges
that can carry a nominated pair under some ALL_ADMITTED
assignment number **59** under the design's domains; the
filed witness set is **61**. (59 is exactly the baseline
nominated-edge total: under per-sign domains no edge
gains a nomination, consistent with G4's no-gain result.)

Diagnostics run before this record was filed, reported
so the search is on the record: the held-tier-inclusive
domain (WITH_CANDIDATES) changes nothing — P060 and P147
have no candidate-only rows at all, and witnesses and
impacts are identical under both domains (59; P060 12).
The filed gap is therefore not a policy-scope difference
between the two on-record domain definitions.

## The named mechanism for the edge-accounting gap

The 2026-12-26 concordance record established, of this
same ledger family, that the source products' candidate
sets were assigned **per token** from each token's Wells
feature vector, while every program-side crosswalk
assigns them **per sign type**. A per-token assignment
gives individual tokens candidates their sign type does
not carry. That single mechanism is consistent with both
edge figures missing in the same direction and by the
same count: two further P060-token edges changeable
(P060 12 → 14), and two further possible-target edges in
the witness set (59 → 61). It is also consistent with
the one-run difference in the exact template count (a
token eligible per-token but not per-sign-type splits or
extends a mapped run). Consistency is not proof: the
per-token candidate sets live in the seal-inventory
workbook in the Co-scientist workspace and are not held
program-side, so the mechanism cannot be verified from
held material, and no figure in this record was adjusted
toward the filed values.

## What this outcome does and does not say

The frame, the conditional scope, the envelope extrema,
and the sign decision impacts of the filed ledgers are
identified exactly from held inputs — the ledgers'
arithmetic on those layers is confirmed, not merely
unrefuted. What does not identify is the template table
(the ranking's discount basis) and the edge-level
accounting (the witness set and one sign's edge impact),
both of which the registered claims turn on: R6-1 is a
claim about a template-discounted ranking's concentration
over at-risk instances, and neither the discount table
nor the at-risk denominator (61 filed witnesses, against
59 computed) is identified. Under the design, no verdict
issues. For the record only, and not as a verdict: under
the design's un-identified construction the at-risk set
computes to 49 edges (the 59 witnesses less the 10
status-forced edges of the two invariant pairs), all 49
attributable to the six impact signs, a top-10 union
share of 1.0 — a figure that must not be quoted as the
study's result, because its inputs are exactly the ones
that failed the gate.

## Unblocking act (named, not executed here)

Retrieve the source workbooks into Spec 109 custody via
the tower Brave automation route, as was done for study
R-2's frozen outputs this morning: `indus-pair-crosswalk-
envelope.xlsx`, `indus-pair-extreme-witnesses.xlsx`,
`indus-pair-template-dependence.xlsx`, and the
seal-inventory workbook carrying the per-token candidate
sets (`seal_inventory_coverage.xlsx`). With the ledgers
themselves held, R-6 executes as the records join the
registration describes, with no reconstruction layer:
the extrema ledger supplies the at-risk accounting, the
template table supplies the discount, and the queue is
produced and tested against R6-1/R6-2 directly. Until
that retrieval, the study stands at the gate.

## Boundaries

No transcription was performed, no reader was engaged,
no external contact was made, and nothing was published.
The 2026-12-26 concordance caveat stands as the design
stated it: all computation stayed inside the object
product. Claims R6-1/R6-2 do not enter the AEE ledger;
the intake cascade is held with the execution, and this
record is the study's repo record of the gate outcome.
The gate was the owner's own clearance that let this
execution run at all: owner approval in the Glossa-Lab
chat, 2026-12-30 09:09 EST, "Approve processing the
cloned glossa-lab repo content on tower".
