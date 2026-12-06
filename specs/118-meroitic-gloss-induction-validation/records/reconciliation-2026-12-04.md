# Spec 118 — Validation reserve identity reconciliation (2026-12-04)

**Kind:** execution record, filed under Spec 118 §6 and
tasks T011 (the reconciliation is filed first, before
any validation use). Executed 2026-12-04 on
tower-compute under the owner's Phase C execution
commission of 2026-12-03. Run directory:
`glossa/spec118-run-2026-12-04/` (harness
`spec118_exec.py`, output `reconciliation.json`).

## Method — identity level only

The 54 designated entries (REM 1327–1342, 1343–1367,
0023F, 1368–1379; designation act of 2026-11-29) were
crosswalked by identifier and metadata only against:

- the Kovetsky inscription index of record
  (`inscriptions.jsonl`, 652 rows, SHA-256
  `1e91e3a0c52626482bc4015b597df862e7818602dab48a7e870240ab2e567bc4`),
  id field and suffixed sub-entry ids;
- the REM plate index (`rem-plate-index-v1.csv`,
  SHA-256 `cc5e22d145d6d544c4aed61cf1535dde3f2e5056788eb148a007e7f3e02f0a0b`),
  covering the REM tomes I–III (REM 0001–1278);
- the Channel 2 metadata join of record (368 distinct
  texts; SHA-pinned in its custody manifest).

**No reserve text was read, transcribed, profiled, or
scored in this reconciliation.** The only reserve-side
input was the HF package's reference rows
(`validation-reserve.jsonl`, SHA-256
`856871cd08526dd910cccadfb01f08e5aa35f45e90267fca7e80430d3a8ccce4`:
corpus ID + hash + designated context metadata), as
the designation act requires ("performed without
consuming the reserve's texts in construction").

## Result — three identity classes

- **Class A — no prior identity: 37 entries.** No row
  in the Kovetsky index, no suffixed sub-entries, absent
  from the plate index and from the Channel 2 join.
- **Class B — identity row of record, no text: 11
  entries** (REM 1332, 1333, 1335, 1336, 1337, 1339,
  1341, 1342, 1360, 1367, 1378). A Kovetsky index row
  exists carrying kind and word-count metadata only;
  the row's text and open_text fields are empty, and
  the entry is absent from the 368 distinct-text
  corpus, from the Channel 2 join, and from every
  induction corpus, profiling, and scoring the program
  has run. The identity is of record; the text is
  untouched.
- **Class C — identity present in parts or as a base
  identity: 6 entries, excluded from the validation
  population pending identity resolution.**
  - REM 1334, 1338, 1340, 1347, 1361: the Kovetsky
    index carries only suffixed sub-entries (REM 1334A;
    REM 1338B, 1338C; REM 1340A, 1340B; REM 1347A–1347H;
    REM 1361A–1361D), so the designated entry's identity
    against those parts is unresolved on the filed
    record.
  - REM 0023F: a fragment designation of REM 0023, an
    existing corpus identity (Kovetsky index row
    REM 0023; plate index row REM 0023). Its material
    cannot be certified untouched, so it is excluded.

## The reconciled validation population

**48 entries** — classes A (37) + B (11): the entries
whose texts are untouched by any part of the program's
construction, under the R-M-13 boundary. The raw 54 is
not the validation population; the 6 class-C entries
are excluded pending an identity resolution this
reconciliation does not perform. Per-entry classes are
filed in the run output (`reconciliation.json`).

## State after this record

The reconciliation is filed. The reserve otherwise
remains sealed: this record performs no validation
use, and (see the preflight outcome record of the same
date) no validation use followed, because KC-1 closed
the study at the preflight gate before §6's step could
run.

**AI disclosure:** executed by an AI agent (Muse, via
Muse) at the direction of Tristen Pierson, 2026-12-04.

---

## Audit determination (2026-12-05, program-wide audit 2026-12-05, Phase 2): NOT REPRODUCIBLE

The program-wide audit of 2026-12-05 (Phase 1, Meroitic
dependents leg) determines this reserve reconciliation
**NOT REPRODUCIBLE**: the harness's reserve input,
`validation-reserve.jsonl`, and the `hf-packages-2026-12-03`
package tree through which the harness addresses its HF inputs,
were deleted in the 2026-12-04 tower cleanup and exist nowhere
on tower-compute today; the harness fails at its pin-computation
step on that missing path, before any reconciliation number is
computed. The filed 54-entry designation and 48-entry
reconciled population (classes A 37 + B 11, 6 class-C entries
excluded) stand as a record only, internally consistent as
filed, not independently re-executable from the surviving
artefacts.

The surviving execution harness, `spec118_exec.py` from the run
directory `~/.syncyard/worktrees/glossa/spec118-run-2026-12-04/`
on tower-compute, is filed with this landing at
`records/spec118_exec.py`, byte-identical to the run-directory
original (SHA-256
`8437b2d3a880e3aa4c8d94a80053f014af96e3a3e0418a96c5053e5600c24ab6`),
with its provenance recorded in
`records/spec118-exec-harness-provenance-2026-12-05.md`, the way
the Spec 120 audit filed its builder. The original text of this
record stands unedited; this determination is appended only.
No standing or verdict changes.

---

## CORRECTION (2026-12-05, program-wide audit 2026-12-05, Phase 3 correction leg): the Phase 2 NOT REPRODUCIBLE determination above is WITHDRAWN

The Phase 3 red team of this audit (finding H-1, with M-4)
refuted the audit determination appended above, and this
correction leg has independently verified the refutation
against the file and this study's own records. The
determination is withdrawn, as follows.

1. **The NOT REPRODUCIBLE determination is withdrawn.**
   Its named missing piece, the reserve input
   `validation-reserve.jsonl`, is not missing from the
   program. It survives byte-identical at its filed pin
   in the goal workspace staging tree on the Muse VM:
   `~/workspace/goals/glossa-lab-spec-kit-aee-migration-and-indus-program/hidden_files/hf-stage-2026-12-04/meroitic/data/validation-reserve.jsonl`,
   SHA-256
   `856871cd08526dd910cccadfb01f08e5aa35f45e90267fca7e80430d3a8ccce4`
   — the exact pin filed in this study's preflight
   outcome record of 2026-12-04 and in the run
   directory's `data-pins.json` (key
   `validation_reserve_refs`). Verified by this leg
   2026-12-05: 39,158 bytes (the staged package
   manifest's own figure); 54 lines carrying exactly
   the 54 designated corpus IDs (REM 1327–1342,
   1343–1367, 0023F, 1368–1379); the package split pin
   recomputes from the sorted ID list as
   `894a8062f109f4e876054af435eb006fec000767da65e1f078299cafe72377eb`,
   matching `split-pins.json` in the same staged tree.
   Its sibling input in the same tree,
   `rem-plate-index-v1.csv`, likewise sits at its
   filed pin `cc5e22d145d6d544c4aed61cf1535dde3f2e5056788eb148a007e7f3e02f0a0b`.
   The Phase 1 search that grounded the determination
   was tower-scoped only; the file was never in tower
   custody alone, and its absence there does not
   establish absence from the program.

2. **The causal claim is withdrawn as unsupported.**
   The Phase 2 annotation's statement that the input
   and the `hf-packages-2026-12-03` tree "were deleted
   in the 2026-12-04 tower cleanup" is not established
   by any Phase 1 record: the leg established absence
   on tower-compute and a `FileNotFoundError` at the
   harness's coded path, and nothing more. No record
   establishes when, how, or by what any tower copy was
   removed, and per item 1 the package was never lost
   to the program at all.

3. **Corrected state.** The reserve reconciliation is
   re-executable in principle today: the harness is
   filed with this record (`records/spec118_exec.py`),
   and the reserve and plate-index inputs survive at
   their filed pins at the path above. Re-execution
   has not been performed by this leg: it remains
   gated on the program's execution-risk clearance
   for tower content, exactly as the other audit legs
   recorded that gate. Until a cleared re-execution
   runs, the filed reconciliation (54 designated
   entries; classes A 37 / B 11 / C 6; reconciled
   validation population 48) stands as a record, now
   with its input located — neither reproduced nor
   refuted by this correction.

The Phase 2 annotation's text above stands unedited;
this correction is appended only. No standing or
verdict changes.
