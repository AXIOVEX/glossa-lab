# Spec 134 record — Deep Language Atlas DLA-R2 publication, 2027-01-01

Act: on the owner's approvals, the Deep Language Atlas repo subpage at
`docs/deep-language-atlas/index.html` is updated from the DLA-R1 build to
the DLA-R2 build of record, and the folder note's release, counts, and
build hash are updated to match. The live research-site redeploy is a
separate act, handed to the Axiovex Systems chat under the standing
research-site direct-upload route; this record does not claim the served
page has changed.

## Authority

Owner approvals, Glossa-Lab chat, 2027-01-01:

- "Publish the DLA-R2 atlas candidate through the atlas's own process
  (recommended)" (13:27 EST).
- "Commission the builder amendment as a recorded Spec 134 build act,
  then publish DLA-R2 (recommended)" (13:31 EST).
- "Approve processing the cloned glossa-lab repo content in
  ~/glossa-work/atlas-r2-publication-2027-01-01 on the mini-server
  (recommended)" (13:40 EST) — the processing approval the platform
  execution-risk check required for this clone.

## Builder amendment (recorded build act)

A first publication attempt stopped at the atlas view builder, which was
pinned to DLA-R1. The builder (`build_atlas_view.py` in the goal
workspace atlas-view package; the template was not changed) was amended
at exactly the proven R1-hardcoded points and nothing else:

- Docstring and release selection retargeted from the DLA-R1 record to
  the DLA-R2 record, with the pin history stated in the docstring; the
  stream-hash assertion now verifies the six streams against the
  DLA-R2 record in `graph/releases.jsonl`.
- Main-view reduction gate updated to the R2 figures: 230 nodes / 237
  edges (R2 adds the CDLI ATF bulk and Perseus Iliad dataset nodes to
  the evidence rail; edges unchanged).
- Source-index gate updated from 26 to 27 sources.
- The two reader-visible gap-count strings are now derived from the
  release data (`len(gaps)`): the gap supernode label reads "Gap
  register · 55 placeholders" and the gaps-view title "55
  known-missing pieces" at R2.
- Integrity label renamed to `stream_hashes_match_DLA_R2_record`; the
  recorded main-view figure updated to "230 nodes / 237 edges".

The amendment act is recorded in the goal workspace at
`files/deep-language-atlas-2026-12-30/atlas-view/VERIFICATION.md`
(DLA-R2 addendum, 2027-01-01), following the 2026-12-31 corrected-build
precedent.

## New build of record

- Path: `docs/deep-language-atlas/index.html`.
- Build: 3,590,193 bytes, SHA-256
  `d5d5020812989ebfbf486d6d38482756ec6de544a92b87f0b259f12916e05836`.
  The file landed by this PR was hash-verified byte-for-byte against
  the goal-workspace build before commit.
- This build supersedes the DLA-R1 viewer-fix build, SHA-256
  `c391964f3043805413c78d7172d4e4c7ce57783e81b4d709530f7b64c960dec4`
  (3,562,406 bytes).
- Data release DLA-R2: 2,769 nodes, 2,763 edges, 11,312 assertions,
  27 sources, 55 gaps, 12 leads.

## Verification (from the build act's own run)

- The six stream SHA-256 values equal the DLA-R2 record — PASS.
- 1,876 drawn edges checked, 0 mismatches — PASS.
- Program-language descent edges drawn: 0.
- Main view 230 nodes / 237 edges; source index 27; leads 12.
- Render verification (headless Chrome on tower-compute, tower copy
  hash-verified identical before rendering): desktop (1440×900) and
  mobile portrait (390×844) screenshots render the plain H1, data
  note, and reduction statement as written; DOM checks found 230 hit
  circles for the 230 regular nodes and both new dataset nodes
  (`dataset:cdli-atf`, `dataset:perseus-iliad`) on the evidence rail;
  click verification opened the CDLI ATF bulk record, the Perseus
  Iliad TEI record, and the Ancient Greek record; view switching
  showed the gaps view's "55 known-missing pieces" title and returned
  to the main view. Mobile landscape and tablet form factors were not
  rendered, as in the R1 verification.

## Landing discipline

This PR touches this bundle record alongside the page change, per the
Spec 132 governance gate requirement recorded in
`records/repo-subpage-publication-2026-12-31.md`. The merge is made
only on genuine per-job CI green with the head SHA verified, and the
branch is deleted in the same motion.
