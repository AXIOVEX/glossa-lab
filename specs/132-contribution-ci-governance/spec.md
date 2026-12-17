# Spec 132 — Contribution and CI governance

**Status: local branch only, 2026-12-14. Not pushed, no pull request, not
landed. Branch protection / required checks not verified.**

Base main `ac78f5ceffcc8871587317dd44c6e4455a7e5698`; specs through 131 in
tree, so 132 is next. Audit: `records/audit-2026-12-14.md`.

## Change gate design

`tools/governance/check_change_gate.py`, Python standard library only, no
network and no secrets, so it is safe on fork pull requests. Given a base and
head, it diffs from their merge base to head (`--name-status`, renames
detected; both sides of a rename or copy count, deletions count) and reads
bundle files from the head tree, not the working copy.

- Exempt, exhaustively: `README.md`; Markdown under `docs/` except
  `docs/governance/**`, `docs/REQUIREMENTS.md`, and `docs/TESTS.md`; and a
  change whose every path is a modification of `package-lock.json`,
  `frontend/package-lock.json`, or `cloud/edge/package-lock.json`
  (lockfile-only). An empty diff passes. Nothing else is exempt: not
  `research/`, `data/`, `backend/`, `frontend/`, `tools/`, `.github/`,
  `specs/`, the ledger, `CONTRIBUTING.md`, `.gitignore`, manifests, or
  workflows. A Dependabot workflow or manifest pull request therefore needs
  a governing spec bundle like any other change.
- Any non-exempt path requires at least one governing spec bundle touched in
  the same change: a `specs/NNN-name/` directory whose head tree carries
  non-empty `spec.md` and `test-cases.md` and an `aee-claims.json` with a
  non-empty `claims` list, unique ids, and per claim a non-empty `id` and
  `text`, a non-empty `falsification_tests` list of non-empty strings, and a
  relative `source_ref` that exists at head (resolved against the spec
  directory first, then the repository root; absolute paths and escapes are
  refused).
- Every bundle whose core files are touched must validate; a valid bundle
  elsewhere does not launder a broken touched bundle. A records-only touch
  in an older, pre-bundle spec is non-exempt but is not itself a governing
  bundle, so it still needs one in the same change.
- Invited outside contributions: the contributor need not learn spec-kit.
  The maintainer registers the spec bundle and adds it to the contributor
  branch or pull request before merge; the gate checks the combined diff and
  does not check authorship. The ledger intake/cascade and AEE regeneration
  stay maintainer work, checked by the existing ledger gate.

The gate proves a bundle is present and well formed. It does not prove the
spec actually governs the code, that claims are true, or that tests are
adequate; review still does that, and CODEOWNERS routes review.

## CI and contributor surface

CI gains a strict `governance-gate` job (full history, pull-request base and
head SHAs; push `before` SHA, with a first-push fallback to the head parent or
the empty tree), top-level `permissions: contents: read`, and
`persist-credentials: false` on CI checkouts. Install and evidence
false-greens that were locally testable are made strict; the remaining
wrapper exit-code shapes are named in the audit. `CONTRIBUTING.md`, the pull
request template, and `.github/CODEOWNERS` (`@tbitcs`, from the in-tree
record) are rewritten for main, small sourced pieces, the maintainer-
registered invited path, AI disclosure with a human check, provenance and
licensing, no sealed/restricted or pirated material, credit without promises
of co-authorship or access, and the local-CI billing-lock substitution.

## Licensing and limits

No DCO or CLA is required or adopted. Owner clarification 2026-12-14 supersedes the earlier same-day MIT/lawyer notes: no lawyer gate, Axiovex steward, Apache-2.0 for software going forward from this change, MIT preserved for prior versions and for contributions that came in under MIT (no retroactive relicensing of anyone's work), papers and curated research CC BY 4.0, narrowly defined project metadata CC0, third-party terms untouched, sealed/restricted closed, Glossa-Lab name stewarded by Axiovex with no registered mark or title transfer beyond the ruling claimed. Scopes are defined in LICENSING.md; canonical license texts are copied from the operating system's common-licenses, never retyped. Branch protection is not verified
and no check is claimed host-required. No GitHub write of any kind.

Playwright harness isolation: every e2e/config/test file that addresses the backend reads PLAYWRIGHT_BACKEND_URL (default http://127.0.0.1:8001), so local lanes can run an isolated throwaway backend without hitting another service on 8001.

## Amendment 2026-12-17 — orphan gitlinks and hosted checkout

The status line at the top is the 2026-12-14 record. Spec 132 has since
landed (pull request #922, merge `d14a3a3f25f166d4188c368a09927c048ad658b6`),
and hosted CI run 50061406926 on that merge exposed a defect the local
lanes could not: with `persist-credentials: false`, `actions/checkout`
runs `git submodule foreach --recursive` while removing its auth header,
and three orphan gitlinks (mode 160000, no `.gitmodules`) made that fatal
in every acquired job. Record: `records/gitlink-ci-fix-2026-12-17.md`.

The tree carries no gitlinks. `external/decipher-ivc`,
`reports/holdat-indus`, and `reports/jambu-dedr` are removed as gitlinks
and gitignored as local placed paths; placed content is never committed.
No submodule is registered for them: one upstream carries no license, one
is recorded in this program as proprietary and not redistributed, and one
is reference use only. Their upstream URLs, exact pins, and licensing
caveats live in the amendment record, and the DEDR pin also stays in
`backend/scripts/restore_jambu_dedr.py`. A future submodule needs a spec
amendment in the same change, with its license recorded, because
TC-132-17 forbids every mode-160000 entry. No new AEE claim: C132-3 and
C132-7 already govern this. Hosted CI green is proved by the pull request
Actions run job by job, never claimed from local lanes alone.
