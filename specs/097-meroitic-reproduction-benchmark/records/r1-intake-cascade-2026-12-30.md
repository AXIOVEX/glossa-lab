# Intake cascade record — Spec 097 study R-1 (2026-12-30)

Branch `r1-rem1003-benchmark-2026-12-30` on PR #952, base main
`b32f28fa` (PR #950 merge). Registration commit `103896df`
(bundle, claims.md, test case); the cascade's runs name the
tree they executed on. Procedure of record: the Spec 133
ledger-growth cascade (2026-12-18) as instanced by Spec 102
Phase C2 (PR #939), adapted to an existing spec's
further-bundle registration. Every figure is measured in this
tree. Ledger-growth cascade only; anchors unchanged, no
reading, tier, or standing moved.

Owner basis: the R-1 execution commission of 2026-12-30.

## Intake and validation

- `tools/ledger/import_bundle.py --spec
  specs/097-meroitic-reproduction-benchmark --date 2026-12-30`:
  **2 appended (C097-12, C097-13), 11 already canonical**, 13
  propositions. Ledger **1,319 -> 1,321 lines**; claims
  **1,266 -> 1,268** (bundle 1,245, extracted 23); annotation
  31; reclassification 22.
- `tools/ledger/validate_ledger.py`: **PASS**, no errors.
  Falsifiers **1,259/1,268** (bundle 1,245/1,245, extracted
  14/23; the 9 gaps are the pre-existing extracted ones).
  Does-not-establish 761/1,268.
- Canonical ledger SHA-256: `86203644a1d111882f79d48fe4d1f7e9fc6f8f020f542446c981594f37bcd00d`
  (was `4e6acc445f795156db1455a525ff494b819c952b8a0324ea8b17cbe90804219a`).
  Anchors raw SHA-256 unchanged:
  `58db9baf65cfd6ea076af862e70d5185e724283812874cd783212ddeb39abbd8`,
  586,289 bytes, 287 records.

## Canonicals, T405, materialization, Stage 4

- `verify-canonicals` BEFORE pin moves: **6/6 reproduce**,
  `expectations_changed: false`.
- T405 pair executed verbatim from the superseded records'
  `run.key.command`: incumbent
  `settling-20261230T130639Z-21cb03` (73 assigned, claims
  touched 1) and full-register
  `settling-20261230T130640Z-e68014` (286 assigned, claims
  touched 1). Programmatic diff: each equals its superseded
  generation (`settling-20261230T032727Z-9ba0a0` /
  `settling-20261230T032727Z-4b16fe`) in every block except
  run and pins.
- Materialization `settling-20261230T130657Z-da74b5`
  (73/286, H003 out of frame). `assignment-sets.json` 25,111
  bytes, SHA-256
  `59a6a202f00b53ef71d68748deea49d40ec0b24dced3e4ae605f143e8e76f222`;
  the diff against the superseded materialization is exactly
  the producing run id.
- Stage 4 comparison re-filed at
  `specs/086-winning-combination-adoption/records/stage-4-dual-run-comparison.json`
  (tool output verbatim); diff exactly the ledger pin
  (`86203644...`, 1,321 lines).

## Pin refresh, legacy, departures

- `settling-canonical.json` round-trip-verified (indent 1,
  raw UTF-8, trailing newline) before editing.
  `re_derivations[61]` appended (62 total),
  `expectations_changed: false`; `provenance.ledger` moved
  to the new pin in the same motion; anchors pin unchanged.
  File SHA-256
  `f78800133bde98935ac5411986cda346380a2e5329804f93237c2fde5fe86191`.
  `verify-canonicals` after: **6/6 PASS**.
- Legacy index: dry run 1 act; real run **1 act appended**,
  folded census **258 entries**.
- The prior cascade's trio departed under run-defs v3
  section 7.1 via `glossa_lab.run_records.append_act`, then
  `git rm`; `superseded_by_commit` is the registration commit
  `103896df`. Run index 537 (main) -> **546 acts** (5 writer
  acts from the new runs, 1 legacy, 3 departures).

| Run | Git blob | Blob SHA-256 |
|---|---|---|
| `settling-20261230T032727Z-9ba0a0` | `26976fe1f282` | `2d8492c3cbe09e25...` |
| `settling-20261230T032727Z-4b16fe` | `57512733f6c5` | `967207f6afb3aad1...` |
| `settling-20261230T032732Z-061cb5` | `54a1c97b9ca7` | `a5355c3f1e2398ae...` |

## Regenerated layers and census pins

No taxonomy change (Spec 097 already stands in the taxonomy).
Generated in order, never hand-edited:

- Program map: **1,268 claims / 134 studies / 29 unjudged /
  1 judgment call** (the judgment call predates this cascade;
  it entered with the Spec 102 adjudications). `program-map.json`
  SHA-256 `dfc453c0f3fb4659b6f807136cab2d977889516bbb4f90a04701e6ae0f5f8180`;
  finds `5bf1d5dc6ebc8e530e8d12505a4853a75c61c275bab53f1176897a692dd4cf6b`;
  HTML `32bfcd43fba6788e41321c155b69c46f1bab854d0e0e3058c5d466365981137f`.
- Matrix: 1,268 rows; columns **658** (documents 330, anchors
  287, research checks 31, studies 10); **1,795 cells**
  (supports 1,786, opposes 9, constrains 0). `matrix.json`
  912,351 bytes, `56aa45220370da2cf74316d22a28c938dd37c0d34282f2bb73617e2bdf9d8dc3`;
  `matrix.md` 39,360 bytes,
  `ea118202a9a465bb4093bd2967b86742bf9a773a6dc65609051388a16065a615`.
- Evidence map: **1,926 elements / 1,795 edges**.
  `map-data.json` 6,329,221 bytes,
  `fe51d8111d4f9b30dbc3ea89d3c48d627a6034dfaa5316b5a9fa1bb56d4ae4f6`.
- Census pins updated from actuals in the five census test
  files (40 pin edits): claims 1,268; ledger lines 1,321;
  falsifiers 1,259; bundle population 1,245; open class 1,246;
  draft status 1,244; elements 1,926; edges/cells 1,795;
  supports 1,786; columns 658; documents 330; claims
  untouched by any run 1,267; no-stage-recorded 50; T405
  incumbent of record `settling-20261230T130639Z-21cb03`. The
  two e2e texts each carried one comma-formatted census pin
  (`1,266` claims in `researcher-dashboard.spec.ts` and
  `system-graph.spec.ts`), updated to `1,268` in the cascade
  fix commit after the first hosted Playwright run named
  them; an earlier draft of this record said the e2e texts
  were untouched, which was wrong (the first grep missed the
  comma form) and is corrected here. No freeze or historical
  pin touched.

## Closing gates (this tree)

- Ledger gate `--all` **32 PASS / 0 FAIL / 1 NOT-RUN** (the
  NOT-RUN is the Indus ledger, "not this ledger"); `--regen`
  **35 PASS / 0 FAIL / 0 NOT-RUN**.
- Generators `--check`: matrix MATCH, map MATCH, program map
  MATCH.
- Targeted tests: the five census files plus
  `test_settling_canonical.py` — **127 passed** on this tree.
- TC-097-R1-01 reproduction: re-running the filed script
  against the pinned custody files reproduces the filed
  alignment CSV byte-for-byte (SHA-256
  `1b42a2f5c7563c1718429fe6a96882924ec8e95204fc4674b01ae35fa72da50a`).

No AEE engine assessment was run in this leg; the two claims
stand at draft / stage created, and no claim stage was
advanced.
