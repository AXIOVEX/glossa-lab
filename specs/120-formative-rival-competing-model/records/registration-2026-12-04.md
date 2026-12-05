# Spec 120 — Registration (2026-12-04)

This record files the registration of Spec 120, the
formative-rival control inventory and the X2
competing-model test over the Stage 4.3 candidate
forms. It registers the study and executes no part of
the test: at registration, no template is fitted and
no candidate is scored. No standing, verdict, anchor,
tally, or paper text in any program is moved by this
registration.

## 1. The commission

The owner, Tristen Pierson, commissioned this work on
2026-12-04 at 23:42 ET (Leg 3 of the commissions
arising from the 2026-12-04 red team): build the
inventory, register the test, execute it. The study is
Phase 1 item 4 of the rolling forward plan and answers
red-team finding M-1. Spec number: **120** — verified
free on main at landing (the tree carries specs to
118; no 119 or 120 directory exists on main; 120 is
taken as commissioned, and the also-free 119 is noted
here so the gap is on the record, not silent).

## 2. What is registered

- **The control inventory** (spec.md §2;
  records/control-inventory-2026-12-04.md + .json):
  12 lexical controls and 10 formative controls,
  anchored in the gold lexicon and gold morphology of
  record, two-pass reviewed, disagreements D-1…D-10
  registered, plus the auxiliary name (8) and formula
  (4) template sets.
- **The corrected measurement basis** (spec.md §3):
  368 distinct texts, example phrases excluded,
  exact-token matching, the frozen Stage 4.4 partition;
  the -l figures stated on their three bases (438 /
  249 / 37). The basis reproduces the filed candidate
  record exactly (TC-120-03): the six candidates'
  development counts (137 / 23 / 23 / 20 / 16 / 10) and
  held counts (10 / 2 / 1 / 0 / 2 / 0) match
  stage-4-3-candidates.json and stage-4-4-results.json.
- **The competing-model test** (spec.md §4): the six
  filed candidate forms under five rivals, pooled
  control templates, the remainder-form segmentation
  model, the frozen bar (≥ 3 held occurrences; margin
  ≥ 10 nats; permutation null 99th percentile,
  B = 999, seed 12001), the §5 control self-check, and
  the §6 kill criteria.
- **The consequence path** (spec.md §7): outcomes are
  Spec 120 findings; no Spec 097 standing moves; the
  outcome record's dated per-candidate rival statement
  is the only consequence.
- **Non-consumption, stated plainly:** the 33 held
  texts are Stage 4.4's historical partition, re-used
  as registered (not a blind test); the 54-entry sealed
  reserve is not designated, opened, or consumed.

## 3. Pins

- Gold lexicon SHA-256
  `a7d0b0a9ea0ce0a0bdc6648025bf3661126073df252750cb72109b09b87fbb99`;
  gold morphology SHA-256
  `c5dc8f3479e81a270a3ee68a9f602c125dcc1211c5fa8b1f8091e56b4bf8a5b8`;
  inscriptions SHA-256
  `1e91e3a0c52626482bc4015b597df862e7818602dab48a7e870240ab2e567bc4`
  (tower custody, Spec 097 Kovetsky source tree).
- Inventory builder: run on tower-compute in
  `~/.syncyard/worktrees/glossa/spec120-run/`
  (build_inventory.py, detached, exit 0); its output is
  the filed inventory JSON, transferred byte-identical.

## 4. Defects found while building the inventory

Filed in the inventory at D-10: the gold lexicon's
filed corpus_token_count values do not reproduce as
exact-token counts and state no basis; the gold files'
corpus_form spellings (capital E/S) never occur in the
inscriptions text as held. Neither defect touches any
filed verdict (the red team's M-verification base
reproduced the Stage 4.2/4.3/4.4 outputs from the
pipeline's own bases); both are recorded here and in
the inventory so no successor consumes those fields
silently.

## 5. Execution order

Registration landing first (this PR). Execution
landing second (task T006), in a follow-up PR off the
merged registration, exactly as spec.md §4 registers.
The claims (C120-1..C120-6) were intaken through the
sanctioned importer in this landing's cascade and
stand at stage `created`, status `draft` in the
canonical ledger; the cascade figures are filed in
`records/registration-cascade-2026-12-04.md`.

*Filed by an AI agent (Muse, via Muse) at the
direction of Tristen Pierson, per constitution sec. VI.*
