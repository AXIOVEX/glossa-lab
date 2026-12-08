# Spec 129 — Registration record (2026-12-07)

## What was registered

Spec 129, Cross-Family Checks: the bidirectional
cross-check study commissioned by the owner in the
Glossa-Lab chat on 2026-12-07 (13:27 ET) as
workstream WS-7 of the afternoon commission of
2026-12-07, executed under the owner's clearance of
2026-12-07 18:31 ET for worktree execution on Specs
125, 126, 127, and 129 and the Spec 123 landings. It
registers three methods, each with two directions,
over the frozen objects of record: M-1, family →
Meroitic, over the R1 (NES) and R2 (Afroasiatic)
pools of record on the frozen 12-concept frame,
recomputing the per-concept hit maps under the frozen
Stage 4.2 machinery and reading an anchor-frame
concentration statistic against a hit-label
permutation null; M-2, Meroitic → family, over the 86
unquarantined comparative entries (9 anchors, 21 NES
languages), with a constraint-propagation verification
leg from the 40 frozen anchors and an entry-level
match statistic under the frozen `match()`, bound by
the registered asymmetry rule (the pool was built by
seeking comparanda, so coverage is supply, never
corroboration); and M-3, language ↔ context over the
335 development texts, with Spec 127's dependency
named and the corpus join artifacts consumed directly
under the registered fallback. Per-slot family priors
are derived mechanically from Spec 119's filed grid
(NES bound 3.0 expected detectable correspondences
over the frame; Afroasiatic bound 1.5) and fixed
before scoring. Every method is gated on conformance
preflights (PF-0 machinery reproduction of Spec 119's
gate values; PF-1 planted-signal controls; PF-2 the
propagation control; PF-3 the attribution control).
Disagreements between directions are filed as named
findings, never averaged away; no composite score
exists under the registration. Spec 119's bounds and
Spec 123's channel admissibility outcomes enter as
inputs and are not reopened.

## What the registration does not do

It does not move any standing. Spec 097 Stage 4.2's
verdict (UNDECIDABLE AT THIS POWER, R3 not displaced),
Spec 119's two answers, Spec 123's admissibility
outcomes, and Spec 118's and Spec 121's records all
stand exactly as filed. No candidate reading is
generated, nothing is scored, and no affiliation
verdict is available to this study under any outcome:
its readings are consistency statements at registered
bars, filed per family, per direction, per method.
The contact pool enters no scored population (wholly
quarantined under rule Q; no arms test is opened).
The sealed validation reserve, the 33 held-out texts,
and the 434 newly acquired sealed texts are untouched.

## Package

`specs/129-cross-family-checks/` — spec.md, claims.md
(C129-1..C129-7), plan.md, tasks.md (T001–T010),
test-cases.md (TC-129-01..TC-129-05), aee-claims.json,
records/ (tc129-checks.py, the AEE assessment, the
registration cascade record, this record,
history-ledger.md).

## Test cases at registration

All four registration test cases pass (payload exit 0
each), executed in the worktree of record over the
pinned custody objects:

- TC-129-01 — package form.
- TC-129-02 — object pin and quarantine reproduction:
  every §2 pin verifies; the freeze rule over the
  pinned lexicon returns exactly 40 anchors; the pools
  parse to 141 entries with 55 quarantine flags and 86
  unquarantined comparative entries over exactly the 9
  anchors abr, asr, ato, kdi, ked, l-, mlo, qo, st.
- TC-129-03 — prior derivation reproduction: the §3
  rule over the pinned Spec 119 grid returns exactly
  NES 3.0 and Afroasiatic 1.5.
- TC-129-04 — decision-point completeness: every
  registered decision point in the checks' decision
  table is pinned exactly once in spec.md.

## AEE assessment

Outcome **iterate**; 7 claims assessed; 31 failure
modes; all 7 claims draft-capped below the 0.70
confidence threshold. Filed byte-identical at
records/aee-assessment-2026-12-07.json, SHA-256
`4214aa0e47b3b99872d2facfb0cd1a12debec48adc1afd64e6f881c769fd4ba7`.
The engine's epistemic-ledger append refusal ("line
17: previous_hash mismatch") is the pre-existing
inconsistency also seen in the Spec 120, 123, 124,
and 128 cascades; the ledger file is unmodified and
the refusal is not the assessment's verdict. The
assessment ran through the shim invoking the same
installed `aee` package from the current `glossa-ci`
venv, as in the Spec 123 cascade; the adapter's
generated `.specify/` files were removed after the
assessment copy was filed, following Spec 128's
cascade practice.

## Dependency and merge order

Spec 127 has not landed at this registration; §7
names the dependency and takes the registered
join-artifacts fallback, and its readings will be
labelled join-fallback readings. PRs #905 (Spec 124
registration) and #908 (Spec 123 execution) stand
ahead of this registration in merge order; the
cascade of record is executed over origin/main at
`cda65e2b` (the Spec 128 execution landing), and any
refresh required by those merges landing first is
recorded in the cascade record.
