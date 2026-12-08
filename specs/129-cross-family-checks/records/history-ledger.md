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

Execution (2026-12-07, records/execution-2026-12-07.py, results at
records/execution-results-2026-12-07.json; TC-129-05 reproduction
byte-identical): PF-0 PASS (Spec 119 gate values reproduced
exactly). M-1 CLOSED as design finding F-129-1: PF-1 unsatisfiable
as registered (planted statistic 2.5 equals its attainable maximum
and the null 99th percentile at S = 6, B = 999; TH-2 requires
strict exceedance); no scoreable output. M-2 EXECUTED: leg 1 filed
20 propagation violations of 86 entries (abr 16 PERSON-vs-MAN,
qo 4 THIS-unexpected; asr 6 adjacent-supply); leg 2 match rate
0.1163 (10/86; ato 9, st 1), TH-2 not passed, recorded as supply
and match facts under the asymmetry rule; register D-129-1..8
(supply asymmetry; absence against prior mass for abr, asr, kdi,
ked, l-, mlo, qo). M-3 CLOSED as design finding F-129-2: PF-3
planted recovery failed on exactly 1 of 40 anchors (at; the gold
entry for ant carries the variant "at", a cross-anchor tie under
the registered rule); longest-form and negative-control legs
passed; no scoreable output. No claims intake at execution, as
registered. No bar moved; quarantine and seal intact throughout.
