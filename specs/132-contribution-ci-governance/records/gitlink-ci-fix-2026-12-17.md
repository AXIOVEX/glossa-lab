# Spec 132 amendment — orphan gitlinks removed, hosted CI checkout — 2026-12-17

Tier-1 small bounded fix amending Spec 132. No new AEE claim: the existing
C132 claims already govern CI (C132-3, fork-safe CI in the tree, and C132-7,
third-party terms untouched), so no ledger intake or cascade is made here.
Base: remote `main` `51e3a5f7d1ea7bc40fca862a043a373e70d9921e` at the start
of this work. AI-assisted change, disclosed again in the pull request; the
maintainer check is the merge decision. No submodule content was fetched
for this fix, and no sealed, restricted, or third-party material is added.

## What broke

Spec 132 landed in pull request #922 (merge
`d14a3a3f25f166d4188c368a09927c048ad658b6`). Hosted CI run 50061406926 on
that merge failed in every job that acquired a runner, at
`actions/checkout@v7`, before any test ran. Spec 132 set
`persist-credentials: false` on CI checkouts; while removing its auth
header the checkout action runs `git submodule foreach --recursive`, which
died with `fatal: No url found for submodule path 'external/decipher-ivc'
in .gitmodules`. The macOS shell job was not acquired (runner capacity),
so it carries no verdict from that run either way.

The tree held three orphan gitlinks, mode 160000, with no `.gitmodules`
in any history. Removing only the named one would have failed on the
next, so all three are handled together:

| Path | Pin removed from the tree | Upstream |
|---|---|---|
| `external/decipher-ivc` | `5e7402a2cff08747e8fed4390ec777a1bb54c847` | https://github.com/Sukii/decipher-ivc |
| `reports/holdat-indus` | `c135f4f11e03e86055638a4e75835ce793986042` | https://github.com/holdatllc/Indus-scripts-deciphering |
| `reports/jambu-dedr` | `d5050e5a9671012df416e9c474c75aba41c07f8c` | https://github.com/moli-mandala/data |

## Decision: remove, do not register submodules

Registering these in `.gitmodules` would have made the checkout command
succeed, but it would also have built a standing fetch-and-place route
for material this program has no recorded right to redistribute. The
licensing-safe fix is the opposite: the gitlinks leave the tree, the
three local paths are gitignored, anything placed there stays local and
is never committed, and the provenance that the gitlinks carried (path,
upstream, exact pin) is preserved in this record, where a reader can
actually see it. A bare gitlink with no `.gitmodules` never carried the
URL at all, so this record preserves strictly more than the tree did.

- `external/decipher-ivc` — added 2026-06-08 in commit
  `4f5c0f759b5b1a06c9cf3a6dbdab21193c2e628d` (pull request #49). The pin
  is verified as Sukii/decipher-ivc `5e7402a`, 2026-05-27, "text hidden
  under image recovered": public, no license, PDFs. No code in this
  repository reads `external/decipher-ivc`; the phase321 script and its
  output carry hardcoded Venkatesan readings, and the v3 preprint cites
  GitHub Sukii/decipher-ivc. There is no `DATA_LICENSES.md` row for it.
  With no license there is no redistribution right to register, and
  nothing here grants one. The citation stands as a citation.
- `reports/holdat-indus` — the pin is verified as
  holdatllc/Indus-scripts-deciphering `c135f4f`, 2026-03-22, and that
  upstream repository is MIT. But this program's own record governs how
  the material is held here: `research/indus/DATA_LICENSES.md` records
  the Holdat corpus as proprietary, not publicly available, and not
  redistributed, with permission still awaited in the program records.
  That tension is not resolved by a CI fix, and the safe reading is the
  program's own: no submodule, no fetch route, no redistribution. No
  code reads `reports/holdat-indus`; the corpus the program works from
  lives outside the tree under the gitignored `corpora/` downloads.
- `reports/jambu-dedr` — the pin is moli-mandala/data `d5050e5`, with no
  license information recorded upstream, and DEDR is reference use only
  in this program (`research/indus/DATA_LICENSES.md`).
  `backend/scripts/restore_jambu_dedr.py` already records the upstream
  URL, the exact pin, and per-file hashes, and places 15 verified files
  into `reports/jambu-dedr/`; consumers read those placed files. That
  script is the recovery route, and it needs no gitlink. The historical
  acceptance record said the gitlink stays; it stands unrewritten as the
  record of its date, and this amendment changes the tree rule going
  forward. The script's docstring is updated to say so.

Placed local content survives: a temporary-repository git test proved
that removing a gitlink and gitignoring the path preserves placed
untracked files across checkout (git prints an "unable to rmdir"
warning and the files stay intact). Anyone with a placed DEDR tree keeps
it; it simply becomes ignored local content, never committed.

## Test

TC-132-17, executable in `backend/tests/test_spec132_gitlinks.py`: no
mode-160000 entry in `git ls-files -s` and nothing tracked at or under
the three paths; `.gitignore` carries the three anchored entries and
`git check-ignore` confirms they bite; this record contains every path,
URL, pin, and caveat; the restore script keeps its URL and pin and no
longer claims the gitlink stays. The test forbids every gitlink, not
only these three, so a future legitimate submodule needs a spec
amendment in the same change, with its license recorded. An exported
tree without `.git` skips the index leg only; hosted CI checkouts carry
`.git`, so the leg that matters runs there.

## Limits

This fix removes the checkout failure mechanism; it does not by itself
prove hosted CI green. The pull request Actions run is that proof, job
by job, and a job that never acquires a runner is no verdict. Removing
a gitlink grants no rights in any upstream, resolves no licensing
question, and does not promise any upstream stays available; the pins
above are the record either way. Branch protection and required checks
remain not verified, as Spec 132 already states.
