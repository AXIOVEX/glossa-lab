# Spec 136 — Plan

1. Registration (this leg, 2027-01-01): the wave freeze
   (records/wave2-freeze-2027-01-01.md), the contingency check
   (records/contingency-check-2027-01-01.md), the claims intake
   (C136-1..8, drafts only), the test cases, and the registration
   cascade, following the Spec 135 package and cascade pattern.
   No experiment is executed in this leg, no corpus is acquired
   beyond census-admission verification, and no result is
   registered.
2. Census admission stage: for each candidate in ranking order,
   the admission act (fetch, verify HTTP 200 with document
   content, pin, count-checks as the freeze states). A candidate
   whose route fails is recorded with the attempt on record and
   its gap re-named per its sketch; nothing is substituted.
3. Administration legs, in ranking order, each only on its
   candidate's admission: Linear B (W2-2), Cypriot Syllabic Greek
   (W2-1), Linear A stage 2 (W2-3), Cypro-Minoan (W2-4),
   Proto-Elamite (W2-5), Old Nubian stage 2 (W2-6). Each leg runs
   under the wave freeze's code, nulls, seeds, and bars, and
   files its own execution record.
4. Results claims intake: at each leg's execution, its result
   claims are appended as drafts under that leg's own record,
   with the ledger-growth cascade run per intake.
5. Wave closing record: the wave's verdicts, the power statement
   for the Eteocypriot surface (W2-1's rarefaction share and its
   pre-fixed reading), the D1(ii) disposition from W2-2, and the
   state of every gap the wave touched.
