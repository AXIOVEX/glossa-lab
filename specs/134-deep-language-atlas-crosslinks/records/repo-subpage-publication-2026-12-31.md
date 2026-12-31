# Spec 134 record — Deep Language Atlas repo subpage publication, 2026-12-31

Act: on the owner's order (Glossa-Lab chat, 2026-12-31 08:11 EST), the Deep
Language Atlas page was published into this repository as a subpage and
linked from the README and the programme's Hugging Face dataset cards.

## Repo subpage

- Path: `docs/deep-language-atlas/index.html`, with the folder note
  `docs/deep-language-atlas/README.md`.
- Landed by PR #957 (branch `docs/deep-language-atlas-subpage`, deleted on
  merge), merged 2026-12-31T13:16:33Z, merge commit
  `0264144bb6b42880f3ae2261b81e1416b49e72bb`.
- The page file is byte-for-byte the verified atlas build of release
  DLA-R1, SHA-256
  `c891ba70ade95dc01f11fb0a011fa602d5b594ead8ef78718373b8429ae45415`,
  identical to the page served at
  https://research.axiovexsystems.com/glossa-lab/deep-language-atlas/.
  Content, embedded data, reductions, edge styling, lead markings, and
  framing untouched. This repository has no GitHub Pages surface; the
  folder note states that the in-repo file is the published page of record
  alongside the live research-site URL.
- README: one row added to the Documentation table linking the live atlas
  page (primary target) and the in-repo subpage.

## CI note (Spec 132 gate)

PR #957's CI run (52971124427, head `d3d86d55`) completed 10 of 11 jobs
successful; the Governance gate (Spec 132) failed. Cause, reproduced
locally with `tools/governance/check_change_gate.py` on the PR base/head
pair: the change carried a non-exempt path
(`docs/deep-language-atlas/index.html`) with no governing spec bundle
touched. This record is the bundle-side record of that act. Any future PR
that changes the atlas page file must touch this bundle in the same PR or
the gate will fail again — including the replacement PR for the corrected
public build of the page (public title/H1 wording), which the Axiovex
website fix pass of 2026-12-31 has in preparation; the subpage currently
carries the pre-correction build named above.

## Other surfaces

- Hugging Face dataset card `axiovex/glossa-eteocypriot`: the Deep
  Language Atlas is named in "How to cite" with the live URL, commit
  `d45f4e5dd40ce02faabe93dd3431226622fbab8d` (2026-12-31), verified by
  read-back (byte-identical). A dated history entry was added in the
  card's own format.
- Hugging Face dataset cards `axiovex/glossa-meroitic` and
  `axiovex/glossa-indus`: the same one-line link is prepared but was not
  applied in this pass — the card fetch was rate-limited (HTTP 429) and
  the edit was deferred rather than made from unverified content. Still
  owed.
- The 2026-11-22 hub package in the goal workspace
  (`files/glossa-hub-2026-11-22/`) was not edited: it is a dated handoff
  snapshot, superseded as the standing hub record by the research site's
  Glossa hub, which already links the atlas.
- Not touched, per the order's limits: the research site, any paper text,
  any dataset data files, CONTRIBUTORS.md.

## Follow-on — corrected build replaces the pre-correction build (2026-12-31)

The subpage now carries the corrected public build of the atlas page:

- **Corrected build SHA-256:** `57aa26cf9517035e084db59f75c0f3acf7a7939f2f09066c8bdd2c2f53cccca9` (3,562,175 bytes), replacing the pre-correction build SHA-256 `c891ba70ade95dc01f11fb0a011fa602d5b594ead8ef78718373b8429ae45415`. The corrected build is the build of record: same DLA-R1 data and integrity results, with the public title and H1 in plain wording, a plain data note, and head metadata (description, canonical, social cards) added. It is already live on the research site under this hash.
- The folder README's served-build hash line was updated to the corrected hash in the same PR.
- This PR touches this bundle record alongside the page change, per the Spec 132 governance gate requirement recorded above.
- Authority: the owner's order of 2026-12-31 08:11 EST (atlas page as a subpage from AXIOVEX/glossa-lab, linked from the README and other surfaces), and the owner's approval of 2026-12-31 09:37 EST, in his own words in the Glossa-Lab chat: "Approve processing the cloned glossa-lab repo content on the mini-server (recommended)" — the processing approval the platform execution-risk check required for this clone.
- Also completed since the record above: the two deferred Hugging Face card links were applied on a later pass the same day (axiovex/glossa-meroitic commit `459affaa50b504829b20730dc3503849098887ed`; axiovex/glossa-indus commit `95ad1c6c343f994d734397dd26682d9e68c8c7e4`), each verified by read-back. All three Glossa dataset cards now carry the atlas link.

## Follow-on 2 — viewer-fix build is the final build of this PR (2026-12-31)

This PR was held unmerged until the final build existed, so the subpage
lands once, carrying the final build. The full build sequence for the
subpage file:

1. Pre-correction build, SHA-256
   `c891ba70ade95dc01f11fb0a011fa602d5b594ead8ef78718373b8429ae45415`
   (landed by PR #957).
2. Corrected build, SHA-256
   `57aa26cf9517035e084db59f75c0f3acf7a7939f2f09066c8bdd2c2f53cccca9`
   (public wording and head metadata; the first head of this PR).
3. Viewer-fix build, SHA-256
   `c391964f3043805413c78d7172d4e4c7ce57783e81b4d709530f7b64c960dec4`
   (3,562,406 bytes) — the final build this PR merges.

The viewer-fix build adopts the node-viewer hit-geometry patch at the
source: the patch was first made on the website side to fix node
clicks being intercepted on the live page, and it is now carried in
the Glossa build itself, so the in-repo page and the live page are the
same file. The build is byte-for-byte identical to the file served at
https://research.axiovexsystems.com/glossa-lab/deep-language-atlas/
under this hash. Same DLA-R1 data and integrity results as the
corrected build; the build's integrity gate passed and click
verification passed on the rendered page. The folder README's
served-build hash line was updated to this hash in the same PR.
