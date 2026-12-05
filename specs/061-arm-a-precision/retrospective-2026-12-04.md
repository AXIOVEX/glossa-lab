# Retrospective status — 2026-12-04

## Spec 061 — Spec 028 Arm A, the Precision Computation (Phase-423, design D-27 arm A1)

Owner decision (RT-I1, 2026-12-04): the 2026-12-03 ruling that
ICIT-lineage derivatives are cross-check (QC) material only, never
study inputs, applies **retrospectively** to this study, under the
three-status record. This file sits alongside the historical
registration; nothing in the original record is altered, and no
verdict is changed. Central record: Glossa-Lab program record
`hidden_files/redteam-2026-12-04/icit-retrospective-2026-12-04.md`
(red team findings I-4/I-5; census gap RT-I1).

historical_execution:
  registered_input_rule: Arm A population (1,593 records at 5 sites) drawn from yajnadevam_inscriptions.csv (SHA-256 c02e3d7b…)
  reproducibility_status: the recorded population could not be reproduced as written: the execution closed at gate 0.5, CANNOT BE RUN AS WRITTEN; Spec 062 is its calibration repair
  original_verdict: none (closure at gate 0.5, 2026-10-21) (unchanged)

current_evidential_status:
  input_rule_version: 2026-12-03 QC-only ruling, applied retrospectively by the owner's 2026-12-04 decision
  admissibility: primary-input status superseded by the provenance ruling — the derivative input is inadmissible as primary evidence under current rules
  unresolved_limitations: the result's population is an ICIT-lineage derivative whose upstream (the ICIT database itself) the program cannot inspect under its own rules; row-level fidelity to the published corpus is unverified except where a later program check states otherwise; plus the population-reproduction failure itself
  permitted_scientific_use: no result stands to be used; the closure itself is the record — citable only with the retrospective caveat

reanalysis:
  required: yes
  primary_source_available: partially — the layer's primary source is the published CISI corpus: vols 1–2 held complete in program custody, vol 3.1 in portions; no registered primary-material replacement input has been assembled
  preregistration_reference: none yet
