# History ledger — Spec 129

## 2026-12-07 — Registration

Spec 129 (Cross-Family Checks) registered under WS-7 of the
commission of 2026-12-07 (afternoon), under the owner's clearance of
2026-12-07 18:31 ET. Package at `specs/129-cross-family-checks/`:
spec.md, claims.md (C129-1..C129-7), plan.md, tasks.md (T001–T010),
test-cases.md (TC-129-01..TC-129-05), aee-claims.json, records/.

Design in one paragraph: bidirectional cross-checks between the two
candidate families (Northern East Sudanic, Afroasiatic) and Meroitic
over the 40 frozen anchors and the registered pools, with the
context channel consumed under the Spec 127 fallback. Per-slot
family priors are derived mechanically from Spec 119's filed grid
and fixed before scoring (NES bound 3.0 expected detectable
correspondences over the 12-concept frame; Afroasiatic bound 1.5;
uniform per-slot distribution). M-1 (family → Meroitic) recomputes
the per-concept hit maps on the R1/R2 pools under the frozen Stage
4.2 machinery and reads an anchor-frame concentration statistic
against a hit-label permutation null. M-2 (Meroitic → family) runs
over the 86 unquarantined comparative entries: a constraint-
propagation verification leg from the frozen anchors and an
entry-level match statistic under the frozen match(), bound by the
asymmetry rule (coverage is supply, never corroboration; apedemk
and kdite carried as uncovered-by-unquarantined-supply). M-3
(language ↔ context) attributes the 40 anchors over the 335
development texts under the longest-prefix rule of record and reads
class and stratum dominant-share statistics in both directions
against anchor-label permutation nulls. Quarantine rule Q in force
(55 of 141 pool entries quarantined; the contact pool enters no
scored population). Every method is gated on its conformance
preflight (PF-0..PF-3). Disagreements between directions are filed
as named findings (D-129-n), never averaged away; no composite
score exists. Spec 119's bounds and Spec 123's admissibility
outcomes are inputs, never reopened (rule N; KC-7). Kill criteria
KC-1..KC-7 registered.

Registration test cases TC-129-01..04 all PASS. AEE assessment:
iterate, 7 claims, 31 failure modes, all draft-capped below 0.70.

Ledger and cascade figures are filed in the registration cascade
record (records/registration-cascade-2026-12-07.md). Execution
follows as T008–T010 under a follow-up branch off the merged
registration.
