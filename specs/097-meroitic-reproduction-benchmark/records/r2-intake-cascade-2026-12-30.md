# Intake cascade record — Spec 097 study R-2 (2026-12-30)

Branch `r2-error-attribution-2026-12-30`, base main
`9a6f5fdb` (PR #952 merge). Registration commit `46c8b331`
(bundle, claims.md, test case); the cascade's runs name the
tree they executed on. Procedure of record: the Spec 133
ledger-growth cascade (2026-12-18) as instanced by Spec
102 Phase C2 (PR #939) and Spec 097 study R-1 (PR #952),
adapted to an existing spec's further-bundle registration.
Every figure is measured in this tree. Ledger-growth
cascade only; anchors unchanged, no reading, tier, or
standing moved.

Owner basis: the R-2 execution commission of 2026-12-30
(the owner's "Do all the items we can do now", 2026-12-30
07:45 EST), and the owner's plain-words approval to
process the cloned glossa-lab repo content on tower
(Glossa-Lab chat, 2026-12-30 09:09 EST).

## Intake and validation

- `tools/ledger/import_bundle.py --spec
  specs/097-meroitic-reproduction-benchmark --date
  2026-12-30`: **2 appended (C097-14, C097-15), 13 already
  canonical**, 15 propositions. Ledger **1,321 -> 1,323
  lines**; claims **1,268 -> 1,270** (bundle 1,247,
  extracted 23); annotation 31; reclassification 22.
- `tools/ledger/validate_ledger.py`: **PASS**, no errors.
  Falsifiers **1,261/1,270** (bundle 1,247/1,247,
  extracted 14/23; the 9 gaps are the pre-existing
  extracted ones). Does-not-establish 763/1,270.
- Canonical ledger SHA-256:
  `b2514fa1d3e77d583b0938f4e4d10e153f4127cf5609d6a9a60a72713b9e287a`
  (was `86203644a1d111882f79d48fe4d1f7e9fc6f8f020f542446c981594f37bcd00d`).
  Anchors raw SHA-256 unchanged:
  `58db9baf65cfd6ea076af862e70d5185e724283812874cd783212ddeb39abbd8`,
  586,289 bytes, 287 records.

## Canonicals, T405, materialization, Stage 4

- `verify-canonicals` BEFORE pin moves: **6/6 reproduce**,
  `expectations_changed: false`.
- T405 pair executed verbatim from the superseded records'
  `run.key.command`: incumbent
  `settling-20261230T140143Z-a06be9` (73 assigned, claims
  touched 1) and full-register
  `settling-20261230T140144Z-296dd6` (286 assigned, claims
  touched 1). Programmatic diff: each equals its
  superseded generation
  (`settling-20261230T130639Z-21cb03` /
  `settling-20261230T130640Z-e68014`) in every block except
  run and pins.
- Materialization `settling-20261230T140209Z-48cc2b`
  (73/286, H003 out of frame). `assignment-sets.json`
  25,111 bytes, SHA-256
  `812429249a699460c6871071721dbf6c570a74598a199fd3178cf57fb2f68c73`;
  the diff against the superseded materialization is
  exactly the producing run id.
- Stage 4 comparison re-filed at
  `specs/086-winning-combination-adoption/records/stage-4-dual-run-comparison.json`
  (tool output verbatim); diff exactly the ledger pin
  (`b2514fa1...`, 1,323 lines).

## Pin refresh, legacy, departures

- `settling-canonical.json` round-trip-verified (indent 1,
  raw UTF-8, trailing newline) before editing.
  `re_derivations[62]` appended (63 total),
  `expectations_changed: false`; `provenance.ledger` moved
  to the new pin in the same motion; anchors pin
  unchanged. File SHA-256
  `606d69b2f788556b8d9f844c87e9767fb1f750761391acb9e27249cb7f5b503c`.
  `verify-canonicals` after: **6/6 PASS**.
- Legacy index: dry run 1 act; real run **1 act appended**,
  folded census **262 entries**.
- The prior cascade's trio departed under run-defs v3
  section 7.1 via `glossa_lab.run_records.append_act`,
  then `git rm`; `superseded_by_commit` is the
  registration commit `46c8b331`. Run index 546 (main) ->
  **555 acts** (5 writer acts from the new runs, 1 legacy,
  3 departures).

| Run | Git blob | Blob SHA-256 |
|---|---|---|
| `settling-20261230T130639Z-21cb03` | `308f1633cd28` | `a059f7ab9ebb689b...` |
| `settling-20261230T130640Z-e68014` | `84fbd77de3da` | `94b1c93c4417611e...` |
| `settling-20261230T130657Z-da74b5` | `9f8f8741b003` | `0342bd2fc627a6e6...` |

## Regenerated layers and census pins

No taxonomy change (Spec 097 already stands in the
taxonomy). Generated in order, never hand-edited:

- Program map: **1,270 claims / 134 studies / 29 unjudged /
  1 judgment call** (the judgment call predates this
  cascade; it entered with the Spec 102 adjudications).
  `program-map.json` SHA-256
  `374047eb1a1e274911d7ac79ec556ac4b0b0b1c223de53ad09030f28ad51b71b`;
  finds `b132a80cb48dacd99ae269cde355f38a3ec684956caf0bd83f6277fd44a7551c`;
  HTML `26345f7f629fb04ac30887db89919d695ca774e033b9b83f45214b4bff36eb53`.
- Matrix: 1,270 rows; columns **660** (documents 332,
  anchors 287, research checks 31, studies 10 — the two
  new document columns are this study's design and
  results records); **1,799 cells** (supports 1,790,
  opposes 9, constrains 0). `matrix.json` 914,160 bytes,
  `b17becc3c5cd29e318126e7f65d598beccee534ce116a4f8e09d2025b4cbea86`;
  `matrix.md` 39,501 bytes,
  `bbd4cee9e26d480685079199133a09daadfd9a0789c5c50c66a72ec4d5a48c4a`.
- Evidence map: **1,930 elements / 1,799 edges**.
  `map-data.json` 6,340,266 bytes,
  `313d0285c44b641186b8d1760c6b7ddf7e77b0d531f1534f12ffc093c9073dbe`.
- Census pins updated from actuals in the five census
  test files (43 pin edits): claims 1,270; ledger lines
  1,323; falsifiers 1,261; bundle population 1,247; open
  class 1,248; draft status 1,246; no-stage-recorded 52;
  claims untouched by any run 1,269; elements 1,930;
  edges/cells 1,799; supports 1,790; columns 660;
  documents 332; T405 incumbent of record
  `settling-20261230T140143Z-a06be9` (two pins in
  `test_spec095_t403_dashboard.py`). The two e2e texts'
  comma-formatted census pins (`1,268` in
  `researcher-dashboard.spec.ts` and
  `system-graph.spec.ts`) were updated to `1,270` in this
  cascade commit itself, not in a later fix. No freeze or
  historical pin touched.

## Closing gates (this tree)

- Ledger gate `--all` **32 PASS / 0 FAIL / 1 NOT-RUN**
  (the NOT-RUN is the Indus ledger, "not this ledger");
  `--regen` **35 PASS / 0 FAIL / 0 NOT-RUN**.
- Generators `--check`: matrix MATCH, map MATCH, program
  map MATCH.
- Targeted tests: the five census files plus
  `test_settling_canonical.py` — **127 passed** on this
  tree.
- TC-097-R2-01 reproduction: re-running the filed script
  against the pinned custody workbook reproduces the
  filed figures and the six filed CSVs byte-for-byte
  (SHA-256 in `test-cases.md`).

No AEE engine assessment was run in this leg; the two
claims stand at draft / stage created, and no claim stage
was advanced.
