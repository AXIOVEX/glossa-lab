# Spec 122 — Registration (2026-12-04)

This record files the registration of Spec 122, the
Eteocypriot 224-Record Stratification (RT-E2): per-row
script and language verdicts over the HF package's
Tier A rows, the Androkles name-bearing adjudication
(E-9), and the Spec 101 §2 correction note. It
registers the study and executes no part of the pass:
at registration, no row is classified, no count is
computed, and nothing is adjudicated. No standing,
verdict, dataset field, or tally in any program is
moved by this registration, and the published
Hugging Face dataset is not modified.

## 1. The commission

The owner, Tristen Pierson, commissioned this work on
2026-12-04 at 23:42 ET (Glossa-Lab commission leg 5,
RT-E2), answering census §12 entry RT-E2 and red team
findings E-4, E-9 and E-11 of 2026-12-04, and ROLLING
FORWARD PLAN Phase 4 item 1. Spec number: **122** —
the package was authored 2026-12-04 and its claims
(C122-1..C122-7) were intaken in the interleaved
Spec 119 cascade build of 2026-12-04/05 on the
unmerged `spec-119-registration` branch; that intake
never landed on main, and this registration is the
landing of record, re-executed over main as it stands
(6387db60, the Spec 120 cascade build, ledger 1,225
lines / 1,175 claims). Owner clearance for this
landing, given in the Glossa-Lab chat on 2026-12-05
21:18 ET: "Go ahead: run git work in the preserved
leg clones, Spec 122 registration first
(recommended)".

## 2. What is registered

- **The objects and pins** (spec.md §2): the 224
  Tier A rows of the Eteocypriot package
  (`data/witnesses-dev.jsonl`, 78 rows, SHA-256
  `2cfe5caa97ede56d9c67573e4d92f4c4d4a56d58e514f9c27aecc692f206b9bb`,
  split pin `9a4988e1…`; `data/witnesses-generation.jsonl`,
  146 rows, SHA-256
  `028a6fca55b9f8b1c2fdfe58b02dee3164561670250850c11d5571601a3315a9`,
  split pin `c31fde53…`); 137 witness rows and 87
  context rows; the per-row custody dossiers as the
  evidence of record; Perna 2015's delimitation as
  the delimitation of record; and the executed
  Androkles intake record of 2026-11-22 as the E-9
  evidence of record.
- **The fields and rule table** (spec.md §3–§4):
  four independent per-row fields (script, language
  class, ICS/IG XV number where one exists, Perna
  delimitation membership), the ten-rule table, and
  the mechanical stratum rule producing the (a)/(b)/(c)
  counts in records as the named unit, under the
  undetermined discipline of KC-1.
- **The consequence map** (spec.md §5): the honest
  count statement replacing the package's blanket
  `language: eteocypriot` form; the dataset
  correction carried as an owner-gated proposal only.
- **The E-9 adjudication and the Spec 101 §2
  correction note** (spec.md §6), filed by the
  execution landing from the intake evidence.
- **Kill criteria** KC-1..KC-4 (spec.md §7).

## 3. Verification at registration

- TC-122-01 (package form): PASS (payload exit 0).
- TC-122-02 (package pin reproduction, over the
  staged package copy in the Spec 122 run directory
  on tower-compute): PASS (payload exit 0) — both
  file hashes, both split pins, the 224-row census
  (137 witness / 87 context; venues Met 78, Commons
  112, Cleveland 34) reproduce.
- TC-122-03 (fields and rule-table form): PASS.
- TC-122-04 (consequence and non-interference form):
  PASS.
- AEE assessment (engine `aee`, adapter run_aee.py,
  phase after_plan, over the spec's aee-claims.json):
  outcome **iterate** — 7 claims assessed, 30 failure
  modes, all seven claims draft-capped below the
  0.70 confidence threshold; filed at
  `records/aee-assessment-2026-12-04.json`,
  byte-identical to the generated assessment of
  2026-12-05T045335Z, whose generated files are
  carried in this package under `.specify/`. The
  adapter wrapper exited 2 on its epistemic-ledger
  append (the pre-existing ledger inconsistency at
  its line 17, as in the Spec 119 cascade); the
  wrapper's exit is not the assessment's verdict.

## 4. Execution order

Registration landing first (this PR, with the full
registration cascade filed at
records/registration-cascade-2026-12-04.md).
Execution landing second (task T009), in a follow-up
PR off the merged registration, exactly as spec.md
registers. The claims (C122-1..C122-7) stand at stage
`created`, status `draft`. Spec 101's successor
execution (RT-E7) is owner-gated and is not part of
this study.

*Filed by an AI agent (Muse, via Muse) at the
direction of Tristen Pierson, per constitution sec. VI.*
