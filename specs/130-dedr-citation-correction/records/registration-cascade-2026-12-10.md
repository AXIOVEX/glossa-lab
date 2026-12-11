# Registration cascade record — Spec 130 (2026-12-10)

Branch `spec-130-dedr-correction`, base main
`94fb49d0636121e4c2f3c72c0f0694195fab42d4` (re-fetched and unchanged
before the cascade and again before the lanes). Prepared commit
`1ae3c5636b9a4de03eff38ad151061e46c35fbe0`; phase-1 canonical/audit
`0f3ca4c7c49f92f192e114d0eb7526ea666e8f2d` and
`0d4e6eb8df650b6e9c394bf18ca0a29bc79a7dfd`; phase-2 registration
`ee8f68a45946cb7a059736fd91aa38512eb01911`; cascade checkpoint
`d752bbbf36048fcd0ceacba1ffca354f8c9b875f`. Procedure of record: Spec
124 fifth-execution cascade, with the Spec 130 order change below.
Every figure is measured in this tree. Landing is by PR on the exact-tree local verdict (Actions billing-locked; re-run owed as verification debt only).

Owner rulings executed: correct canonical/live fields delete-only and
pay the pin cascade; all 19 named rows to class R pending real
re-derivation; revoke tiers earned solely through defective DEDR gates
and recompute membership in one act; audit v2. Tiers
166H/5M/3L/113C -> 45H/69M/60L/113C (121 changes: 64 HIGH->MEDIUM,
57 HIGH->LOW); strict 94 (90H/4M) -> 73 (43H/30M); strict tokens
5,159/7,002 -> 4,881/7,002; former 94 at 3E/47I/23R/3P/18U; current
strict 3E/47I/6R/3P/14U; no reading changed; no strict entries; 21
strict exits named in the canonical act. The 74 census-correct DEDR
relations live only in `records/verified-allowlist.json`; no live DEDR
number, tick, placeholder, `dedr*` anchor field, or DEDR support
wording as evidence survives on the named live surfaces. Paper v14
untouched. PR #919 not merged, contacted, or endorsed.

## Registration before intake

- Stale C130-3/C130-4/C130-7 rewritten in `claims.md` and
  `aee-claims.json` to the ruled act before intake. After intake,
  `aee-claims.json` was not edited.
- Anchors schema amended (`specs/029-tao-claim-lifecycle/anchors-schema.json`,
  annotator constants, Phase H test): unobserved `dedr`, `dedr_gloss`,
  `dedr_id`, `dedr_source`, `dedr_support`, and
  `commodity_corroboration` optional fields withdrawn; strict 73
  (43H/30M); validation counts strict 73 / pending 44 / SA-chain 33 /
  premise-superseded 113 / no-record 24. Historical Phase-D and
  pre-migration pins stay as constants; live stripped pins are
  `e25c18740b1adfd8386ebee603763c5fd0f9de97d5c0c7d6d9de429eac43bf32`
  (strip H) and
  `6376bbef51d8c05070e7ad6dc68aeca3561eeecdb28d93ed69de189bb48ff73c`
  (strip D+H).
- `records/tc130-checks.py` added; targeted Phase H + guard 24 passed
  before the registration commit. `load_state` accepted the corrected
  register before any settling run; no trial settling run was made.
- Public 397-sign anchor tables: DEDR withdrawn delete-only and the
  directory README declares the confidence column the historical May
  snapshot, not current standings; canonical anchors and audit v2
  govern. They were not silently re-tiered into a different table.
- Signs API `_withdraw_dedr` kept as defence in depth; guard and e2e
  now assert no `dedr_ref`/`dedr_source` and no DEDR citation in basis.
- UI: removal only (DEDR line/row deleted, basis shown when present).
  Wireframes are not applicable; no badge, notice, or new layout was
  added.

## AEE disclosure

An earlier unpushed local execution found the evidence field defect
(`source_ref` where the valid field is `ref`, with direction/kind/
source_quality unstated) only after intake. Because the branch was
unpushed, it was rebuilt cleanly from the phase-1 commit: the
registration source was fixed before intake (evidence `ref`,
`direction: supports`, `kind: asserted`, `source_quality: unknown`,
the prior-spec shape), and claims intake, cascade and pins were
re-executed in full. No transformed copy was presented and no hash
mismatch remains. The after-plan adapter then completed the
assessment over the filed bundle: outcome **iterate**, 7 claims
assessed, 27 failure modes, all 7 below the 0.70 confidence
threshold, draft/stage-capped, 14 residual unknowns, shared evidence
across 7 of 7 claims noted. Filed byte-identical at
`records/aee-assessment-2026-12-10.json` (SHA-256
`a2caa2781ed35ffeefdfd32436a5bf8660c4ccaafd304783bc70ebf52ed356d5`),
generated files `aee-after_plan-20261211T045739Z.json` carried under
`.specify/`. The wrapper still exited 2 on the pre-existing
epistemic-ledger inconsistency (`line 17: expected sequence 17; line
17: previous_hash mismatch`), refusing to append; that ledger was not
modified. This is not a green assessment and not proof.

## Intake and validation

- `tools/ledger/import_bundle.py --spec specs/130-dedr-citation-correction --date 2026-12-10`:
  **7 appended, 0 already canonical**, 7 propositions. Ledger
  **1,287 -> 1,294 lines**; claims **1,237 -> 1,244** (bundle 1,221,
  extracted 23); annotation 31; reclassification 19.
- `tools/ledger/validate_ledger.py`: **PASS**, no errors. Falsifiers
  **1,235/1,244** (bundle 1,221/1,221, extracted 14/23, 9 pre-existing
  gaps); does-not-establish 755/1,244.
- Canonical ledger SHA-256 (shared LF-canonical helper, not raw):
  `d252005bfdbf79ae5fa3e8e73314edef34770262ee2ab89f7b3a0055a4d38cce`
  (was `fd2848d116fb553a4ed970518147a11284c73e33f02ecfc66a6da8716b53f3fa`).
- Anchors raw SHA-256:
  `58db9baf65cfd6ea076af862e70d5185e724283812874cd783212ddeb39abbd8`,
  586,289 bytes, 287 records (was
  `df0cf620a0d66b71d778300b93a91d96b2f30f23580088e6086592b32d34f569`,
  570,344 bytes).

## Canonicals, materialization, T405, Stage 4

- `verify-canonicals` BEFORE pin moves: **3/6 reproduce**, honestly
  changed. Pass: null-over-subset, untouched-sign,
  incumbent-vs-full-register-over-subset. Divergences:
  incumbent-over-subset contexts[0].confidence MEDIUM vs registered
  HIGH; full-register-over-subset contexts[0] LOW, contexts[1] MEDIUM,
  contexts[2] LOW vs HIGH; seeded-conflict-over-subset contexts[0]
  MEDIUM vs HIGH. Mechanism: defective-DEDR-gate tier revocation.
  Scenario inputs unchanged.
- Materialization ran **before** T405, unlike ledger-growth cascades:
  `settling-20261211T045759Z-f1ef24`; incumbent **73**, full-register
  **286**, H003 out of frame. `assignment-sets.json` 25,111 bytes,
  SHA-256
  `b10b43be5774ef03765aa3b17b5159fbeb92cc8b774452a3514ff41f8a706008`.
- T405 invocations extracted verbatim from incumbent records'
  `run.key.command`, not retyped. Incumbent
  `settling-20261211T045759Z-63b822` supersedes
  `settling-20261209T152153Z-c0dff8`: assigned/contexts/strict/
  consistent **73** (was 94), non-strict 0, conflicts 0, forced 0,
  claims touched 1. Full-register
  `settling-20261211T045800Z-dbe121` supersedes
  `settling-20261209T152154Z-0d8dda`: assigned/contexts 286,
  strict/consistent **73** (was 94), non-strict **213** (was 192),
  conflicts 0, forced 0, claims touched 1. Results differ by the ruled
  correction; equality is not claimed. Ledger gate V11 later examined
  2 comparable pairs, 0 divergent, junction store 0 reports; no
  quarantine or unexplained junction file exists.
- Stage 4 re-filed incumbent-then-full-register at
  `specs/086-winning-combination-adoption/records/stage-4-dual-run-comparison.json`,
  SHA-256
  `49b2147eebdb440acdeadd6888544b282a05fe3b4d7b306d81f6e13c46434e83`;
  pins ledger `d252005b...`/1,294 and anchors `58db9baf...`/586,289/
  strict 73.

## Pin refresh, legacy, departures

- `settling-canonical.json` round-trip-verified (indent 1, raw UTF-8,
  trailing newline) before editing. Only the three changed scenario
  `expected` blocks were re-derived from the engine over the corrected
  register. `provenance.ledger` and `provenance.anchors_register`
  moved in the same motion. **`re_derivations[54]`** appended (55
  total), `expectations_changed: true`, divergences and mechanism
  named. File SHA-256
  `32cfdb09e8ff1e295d7ab875466780faa7244f85e92e0eecfef5ba5f1a4f9072`.
  `verify-canonicals` after: **6/6 PASS**.
- `SETTLING-SEMANTICS.md` not rewritten: its pins say "At this
  registration" and are historical.
- Legacy index dry run: 1 act,
  `legacy:settling-canonical/re_derivations[54]`, folded census 229.
  Real run: **1 act appended, folded census 230 entries**.

Old trio departed under run-defs v3 section 7.1 via
`glossa_lab.run_records.append_act`, then `git rm`;
`superseded_by_commit` is the registration commit above. Run index
474 -> **483 acts** (3 entries + 2 supersedes + 1 legacy + 3
departures).

| Run | Git blob | Blob SHA-256 |
|---|---|---|
| `settling-20261209T152153Z-c0dff8` | `6c881fcf3d9270c744dc52c08f7e252db761c3ec` | `2eec65b8c4b37e7bf2f0bebfff9222ada6f518c1b84dddfd88a4016ae168cdd6` |
| `settling-20261209T152154Z-0d8dda` | `14d6ef03a9edb1bbd07e9080ea0a942d30c6ef43` | `5cab513aed0781cffee354e6d76c030ff33adbc302209b37b3cc0711c32a1c1f` |
| `settling-20261209T152208Z-7e5182` | `492244380294236e093df1c5742b0d6473dd0baa` | `e4fad1d693c9ac9e1ebe50e23f1bdbf248b9ce343ecfd58219ae7fe6b873f0f7` |

## Taxonomy and regenerated layers

Spec 130 appended to the taxonomy studies tail under Program
infrastructure / Governance, lifecycle & generated layers. Generated
in order, never hand-edited:

- Program map: **1,244 claims, 131 studies, 29 unjudged, 0 judgment
  calls**. Claims closed_other 2 / negative 7 / open 1,225 / positive
  10; studies closed_other 0 / negative 1 / open 99 / positive 1 /
  unjudged 29, restricted 1.
  `program-map.json` 630,474 bytes,
  `e1bd47b993a2c5cec7cbb039d2645e46a2d9b0debae38348b3e6964f47003282`;
  `program-map-finds.json` 4,803 bytes,
  `d240723c1a8e79f3ef5f616d343060bcd745a91e5431c647b9109a57dbc983a9`;
  `program-map.html` 650,889 bytes,
  `8b81a8d8006c7bca171caac8c9c20aaca34c55aa3e89d09d43d4d70c2d5e75e9`.
- Matrix: 1,244 rows, 1,230 with a cell, 14 empty; columns studies 10,
  documents 322, research_checks 31, anchors 287, corpus_texts 0;
  **1,767 cells** (supports 1,760, opposes 7, constrains 0).
  `matrix.json` 900,170 bytes,
  `62778ca06933654561db49fb707ed6d5f13f35fdd4638ee0a07fb151c7d021ce`;
  `matrix.md` 38,856 bytes,
  `54b18acca0175331fe72aaa54c17f552002e9cafb966ad93abf8d08c26092c38`.
- Evidence map: 1,244 claims, **1,894 elements / 1,767 edges**,
  validated-anchor share 73/287 = 0.2544, settling runs carried 2,
  claims carrying sign_refs 1, falsifiers 1,235/1,244.
  `map-data.json` 6,225,705 bytes,
  `94af886c50b88b13c472d65816da16524069f1bd5a941c72efb9374180c52706`.
- Census pins updated from actuals in the five census tests and two e2e
  census texts (claims 1,244, ledger 1,294, studies 131, strict 73,
  dashboard T405 `settling-20261211T045759Z-63b822`, assigned/
  consistent 73). The files passed in Lane 1 and the full suites.

## Freeze and live-count family

Central record: `records/freeze-amendments.md`. Twenty-nine freeze
tests amended by named drift only; no `freeze.json`, definition pin,
digest, or historical result changed. Adjacent Phase 113/115/117/118,
126, 128, 132, 133, 136, 137, 138, 140, 141, 397, Spec 029 Phase D/J,
Spec 087, and Spec 091 dispositions are itemized there. Live release
gate pin/census moved to `58db9baf...` and 45H/69M/60L/113C.
Foundation counts moved to (37, 0, 10) because two Phase-166 sibilant
DEDR OK checks were retired and replaced by one warning. Spec 029
Phase A `verified_unexplained` 94 was triaged audit-historical (frozen
Phase-D stamp), not a live strict cache.

## Foundation H21

The Holdat corpus was located at the restored mini-server backend venue
and copied only to the tree's gitignored `corpora/` location; it was
never committed or exposed. Source and tower hashes matched:
corpus `62d14d2bebf7c2c80d98a2958e75ec52bff3f240ff3f5e85d1f7f40cbe28218e`,
roles `eb6d3b6ae195a2570e098dc6779dbd6c7bea97da5c4714bf406c3bb98f9d2aaf`.
`backend/scripts/foundation_check.py`: **37 passed, 0 failed, 10
warnings**; 1,670 seals / 7,002 tokens / 390 signs; 45H/69M/60L/113C;
strict 73 (43H/30M); H+M coverage 83.8%. Warning includes
`torch not installed: GPU checks skipped` in the glossa-ci venv.
Tracked `reports/foundation_check_report.json` regenerated by the
script, never hand-edited, anchors hash `58db9baf...`.
Regenerated on the rebuilt cascade: again **37 passed, 0 failed, 10 warnings**, report generated `2026-12-11T04:58:41+00:00`, SHA-256 `211414d1da1a3ea93ac4ef85785b94ad32a9e451be811ffc1ec178433f8640c0`.

For CI-shaped backend suites the corpus was held aside inside gitignored
`corpora/` so the tree matched CI (corpus absent at the expected path);
it was restored and hash-verified for the foundation check.

## Lanes (local only)

Environment: tower-compute, Python 3.12.3, pytest 9.2.0, Node
v22.23.5 / npm 10.9.9 (CI Node 24), Playwright 1.60.0 / chromium
v1223 installed without `--with-deps`. Fresh data dir per suite. No
`-x`. GPU files `test_pipelines_gpu.py` and `test_install_gpu.py`
ignored as in CI. Actions is billing-locked; this is the local verdict,
substitution to be stated on any landing PR, Actions re-run owed as
verification debt only.

- **Lane 1 targeted:** guard, M222, Phase H/J, settling canonical,
  five census files, ledger migration, Phase 118: **186 passed, 3
  skipped**. `tc130-checks.py` ALL PASS (121 tier-changed
  rows); ledger validate PASS; verify-canonicals 6/6; freeze-gate
  machinery **25 passed**; signs API no-DEDR proof in the guard.
  Ruff: whole `backend/` clean and Spec 130 Python clean. One
  pre-existing SIM102 in untouched lines of
  `specs/029-tao-claim-lifecycle/annotate_phase_h_anchors.py` remains
  if that spec script is linted outside the backend CI surface.
- **Lane 2:** full backend CI-shaped **3,107 passed, 0 failed, 23
  skipped, 1 deselected, 31 warnings**. Boot/smoke:
  frontend built first, uvicorn on 127.0.0.1:8001 in an isolated network
  namespace because tower 8001 already carries another backend; health,
  `/`, signs summary (287; 45/69/60), signs list 287 with no DEDR,
  foundation status 37/0/10, dashboard census 1,244 claims / 1,294
  lines / 131 studies / strict 73 all 200. Backend killed by PID.
- **Lane 3 backend:** full backend again on the final tree **3,107 passed, 0 failed, 23 skipped, 1 deselected, 31 warnings**
- **Lane 3 gates:** ledger default and `--all` **32 PASS / 0 FAIL / 1
  NOT-RUN**; `--regen` **35 PASS / 0 FAIL / 0 NOT-RUN**; `--pr-scope
  --base origin/main` **32 PASS / 0 FAIL / 1 NOT-RUN**;
  `--contamination` 1,294 presentations, 0 flags, PASS. Program-map,
  matrix, and map generators `--check` all MATCH. Freeze gate machinery
  25 passed; `--pr-scope` touches no freeze in scope and passes;
  `--all` PASS for Specs 075-078. Closing gate rerun after records:
  **32 PASS / 0 FAIL / 1 NOT-RUN — RESULT: PASS** (NOT-RUN is the Indus ledger, "not this ledger").
- **Lane 3 public checks:** 5/5 PASS (anchor table integrity, fish-sign
  compound-only, formula bigram backbone, positional profile, coverage
  arithmetic). The 161 H+M there is the declared historical May table.
- **Lane 3 Playwright alone:** CI shape in an isolated network namespace (built dist first, backend 127.0.0.1:8001, CI throwaway token read from ci.yml and not recorded, workers 1, retries 2): **310 passed, 0 failed, 6 skipped** (316 tests). Signs no-DEDR e2e included. Test churn and built dist restored; backend killed by PID.
- **Shell/evidence/cloud:** `bash -n shell.sh setup-os.sh` PASS; usage
  and setup status smokes PASS; whole-backend Ruff PASS (the
  proportionate substitute for `./shell.sh lint backend/` bootstrap,
  and in fact the same Ruff surface). Indus evidence: intake status
  PASS, sweep.yaml valid, 10 extracted-claim files / 31 claims, and
  `indus_claims.py` PASS in a throwaway copy (17 documents, 31 claims)
  because it writes. Docker cloud smoke not run: Dockerfile, cloud
  machinery, and backend dependencies are untouched by this branch.
  Windows/macOS shell jobs not run on tower.

## Landing state

Landed by PR on the exact-tree local verdict; the Actions re-run is verification debt only and never gates a later merge. If main moves before merge, the
cascade re-executes in full over the new build; pins are never
hand-adjusted to fit. Paper v15/venues and PR #919 disposition remain
separate owner acts.
