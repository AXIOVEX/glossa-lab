# Spec 118 — Registration (2026-12-03)

This record files the registration of Spec 118, the
Meroitic Gloss Induction study: whole-corpus gloss
induction scored by the context channel, with its
validation carried on the sealed reserve under three
closures. It registers the study and executes no part
of it: at registration, no gloss has been induced, no
candidate has been generated, no preflight has been
run, and no reserve text has been touched. No standing,
verdict, anchor, or tally in any program is moved by
this registration.

## 1. The commission

The owner, Tristen Pierson, commissioned this
registration in the Glossa-Lab chat on 2026-12-03, as
Phase C of the major commission of that day: register —
do not execute — the Meroitic context-channel
gloss-induction study through the standing spec-kit +
AEE flow, following the Spec 117 registration (PR #887)
as the template for form.

The study is discovery part 4 of the owner's discovery
governance of 2026-11-27 (Meroitic gloss induction),
scored by discovery part 3 (the context channel). It is
registered as a new, self-contained spec at
whole-corpus scope; where its design differs from Spec
113 W3's (corpus basis, validation material), this spec
governs its own execution only and amends nothing in
Spec 113 or Spec 102.

## 2. What is registered

- **Generation** (spec.md §2): candidate glosses per
  unknown segment by constraint propagation from the 39
  confirmed anchor lexemes (anchor inventory of record,
  five evidence classes A–E) and the funerary formula
  skeleton, over the entire held Meroitic corpus (the
  REM tomes as referenced, the Kovetsky index, the
  sweep witnesses), the sealed reserve excluded in its
  entirety; full generation provenance on every
  candidate.
- **The three scoring channels and their separation**
  (spec.md §3): (a) the context channel — object type,
  material, findspot, period, iconography, all site
  strings through the registered normalisation tables
  before any join, entering scoring only under the W3
  §10 integration rule (standing moves only on M);
  (b) family-prior lexicon pools per slot under each
  registered rival separately (NES pool under R1
  Northern East Sudanic, Afroasiatic pool under R2, no
  pool under the isolate-null R3), never merged or
  averaged; (c) the Egyptian genre-convention channel —
  formula structure, slot expectations, context
  pairings — as cultural-contact evidence only,
  structurally incapable of counting as family evidence,
  because Egyptian is Afroasiatic and contact
  resemblance scored as family evidence would smuggle
  R2's conclusion into the priors. The data model keeps
  the channels separate.
- **Preflight and scoring** (spec.md §4): the generator
  conformance preflight — leave-one-out over the 39
  anchors, the withheld comparandum in the top 5 for at
  least 32 of 39 rotations and the aggregate margin
  above the label-permutation null's 99th percentile
  (B = 999, seed 11801) — before any scoreable output;
  scoring under the frozen decide() (penalized margin
  ≥ 10 nats; above the permutation null's 99th
  percentile, B = 999, seed 9801; ≥ 5 tokens per scored
  form; 2 nats per free choice), with the wrong-family
  control. Outputs are ranked candidate sets with
  margins, never proclaimed readings; the frozen gates
  dispose.
- **Validation** (spec.md §6): the sealed validation
  reserve (REM 1327–1342, 1343–1367, 0023F, 1368–1379;
  54 entries) designated for this validation use only,
  in advance of construction, under the R-M-13
  boundary, the identity reconciliation required before
  use; and all three closures required — Forward
  (99th percentile, B = 999, seed 11802, and ≥ 10 nats),
  Backward (99th percentile, B = 999, seed 11803, and
  ≥ 10 nats), Shuffle (no structure; a structure find
  fails the method, not the data).
- **Kill criteria** (spec.md §7): KC-1 (preflight
  failure), KC-2 (closure failure), KC-3 (channel
  leakage), KC-4 (reserve breach) — under the discipline
  that a failure revises the search design, never the
  bar, and a negative result is filed as a finding about
  the search.

## 3. Determinations made at registration

- **Registration only.** Nothing in §§2–6 is executed
  by this landing; the preflight, generation/scoring,
  and validation landings are separate follow-up PRs
  (tasks T009–T011).
- **Taxonomy placement.** Spec 118 is placed in
  `program-map-taxonomy.json` under Program
  infrastructure / Governance, lifecycle & generated
  layers, alongside Specs 112–117 — the taxonomy's
  standing placement for the program's registered
  studies.
- **The reserve is designated, not opened.** This
  registration is the advance designation the
  designation act of 2026-11-29 and the R-M-13 boundary
  require; the seal otherwise stands exactly as
  designated.

## 4. Terms of this filing

The claims (C118-1..C118-8) enter the ledger at stage
`created`, status `draft`. The cascade figures measured
at execution — intake counts, the canonical
verification, the T405 pair, the pin refresh as
re_derivations[43], the regenerated layers, the census
pins, and the ledger gate — are filed in
`records/registration-cascade-2026-12-03.md`.

*Filed by an AI agent (Muse, via Muse) at the direction
of Tristen Pierson, per constitution sec. VI.*
