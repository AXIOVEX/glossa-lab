# Retrospective status — 2026-12-04

## Spec 042 — Arm B Split by Object Type (Phase-407; registered primary variant of Spec 028 Arm B)

Owner decision (RT-I1, 2026-12-04): the 2026-12-03 ruling that
ICIT-lineage derivatives are cross-check (QC) material only, never
study inputs, applies **retrospectively** to this study, under the
three-status record. This file sits alongside the historical
registration; nothing in the original record is altered, and no
verdict is changed. Central record: Glossa-Lab program record
`hidden_files/redteam-2026-12-04/icit-retrospective-2026-12-04.md`
(red team findings I-4/I-5; census gap RT-I1).

historical_execution:
  registered_input_rule: population flow of record (Phase-393) over yajnadevam_inscriptions.csv (SHA-256 c02e3d7b…, the 5,679-record layer), primary test split by object type
  reproducibility_status: executed as registered under its freeze; not independently re-run in this pass
  original_verdict: EXECUTED, THIN (gate 0.4); no new verdict recorded; Spec 028 Arm B's INCONCLUSIVE stands (2026-10-21) (unchanged)

current_evidential_status:
  input_rule_version: 2026-12-03 QC-only ruling, applied retrospectively by the owner's 2026-12-04 decision
  admissibility: primary-input status superseded by the provenance ruling — the derivative input is inadmissible as primary evidence under current rules
  unresolved_limitations: the result's population is an ICIT-lineage derivative whose upstream (the ICIT database itself) the program cannot inspect under its own rules; row-level fidelity to the published corpus is unverified except where a later program check states otherwise
  permitted_scientific_use: historical record only — not confirmatory evidence under current rules until reanalysed on primary material; citable only with the retrospective caveat (no summary without the caveat until reanalysis lands)

reanalysis:
  required: yes
  primary_source_available: partially — the layer's primary source is the published CISI corpus: vols 1–2 held complete in program custody, vol 3.1 in portions; no registered primary-material replacement input has been assembled
  preregistration_reference: none yet
