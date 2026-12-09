# Registration record — Spec 124 (2026-12-07)

Spec: `specs/124-formative-rival-inventory-x2/` — Formative-Rival Control
Inventory (audited rebuild) and the X2 Competing-Model Test (Spec 120
successor). Branch `spec-124-registration`; registration commit `35e39b86`;
build of record: `origin/main` at `b1175625`, the Spec 123 registration
landing. This is Phase 1 item 4 of the rolling forward plan (PROGRAM-STATE,
2026-12-06): the formative-rival inventory is rebuilt under a registered
independence criterion and the X2 competing-model test is registered as the
successor to Spec 120's X1. Registration only: no candidate was scored,
nothing was adjudicated, and no standing moved. Spec 120's outcome stands
exactly as filed; Spec 097's standings are untouched.

## What was registered

- `spec.md` — the audited control inventory (the registered control set of
  record, frozen at registration) and the X2 design. §2 registers the
  independence criterion as clauses E-1..E-7 with the two-pass review and
  its disagreement register D-124-1..D-124-11; §3 registers the inventory
  itself (counts below); §4 registers the X2 test with the audit answers
  carried on its face (F-1, F-2 with reporting duties RD-1..RD-6, F-4, F-5,
  F-6, F-9) and kill criteria KC-1..KC-5. The bar is unchanged from Spec 120.
- `claims.md` + `aee-claims.json` — claims C124-1..C124-6.
- `plan.md`, `tasks.md` (T001..T011), `test-cases.md` (TC-124-01..05).
- `records/control-inventory-2026-12-07.json` (+ `.md` rendering) — the
  machine-readable inventory: every control with its counts, basis, source
  loci and tier; every excluded gold entry with its clause and cause; the
  disagreement register. Built by `records/build_inventory.py` from the
  pinned gold files and the pinned corpus; deterministic.
- `records/tc124-checks.py` — the executable TC-124-01..04 checks (TC-124-05
  is the standing CI gate set). Result at registration: ALL PASS.
- `records/aee-assessment-2026-12-07.json` — the AEE after-plan assessment,
  filed byte-identical to the generated assessment (see the cascade record
  for the adapter incident disclosure).

## The inventory (dev / held occurrences on the Spec 120 §3 basis)

Gold pins (custody `glossa-custody/spec097/meroitic-kovetsky-src/data/`):
`gold_lexicon.json` SHA-256 `1215f194…`, `gold_morphology.json` `644a148d…`,
`inscriptions.jsonl` `1e91e3a0…` — all verified at build time. Corpus: 368
distinct texts (335 dev / 33 held), freeze-v2 partition. All 82 lexicon and
all 26 morphology gold entries are accounted for: counted, tier 2, or
excluded with clause and cause (49 lexicon + 14 morphology exclusions).

| Class | Counted | Pooled dev | Pooled held |
|---|---|---|---|
| Lexical | 15 | 643 | 40 |
| Formative | 8 | 177 | 30 |
| Formative tier 2 (never counted) | 3 | — | — |
| Name template | 13 | 200 | 25 |
| Formula template | 3 | 6 | 0 |

- Lexical (15): ato, at, mẖe, mlo, kdi, lẖ, mk, wide, mte, ste, sem, nbr,
  abr, asr, tewiseti — the audit B-1 completed census exactly (pooled dev
  643 is the audit's completed figure, reached independently by the
  builder).
- Formative (8): -l, -leb, -se, -te, -i, -o, -kwi, qo. Tier 2 (probable):
  -ḫ(e), -kete, kelw.
- **Gap G-124-1 (filed, not padded):** the formative class reaches 8 of the
  registered floor of 10. The shortfall is the audit's warning made
  measured: Spec 120's ten formative controls are at most 7 strongly
  independent, and the audited rebuild counts 8 (qo restored under
  D-124-1). Closers, any one of which re-opens the gate: (1) the Rilly 2010
  acquisition (Spec 102; expected in custody around 2026-12-16) followed by
  a gold-file amendment certifying at least two further formatives at
  *certain*; (2) expert adjudication through the outstanding Rilly letter;
  (3) the program's own experiment — distributional nomination over the
  joined corpus with each nomination certified against Rilly 2010 before
  entering gold. Under KC-1 the X2 execution does not open until the count
  reaches 10 by a closer and the inventory is re-filed by amendment.
- Name template (13): Spec 120's eight plus the audit B-1 completion
  (akine, arome, atiye, npte, pilqe). Formula template (3): tedḫe, terike,
  yetmde — pooled held 0, so under F-9 no candidate can be supported under
  R-FORMULA on this inventory; stated in advance.
- Candidates carried (not controls): soreyi, asoreyi, xolkete, pxolkete,
  xolkte, wisi, with their counts in the inventory.

## Independence basis

E-1 distinct gold entry; E-2 *certain* confidence (probable demotes to tier
2); E-3 two-pass placement agreement or a registered disagreement; E-4
non-derivation (source-stated composites and bound-internal elements
excluded); E-5 no live counting-form collision (the four Spec 120 excluded
counting forms, exhaustively); E-6 attestation floor (dev ≥ 1); E-7 class
eligibility (audit B-1's rule). Eleven disagreements are registered
(D-124-1..D-124-11), including qo counted as a formative against Spec 120's
D-1, -kete in formative tier 2 against Spec 120's formula filing, -leb
counted with its composition question on its face, and the sorey/asoreyi
premise correction (D-124-11: Spec 120's stated decomposition cannot
produce its own pinned residue).

## AEE

`run_aee.py assess --phase after_plan` over the six claims: outcome
**iterate** — 6 claims assessed, 27 failure modes found, all six claims
below the 0.70 confidence threshold and draft-capped at
gather_evidence/iterate (FR-2.3), 12 residual unknowns recorded. The
assessment is filed at `records/aee-assessment-2026-12-07.json`,
byte-identical to the generated assessment
(`aee-after_plan-20261207T184105Z.json`), whose generated files are also
carried under the repository-root `.specify/`. The adapter incident (the
wrapper's exit 2 on the pre-existing epistemic-ledger inconsistency, ledger
unmodified) is disclosed in the cascade record.

## Intake

Six claims intaken through `tools/ledger/import_bundle.py` (2026-12-07):
6 appended, 0 already canonical; ledger 1,246 → 1,252 lines;
`validate_ledger.py` PASS (1,202 claims; the 9 falsifier gaps are the
pre-existing extracted-population gaps; all six new claims carry
falsifiers). The cascade (pin refresh at `re_derivations[48]`, T405 pair,
regenerated layers, census pins) is recorded in
`records/registration-cascade-2026-12-07.md`.

## Serialization addendum (2026-12-09)

The cascade recorded above was superseded before landing, twice.
First execution (2026-12-07, pin re_derivations[48]): the repo-wide
GitHub Actions startup outage held PR #905's merge, and the
Spec 127, 128 and 129 cascades moved the ledger on main. Second
execution (2026-12-09, over the Spec 129 execution landing
7a518933; ledger 1,260 → 1,266; pin re_derivations[50]; canonical
c117187e…): superseded before landing when the Spec 126
registration landed (PR #914) and took re_derivations[50]. The
registration commit was re-based over that merged build (973d53a1)
as commit f60e7e6e and the cascade was re-executed in full a third
time on 2026-12-09: 6 appended, 0 already canonical; ledger
1,267 → 1,273 lines; validate_ledger PASS (1,223 claims); pin
refreshed at re_derivations[51]; canonical c48c69cf…. The third
execution is recorded in records/registration-cascade-2026-12-09.md.
The inventory, the claims, and every other part of this record are
unchanged.
