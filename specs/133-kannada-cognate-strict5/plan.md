# Spec 133 — Plan

1. Maintainer registration on top of the contributor's PR #925 head
   `0ec5fddc5bdc07aeac559c2e3c0167413b60822f`, local branch
   `spec-133-kannada-strict5` only; no push, no GitHub write. Audit
   record, spec, claims with falsifiers, test cases, AEE bundle.
2. Citation and license entries: root `CITATIONS.md` E.6 (Kittel
   revised edition via DSAL) and a DSAL Kittel row in
   `research/indus/DATA_LICENSES.md`. Reference use only; no DSAL text.
3. Executable test `backend/tests/test_spec133_kannada_strict5.py`
   pinning the CSV against `anchor_table.csv` and the DSAL-verified
   DEDR numbers and Kittel pages from the 2026-12-14 / 2026-12-18
   audit.
4. AEE after-plan assessment over the bundle, filed in `records/`;
   the outcome is reported as returned, never forced. Change gate
   against main. Ledger gate in PR scope (ledger untouched; intake and
   cascade deferred to the landing leg per spec.md, following the
   Spec 131 registration precedent).
5. Landing leg, separate and not authorized by this prep: push the
   bundle to the contributor branch under maintainerCanModify, approve
   the fork CI run, run ledger intake and the full cascade over the
   registration commit, run the full local lanes on the exact tree,
   then a merge decision to the owner.
