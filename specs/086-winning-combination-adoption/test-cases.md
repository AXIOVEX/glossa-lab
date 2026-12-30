# Spec 086 — Test Cases

Bundle completion, 2026-12-29: this file was the one core
file the Spec 132 change gate found missing in this
spec's bundle (the aee-claims.json validates as filed).
The test cases below name the verification routes that
already exist in the repository for this spec's claims —
the ledger gate (`tools/ledger/check_ledger_gate.py`,
classes V1–V12), the ledger validator
(`tools/ledger/validate_ledger.py`), the settling
canonical verifier, and the pytest files
`backend/tests/test_spec086_*.py`,
`backend/tests/test_settling_canonical.py`,
`backend/tests/test_settling_run_scoped.py`, and
`backend/tests/test_program_map_conformance.py`. No new
test is created by this file; it registers the cases the
existing routes execute.

## TC-086-01 — The ledger is the sole entry point (C086-1, C086-7, C086-8)

*Route:* the ledger gate's equivalence classes over the
published matrix and map; `test_spec086_matrix.py`,
`test_spec086_map.py`.
*Assertions:* every matrix cell and map element traces to
ledger entries by id; regeneration over an unchanged
ledger is byte-identical; a sampled non-empty cell names
its rule id and its cited entries carry the stored
relation.
*Pass condition:* gate reports no FAIL in the equivalence
classes; the named tests pass.

## TC-086-02 — Intake is schema-pinned, append-only, and fabricates nothing (C086-2, C086-3, C086-4, C086-5, C086-6)

*Route:* `validate_ledger.py`;
`test_spec086_ledger_intake.py`,
`test_spec086_ledger_migration.py`.
*Assertions:* every ledger line validates against the
schema; canonical fingerprints are unique and recompute;
corrections exist only as appended reclassification
entries (git history shows no modified ledger line for an
existing id outside a registered migration); a seeded
malformed entry is rejected by the validator.
*Pass condition:* validator PASS on the ledger of record;
the named tests pass.

## TC-086-03 — The gate guards the chain, including lossless regeneration (C086-10, C086-11, C086-12)

*Route:* `check_ledger_gate.py --all` and `--regen`, run
in CI as the ledger-gate job.
*Assertions:* `--all` reports no FAIL over classes V1–V12;
`--regen` regenerates, byte-compares, and classifies any
diff, and a seeded divergence is reported rather than
published over.
*Pass condition:* both modes exit 0 on the ledger of
record; a seeded divergence fails the gate (negative
control, exercised at the gate's own stage records).

## TC-086-04 — Settling is mechanical, labeled, and moves nothing (C086-13, C086-14, C086-15, C086-16)

*Route:* `test_settling_canonical.py` (the canonical
scenarios and the verify-canonicals reproduction),
`test_settling_run_scoped.py`, and the T405 run records.
*Assertions:* every canonical scenario reproduces from
its registration; a settling run creates only run
records (store diff shows no ledger, claim, or artifact
change attributable to it); a dual-reading comparison's
two run records carry identical input hashes.
*Pass condition:* verify-canonicals reproduces all
registered canonicals; the named tests pass.

## TC-086-05 — The map renders the generated data exactly, scoped (C086-17, C086-18, C086-19)

*Route:* `test_spec086_map.py`,
`test_program_map_conformance.py`.
*Assertions:* rendered counts and header values equal the
artifact values for the same selection; generated
artifacts carry as-of stamps; a workspace-scoped response
contains no out-of-scope element or relation.
*Pass condition:* the named tests pass.

## TC-086-06 — The adoption changes no verdict (C086-20)

*Route:* the migration comparison in
`test_spec086_ledger_migration.py` and the stage records.
*Assertions:* no claim's status, stage, or verdict differs
between its source of record before migration and its
ledger migration entry.
*Pass condition:* the named test passes; any difference
found is a migration defect, not an adjudication.
