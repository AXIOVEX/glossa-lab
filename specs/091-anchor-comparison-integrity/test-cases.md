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
