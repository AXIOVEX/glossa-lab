# Spec 114 — Registration cascade record (2026-11-28)

The ledger cascade for the Spec 114 registration (branch
`spec-114-registration`), executed under the owner's never-idle order of
2026-11-28, following the Spec 113 registration cascade as the procedure
of record. Registration commit `ca2fd934f509b5c613e908ad4de05b559e7eb231`;
this record rides the completion commit.

## Serialization and venue (disclosed)

- The task named the owner-cleared clone `spec113-reg-20261128` as the
  work home. On arrival that clone was occupied by the Spec 115
  registration in flight: branch `spec-115-registration` checked out with
  a full uncommitted intake cascade in its working tree. That tree was
  not touched — no checkout, reset, or stash. The Spec 114 work ran in a
  worktree of the same repository,
  `~/.syncyard/worktrees/glossa/spec114-reg-20261128`, at origin/main
  `993094ce`, branch `spec-114-registration`. The execution-risk flag did
  not trip on any operation there.
- Main had advanced past the spawn-time head by PRs #830, #831, #832;
  114 was verified the next free number (specs on main end at 113; 115
  exists only in the other worker's unlanded branch).
- Spec 115's cascade was computed over the 1,180-line ledger. This intake
  took pin [39] first. When Spec 115 lands, its cascade must re-execute
  over the merged build and its pin becomes [40] — the standing
  disclosed-serialization pattern (the Spec 113 cascade re-executed over
  advancing main; the E6 cascade ran four times).

## Intake

Baseline: ledger 1,180 lines, canonical SHA-256
`0e0f25419788fdd0da4d4a79f27e3ead5cabcec811d561d2dbbc5583e064eb55`,
re_derivations[38] the current pin, program map 1,130 claims · 114
studies.

1. `tools/ledger/import_bundle.py --spec
   specs/114-meroitic-joint-structure-induction --date 2026-11-28`:
   7 appended, 0 already canonical, 7 propositions. Ledger 1,180 →
   1,187 lines.
2. `tools/ledger/validate_ledger.py`: PASS, errors none; 1,137 claims
   (bundle 1,114, extracted 23); falsifier coverage bundle 1114/1114,
   extracted 14/23 (the standing nine gaps); does_not_establish coverage
   755 of 1,137.
3. `run_settling.py verify-canonicals`: PASS 6/6 over the grown build,
   before the pin moved.

## T405 pair re-execution

The canonical invocations were read from the incumbent records' nested
`key.command` (scope 286 Mahadevan signs):

- incumbent: `settling-20261129T030405Z-c2b54f`
- full-register: `settling-20261129T030405Z-7da10c`

Direct block-by-block comparison against the superseded generation
(`settling-20261128T183524Z-9996b7` incumbent,
`settling-20261128T183535Z-d0420e` full-register): every block EQUAL
except `run` and `pins` — the required invariant holds. The Stage 4
dual-run comparison was re-filed at
`specs/086-winning-combination-adoption/records/stage-4-dual-run-comparison.json`
(the `compare` subcommand over the two new run files): git diff exactly
2 lines (the ledger pin sha256 and lines). Materialization re-run:
`settling-20261129T030434Z-a9a17c`; assignment sets unchanged (incumbent
94 assignments, full-register 286, H003 out of frame).

## Pin refresh

Canonical hash of the grown ledger:
`6cba356484754340545ef829819a6ea969be480d2a752c698059ca417446454b`
(1,187 lines). re_derivations entry [39] appended to
`glossa-indus/ledger/settling-canonical.json` in the established form,
and `provenance.ledger` moved to the new pin in the same motion; the file
now carries 40 re_derivations entries.

## Generated layers

- Matrix: `generate_matrix.py` → GENERATED; matrix.json 859,479 bytes,
  SHA-256 `3dd6dfae31ad218edd20f1804e14d6b76c11e0a0a27c6fa4e557107870f263dd`;
  matrix.md SHA-256
  `e40acb140618edc5c610b3647d0e9fed9c91933675bf325d52eb37cdbed6647e`;
  1,137 rows, 649 columns, 1,660 cells (supports 1,653, opposes 7,
  constrains 0).
- Evidence map: `generate_map.py` → map-data.json 5,752,954 bytes,
  SHA-256 `b311d01a39ad2fc0b8418bd1135e8deaa1711339db67eb5a71fb83c44dc7d763`;
  falsifier census 1,128 of 1,137 claims (the same nine gaps); settling
  runs carried: 2.
- Program map: 1,137 claims · 115 studies · 28 unjudged studies · 0
  judgment calls.
- Taxonomy: Spec 114 placed under Program infrastructure / Governance,
  lifecycle & generated layers, immediately after the Spec 113 entry.

The map generation first refused because the superseded generation's run
records still stood in the store pinned to the old ledger; the three
records departed the store (below) and generation then proceeded — the
departure-before-generation order the generator's own refusal states.

## Departures (completion commit)

The superseded generation's three run records depart the store under
run-defs v3 §7.1, their departure acts appended to
`glossa-indus/ledger/runs/run-index.jsonl` naming the records, their blob
hashes, and the registration commit as `superseded_by_commit`:

- `settling-20261128T183524Z-9996b7.json` — blob SHA-256
  `c96b0b346dc12ec8d937e1f02d7076104e2722cf6deef06f166c0116a55b9c05`,
  git blob `405a66f9d441a70887d3e5975bd3e8e7dd137c25`.
- `settling-20261128T183535Z-d0420e.json` — blob SHA-256
  `ed57b0f686552f3911132a2438611961914ec58a8e86e54e5f6e7ce1fc593ad1`,
  git blob `43bc11991c879d8facca093f2896d2b8b8248a7e`.
- `settling-20261128T183557Z-a66f2c.json` — blob SHA-256
  `b662251eb34794c7f90caa5b3ef97582f3fb3b92ecf483bee8fc17f9da262612`,
  git blob `181e6e716f20475c88eff72ad94430342311df89`.

The legacy-index completion pass (`build_legacy_index.py`) appended 1
act (the legacy entry act for re_derivation [39]); folded census 164
entries. The three departed records are post-spec records (run header
present) and were skipped by the history pass with the skip named on its
output, as the rule states.

## Census and gate

Census pins were updated from the regenerated actuals across the five
backend census files and the two frontend e2e census texts (claims
1,130 → 1,137; ledger lines 1,180 → 1,187; studies 114 → 115; bundle
population 1,107 → 1,114; falsifier present 1,121 → 1,128; by-class open
1,111 → 1,118; draft status 1,106 → 1,113; element census 1,779 → 1,786;
claims untouched by any run 1,129 → 1,136; matrix supports cells
1,646 → 1,653; the T405 run of record
`settling-20261129T030405Z-c2b54f`). Pin-correction rounds: first run 20
failed / 94 passed; second run 8 failed / 106 passed; final run
114 passed (111 in the joint run; the 3 remaining evidence-text pins in the ledger-gate file corrected from the gate's own recomputed actuals — 1,660 matrix cells, 1,660 map edges by relation with supports 1,653, 115 study nodes — and that file re-run over the identical tree: 67 passed).

Ledger gate over the final tree (`check_ledger_gate.py`): 32 PASS /
0 FAIL / 1 NOT-RUN — RESULT: PASS. (Before the departure acts were
appended the gate stood at 31 PASS / 1 FAIL / 1 NOT-RUN, the FAIL being
V11 run-binding store census and index integrity — the leg the departure
acts close.)

## Incidents disclosed

- The AEE assessment's first run used the cascade venv's aee 1.5.3
  (methodology 2.0) — the wrong engine. Its artifacts were discarded in
  full and the run re-done under aee 1.6.0 in a dedicated venv
  (`/tmp/glossa-venv-aee160`); the filed assessment is the 1.6.0 run. The
  assess run also modified the AEE extension's own ledger files despite
  `--no-ledger`; per the Spec 113 precedent those two files ride the
  registration commit.
- The local /tmp was wiped mid-task (a fresh tmpfs); all working copies
  were recovered from the tower copies and the repository, and durable
  copies were kept under the workspace thereafter. No repo state was
  affected.
