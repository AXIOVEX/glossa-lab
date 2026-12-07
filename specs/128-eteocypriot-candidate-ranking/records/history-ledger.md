# History ledger — Spec 128

## 2026-12-07 — Registration

Spec 128 (Eteocypriot Candidate Ranking) registered under WS-6 of the
commission of 2026-12-07 (afternoon). Package at
`specs/128-eteocypriot-candidate-ranking/`: spec.md, claims.md
(C128-1..C128-7), plan.md, tasks.md (T001–T009), test-cases.md
(TC-128-01..TC-128-04), aee-claims.json, records/.

Design in one paragraph: over the frozen Eteocypriot corpus (version
1.2.0, SHA-256
`130f5d3a7a3a0ca1b4f6e52be4730f1aee27f5b830b83e1461583e334a44aff8`),
the §3 derivation yields exactly one scoreable text, ICS 196 (9
segments, lengths [2, 3, 12, 6, 10, 7, 7, 2, 5], 54 signs). Part B is
the conformance preflight at the frozen profile (20 true isolate
corpora, 20 false-positive controls; PASS iff median morpheme-boundary
F1 ≥ 0.80 AND min true fit strictly greater than max FP fit; the
admission line is the min true-replicate penalized fit). Part C runs
only on a passed preflight: 10 runs × 8 restarts under Spec 116's F1
statistic and search profile; the candidate set is the restart-best
candidates ranked by penalized fit with margins and full generation
provenance. Outcome A admits candidates as generator output only;
Outcome B files NO ADMITTED CANDIDATE AT THIS FREEZE and "Too Thin to
Test" stands, with gaps G-1 (Androkles sign streams) and G-2
(unsealing / new material) named. Kill criteria KC-1..KC-5 registered;
KC-2 closes the spec at a failed preflight with the identifiability
bound; KC-3 voids the execution on any seal breach.

Registration test cases TC-128-01..04 all PASS. AEE assessment:
iterate, 7 claims, 31 failure modes, all draft-capped below 0.70.

Ledger: 1,246 → 1,253 lines; 1,196 → 1,203 claims; canonical SHA-256
`6ba09ea9…` → `128ad99dff277e9cc70e6e59ad927a4fcef8bcca544a990dce1a11e154b8a882`.
Settling canonical pin refreshed at re_derivations[48]; the T405 pair
and materialization re-executed over the grown ledger with result
blocks equal to the superseded generation in every block except run
and pins; assignment sets unchanged (incumbent 94, full-register 286,
H003 out of frame). The superseded generation departed the run store
under run-defs v3 §7.1. Program map: 1,203 claims · 125 studies · 29
unjudged · 0 judgment calls. Evidence map: 1,852 elements, 1,726
edges; falsifier census 1,194 of 1,203.

Registration commit: `b00a69caebd16df78ad3e5dae95b7b328065a73c`.
Local gates over the final registration tree: census 114 passed / 0
failed; full backend suite (CI invocation) 3,114 passed / 0 failed /
30 skipped / 1 deselected; closing ledger gate as recorded in the
cascade record. Execution follows as T009 under a follow-up branch
off the merged registration.

## 2026-12-07 — Execution (T009): preflight PASS, Outcome B

Executed exactly as registered (spec.md §§3, 5, 6, 7) in the
follow-up worktree off the merged registration; harness
`harness/s128.py` (SHA-256
`7fc3ed9e20b8520560100a3b07895f4c5abf3508a2526666cd8145e5b0ec3338`).
Raw outputs: `records/execution-2026-12-07/`
(`preflight-replicates.json`, `preflight-verdict.json`,
`ranked-candidates.json`); outcome record:
`records/execution-outcome-2026-12-07.md`.

Gates before search: corpus pin verified (KC-1); the §3 derivation
under the sealed-field guard yields exactly the 9 segments / 54
signs with no sealed-field read (KC-3 silent); the §5.1 sign
inventory measures 38 types. Harness conformance: the per-restart
annealer reproduces Spec 116's `search_f1` exactly on two corpora at
their registered seeds (fits identical to full precision, boundaries
identical).

Preflight (Part B): **PASS**. Median morpheme-boundary F1 over the
20 true replicates **0.9210** (bar 0.80; per-replicate range 0.6286
to 1.0000); minimum true fit **−21.4107** strictly exceeds the
maximum false-positive fit **−33.0247** (separation margin +11.6140
nats). Admission line filed: **−21.4107**.

Ranking run (Part C): 10 runs × 8 restarts; the 80 restart-best
slots collapse to **2 distinct candidates** — rank 1 at fit
−43.0469 (79 of 80 provenances; margin to next 1.2176; margin to the
admission line −21.6362) and rank 2 at −44.2645 (1 provenance;
margin to the line −22.8538). Anchor diagnostic (reported, never
scored): both candidates split segments 4 and 5 after the initial
*a*, leaving the remainder of each anchored segment whole.

**Outcome B — NO ADMITTED CANDIDATE AT THIS FREEZE.** The frozen
study's "Too Thin to Test" verdict stands; gaps G-1 (Androkles sign
streams) and G-2 (unsealing / new material) named on the outcome
record. Kill criteria: KC-1, KC-3, KC-4 silent; KC-2 not engaged;
KC-5 observed. The study is CLOSED under §8. No standing, verdict,
anchor, or tally in any program moved.
