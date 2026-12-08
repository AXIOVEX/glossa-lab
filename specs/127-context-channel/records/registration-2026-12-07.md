# Spec 127 — Registration record (2026-12-07)

## What was registered

Spec 127, the Meroitic Context Channel: discovery part
(3) of the program's discovery governance (2026-11-27),
registered under the owner's commission of 2026-12-07
(afternoon, Glossa-Lab chat), workstream WS-5, on the
prepared design filed in the WS-5 worker record of the
same day. It registers per-text context vectors over
the 335 development texts of the freeze-v2 population
(four families under frozen construction rules —
genre stratum, find-context class, object type,
material — with the seal/iconography component filed
as not carried by the pinned sources, gap G-127-1), a
genre-recovery conformance preflight (genre recovered
from context features alone, read against the
label-permutation null at the program's Spec 118
conventions, TH-1), and a context-profile scoring run
over the frozen 40-anchor inventory (the corrected
segmentation-aware attestation probe of Spec 123's
Stage A, expected field profiles fitted on an internal
fit subset only, ranked candidate sets with margins,
the anchor-label permutation null, TH-4), the whole
under the circularity guard of spec.md §6 (rules
S/C/G/P).

The objects are pinned exactly: the corpus of record
at SHA-256 `1e91e3a0…bc4` (freeze-v2 population
re-derived at drafting: 368 distinct texts, 335
development / 33 held out, development strata
223/41/42/22/7); the gold lexicon at `1215f194…4055`
(the freeze rule reproducing exactly 40 anchors); the
RT-M1 join's texts-full.csv at `b731c7dd…7389`.

## What the registration does not do

It builds no vector, runs no preflight, and scores
nothing. It moves no standing: Spec 123's channels,
exhibits, and outcomes stand as filed (this channel is
a separate construction over a differently constructed
population); Spec 118's and Spec 121's outcomes stand;
the 41 candidate-grade Object rows are not consumed
and their promotion is not assumed; Egyptian material
is not an input. A ranked candidate set under this
registration, if the execution produces any, is
generator output only; standings move only through the
program's frozen gates.

## Package

`specs/127-context-channel/` — spec.md, claims.md
(C127-1..C127-7), plan.md, tasks.md (T001–T010),
test-cases.md (TC-127-01..TC-127-05), aee-claims.json,
records/ (the three TC scripts, the AEE assessment,
the registration cascade record, this record,
history-ledger.md).

## Test cases at registration

All four registration test cases pass (payload exit 0
each):

- TC-127-01 — package form.
- TC-127-02 — object pin and population reproduction:
  the three pins verify; the freeze-v2 rule reproduces
  368 distinct texts, the 335/33 partition, and both
  strata tables exactly; the freeze rule over the
  pinned lexicon returns exactly the 40 anchors.
- TC-127-03 — design form (vector construction, split
  rule, preflight, scoring, rules, thresholds, and
  kill criteria present and consistent; no execution
  artifact at registration).
- TC-127-04 — consequence / non-interference (the
  consequence map on the face; the diff confined to
  this spec's tree over every other spec).

## AEE assessment

Outcome **iterate**; 7 claims assessed; 29 failure
modes; all 7 claims draft-capped below the 0.70
threshold at this stage. Filed byte-identical at
`records/aee-assessment-2026-12-07.json`, SHA-256
`c482a586c34c2375bfa1cba956cad268d1ae47ad1601ffea3d4b25e2ff0062b5`.
No epistemic-ledger file in the tree was modified by
the assessment run (the tree's git status after the
run showed only this spec's package as new).

## Landing

Registration commit `ec4ce4836a40add8c138a095f6eb3ae42e2e9afd`
(package, taxonomy, grown ledger, refreshed canonical,
re-filed Stage 4 comparison, three new run records,
assignment sets, program map, matrix). Departures, the
legacy-index completion act, the evidence map
regeneration, the census pins, and this record land in
the closing commit of the registration branch. Local
gates over the final tree and the per-job CI figures
are recorded in the registration cascade record
(`records/registration-cascade-2026-12-07.md`) and in
the commission record (ws5-spec127-execution-record.md)
once read.
