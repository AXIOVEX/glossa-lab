# Spec 134 — Plan

1. Census (Phase 1, done 2026-12-30): inventory repo data, the claims
   ledger, Spec 108 streams, the 2026-11-22 hub graph, HF datasets (per the
   2026-12-29 audit), custody indexes (metadata only), and external
   catalogues with access labels. Gaps named, never filled by invention.
2. Canonical graph v0 (done 2026-12-30): builder script on tower-compute
   imports Spec 108 WLG-R1 and the hub graph (deduplicated by label),
   intakes the claims ledger as claim nodes, builds Indus sign/site/material
   and motif nodes from canonical aggregates, Eteocypriot text and sign
   nodes from the Spec 096 corpus surface, Meroitic formative and coverage
   assertions from Spec 097/102/124 records, and dataset nodes for external
   catalogues. Validation gates run as test cases TC-134-01..06.
3. Analyses (done 2026-12-30): structural profiles with permutation nulls
   (500 reps, seed fixed); site x sign diversity from canonical objects;
   bridge/orphan/component mining on the core graph excluding claim nodes;
   missing-edge candidates from shared context. All reported as
   measurements, not interpretations.
4. Lead register (done 2026-12-30): 12 leads, each with basis, falsifier,
   and the test that would settle it. No standing moves.
5. Wireframe (done 2026-12-30): one rendered HTML frame for owner approval.
6. Phase 2 (not commissioned): WALS/PHOIBLE ingestion delta, per-site
   motif recounts, semantic-field census of the Spec 102 mapping table,
   and any lead promoted only by its own registration.
