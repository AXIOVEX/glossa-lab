# Spec 118 — Generator conformance preflight: outcome and KC-1 closure (2026-12-04)

**Kind:** execution record, filed under Spec 118 §4
and tasks T009. Executed 2026-12-04 on tower-compute
under the owner's Phase C execution commission of
2026-12-03. Run directory:
`glossa/spec118-run-2026-12-04/` (harness
`spec118_exec.py`, SHA-256 of the run outputs in the
run directory; full rotation table in
`preflight.json`).

## The generator under test

`spec118-generator-v1` — the Channel 1 graded-T
ranking machinery of record (Spec 097 campaign freeze
v2 §4; Spec 102 §3.2; Spec 113 W1 §2): consonant
skeletons (vowels a, e, i, o, u removed; ASJPcode
mapped by the registered table; Meroitic forms folded
only by the registered diacritic fold); pair grade 2
if the pair matches under the frozen correspondence
rule (first skeleton consonants equal, and second
consonants equal or either skeleton of length 1), 1
if the first consonants alone are equal, 0 otherwise.
Candidate ranking per rival pool, separately: grade
descending, then the cross-anchor concept prior
(constraint propagation from the remaining anchors:
the sum over the other anchors of their best grade
against the candidate's concept), then skeleton-length
similarity, then form string (deterministic). Pools
of record, never merged: R1 = NES lists (OLD_NUBIAN,
NOBIIN, DONGOLESE_NUBIAN, KUNUZ_NUBIAN, MEIDOB_NUBIAN,
NARA); R2 = Afroasiatic lists (COPTIC, LATE_EGYPTIAN,
MIDDLE_EGYPTIAN, AKKADIAN, BIBLICAL_HEBREW, AMHARIC,
HAUSA), as assembled in the Channel 1 comparanda of
record (`comparanda.json`, SHA-256
`bf548486d323257e84689162eff4e1d84db213be3ce2f1bff117430fb9c6b57f`).

## The anchor set — a filed discrepancy

Spec 118 §§2/4 name "the 39 confirmed anchor lexemes"
(Rilly 2016; Rilly & de Voogt 2012, carried at freeze
record E6). The program's filed apparatus nowhere
enumerates the 39 as a list: E6 is a scale note, and
the anchor inventory (freeze v1 as re-sourced by
campaign freeze v2 §3) names 14 lexeme anchors plus
classes. The mechanical enumeration from the gold
lexicon of record (SHA-256
`a7d0b0a9ea0ce0a0bdc6648025bf3661126073df252750cb72109b09b87fbb99`)
— entries rated **certain** whose apparatus cites
Rilly 2016 or Rilly & de Voogt 2012 — yields **40
lexemes**, not 39. The preflight was run over all 40
rotations; no lexeme was dropped to force the
registered count. The frozen bar was applied in both
of its registered forms (≥ 32 rotations in the top 5;
≥ 80% of rotations). The discrepancy is filed here as
a finding about the registration's enumeration, and
it does not affect the outcome: the result fails
under either form of the bar, by a wide margin.

## Result — FAIL on both legs of the frozen bar

- **Top-5 leg: 1 of 40 rotations** placed the withheld
  gloss's filed comparandum in the candidate set's
  top 5 (the single hit: *ato* "water", R1 pool).
  Bar: ≥ 32 of 39. **FAIL.**
- **Margin leg: aggregate margin −21**, against the
  label-permutation null's 99th percentile of **−17**
  (B = 999, seed 11801; null median −23, null max −14).
  The observed margin does not exceed the null's 99th
  percentile. **FAIL.**

**Only 8 of the 40 rotations have any filed
comparandum at all** in the assembled pools: the
anchors whose glosses fall inside the ASJP 100-concept
frame (man 17, woman 16, water 75, kill 62, give 70,
good 97, foot 46, this 4). The remaining 32 anchors —
the theonyms, titles, place names, and the
non-basic vocabulary (priest, scribe, gold,
queen-mother, brother, sister, mother, child, wife,
god, bread, meat, and the rest) — have no comparandum
in the candidate supply, so no ranking of that supply
could have recovered them. Of the 8 measurable
rotations, the true concept's best grade was 0 in 5
(the filed comparandum does not match the anchor form
under the frozen correspondence rule even at grade 1),
and no rotation's true-concept grade exceeded the
best rival concept's grade.

Rotation table (measurable rotations; the other 32
are recorded NO COMPARANDUM in `preflight.json`):

| Form | Gloss | Concept | R1 margin (T true / rival) | R1 top-5 | R2 margin (T true / rival) | R2 top-5 |
|---|---|---|---|---|---|---|
| abr | man | 17 | −2 (0/2) | no | −2 (0/2) | no |
| kdi | woman | 16 | −2 (0/2) | no | −2 (0/2) | no |
| ato | water | 75 | 0 (2/2) | **yes** | −2 (0/2) | no |
| ked | kill, slay | 62 | −2 (0/2) | no | −1 (1/2) | no |
| l- | give | 70 | −2 (0/2) | no | −2 (0/2) | no |
| mlo | good | 97 | −2 (0/2) | no | −2 (0/2) | no |
| st | foot, feet | 46 | 0 (2/2) | no | 0 (2/2) | no |
| qo | this | 4 | 0 (0/0) | no | 0 (0/0) | no |

## KC-1 closure

Under Spec 118 §7 KC-1, the generator has failed the
§4 frozen preflight bar: **it produces no scoreable
output.** Accordingly, in this execution:

- **Generation and scoring (§§2–4) were NOT run.**
  No candidate gloss was generated for any segment;
  generation counts are zero by the kill criterion,
  not by omission. The wrong-family control and the
  decide() scoring have no object to run on.
- **Validation (§6) was NOT run.** None of the three
  closures (Forward, seed 11802; Backward, seed 11803;
  Shuffle) was executed, and no closure outcome is
  reported, because the line that gates them stopped
  at the preflight. The identity reconciliation filed
  the same date stands as filed; the reserve was not
  opened, and no reserve text was used in any part of
  this execution beyond that ID-level reconciliation.
- **Channel-leakage audit (KC-3):** the harness reads
  no Egyptian genre-convention input at all — the
  egyptian-comparison package was never opened (its
  only occurrence in the harness is the docstring
  statement that it is not read), and no family-evidence
  aggregate exists in this execution for a genre figure
  to leak into. The rival pools were run separately
  throughout; no merged or averaged pool figure was
  computed. No KC-3 voiding arises.
- **The bar was not moved.** No tuning against the
  preflight was performed and no rerun was attempted
  in this commission, per the commission's own order
  and §7's discipline.

## The finding, as filed

The failure is a finding about the search design and
the information available, in two parts. (1) The
candidate supply of record — ASJP basic-vocabulary
comparanda — cannot express 32 of the 40 confirmed
anchors' glosses at all, so a leave-one-out preflight
over the whole anchor inventory is unreachable by any
ranking of that supply; a future design must either
supply comparanda for the anchors' actual semantic
range or register a preflight population the supply
can express (the W3 §3 control leg's restriction to
forms that have comparanda is the program's own
precedent for the latter). (2) On the 8 rotations the
supply can express, the frozen correspondence rule's
grades do not separate the true concept from the best
rival concept (aggregate margin −21 against a null
99th percentile of −17), which is the same weakness
the filed Stage 4.2 behaviour recorded (S_R1 = 4,
S_R2 = 1 over the 12 concepts, neither significant).
The study returns to search design under KC-1. No
standing, verdict, anchor, or tally anywhere in the
program is moved by this record.

**Data pins.** Kovetsky inscriptions `1e91e3a0…`;
gold lexicon `a7d0b0a9…`; ASJP parameters
`2ed306c24552ea61e48ad6dc067859d8b70029abfc1d36668246214a5a1183ec`;
Channel 1 comparanda `bf548486…`; site-normalisation
table `bb5a3be4be4c868cb554fb1c68ad4c9164c8f216cab2dbb8b035cd5c0eace650`
(not consumed: the context channel has no object
before generation); reserve reference rows
`856871cd…`; REM plate index `cc5e22d1…`. Full pins in
the run directory's `data-pins.json`.

**AI disclosure:** executed by an AI agent (Muse, via
Muse) at the direction of Tristen Pierson, 2026-12-04.
