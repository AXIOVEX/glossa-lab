# Spec 134 — Test Cases

- TC-134-01 Edge resolution: every edge's subject and object exist in
  nodes.jsonl. Phase 1 result: PASS (778 edges, 0 unresolved).
- TC-134-02 Program-language descent ban: zero descent edges touching the
  Indus, Eteocypriot, or Meroitic language nodes. Result: PASS (0/0/0);
  their affiliation edges are hypothesised-affiliation only (Indus 3,
  Eteocypriot 4, Meroitic 4).
- TC-134-03 Population discipline: no population/genetic record typed as a
  descent edge; Spec 108 POPULATION_MOVEMENT records (7) enter as
  assertions. Result: PASS.
- TC-134-04 Provenance wrapper: every edge carries evidence class,
  confidence label, source locator, scope, review state; every assertion
  carries the wrapper. Result: PASS (0 missing).
- TC-134-05 Custody discipline: custody sources contribute line counts and
  SHA-256 pins only; the Spec 097 corpus index recomputes to the P-3
  amended pin 56a615e3…91 (652 lines). Result: PASS.
- TC-134-06 Ledger immutability: claims ledger recomputes to canonical
  SHA-256 8971f358…ea65 after the build. Result: PASS.
