# Spec 118 — Execution harness provenance (2026-12-05)

**Filed by:** program-wide audit 2026-12-05, Phase 2.

The execution harness for Spec 118's 2026-12-04 execution was
held only in its run directory on tower-compute,
`~/.syncyard/worktrees/glossa/spec118-run-2026-12-04/spec118_exec.py`,
and was not filed in this repository's `records/` at execution
time (the artefact gap named by the program-wide audit of
2026-12-05, Phase 1, Meroitic dependents leg).

With this landing the harness is filed at
`records/spec118_exec.py`, byte-identical to the run-directory
original:

- SHA-256: `8437b2d3a880e3aa4c8d94a80053f014af96e3a3e0418a96c5053e5600c24ab6`
- Lines: 356

The run directory's filed outputs (`preflight.json`,
`reconciliation.json`, `data-pins.json`, `KC1-STOP.txt`,
`run.log`) remain in the run directory; the reconciliation and
preflight outcome records of record are the repository records
filed 2026-12-04. This filing follows the pattern of the
Spec 120 audit, which filed its inventory builder into that
spec's records.

No standing or verdict changes.
