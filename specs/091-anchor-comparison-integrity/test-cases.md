# Spec 091 — Test cases

Added 2026-12-17 to complete this spec's governing bundle under the
Spec 132 change gate (`tools/governance/check_change_gate.py`). The
spec's historical executable tests stand where they were filed
(`backend/tests/test_spec091_*.py` and the records); this file does
not restate or rewrite them. The cases below cover the 2026-12-17
records change governed by the dated note in `spec.md`.

- TC-091-R1: row C-M-23 of
  `records/coscientist-recommendations-ledger.md` keeps its prior
  text verbatim as a prefix, gains exactly one dated 2026-12-17
  in-cell append, and its status cell stays exactly `accepted`.
- TC-091-R2: the append names CODECHECK #255 (open, no labels, no
  assignee, no certificate, as read live 2026-12-17), Propylaeum-DOK
  eprint 7162 (deposited 2026-12-04, in review, not yet public), the
  Zenodo DOI of the same PDF, and comments 7802658151, 7807016170,
  and 7808500731 with their URLs.
- TC-091-R3: the append states the obligation to notify #255 when
  eprint 7162 is verified public, subject to the owner's approval
  of the exact notification text, and states no verdict change and
  closure only on a CODECHECK certificate.
- TC-091-R4: the diff touches no code, corpus, claim, or generated
  layer; `aee-claims.json` is unchanged, so no intake or cascade is
  triggered; no sealed or restricted material is present.
- TC-091-R5: `python3 tools/governance/check_change_gate.py --base
  <main-sha>` passes with this spec as the governing bundle, and the
  Spec 132 gate tests pass locally. Hosted CI is not claimed.

The cases below cover the 2026-12-18 records change governed by
the dated 2026-12-18 note in `spec.md` (Round T dispositions,
C-E-19 half-discharge, totals restatement).

- TC-091-R6: the ledger carries exactly nine new data rows, T-I-1
  to T-I-3, T-M-1 to T-M-3, and T-E-1 to T-E-3, in a single Round T
  section; each row's status cell is exactly `done`, names its
  card's date and title, points at the verbatim saved output under
  the goal's `hidden_files/nightly-research-check/outputs/`, and
  records that no standing, verdict, score, or tally moved.
- TC-091-R7: row C-E-19 keeps its prior text verbatim as a prefix,
  gains exactly one dated 2026-12-18 in-cell append, and its status
  cell stays exactly `accepted`; the append names the custody path
  and SHA-256 of the Masson portion copy (arrived 2026-12-01),
  Spec 117 and its two 2026-12-04 execution passes as the
  discharge of the ICS 196 half, and the Steele remainder (letter
  sent 2026-11-23, Gmail `1a208a7c1359beeb`, reply outstanding) as
  the reason the row is not closed.
- TC-091-R8: the post-publication totals lines read 253 rows —
  222 done, 9 accepted, 0 open, 22 rejected, with a dated
  restatement note naming the C-M-23 reopening as the cause; a
  recount of all data-row status cells in the landed ledger gives
  262 rows — 231 done, 9 accepted, 0 open, 22 rejected, matching
  the Round T totals statement.
- TC-091-R9: the diff touches no code, corpus, claim, or generated
  layer; `aee-claims.json` and the epistemic claims ledger are
  unchanged, so no intake or cascade is triggered; no sealed or
  restricted material is present.
- TC-091-R10: `python3 tools/governance/check_change_gate.py
  --base <main-sha>` passes with this spec as the governing
  bundle, and the Spec 132 gate tests pass locally. Hosted CI is
  read per job and claimed only as it reports.

The cases below cover the 2026-12-20 records change governed by
the dated 2026-12-20 note in `spec.md` (Round U dispositions).

- TC-091-R11: the ledger carries exactly ten new data rows,
  U-I-1 to U-I-3, U-E-1 to U-E-6, and U-W-1, in a single Round U
  section; each row's status cell is exactly `done`, names its
  card's date and title, points at the verbatim saved output (the
  four 2026-12-18 cards under the goal's
  `hidden_files/nightly-research-check/outputs/`, the six
  2026-12-19 cards under the goal's
  `hidden_files/coscientist-run-2026-12-19/outputs/`), and records
  that no standing, verdict, score, or tally moved.
- TC-091-R12: a recount of all data-row status cells in the
  landed ledger gives 272 rows — 241 done, 9 accepted, 0 open,
  22 rejected, matching the Round U totals statement; no other
  row's text or status changed, and the two Indus merge-control
  cards (2026-12-18 matched controls; 2026-12-19 fixed anchors)
  are logged as two distinct rows, not one card counted twice.
- TC-091-R13: the diff touches no code, corpus, claim, or
  generated layer; `aee-claims.json` and the epistemic claims
  ledger are unchanged, so no intake or cascade is triggered; no
  sealed or restricted material is present; the 2026-12-19
  iteration outputs (the program's own follow-up briefs) carry no
  ledger rows.
- TC-091-R14: `python3 tools/governance/check_change_gate.py
  --base <main-sha>` passes with this spec as the governing
  bundle, and the Spec 132 gate tests pass locally. Hosted CI is
  read per job and claimed only as it reports.

The cases below cover the 2026-12-21 records change governed by
the dated 2026-12-21 note in `spec.md` (GitHub issue #930
suggestion entered as row X-1).

- TC-091-R15: the ledger carries exactly one new data row, X-1,
  in a single outside-suggestion section for GitHub issue #930;
  its status cell is exactly `open`, the row names its source
  (Mqrius, issue #930 of 2026-12-20) and the maintainer
  commitment it discharges (the reply of 2026-12-21, comment
  7922794190), and records that it awaits disposition and that
  no standing, verdict, score, or tally moved.
- TC-091-R16: a recount of all data-row status cells in the
  landed ledger gives 273 rows — 241 done, 9 accepted, 1 open,
  22 rejected, matching the entry's totals statement; no other
  row's text or status changed.
- TC-091-R17: the diff touches no code, corpus, claim, or
  generated layer; `aee-claims.json` and the epistemic claims
  ledger are unchanged, so no intake or cascade is triggered;
  no sealed or restricted material is present.
- TC-091-R18: `python3 tools/governance/check_change_gate.py
  --base <main-sha>` passes with this spec as the governing
  bundle, and the Spec 132 gate tests pass locally. Hosted CI is
  read per job and claimed only as it reports.
