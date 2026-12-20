# Development-only Meroitic frame-occurrence export — 2026-12-20

**Spec:** 097 (Meroitic reproduction benchmark; the campaign
freeze of record). **Kind:** a dated data-artifact record
under this spec, in the records-only shape of PRs #926–#928.
No standing, verdict, anchor, tally, or paper text is
changed by this record, and no study is run under it. The
export is descriptive material for two already-briefed
Co-scientist iterations; it assigns no meanings and makes
no affiliation claim.

## 1. Commission and the gap it closes

Commissioned under the owner's 2026-12-20 order ("Fix all
blockers and get back to progress"), which named this
export as the next program-side step, no separate owner
decision required.

The gap is filed in the Co-scientist iteration record of
2026-12-19 (blocked iteration 5). The Meroitic frame
source stability iteration stopped, safely, because the
Co-scientist workspace's Meroitic workbooks describe
previously exposed nonfunerary text groups with no
development-partition field, so the assistant would not
open corpus sheets that might include sealed or held-out
material. It requested a development-only export of frame
occurrences with contexts and source/cluster labels. The
second Meroitic brief of that round was never sent: it
needs the same export and would have drawn the same stop.
This record builds that export.

## 2. Form of this landing, and why

A dated record under Spec 097, not a new spec folder.
Spec 097 owns the freeze that defines the partition, and
the export is an artifact of that freeze, consumed at its
pin. A new spec directory would move the program's served
census (the researcher dashboard counts `specs/` study
directories; the count is pinned at 134 in the dashboard
tests, the program map, and the e2e census texts), and on
the Spec 133 precedent the intake-and-cascade leg that
such a move requires is a separate, separately cleared
leg. This landing performs no ledger intake and no
cascade: the claims below are artifact claims about this
export, they change no evidence register, and the ledger
is untouched. The claims are registered in §7 in this
spec's claims shape and appended to `claims.md`; the test
cases are registered in §8 and filed in this spec's
`test-cases.md` (created by this landing, the one core
file the bundle lacked). Specs 124 and 129, which also
consume this partition, are not amended.

## 3. Sources and pins

- **The corpus of record.** The acquired inscription
  corpus (Kovetsky build, CC BY 4.0 data), git pin
  `145af0836c071e7c9796d37d4b36add00d347c8a`, held in
  custody on tower-compute. The build consumes
  `data/inscriptions.jsonl`, SHA-256
  `1e91e3a0c52626482bc4015b597df862e7818602dab48a7e870240ab2e567bc4`
  — the same pin Spec 129 files as its CORPUS_PIN. The
  corpus is not committed by this change; only the export
  derived from its development partition is.
- **The source workbook.** `pattern_occurrences.csv`,
  SHA-256
  `feb717870161b48423e65f290a32474334c57613c14cd5eaeb609a247e41a403`:
  the pattern-occurrence census (3,443 rows) produced by
  the 2026-11-29 Co-scientist task 38 run over that
  corpus and held in the goal records. It is the workbook
  population the Co-scientist workspace's frame materials
  rest on. It is not committed by this change: it carries
  occurrence rows for held-out and funerary texts, and
  committing it would expose exactly what this export
  exists to withhold. The builder takes it as a pinned
  input; provenance is by hash.
- **The builder.** `tools/build_meroitic_dev_export.py`,
  standard library only. It refuses to run on input bytes
  that do not match the two pins, refuses to proceed
  unless the freeze census and strata table reproduce
  exactly, and asserts the leakage conditions on the
  artifact before writing it.

## 4. The partition definition consumed

This spec's campaign freeze v2 §1
(`records/campaign-freeze-v2-2026-11-20.md`), carried
unchanged by freeze v3 (2026-11-22), which adopts freeze
v2 §§1–3 and 5–8 entire. The basis is the corpus's 368
distinct texts (the `text` field, deduplicated exactly).
A distinct text is held out iff SHA-256(text) mod 10 == 0,
applied within the whole basis; every other basis text is
development. Filed result: 335 development / 33 held out,
strata funerary 223/16, royal-temple 41/10, document 42/5,
graffito 22/2, other 7/0 (development / held out). The
build re-derives the split from the pinned corpus and
reproduces every one of those numbers before any row is
exported; a mismatch stops the build.

An occurrence row's text is its `open_text`. The build
verifies that whenever the corpus row for the row's
`open_reading_key` carries a `text`, it equals the
occurrence's `open_text` (true for all 3,443 rows), and
that the key joins uniquely to the corpus's `open_reading`
(true for all 3,443 rows). A row's partition is the
partition of its text under the rule above.

## 5. Scope and exclusions, with counts

The export's population is the nonfunerary occurrence
census — the population of the workspace workbooks the
stopped iteration was working from. The census closes
exactly:

| Class | Rows | Text groups |
|---|---|---|
| Exported (nonfunerary, development) | **271** | 78 |
| Nonfunerary, held out under the freeze rule | 40 | 12 |
| Nonfunerary, outside the freeze basis | 106 | 15 |
| Funerary (scope exclusion) | 3,026 | 214 |
| **Source workbook total** | **3,443** | 319 |

The funerary scope exclusion itself splits 2,788
development / 188 held out / 50 outside basis.

The outside-basis class is the freeze working as
registered, not a defect: those rows' texts are reading
texts (chiefly Griffith edition readings) that no corpus
row carries in its `text` field, so they are not among
the 368 basis texts and the freeze assigns them no
partition. Under the standing rule for this export —
partition membership must follow from the registered
definition, never from a guess — they are excluded and
counted, and no text of that class appears in the export.

The sealed validation reserve (REM 1327–1379), the 434
newly acquired sealed texts, and the program's reserve
class are not occurrence rows of the source workbook and
are not touched by this build in any form. No held-out
text, and no text whose partition is undetermined, is
written to the export; the export contains no key by
which a withheld text could be reconstructed.

## 6. The artifact

`records/meroitic-dev-frame-occurrences-v1.csv`, SHA-256
`0366ec67070dc58d383dc4a4b7108b03919808759c51dcd45c2cc6978258860a`:
271 data rows over 78 text groups, 93 patterns, and 54
REM inscriptions (royal-temple 98 rows, document 96,
graffito 62, other 15), each row carrying the pattern,
the text group and inscription identifiers, the genre and
stratum, the site and site group, the edition source and
its page reference, the reading key, the full text of the
development inscription (the context the iterations
tabulate from), the within-text count, the template
cluster, the licence, and two added fields the workbooks
lacked: `partition` (development, on every row) and
`text_sha256`, the SHA-256 of the row's text, by which
any reader can verify the row's partition against §4's
rule without trusting this record. The genre labels and
the corpus strata agree on every exported row (0
disagreements). `records/EXPORT-README-dev-export.md`
restates the provenance beside the artifact, and
`records/meroitic-dev-frame-occurrences-v1-counts.json`
files the machine-readable census.

One defect found and fixed during the build: the first
export used the csv module's default CRLF line endings,
which the repo's `.gitattributes` (eol=lf) would have
normalized on commit, splitting the filed hash from the
committed blob. The builder now writes LF; the rebuilt
file's SHA-256 equals the committed blob's hash exactly,
verified from `git show`.

## 7. Claims (registered in `claims.md` as C097-DE-1..5)

- **C097-DE-1** — the export contains exactly the 271
  nonfunerary development rows of the pinned workbook
  (78 groups, 93 patterns, 54 REM; 98/96/62/15 by genre).
  Falsifier: a rebuild from the pinned inputs producing
  any other count, or one funerary or held-out row in it.
- **C097-DE-2** — no exported row belongs to a held-out,
  sealed, reserve, or outside-basis text: on every row
  `text_sha256` is the SHA-256 of its `open_text`, the
  text is a basis text, and its hash is not 0 mod 10.
  Falsifier: one row failing any of the three conditions.
- **C097-DE-3** — the freeze v2 split reproduces on the
  pinned corpus exactly as filed (368; 335/33; the strata
  table). Falsifier: a recomputation yielding any other
  number.
- **C097-DE-4** — the exclusion accounting closes:
  3,443 = 271 + 40 + 106 + 3,026, no row unaccounted or
  counted twice. Falsifier: a recount under the filed
  classification producing any other split.
- **C097-DE-5** — the export carries no meaning
  assignments, affiliation content, standings, or verdict
  language. Falsifier: a field or row carrying any of
  those.

Full claim texts with their does-not-establish bounds are
in `claims.md` under the same ids.

## 8. Test cases (filed in `test-cases.md`)

TC-097-DE-01 census of the artifact; TC-097-DE-02 per-row
partition proof from the artifact alone; TC-097-DE-03
census closure and the filed hash; TC-097-DE-04 provenance
pins in the README and the builder; TC-097-DE-05 rebuild
determinism against the pinned custody inputs (NOT-RUN
without them); TC-097-DE-06 register consistency of the
claims and cases across this record, `claims.md`, and
`test-cases.md`. Executable:
`records/tc097-dev-export-checks.py`; in-suite subset:
`backend/tests/test_spec097_meroitic_dev_export.py`.

## 9. Lanes

All runs local on tower-compute in the glossa-ci venv, on
the exact tree of this landing's head commit, base main
`373e035c3cea4a37b5760e07240cc3890549519d` (PR #928 merge,
verified from the remote head before branching). No
execution-risk check fired at any point in this build.

**Lane 1 — targeted.** TC-097-DE checks
(`records/tc097-dev-export-checks.py`): TC01–TC04 and
TC06 PASS from the tree; TC05 PASS with the custody
inputs located (rebuild byte-identical to the committed
export). Pytest targeted set — the new
`test_spec097_meroitic_dev_export.py`, the dashboard
census, program-map conformance, Spec 086 ledger gate and
migration, Spec 132 change gate, and governance lint:
118 passed (this set includes the four census families
named below). Change gate against main: PASS (governing:
097-meroitic-reproduction-benchmark). Ledger gate, PR
scope: 4 PASS / 0 FAIL / 12 NOT-RUN, PASS (the ledger is
untouched). Ruff on the changed Python: clean.

**Lane 2 — full quick.** Full backend suite (CI shape:
`pytest tests/ --tb=short -q`, PYTHONPATH=backend,
GLOSSA_DEV_MODE=1): **3,160 passed, 30 skipped, 1
deselected, 0 failed**. Boot gate: uvicorn boot of this
tree's backend; `/api/v1/health` returned the exact
six-key identity (status healthy, component
glossa-lab-backend, auth token). Smoke: the Spec 097
export test and the governance subset are inside the full
suite and pass.

**Lane 3 — comprehensive.** Full backend suite, second
run on the same tree: 3,158 passed with two failures in
the known Spec 095 dispatch-timing predicate pair
(`test_spec095_t404_remediation.py`, the pair the
program's records document as timing flakes) and one
workspace-scope error, all three passing on immediate
re-run (3 passed); the Lane 2 clean run on the identical
tree is the suite verdict of record. Ledger gate: `--all`
32 PASS / 0 FAIL / 1 NOT-RUN; `--regen` 35 PASS / 0 FAIL /
0 NOT-RUN. Freeze gate: `check_freeze_gate.py --all` exit
0; machinery tests 25 passed. Playwright alone, against a
throwaway token-auth backend on this tree serving this
tree's built frontend: 300 passed, 15 skipped, 1 failed —
the failure a jobs.spec.ts case that passes on immediate
re-run (its file 12/12: 8 passed, 4 skipped). Not run
locally: Docker cloud smoke and the Windows/macOS shell
wrappers (hosted CI covers those jobs; they are untouched
by this change).

**Design note filed with the lanes.** The first build of
this landing used a new spec folder (134). Lane 2 of that
shape failed 16 tests in exactly the census families
(program-map conformance, Spec 086 ledger gate and
migration, Spec 095 dashboard census): a new `specs/`
directory moves the served study census (134 → 135), and
absorbing that move is the intake-and-cascade leg, which
on the Spec 133 precedent is separately cleared. The same
four families pass 96/96 on pristine main, and the
landing was therefore re-shaped to this dated record
under Spec 097 (§2) before any push; nothing of the 134
shape was ever pushed.

## 10. What this unlocks

The two held iterations of the 2026-12-19 round, both
already briefed and both development-partition only:

1. **Meroitic frame source stability**
   (`brief-meroitic-frame-edition-stability.txt`): the
   edition-stability method applied to the Meroitic
   formula frames — per-frame immediate-left and
   immediate-right contexts tabulated by source cluster,
   with the strict and loose intersections. This is the
   iteration that stopped for want of this export.
2. **Meroitic frame out-of-unit prediction**
   (`brief-meroitic-frame-out-of-unit.txt`): whole-text
   leave-one-out prediction over development texts for
   the next element inside a formula frame, against a
   frequency baseline. It was not sent because it needs
   the same export.

Nothing in this record runs either iteration; they run in
the Co-scientist workspace under their own briefs, as
leads only.

## 11. Non-interference

This landing moves no standing, verdict, anchor, tally,
or paper text anywhere in the program, consumes no
reserve material, opens no sealed material, and touches
no held-out text beyond the hash-rule classification the
freeze itself registers — the build reads the corpus of
record on the venue the freeze names (tower-compute) and
writes only development rows. Specs 097 (beyond this
record and its bundle completion), 102, 124, and 129
stand exactly as filed. The backend is not touched. The
claims ledger is not touched.

*Filed by an AI agent (Muse, via Muse) at the
direction of Tristen Pierson, per constitution sec. VI.*
