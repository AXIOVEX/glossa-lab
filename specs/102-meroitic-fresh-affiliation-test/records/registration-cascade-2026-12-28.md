# Registration cascade record — Spec 102 Phase C2 (2026-12-28)

Branch `spec102-phase-c2-2026-12-28` on PR #939, base main
`f455d68d` (PR #938 merge). Registration commits: `629c086a`
(A-2 study registration), `17d18512` (A-2 outcome), `3520c7ff`
(claims registration, first form), `42c6b0d1` (gate fixes),
`bf355dd5` (registration re-carried in the further bundle file;
the cascade's T405 code_version names this head). Procedure of
record: the Spec 133 ledger-growth cascade (2026-12-18), adapted
to an existing spec's further-bundle registration. Every figure
is measured in this tree. Ledger-growth cascade only; anchors
unchanged, no reading, tier, or standing moved.

Owner basis: the source-expansion commission of 2026-12-28
20:16 EST (Phase C2 tasking) and the owner's same-day processing
approval covering this program's repo and custody trees.

## Route correction (disclosed)

The registration was first executed by appending C102-6..C102-9
to the package's original bundle `aee-claims.json`. The settling
source verification refused the amended bundle: a bundle once
intaken is never amended, and its recorded pin
(20211fc7…) no longer matched the file. The four appended ledger
lines were removed on this unmerged branch, restoring the ledger
byte-exact to main, `aee-claims.json` was restored byte-exact to
its intaken pin, and the registration was re-executed in the
further bundle file `claims-phase-c2.json` — the route the intake
tooling itself states, first instanced by Spec 107's
`claims-m2-reregistration.json` (2026-11-27). The registration
record (`records/phase-c2-registration-2026-12-28.md`) carries
the same disclosure. No merged record carries the first attempt.

## Intake and validation

- `tools/ledger/import_bundle.py --spec
  specs/102-meroitic-fresh-affiliation-test --date 2026-12-28`:
  **4 appended (C102-6..C102-9), 5 already canonical**, 9
  propositions. Ledger **1,312 -> 1,316 lines**; claims
  **1,262 -> 1,266** (bundle 1,243, extracted 23); annotation
  31; reclassification 19.
- `tools/ledger/validate_ledger.py`: **PASS**, no errors.
  Falsifiers **1,257/1,266** (bundle 1,243/1,243, extracted
  14/23; the 9 gaps are the pre-existing extracted ones).
  Does-not-establish 759/1,266.
- Canonical ledger SHA-256: `b37ca937c750c02bc6e0a058d9894fbf698b228be7fa39e6f1eafd1a097f16aa`
  (was `63ef5b8bcfdebc875f478e941c13ef9b2f4f8707f84b04c6ee15c918b9e1259f`).
  Anchors raw SHA-256 unchanged:
  `58db9baf65cfd6ea076af862e70d5185e724283812874cd783212ddeb39abbd8`,
  586,289 bytes, 287 records.

## Canonicals, T405, materialization, Stage 4

- `verify-canonicals` BEFORE pin moves: **6/6 reproduce**,
  `expectations_changed: false`.
- T405 pair executed verbatim from the superseded records'
  `run.key.command`: incumbent
  `settling-20261229T020041Z-93f757` (73 assigned / 73 strict /
  73 consistent, claims touched 1) and full-register
  `settling-20261229T020041Z-43d002` (286 assigned, 73 strict,
  213 non-strict, claims touched 1). Their `code_version` names
  the registration head `bf355dd5`. Programmatic diff: each
  equals its superseded Spec 133 generation in every block
  except run and pins.
- Materialization `settling-20261229T020042Z-9139e3` (73/286,
  H003 out of frame). `assignment-sets.json` 25,111 bytes,
  SHA-256 `98c175d153f3109fe98a2ae970b37090ec18d13158f21a16b1361d067237136f`;
  the diff against the superseded materialization is the
  producing run id.
- Stage 4 comparison re-filed at
  `specs/086-winning-combination-adoption/records/stage-4-dual-run-comparison.json`
  (tool output verbatim); diff exactly the ledger pin
  (`b37ca937...`, 1,316 lines).

## Pin refresh, legacy, departures

- `settling-canonical.json` round-trip-verified (indent 1, raw
  UTF-8, trailing newline) before editing. `re_derivations[58]`
  appended (59 total), `expectations_changed: false`;
  `provenance.ledger` moved to the new pin in the same motion;
  anchors pin unchanged. File SHA-256
  `ad97aef5a4fb8b4a413fd4eb7b390e360657ceea7fd2dd46c222a7db453005b1`.
  `verify-canonicals` after: **6/6 PASS**.
- Legacy index: dry run 1 act; real run **1 act appended**,
  folded census **246 entries**.
- The Spec 133 trio departed under run-defs v3 section 7.1 via
  `glossa_lab.run_records.append_act`, then `git rm`;
  `superseded_by_commit` is the registration commit `bf355dd5`.
  Run index 510 -> **519 acts** (3 entries + 2 supersessions
  from the new runs' own writer, 3 departures, 1 legacy).

| Run | Git blob | Blob SHA-256 |
|---|---|---|
| `settling-20261218T142028Z-b9f407` | `e6a8c26a64e9` | `cd6e3e5af5e6...` |
| `settling-20261218T142029Z-062fff` | `be8527b00f8e` | `2d8a945fb054...` |
| `settling-20261218T142035Z-389519` | `a3775a782432` | `8abf6b6a4169...` |

## Regenerated layers and census pins

No taxonomy change (Spec 102 already stands in the taxonomy).
Generated in order, never hand-edited:

- Program map: **1,266 claims / 134 studies / 29 unjudged / 0
  judgment calls**. `program-map.json` SHA-256
  `599dc3cce821e24d6edf7faae36bf09589d87665043d8fb1255e9980afd22984`;
  finds `b8fcec53f600254700bfc7cd2555495cd264baf61c3fa54622972b4f171b60ea`;
  HTML `6a670dc0357e150f4b1734d1b5062b25925d962d3d75bf00e8d7bd78b1fa88e3`.
- Matrix: 1,266 rows; columns **656** (documents 328, anchors
  287, research checks 31, studies 10); **1,791 cells**
  (supports 1,782, opposes 9, constrains 0). `matrix.json`
  910,542 bytes, `ef484cbecb4ece6d51ccdf871e6abe82609bf25c0d06c110d2d2ce5915600092`;
  `matrix.md` 39,219 bytes,
  `6cc8712522d7bd33b747e6fb2c2148e60e423609353911260324829539355371`.
- Evidence map: **1,922 elements / 1,791 edges**.
  `map-data.json` 6,317,979 bytes,
  `0b485521ceae3017429c0af8ec4f4135e0501972c4e0274016935b8217e1d585`.
- Census pins updated from actuals in the five census test
  files and two e2e texts: claims 1,266; ledger lines 1,316;
  falsifiers 1,257; bundle population 1,243; open class 1,247;
  draft status 1,242; elements 1,922; edges/cells 1,791;
  supports 1,782; opposes 9; columns 656; documents 328;
  claims untouched by any run 1,265; no-stage-recorded 48 (the
  four further-bundle entries carry no stage in the ledger,
  the recorded behaviour of the route); T405 incumbent of
  record `settling-20261229T020041Z-93f757`. No freeze or
  historical pin touched.

## Closing gates (this tree)

- Ledger gate `--all` **32 PASS / 0 FAIL / 1 NOT-RUN** (the
  NOT-RUN is the Indus ledger, "not this ledger"); `--regen`
  **35 PASS / 0 FAIL / 0 NOT-RUN**.
- Generators `--check`: matrix MATCH, map MATCH, program map
  MATCH.
- Targeted tests: the five census files plus
  `test_settling_canonical.py` pass on this tree
  (`test_spec086_map.py` 17 passed; the combined run of the six
  files passed in full after the final two pin updates).
- Change gate `--base origin/main --head HEAD`: PASS at the
  registration commits; re-run over the cascade head before
  merge is part of the landing check.

No AEE engine assessment was run in this leg; the four claims
stand at draft / stage created, and no claim stage was advanced.
