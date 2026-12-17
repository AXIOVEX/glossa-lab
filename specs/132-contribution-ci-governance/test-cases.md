# Spec 132 — Test cases

TC-132-01 code plus valid spec bundle passes. TC-132-02 code alone fails.
TC-132-03 missing/empty falsifier fails. TC-132-04 bad, absolute, or escaping
source_ref fails. TC-132-05 research alone fails. TC-132-06 docs-only and
README pass; governance docs fail alone. TC-132-07 workflow alone fails.
TC-132-08 invited contribution (research plus maintainer-added valid bundle)
passes. TC-132-09 lockfile-only modification passes; lockfile plus manifest
fails. TC-132-10 mixed docs plus code fails. TC-132-11 deletion and
rename-away count. TC-132-12 broken core-touched bundle is not laundered by a
valid bundle; records-only old spec plus valid bundle passes. TC-132-13 merge
simulation: two branches registering different specs merge and the gate over
the pre-merge base passes; a same-file conflict is a git conflict, not a gate
pass, and ledger/AEE regeneration after a merge is the ledger gate's job.
TC-132-14 this repository's own Spec 132 diff passes the gate; CI and
contributor files carry the required strings and none of the banned ones.
TC-132-15 LICENSE is canonical Apache-2.0 (pinned hash), prior MIT text preserved byte-for-byte, CC0 text pinned, NOTICE and LICENSING state prospective-only, CC BY, narrow CC0, third-party, sealed closed, and name stewardship without a registered-mark claim; vendored third-party licenses unchanged. TC-132-16 Playwright harness files read PLAYWRIGHT_BACKEND_URL, so an isolated backend on another port is the only backend hit. Executable: `backend/tests/test_spec132_change_gate.py` with temporary git
fixture repositories.

TC-132-17 (amendment 2026-12-17) the tree carries no gitlinks: no
mode-160000 entry in `git ls-files -s`, nothing tracked at or under
`external/decipher-ivc`, `reports/holdat-indus`, or `reports/jambu-dedr`,
the three anchored `.gitignore` entries present and effective under
`git check-ignore`, the amendment record carrying every upstream URL,
exact pin, and licensing caveat, and `restore_jambu_dedr.py` keeping its
URL and pin without claiming the gitlink stays. Falsifier: one gitlink
back in the index, one placed path tracked or unignored, or one pin
missing from the record. Executable: `backend/tests/test_spec132_gitlinks.py`.
Hosted proof is the pull request Actions run: checkout, including auth
removal under `persist-credentials: false`, must pass in every acquired
job; a job that never acquires a runner is no verdict.
