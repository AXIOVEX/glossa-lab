# Spec 135 — Test Cases

Registration-state test cases. Each family case asserts the freeze is
complete and machine-checkable for that family (measures, nulls,
seeds, and bars all stated). Execution results are recorded under
their own execution records, not here.

- TC-135-01 Battery A freeze completeness: the freeze states, for
  each of A1–A6, its measure, its null (where the test carries one),
  the master seed 1352027, the permutation reps where applicable, and
  the bar p < 0.01 with Bonferroni correction within Battery A.
  Registration result: PASS by inspection of
  records/battery-freeze-2027-01-01.md (all six tests stated).
- TC-135-02 Battery B freeze completeness: the freeze states, for
  each of B1–B4, its measure, its null, the master seed, the reps,
  and the bar; B2 carries its explicit data gate in the freeze text.
  Registration result: PASS by inspection of the freeze record.
- TC-135-03 Battery C freeze completeness: the freeze states the
  census admission rule (a concrete file URL returning HTTP 200 with
  document content, or held custody with a pin; an aggregator OA flag
  is never proof), the identical code / nulls / seeds requirement,
  and the bar. Registration result: PASS by inspection of the freeze
  record.
- TC-135-04 Battery D1 freeze completeness: the freeze states each
  D1 leg, its field requirement, its permutation null, and the bar.
  Registration result: PASS by inspection of the freeze record.
- TC-135-05 Battery D2 freeze completeness: the freeze states the
  century binning, the spheres, the Spearman statistic, the block
  time-shuffle null (1000 reps), the bar, and the gate (fewer than 8
  usable century bins = NOT ADMINISTERED with the gate named).
  Registration result: PASS by inspection of the freeze record.
- TC-135-06 Battery D3 freeze completeness: the freeze states the
  calendrical target set {7, 12, 13, 27, 28, 29, 30, 354, 365}, the
  smoothed permutation null, Bonferroni across corpora, the
  chance-match baseline construction for asterism claims, the shape
  gate, and the NOT SUPPORTED recording rule. Registration result:
  PASS by inspection of the freeze record.
- TC-135-07 Custody integrity: no leg's registered input surface
  includes held-out, sealed, or reserve Meroitic material; the freeze
  names the development side only and the NOT ADMINISTERED gate for
  any test whose input would require the excluded material.
  Registration result: PASS by inspection of the freeze record;
  execution-state verification runs at each execution leg against its
  input pins.
- TC-135-08 Ledger immutability at intake: after this spec's claims
  intake, every pre-existing ledger line stands byte-identical and in
  order; the intake appends only this bundle's draft claims. Verified
  by recomputing the ledger canonical hash before and after intake
  per the registration cascade record's method, and by the cascade
  record's line counts. Registration result: recorded in
  records/registration-cascade-2027-01-01.md.
- TC-135-09 D2 no-causation wording: the spec and the freeze contain
  no causal claim form for D2; every D2 statement is in
  correlation-with-stated-null form, and the freeze states that no
  causal claim is registered or permitted for D2. Registration
  result: PASS by inspection of spec.md and the freeze record.
