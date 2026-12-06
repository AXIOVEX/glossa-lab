# Spec 123 — Registration (2026-12-06)

This record files the registration of Spec 123, the
Meroitic Gloss-Induction Successor Benchmark (RT-M3):
the two-stage expressibility audit and blind recovery
benchmark over the frozen gold inventory, with the
Part V constraint-based arms test as candidate
architecture. It registers the study and executes no
part of either stage: at registration, nothing is
adjudicated, no candidate is generated, and nothing is
scored. No standing, verdict, anchor, or tally in any
program is moved by this registration, and no paper is
changed.

## 1. The commission

The rolling forward plan's Phase 2 item 3 (RT-M3)
directs this registration: the expressibility audit
design, then the successor registration, landed through
the spec flow with the two-stage preflight, the
source-quarantine rule, the channel-attribution rule,
and the LLM-contamination rule built in, per-anchor
comparandum sourcing and a detection-rate exhibit on
known correspondences as registration requirements.
Spec 121 landed the Stage A design and its first
execution (2026-12-04) as a records-only landing; its
history ledger states the successor registration
follows as its own landing. This is that landing. The
inputs were built under the owner's commission of
2026-12-06 (Glossa-Lab chat, 2026-12-06 04:42 ET): the
RT-M4 comparanda pools and the RT-M1 full corpus join,
both closed 2026-12-06 with their records filed.
Spec number: **123**, the next free number on main
(Specs 119–122 landed; no C123 claim exists in the
ledger at this registration's baseline, 1,239 lines /
1,189 claims, SHA-256 `7a75932e…`).

## 2. What is registered

- **The objects and pins** (spec.md §2): the 40-item
  gold inventory of record over the gold lexicon at
  its post-audit pin (`1215f194…4055`); Spec 121's
  Stage A audit of record as the measured baseline
  (CL 8, CT 14, PR 14, AR 13, ST 21; 35 of 40 anchors
  with a channel present; direct-lookup flags 40 of
  40); the RT-M4 pools at their pins (contact
  `958c8c5d…`, comparative `bb88c9ec…`, coverage
  `06411aa0…`, SOURCES `64bc753a…`), carrying CT
  coverage 19 of 21 with apedemk and qore
  CT-uncovered-by-form, CL coverage 10 of 10, and
  quarantine flags on 55 of 141 entries; and the
  RT-M1 joined corpus (18,612 of 18,612 page units;
  651 REM keys; 434 candidate-new texts in the NEWLY
  ACQUIRED SEALED partition).
- **Stage A** (spec.md §3): independent adjudication
  re-measuring coverage C and pool ambiguity per
  channel over the frozen supplies, direct-lookup
  flags, the genre/stratum adjudication of the 434
  sealed texts as Stage A scope (metadata work; the
  seal preserved), and the eligible-set freeze.
- **Stage B** (spec.md §4): the blind recovery
  benchmark over the frozen eligible set, generation
  and scoring separated, deterministic extraction and
  ranking over whitelisted records only, verdicts
  read against the Spec 118 null conventions.
- **The four governing rules** (spec.md §5): rule Q
  (source quarantine), rule A (channel attribution),
  rule L (LLM contamination), rule D (direct-lookup
  exclusion).
- **The exhibit and arms test** (spec.md §6): the
  detection-rate exhibit per channel over known
  correspondences, apedemk and qore carried as
  CT-uncovered-by-form; the Part V constraint-based
  arms test as candidate architecture, adoption only
  under TH-4.
- **Thresholds TH-1..TH-6** (spec.md §7), registration
  decisions set at drafting from the record and
  flagged for the owner in the landing report.
- **Kill criteria** KC-1..KC-6 (spec.md §10).

## 3. Verification at registration

- TC-123-01 (package form): PASS (payload exit 0).
- TC-123-02 (object pin reproduction, over the custody
  objects on tower-compute): PASS (payload exit 0) —
  the freeze rule over the pinned lexicon returns
  exactly 40 anchors; the four pool pins reproduce
  with 141 entries and 55 quarantine flags; the join's
  texts-full.csv matches its pin and join-summary.json
  reproduces 651 keys, 434 CANDIDATE_NEW_SEALED, and
  18,612 page units.
- TC-123-03 (stage and rule form): PASS.
- TC-123-04 (consequence and non-interference form):
  PASS.
- AEE assessment (engine `aee`, adapter run_aee.py,
  phase after_plan, over the spec's aee-claims.json):
  outcome **iterate** — 7 claims assessed, 32 failure
  modes, all seven claims draft-capped below the 0.70
  confidence threshold; filed at
  `records/aee-assessment-2026-12-06.json`,
  byte-identical to the generated assessment
  (2026-12-06T120747Z), whose generated files are
  carried in this package under `.specify/`. The
  adapter wrapper exited 2: the engine's assessment
  completed and filed, but its append to the AEE
  epistemic ledger was refused on the pre-existing
  inconsistency in that ledger (the file is unmodified
  by this cascade, and no spec-local epistemic-ledger
  files are carried). The wrapper's exit is not the
  assessment's verdict. (The tower's `aee` launcher
  carries a stale interpreter path from a retired venv
  location; the assessment was run through a shim
  invoking the same installed `aee` package from the
  current venv, with no package content altered.)

## 4. Execution order

Registration landing first (this PR, with the full
registration cascade filed at
records/registration-cascade-2026-12-06.md). Stage A
execution landing second (task T009) and Stage B
execution landing third (task T010), each in a
follow-up PR off the merged prior landing, exactly as
spec.md registers. The claims (C123-1..C123-7) stand
at stage `created`, status `draft`.

*Filed by an AI agent (Muse, via Muse) at the
direction of Tristen Pierson, per constitution sec. VI.*
