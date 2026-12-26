# Contributing to Glossa-Lab

Glossa-Lab is a research program for the computational study of ancient and
undeciphered writing systems, stewarded by Axiovex. Contributions are welcome
in small, sourced pieces. Governance lives in `AGENTS.md`,
`.specify/memory/constitution.md`, and `docs/governance/`.

## The short version

1. Branch from `main` and open your pull request against `main`. (`develop`
   is an old diverged branch, not the contribution base.)
2. Keep the change small and sourced: one fix, one table, one check, with
   where every fact and row came from.
3. Say what you ran, disclose any AI assistance, and check the result
   yourself. A human is responsible for every submission.
4. Never include sealed, restricted, pirated, or private material.

Documentation fixes (the README and ordinary `docs/` Markdown) and
lockfile-only updates need no spec. Everything else is governed by a spec
bundle in the same pull request (see below); CI checks this mechanically.

## Outside contributions, and the invited path

You do not need to learn this project's spec tooling to contribute. Open an
issue or a small pull request with the sourced change and its evidence. If the
maintainer invites the change in, the maintainer registers the spec bundle
(`specs/NNN-name/` with claims, falsifiers, and test cases) and adds it to
your branch or pull request before merge, and runs the ledger intake. Your
commits stay yours and your credit stays on them. Contributors are credited
in `CONTRIBUTORS.md`.

If you already work in the spec flow, include the bundle yourself:
`specs/NNN-name/spec.md`, `test-cases.md`, and `aee-claims.json` where every
claim carries a falsifier (a stated way it could be wrong) and a `source_ref`.
A claim without a falsifier is not a Glossa claim.

## Evidence rules

- Every data row, citation, and reading names its source, and you have opened
  that source yourself. No uncited material enters a corpus.
- No sealed or restricted corpora, no pirated texts or scans, no material you
  do not have the right to redistribute, and no private correspondence or
  third-party contact details. Contributing grants no access to sealed data.
- AI assistance is disclosed plainly in the pull request: what tool, what it
  did, and what you checked by hand. Invented citations are the known failure
  mode; verify every reference against the original.
- Credit is recorded where the work lands. Contributing promises no
  co-authorship, pay, or access; authorship is decided per paper, on the work.

## Checks

Run what your change touches and report exact results, including failures:

- Backend: `pytest` in `backend/` (CI ignores the two GPU test files), `ruff`
  on changed Python.
- Change gate: `python tools/governance/check_change_gate.py --base <main-sha>`.
- Ledger gate, if you touched the ledger or generated layers:
  `python tools/ledger/check_ledger_gate.py --all`.

GitHub Actions on this repository is currently billing-locked, so hosted runs
can start zero steps and produce no verdict. The landing verdict is the local
test suite run on the exact tree being landed, stated on the pull request; the
Actions re-run stays owed as verification debt only. A zero-step run is never
reported as green.

## Licensing

See `LICENSING.md`. In short: software is Apache-2.0 going forward (prior
versions and contributions that came in under MIT remain under MIT), papers
and curated research are CC BY 4.0, narrowly defined project metadata is CC0,
third-party material keeps its own terms, and sealed material is closed. By
submitting a contribution you submit it under the license that applies to that
kind of material, and you keep your copyright. No DCO sign-off and no CLA is
currently required; if that changes, it will change here first and only for
future contributions.
