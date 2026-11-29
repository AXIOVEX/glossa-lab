# Spec 114 — Plan

Registration and execution under one commission
(spec.md §7); the execution landing is a separate
pull request from the registration landing.

1. **Package and assessment.** spec.md, claims.md,
   plan.md, tasks.md, test-cases.md authored;
   aee-claims.json built in the program's bundle
   form; AEE assessment run and filed
   (records/aee-assessment-2026-11-28.json).
2. **Package form and pin checks.** TC-114-01
   (package form), TC-114-02 (corpus pins), and
   TC-114-03 (ground-truth byte-identity) executed
   over the package before intake.
3. **Intake cascade.** The seven claims intaken
   through the sanctioned importer; the standing
   cascade executed in full (canonical verification,
   the T405 pair, pin refresh as a new
   re-derivation, generated layers regenerated,
   superseded generation departed, census pins from
   actuals, ledger gate over the final tree),
   recorded in records/registration-cascade-
   2026-11-28.md with the serialization on its face.
4. **Registration landing.** Pull request, CI green
   per job, merge, branch deleted, read-back
   verified, PROGRAM-STATE updated.
5. **Execution freeze.** The harness and verifier
   committed under records/ and hash-frozen in
   records/execution-freeze-2026-11-28.md before
   any computation under them.
6. **Fixture proofs and preflight.** The fixture
   proofs run and are filed; on their full pass the
   preflight runs once, is judged by the independent
   recomputation (TC-114-05), and its verdict is
   filed verbatim against the floors.
7. **Induction or closure.** Only on PASS IN FULL,
   the induction runs as registered and its outputs
   are filed; on any failure the study closes as
   filed. The close record and the PROGRAM-STATE
   update complete the execution landing.
