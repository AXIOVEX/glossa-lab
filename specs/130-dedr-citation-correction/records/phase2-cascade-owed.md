# Phase 2 cascade owed (exact, discovered 2026-12-10)

Not executed in phase 1. Refresh main first; parallel work may move pins.
Procedure of record: Spec 124 fifth-execution cascade record.

1. Claims intake only: `tools/ledger/import_bundle.py --spec specs/130-dedr-citation-correction --date <date>`; then `tools/ledger/validate_ledger.py`; canonical ledger hash in canonical form.
2. `run_settling.py verify-canonicals` before pin moves (canonical anchors changed, so expect honest non-reproduction/expectations_changed handling, never a bent gate). T405 pair re-executed verbatim from incumbent `run.key.command`; Stage 4 `specs/086-winning-combination-adoption/records/stage-4-dual-run-comparison.json`; materialization (`glossa-indus/ledger/assignment-sets.json`, incumbent 94 will change); `glossa-indus/ledger/settling-canonical.json` next re_derivation ([54] if still next) + provenance, serialization round-trip; departures in `glossa-indus/ledger/runs/run-index.jsonl` under run-defs 7.1 with blob hashes; `tools/ledger/build_legacy_index.py`.
3. Anchor schema: `specs/029-tao-claim-lifecycle/anchors-schema.json`, `annotate_phase_h_anchors.py`, `backend/tests/test_spec029_phase_h.py` (94/90H/4M, validation counts, byte-identical stripping pins) amended through governed act to 73/43H/30M, strict 73/pending 44/sa-chain 33/premise 113/no-record 24.
4. Canonical hash consumers: `glossa-indus/ledger/SETTLING-SEMANTICS.md`, `glossa-indus/map/map-data.json` (historical runs/claims not rewritten to chase hash).
5. Taxonomy `glossa-indus/map/program-map-taxonomy.json`; `tools/map/generate_program_map.py`; `tools/ledger/generate_matrix.py`; `tools/ledger/generate_map.py`.
6. Census pins from actuals: `backend/tests/test_program_map_conformance.py`, `test_spec086_map.py`, `test_spec086_ledger_gate.py`, `test_spec095_stage4_instantiation.py`, `test_spec095_t403_dashboard.py`, `frontend/e2e/researcher-dashboard.spec.ts`, `frontend/e2e/system-graph.spec.ts`, plus any strict-94 dashboard/foundation/signs tests found by Lane 2.
7. Regenerate `reports/foundation_check_report.json` from corpus venue (stale DEDR snapshot; do not hand-edit); anchor schema validator + foundation check.
8. `tools/ledger/check_ledger_gate.py` closing; Lane 2 full backend/boot/smoke; Lane 3 comprehensive backend + frontend Playwright alone + ledger/freeze/public + ruff. Actions billing-locked: PR states local-CI substitution, Actions re-run verification debt.
9. Separate owner acts: paper v15/venues, PR #919 disposition. Paper v14 untouched.
