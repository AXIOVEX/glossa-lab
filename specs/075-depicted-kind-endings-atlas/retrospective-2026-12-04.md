# Retrospective status — 2026-12-04

## Spec 075 — Depicted-Kind Endings Atlas on the Shakti Corpus (Phase-441)

Owner decision (RT-I1, 2026-12-04): the 2026-12-03 ruling that
ICIT-lineage derivatives are cross-check (QC) material only, never
study inputs, applies **retrospectively** to this study, under the
three-status record. This file sits alongside the historical
registration; nothing in the original record is altered, and no
verdict is changed. Central record: Glossa-Lab program record
`hidden_files/redteam-2026-12-04/icit-retrospective-2026-12-04.md`
(red team findings I-4/I-5; census gap RT-I1).

historical_execution:
  registered_input_rule: the study corpus is the Shakti corpus entire (sanitized_corpus.json, SHA-256 345241b1…; 5,704 rows / 5,536 analyzable), graded by the 2026-10-22 provenance audit's row grades (3,212 documented-lineage / 2,087 undocumented-corroborated / 405 undocumented-uncorroborated); the spec carries its lineage block on its face
  reproducibility_status: split by leg — the execution ran twice with byte-identical results on the pinned deposit (reports/phase441_results.json, SHA-256 f55ae911…); the S3 leg's basis is NOT REPRODUCIBLE from the deposit: S3's population is the documented + corroborated population, and the corroborated tier (2,087 rows) is a grade no one can recompute from the deposit (2026-10-25 program red team, cell C-5). The tier is not reconstructed here; that is gap RT-I6, separate
  original_verdict: the four per-kind verdicts as recorded (2026-10-25), with sensitivities S1–S3 agreeing with the primaries in every word (unchanged)

current_evidential_status:
  input_rule_version: 2026-12-03 QC-only ruling, applied retrospectively by the owner's 2026-12-04 decision
  admissibility: primary-input status superseded by the provenance ruling — the derivative input is inadmissible as primary evidence under current rules
  unresolved_limitations: every S3 quantity is conditioned on a tier whose derivation cannot be recomputed from the deposit; the remaining legs are conditioned on the deposit's documented and uncorroborated grades as pinned
  permitted_scientific_use: historical record only — not confirmatory evidence under current rules until reanalysed on primary material; citable only with the retrospective caveat (no summary without the caveat until reanalysis lands)

reanalysis:
  required: yes
  primary_source_available: partially — reanalysis under current rules must run on the underlying published corpora (CISI vols 1–2 held complete, 3.1 in portions), not on the deposit; the deposit itself is held restricted-local but is the derivative, not a primary source; no registered primary-material replacement input has been assembled
  preregistration_reference: none yet
