# Spec 129 — Plan

**Commission.** The owner's commission of 2026-12-07
(Glossa-Lab chat, 13:27 ET: "Do all of these. And
also cross language and context checks under similar
families"), executed as workstream WS-7 of the
afternoon commission of 2026-12-07, under the owner's
clearance of 2026-12-07 18:31 ET for worktree
execution on Specs 125, 126, 127, and 129 and the
Spec 123 landings. The design carries the owner's
theory of 2026-12-03 (context as a scoring channel,
constraint propagation, per-slot family priors,
bidirectional cross-checks, circularity guards) into
a registered study. No number in this registration
comes from any external proposal: the priors derive
mechanically from Spec 119's filed grid by the rule
of spec.md §3, and the null conventions (label
permutation, 99th percentile at B = 999, Δ ≥ 0.05)
are the program's frozen Spec 118/123 conventions,
carried unchanged.

**Shape.** One study, two landings.

*Registration landing (this PR):*

1. **The package** (spec.md, claims.md, plan.md,
   tasks.md, test-cases.md, aee-claims.json): the
   two candidate families and their supply as filed
   (the NES comparative pool; the Afroasiatic R2 pool
   of record; the asymmetry stated on the face), the
   per-slot priors derived from Spec 119's grid, the
   three methods with their two directions each, the
   four governing rules (Q, A, L, B) plus rule N,
   the preflights PF-0..PF-3, thresholds TH-1..TH-6,
   and kill criteria KC-1..KC-7.
2. **The registration test cases** TC-129-01..04
   executed over the package and the pinned custody
   objects (records/tc129-checks.py): package form;
   pin and quarantine-state reproduction; prior
   re-derivation from the pinned grid; decision-point
   completeness against the spec's own decision table.
3. **The AEE after-plan assessment** over the seven
   claims, filed at records/aee-assessment-2026-12-07.json.
4. **The claims intake and the T405 registration
   cascade** (procedure of record: Spec 113's cascade
   record; most recent executions: Specs 124 and 128):
   intake of C129-1..C129-7, ledger validation,
   canonical verification, the T405 pair and
   materialization re-executed, the pin refreshed,
   the regenerated layers (program map, matrix,
   evidence map), census pins updated from the
   regenerated actuals, the local gates (census files,
   full backend suite, closing ledger gate), and the
   cascade record filed with every figure measured in
   the tree.

*Execution landing (follow-up PR):*

5. **The preflights** PF-0..PF-3 run first and filed;
   a method whose preflight fails files its design
   finding and stops.
6. **The three methods** exactly as registered:
   M-1 per family (hit-map exhibit, concentration
   statistic, prior-consistency reading); M-2 (the
   propagation verification, the entry-level match
   statistic, the per-anchor and per-language
   profiles, the asymmetry rule binding the wording);
   M-3 per direction (attribution, class and stratum
   statistics, the registered predictions read as
   filed). The disagreement register collects every
   D-129-n in encounter order.
7. **The outcome record** with every reading and
   finding on its face, TC-129-05 (execution
   reproduction) executed, the history-ledger entry
   completed, and the landing under the same CI
   discipline as the registration.

**Dependency.** Spec 127 (the context channel) is
executed in parallel and has not landed at this
registration. As the commission's dependency ruling
provides, §7 names the dependency and consumes the
corpus join artifacts directly under the registered
fallback; its readings are labelled join-fallback
readings. Nothing in this plan waits for Spec 127.

**Merge order.** PRs #905 (Spec 124 registration) and
#908 (Spec 123 execution) stand ahead of this
registration in merge order. The cascade is executed
over origin/main as it stands at cascade time; if
either lands first and moves the ledger, the cascade
is refreshed over the new base before this PR merges,
and the refresh is recorded in the cascade record.
