# Spec 132 — Claims

**C132-1.** Spec 132 adds a standard-library-only, secret-free change gate that refuses any non-exempt base-to-head diff without a touched governing specs/NNN-name bundle carrying non-empty spec.md and test-cases.md and an aee-claims.json whose claims each have a unique id, non-empty text, non-empty falsification_tests, and a relative source_ref existing at head, and that strictly validates every bundle whose core files are touched. Does not establish: That the bundle semantically governs the code, that its claims are true, or that review is unnecessary.

*Falsifier:* One fixture diff with a non-exempt path and no valid governing bundle, a missing falsifier, or a bad source_ref that the gate passes.

**C132-2.** Spec 132 gate exemptions are exhaustive and narrow: README.md, non-governance docs Markdown other than docs/REQUIREMENTS.md and docs/TESTS.md, lockfile-only modifications of the three named package-lock.json files, and an empty diff; research, data, backend, frontend, tools, .github, specs, ledger, workflow, manifest, deleted, and renamed-away paths are never exempt. Does not establish: That an exempt documentation change is accurate.

*Falsifier:* One research-only, workflow-only, mixed docs-plus-code, deletion, or rename-away fixture that passes without a governing bundle.

**C132-3.** Spec 132 CI is fork-safe in the tree: top-level contents:read, persist-credentials false on CI checkouts, a strict governance-gate job using full history and pull-request base/head or push before SHAs, and the locally testable install and evidence false-green fallbacks removed, with remaining wrapper exit-code shapes named in the audit. Does not establish: That GitHub branch protection requires any check, or that Actions has run.

*Falsifier:* A CI file with write permissions, a secret or pull_request_target in the governance job, or one of the named install/evidence || true fallbacks still present.

**C132-4.** Spec 132 contributor documentation names main as the base, the small sourced outside path and maintainer-registered invited-contribution path, AI disclosure with a human check, provenance and the LICENSING.md scopes, a ban on sealed, restricted, and pirated material, credit without co-authorship or access promises, the local-CI billing-lock substitution, and that no DCO or CLA is currently required. Does not establish: Any contributor terms, DCO, CLA, or title adoption.

*Falsifier:* Contributor text directing work to develop, requiring a DCO or CLA, or omitting the sealed-material or AI-disclosure rule.

**C132-5.** Spec 132 adds .github/CODEOWNERS for the in-tree-recorded maintainer handle @tbitcs and a pull-request template requiring the governing spec link, provenance, AI disclosure and human check, sealed/restricted declaration, licensing, and tests run, with no stale docs/TEST_SPEC.md reference. Does not establish: That the host enforces code-owner review.

*Falsifier:* A missing CODEOWNERS, a different unrecorded handle, or a template still naming docs/TEST_SPEC.md.

**C132-6.** Spec 132 is local-only and honest about its limits: branch protection not verified, no GitHub write or landing claimed after the connector 403, deploy-cloud untouched, Dependabot gaps flagged not widened, and no ElectroInnovator identity found in local history (the only 11-commit identity is Tristen Pierson), with any such outside contributions left under the MIT terms they came in on. Does not establish: A title transfer, a registered mark, or a landed change.

*Falsifier:* A claimed title transfer or registered mark, an ElectroInnovator author in local history, or a claim of verified branch protection or landing.

**C132-7.** Spec 132 licenses Glossa-Lab software Apache-2.0 going forward under Axiovex stewardship, with canonical license text copied from the operating system common-licenses, the prior MIT license preserved byte-for-byte for prior versions and contributions that came in under MIT, no retroactive relicensing, papers and curated research CC BY 4.0, narrowly defined project metadata CC0, third-party and vendored licenses untouched, sealed and restricted material closed, and the Glossa-Lab name stewarded without a registered-mark claim. Does not establish: That prior MIT recipients lose MIT rights, or that third-party material changed terms.

*Falsifier:* A LICENSE hash different from canonical Apache-2.0, a missing or altered prior MIT text, a retroactive-relicensing statement, or one changed third-party license file.
