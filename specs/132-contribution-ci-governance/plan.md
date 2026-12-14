# Spec 132 — Plan

1. Registration commit first: audit, spec, claims with falsifiers, test cases,
   AEE bundle. Local branch only; no GitHub write.
2. Ledger-growth cascade per the Spec 131 runbook over that registration
   commit if the machinery runs: `tools/ledger/import_bundle.py --spec
   specs/132-contribution-ci-governance --date 2026-12-14`, validate,
   verify-canonicals before pin moves, T405 pair verbatim from filed
   commands, materialization, Stage 4, next re-derivation and provenance,
   legacy index, departures naming the registration commit, taxonomy tail,
   regenerated program map/matrix/evidence map, census pins from actuals,
   closing ledger gates. If a step blocks, file the exact block; never fake a
   cascade or hand-edit a generated layer.
3. Implement the change gate, fixture tests, CI, CODEOWNERS, template, and
   CONTRIBUTING. Apache-2.0 going forward with preserved MIT history, CC BY/CC0 scopes, third-party licenses untouched; no DCO/CLA, sealed data, or unconsented contributor names.
4. Lane 1 targeted, Lane 2 full backend plus ledger gate, Lane 3 as feasible
   (backend, ledger all/regen, freeze, public checks, Playwright if the
   environment is ready), local only, exact counts reported. Export a patch;
   do not claim landed.
