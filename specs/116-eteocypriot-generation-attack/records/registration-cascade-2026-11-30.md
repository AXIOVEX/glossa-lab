# Spec 116 registration cascade — 2026-11-30

The record of the claims-ledger intake cascade that carried the eight
Spec 116 claims (C116-1..C116-8) onto the canonical ledger, executed
2026-11-30 in the registration worktree (`spec116-reg-20261130`,
branch `spec-116-registration`, base main `aebaa6f3`, the merge of
PR #884). The discipline followed is the standing one (run-defs v3 §7;
the Spec 113 registration cascade record is the procedure of record,
the Spec 115 cascade the serialization reference): intake, canonical
verification, the T405 pair re-executed over the grown build, the pin
refreshed as a new re-derivation, the generated layers regenerated,
the superseded generation departed, and every census pin updated from
the regenerated actuals. Every figure below was measured in the
worktree at execution time.

## Serialization disclosure

Main did not advance during this landing: the branch was taken from
`aebaa6f3` and origin/main still stood at `aebaa6f3` when the pull
request opened, so the cascade executed exactly once, over the merged
build described below. Execution incidents are disclosed on their
face: (1) the local test environment of record did not exist on this
host: a venv was built at `/tmp/glossa-venv-116` from the backend's
own declared dependency set (`pip install -e ".[dev]"` plus
`jsonschema`, the CI install path), and every ledger tool and test in
this cascade ran under it; the AEE engine it carries is `aee` 1.5.3
(the backend's declared pin `>=1.5.0,<1.6`), where the Spec 113/115
cascades ran under 1.6.0 — the assessment below is in the same filed
form and its engine and methodology versions are recorded on its
face. (2) The first AEE invocation was run from the repository root
and refused on that root's stale extension ledger before writing
anything under this spec; the assessment was then computed in the
standing form, with the spec directory as the project root, exactly
as Spec 113's filed assessment was produced, and the two stray
root-level artifacts of the refused invocation were removed. The
adapter's wrapper exited 1 on its evaluator step while the engine's
own assessment completed and filed (outcome below); the filed
assessment is the engine's output, byte-identical to the generated
assessment file. (3) The first T405-pair driver launch died with its
SSH session before executing anything (no run record landed, the
store byte-unchanged); the pair was executed by a second launch
under `setsid`, identified from the store, with no duplicate run.
(4) The evidence-map generation was first refused because the
superseded settling generation still stood in the store pinned to
the prior ledger; the generation's records were departed (files
removed in the registration commit, departure acts appended in the
completion commit) and the map then generated clean. The census
pins, the departure acts, the legacy-index act and this record land
in the completion commit, following the Spec 112/113 form.

## The baseline and the growth

- Baseline (main at `aebaa6f3`): ledger 1,197 lines, canonical
  SHA-256 `21a44e0f5da7272360a93ac48692a70a3a240443fde80ae84cf03903da57dd98`;
  settling generation of record `settling-20261129T035922Z-0864c0`
  (incumbent), `settling-20261129T035923Z-189fb9` (full-register),
  `settling-20261129T035951Z-384ad6` (materialization); pin
  re_derivations[40].
- AEE assessment: outcome **iterate**, eight claims assessed, 36
  failure modes, 16 residual unknowns; all eight claims draft-capped
  below the 0.70 threshold, all below 'explained' under the stage
  cap. Filed at `records/aee-assessment-2026-11-30.json` (schema
  1.0, methodology 2.0, project `116-eteocypriot-generation-attack`,
  phase after_plan), computed by the repo's own AEE engine
  (`aee` 1.5.3) over `aee-claims.json`, in the same form as Spec
  113's filed assessment.
- TC-116-01 (package form): **PASS** — bundle ids and order equal
  claims.md C116-1..C116-8; every claim carries a falsifier and a
  does-not-establish line in both files; spec.md states the
  objective, the corpus and pins, the census extension, the context
  assembly's constraint-only role, the generator with its fit
  functions and closed sets, the preflight with its construction,
  bars, and guard, the Part E discipline, the sequencing and
  closure forms, the non-interference, and the kill criteria. The
  check is filed at `records/tc116-01-package-form.py` and was run
  with payload exit 0.
- TC-116-02 (corpus reproduction): **PASS** — Spec 110's derivation
  applied to `specs/096-eteocypriot-program/corpus/corpus.json`
  (SHA-256 `2954283d…`, recomputed to the pin) reproduces exactly
  11 sequences with length vector [2, 3, 5, 4, 3, 6, 10, 7, 7, 2, 5],
  54 tokens, and 32 sign types. The check is filed at
  `records/tc116-02-corpus-reproduction.py` and was run with
  payload exit 0.
- TC-116-03 (census form): **PASS** — the census extension carries
  families F1–F5, each with its Spec 115 class mapping, its
  predictions, its kill evidence, and its bounded parameter space;
  the owner's 2026-11-30 precedent point is recorded in substance
  (absence of precedent is a prior, not a closure); F5 and subtype
  3M carry their inexecutability with its reasons; Spec 110's
  NOT TESTABLE AT THIS POWER verdict is cited as standing and is
  nowhere restated as this study's verdict.
- TC-116-04 (assembly form): **PASS** — the context assembly
  carries a section for each of the owner's variables plus the
  external-domination sequence, every section closing with its
  admissibility consequence; the determination table grades Greek
  admissible and executable, Phoenician admissible and not
  executable, the Cypro-Minoan-descended substrate and the
  otherwise-unknown language admissible and not executable, and
  Anatolian, Egyptian, and Hurrian not admissible; the
  ancestry-is-not-language caution and the constraint-only role
  are stated on its face; unknowns are stated as unknowns. The
  assembly (437 lines, SHA-256
  `7e2dfa0cd5ed2f69f367027e3c2dec143b3fbcd8a20a5b081dd516124ce2e818`)
  rides this registration.
- TC-116-05 (preflight design form): **PASS** — spec.md and the
  registration together state the pool construction and its
  verification (the amended §6.2 morphological verification: at
  least 1,500 tokens; at least 50 of the 55 syllabary values
  attested; `pa-si-le-wo-se` at least 3 times as a whole word; at
  least 8 distinct whole words ending in (wo, se)), every control
  kind's construction, the fit functions and penalty, the search
  budget (20,000 proposals × 8 restarts) and schedule, the seed
  formula with the cell table (base seed 116001; Part E seeds
  116901 + j), R = 20 per cell, the three bars and the F4-MIX /
  F4-NOT symmetric forms, the guard, and the admission-line
  definition. At registration, no search has run and no candidate
  exists. The checks for TC-116-03..06 are filed at
  `records/tc116-03-04-05-06.py` and were run with payload exit 0.
- TC-116-06 (non-interference): **PASS** — the registration moves
  no standing, verdict, anchor, or tally; Spec 110's battery, Spec
  101's C101-1, and Spec 109 Stage 4's RANKING NULL stand as filed;
  the sealed ICS 194/195 and ICS 193 material is not reached by the
  corpus derivation; the frozen transcription stands and the
  IG XV 1,7 divergence is nowhere used. The tree diff over every
  other spec against origin/main is confined to the cascade
  surfaces named in this record.
- Taxonomy: Spec 116 placed in `program-map-taxonomy.json` under
  Program infrastructure / Governance, lifecycle & generated
  layers, alongside Specs 096, 109, 110, and 111–115 — the
  taxonomy's standing placement for the program's registered
  studies, the Eteocypriot line (096, 110) included; studies
  count 117.
- Intake: **8 appended, 0 already canonical, 8 propositions.**
  Ledger 1,197 → **1,205 lines**. `validate_ledger` PASS, errors
  none: **1,155 claims** (bundle 1,132, extracted 23); falsifier
  coverage 1,146 of 1,155.
- Canonical verification before the pin moved: `verify-canonicals`
  **6/6 PASS** over the grown build.
- The T405 pair, re-executed with the canonical invocations (scope
  verbatim from the incumbent records' `key.command`, 286 Mahadevan
  signs): incumbent run `settling-20261130T173244Z-cdb429`,
  full-register run `settling-20261130T173245Z-8ce130`. **Both
  result blocks are byte-equal to the superseded generation's, and
  the records are equal in every block except `run` and `pins` —
  the only difference is the ledger pin itself.** The Stage 4
  dual-run comparison was re-filed at
  `specs/086-winning-combination-adoption/records/stage-4-dual-run-comparison.json`;
  its diff against the previous filing is exactly the ledger pin
  (sha256 + lines).
- Materialization re-run: `settling-20261130T173245Z-c2101b`; the
  assignment sets are unchanged (incumbent 94 assignments,
  full-register 286, H003 out of frame).
- Canonical hash of the grown ledger:
  `c8557e546ecb6cd0194caef1b43b8bbdf8c2c88863ad9a6795f29390850b4cde`
  (1,205 lines).
- Pin refresh: re_derivations entry **[41]** appended to
  `glossa-indus/ledger/settling-canonical.json` in the established
  form (prior pin 21a44e0f…/1,197 → new pin c8557e54…/1,205,
  expectations_changed false, verification naming the pair, the
  comparison and the materialization; the act text records this
  registration and its commission, the owner's 2026-11-30
  brute-force commission and precedent argument), and
  `provenance.ledger` moved in the same motion.

## The generated layers and the census

- Matrix: 1,678 cells (matrix.json SHA-256 `5425860c…`).
- Evidence map: 1,804 elements (1,155 claims); edges 1,678;
  falsifier census 1,146 of 1,155 claims carry a falsifier, the
  same 9 pre-existing gaps (the eight Spec 116 claims all carry
  falsifiers); settling runs carried: 2 (the new pair).
- Program map: 1,155 claims · 117 studies · 28 unjudged studies ·
  0 judgment calls; claims by governing class: positive 10,
  negative 7, open 1,136, closed_other 2.
- Census pins updated from the regenerated actuals:
  `backend/tests/test_program_map_conformance.py`,
  `backend/tests/test_spec086_map.py`,
  `backend/tests/test_spec086_ledger_gate.py`,
  `backend/tests/test_spec095_stage4_instantiation.py`,
  `backend/tests/test_spec095_t403_dashboard.py` (including the
  T405 run of record, now `settling-20261130T173244Z-cdb429`), and
  the two frontend e2e census texts (1,155). Over the final tree the five files pass: **114 passed** (pin-correction rounds over the cascade trees: 19 failed / 95 passed, then 5 failed / 109 passed, then 0 — every failure a census pin read from the regenerated actuals).
- Ledger gate over the final tree: **32 PASS / 0 FAIL / 1 NOT-RUN — RESULT: PASS.**

## Finalization

- Registration commit: `2a4f04e48e175ccd3db13a0122cc8de632e8ab9b`
  (the Spec 116 package, the AEE assessment and its ledger files,
  the taxonomy placement, the grown ledger, the refreshed
  canonical, the re-filed comparison, the new run records, the
  assignment sets, the matrix, the evidence map and the program
  map).
- Departures (this completion commit): the superseded generation's
  three run records (0864c0, 189fb9, 384ad6) depart the store under
  run-defs v3 §7.1; their departure acts in `run-index.jsonl` name
  the records, their blob hashes, and the registration commit as
  `superseded_by_commit`. The legacy-index completion pass appended
  the legacy entry act for re-derivation [41] (folded census 172
  entries). Both gated publications were re-run over the final
  tree and passed the full gate, so the published bytes are the
  gated bytes.
- No standing, verdict or tally moved anywhere in the program: the
  eight claims entered at stage `created`, status `draft`, and the
  cascade's only ledger effect is their intake. No search was
  executed under Spec 116, and no candidate of any kind exists.

*This record was executed by an AI agent (Muse, via Muse) at the
direction of Tristen Pierson, per constitution sec. VI.*
