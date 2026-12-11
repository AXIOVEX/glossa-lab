# Spec 130 freeze amendments (2026-12-10)

Authority: the owner rulings of 2026-12-10 to correct the canonical
live anchors register delete-only, revoke tiers earned solely through
defective DEDR gates, recompute strict membership in one act, and pay
the pin cascade. Canonical act:
`specs/130-dedr-citation-correction/records/canonical-act.json`.
Cascade record:
`specs/130-dedr-citation-correction/records/registration-cascade-2026-12-10.md`.

## Rule applied to every file below

- No `freeze.json` was regenerated or edited. No freeze definition,
  digest, source set, input pin, result, or historical assertion was
  changed.
- Freeze-time anchors bytes remain
  `df0cf620a0d66b71d778300b93a91d96b2f30f23580088e6086592b32d34f569`
  (570,344 bytes, strict 94) in git history at base
  `94fb49d0636121e4c2f3c72c0f0694195fab42d4`, and each test keeps that
  pin where it asserts the freeze definition.
- Only assertions about the LIVE register move, to
  `58db9baf65cfd6ea076af862e70d5185e724283812874cd783212ddeb39abbd8`
  (586,289 bytes, 287 records, strict 73 = 43 HIGH / 30 MEDIUM),
  under a named `SPEC130_ANCHORS_SHA256` supersession comment pointing
  here.
- Each amended freeze test is itself a frozen source, so its
  `verify_freeze(record, REPO)` expectation is exactly one named drift:
  `frozen source changed: backend/tests/test_specNNN_freeze.py`.
  Any second drift still fails. This is the Spec 029 named-drift
  precedent; no gate was bent and no freeze was re-frozen.
- None of these specs' `freeze.json` source sets lists
  `backend/reports/INDUS_FINAL_ANCHORS.json`; that was verified before
  editing.

## Amended freeze specs and tests (29)

| Spec | Test | Live change beyond hash/drift |
|---|---|---|
| 033-sa-free-language-comparison | `test_spec033_freeze.py` | live strict 94 -> 73 |
| 041-site-local-label-period-mapping | `test_spec041_freeze.py` | none |
| 042-arm-b-object-type-split | `test_spec042_freeze.py` | none |
| 044-fish-sign-coastal-residue | `test_spec044_freeze.py` | none |
| 047-roif-ledger-distribution | `test_spec047_freeze.py` | none |
| 048-parpola-fish-family-profiles | `test_spec048_freeze.py` | live strict 94 -> 73 |
| 051-roif-arrow-sign | `test_spec051_freeze.py` | none |
| 053-yadav-zipf-controls | `test_spec053_freeze.py` | live strict 94 -> 73 |
| 054-yadav-opening-closing | `test_spec054_freeze.py` | none |
| 055-sign900-numeral | `test_spec055_freeze.py` | none |
| 056-sign821-recovery | `test_spec056_freeze.py` | none |
| 057-five-sources-heading | `test_spec057_freeze.py` | none |
| 058-transcription-disagreement-mechanism | `test_spec058_freeze.py` | PINS loop substitutes Spec 130 hash for ANCHORS only |
| 059-f1-object-join | `test_spec059_freeze.py` | none |
| 060-f2-margin-curve | `test_spec060_freeze.py` | none |
| 061-arm-a-precision | `test_spec061_freeze.py` | none |
| 062-arm-a-precision-calibration-repair | `test_spec062_freeze.py` | none |
| 063-sign821-identification-successor | `test_spec063_freeze.py` | none |
| 065-s1-s5-heading-successor | `test_spec065_freeze.py` | PINS loop substitutes Spec 130 hash for ANCHORS only |
| 067-f1-enlarged-join | `test_spec067_freeze.py` | none |
| 068-yadav-zipf-controls-successor | `test_spec068_freeze.py` | LIVE_PINS anchors hash; live strict 94 -> 73 |
| 069-hunt-asset-a | `test_spec069_freeze.py` | none |
| 070-hunt-opening-signs-successor | `test_spec070_freeze.py` | none |
| 071-hunt-sky-signs-successor | `test_spec071_freeze.py` | none |
| 074-hunt-opening-signs-repaired-surface | `test_spec074_freeze.py` | none |
| 075-depicted-kind-endings-atlas | `test_spec075_freeze.py` | none |
| 076-projected-constraint-corpus-model | `test_spec076_freeze.py` | live strict 73; live strict tokens 5,883 -> 5,595 |
| 077-signary-triangulation | `test_spec077_freeze.py` | live strict 94 -> 73 |
| 078-projected-constraint-bridge-redesign | `test_spec078_freeze.py` | live strict 73; strict tokens 5,595; frame-absent {039,362} (freeze-time also 044,046,374); frame-attested 89 -> 71; counted 86 -> 68 |

Where a test asserted the live anchors byte length, 570,344 became
586,289. Definition-side 94s, hashes, tokens, and frames stay.

## Adjacent named supersessions (not freeze.json amendments)

- Spec 091 `test_spec091_stage3_site_stats.py`: no `freeze.json`.
  The T303 pin stays in `PINS`; the live loop substitutes the Spec 130
  hash for ANCHORS only.
- Phase 397 / Spec 033 build test: live census 287/73; the whole
  primary freeze list remains strict; robustness signs M145 and M351
  are named strict exits and asserted non-strict, all others strict.
- Spec 029 Phase D and Phases 126, 132, 133, 136, 137, 138, 140, 141:
  historical stripped pin
  `eccea6d527c412c8e882f9a6a786b002aebaf8be1f282c86ebb1fa3b602cfaed`
  stays for filed records/results; live stripped register is
  `6376bbef51d8c05070e7ad6dc68aeca3561eeecdb28d93ed69de189bb48ff73c`.
- Phases 113/115/117/118 batteries: live strict 73 is asserted, then
  former tiers/statuses are reconstructed explicitly from the canonical
  act so the frozen historical sets recompute as filed. The live file
  is never presented as the former register.
- Phase 126: committed historical records keep `has_dedr`/
  `dedr_source` for M157/M256/M307/M400; fresh live build has none.
  Headline counts and every other record field and cross-tab recompute
  exactly; live `by_dedr_presence` is False-only.
- Phase 128: the historical builder still refuses the corrected
  register on hash drift, and the test asserts that refusal; dossier
  checks run over the committed historical dossiers, byte-unchanged.
- Spec 087 conversion fixtures: fixture files stay the pre-conversion
  captures. Only the live-anchor cases are transformed in the test by
  the canonical act (anchor threshold membership/count/verdict;
  `our_confidence` from `tier_after`). Readings and all other fields
  must still match exactly.
- Spec 029 Phase A `verified_unexplained` 94: left unchanged. It is a
  frozen Phase-D ledger stamp, not a live strict cache; 73 current
  strict rows plus the 21 strict exits carry it. Live strict is
  asserted separately in Phase H/J, the guard, and the dashboard.

## What this does not establish

That any frozen study would reach the same verdict if rerun over the
corrected register, that preserved tiers or readings are validated, or
that historical statements are true. Reruns, paper v15, and venue
updates are separate owner acts.
