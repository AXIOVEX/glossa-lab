# Spec 125 — T009 benchmark construction record (2026-12-09)

Construction executed under T009 on branch
`spec-125-t009-construction` off the merged registration
(main at `8b688312`), by `records/t009-builder.py` over
exactly the artifacts pinned in Spec 125 §2 — the four
join artifacts and the corpus of record, all five pins
verified byte-exact by the builder before any read
(texts-full.csv `b731c7dd…`, objects-full.csv
`3a34bfb9…`, join-summary.json `e66da727…`,
page-accounting-full.csv `4009b876…`,
inscriptions.jsonl `1e91e3a0…`). No other input was
consumed. No model was trained, nothing was scored, and
no recogniser output exists under this spec.

## Universe (§3.1), measured

Of the join's 1,102 attestation records, **203** carry a
key whose partition class is CORPUS_DEVELOPMENT. Grouped
into (text, witness) items — an inscription text as
witnessed on a specific witness page set — the universe
is **166 items over 114 distinct keys**. The join holds
137 CORPUS_DEVELOPMENT keys; 23 of them carry no
attestation record (their witness pages produced no
body-hit attestation) and contribute no item. Every
other partition class was excluded at the universe step.
152 of the 166 items attest texts present in the frozen
corpus of record.

## Tiers (§3.2), measured yields

Assignment is by the strongest verification carried on
file, with demotion to T4 by default:

| Tier | Items | Basis |
|---|---|---|
| T1 | 0 | No sign-level alignments exist in the pinned artifacts; nothing on file verifies sign-image correspondence for any item. |
| T2 | 0 | No line-image to transliterated-line joins exist in the pinned artifacts; the attestations' page lines are OCR of printed pages, not transliteration joins. |
| T3 | 43 | The item's witness pages include a page flagged as an image page in the pinned page accounting, and the page's identity as a witness of the inscription is established by the join attestation (extraction verified at the join's fj5 standard: critical-span agreement 1,282 of 1,307 REM instances, 98.1 percent). |
| T4 | 123 | The attestation joins the key to witness pages carrying no image flag; no verified image-to-inscription join on file (demotion by default). |
| T5 | 0 | Synthetic items are derived at training time under registered transforms and inherit their sources' splits; none are constructed here. |

**Per-register counts.** No per-text script register
(cursive vs hieroglyphic) is recorded in the pinned
artifacts — not in the join files and not in the corpus
of record — so every item files register as
*unrecorded*, and the per-tier per-register table is
the unrecorded row: T3 43 unrecorded, T4 123 unrecorded.
Per-track yields cannot be separated until register is
assigned; see the scale statement below.

## Splits (§3.3), measured

Grouping keys: object identity and witness family,
closed transitively, groups never divided.

- **Object key.** A candidate Object row's identity
  where the item's witness page is among the row's
  evidence pages; otherwise the inscription text
  itself (`text:<REM key>`). Measured: **no universe
  item's page falls on any of the 41 candidate Object
  rows' evidence pages**, so all 166 items carry the
  text-default object key, and the candidate rows
  contribute no grouping key to this universe (G-C5).
- **Witness family.** The registration defines the
  family by "the witness's publication and plate
  lineage as recorded in the join". The join records
  lineage at the witness image: items sharing a witness
  **image page** (same file and page, image flag set)
  are one family; a page carrying no image has no plate
  lineage to share and confers no family relation. The
  coarser readings were measured and are filed here
  because they cannot be the registered meaning:
  family as the witness *file* closes the universe into
  **one group of all 166 items**, and family as any
  shared witness *page* gives 27 groups with a largest
  of 111 — both chain through co-discussion of the same
  inscriptions across the journal literature (single
  article pages attest up to 11 universe texts), which
  is a property of the secondary literature, not of any
  witness image, and either reading makes §3.3's own
  directive (form three grouped splits) unsatisfiable
  in principle. Under the adopted reading the closure
  gives **96 groups**.

Assignment is deterministic (groups largest first by
size and group hash, each to the split furthest below
its target share: train 0.70, validation 0.15, test
0.15). Result: **train 116 items (T3 39, T4 77),
validation 25 (T3 2, T4 23), test 25 (T3 2, T4 23)**.

## Gates (§3.4), executed by the builder's verify mode

- **G-C1 PASS** — closure recomputed over the filed
  manifest: 96 groups, zero straddles.
- **G-C2 PASS** — every one of the 166 items carries
  exactly one tier with its verification basis stated;
  basis-less items stand at T4 (123 of them, basis
  stated as the demotion rule).
- **G-C3 PASS** — every manifest item's partition class
  cross-checked against the pinned join: zero items
  from HELDOUT, RESERVE, CANDIDATE_NEW_SEALED, or the
  named validation-reserve stems.
- **G-C4 — the freeze below**, pinned in this record
  before any training run exists under this spec.
- **G-C5 PASS** — the manifest carries no label field
  of any kind; the candidate Object rows appear only
  as (unused, measured above) grouping keys; no item
  label derives from an Object row, and no row is
  promoted.

## The freeze (G-C4)

- Manifest: `records/benchmark-manifest-v1.json`,
  SHA-256
  `531eba5bb7edf0734ebc065807d87d648ca7ad040be00ce322a3f18a76d494b6`.
- Test membership: 25 items — B125-0015, B125-0030,
  B125-0031, B125-0035, B125-0059, B125-0060, B125-0065,
  B125-0066, B125-0070, B125-0079, B125-0080, B125-0085,
  B125-0099, B125-0100, B125-0102, B125-0103, B125-0111,
  B125-0113, B125-0120, B125-0122, B125-0123, B125-0129,
  B125-0135, B125-0150, B125-0166 — SHA-256 of the sorted
  membership list
  `1bd6c85644b59d8761839f3ff7c78a9d42843b9fe720b08594c4d0cce0693e4d`.
- Test material is frozen as of this record. Any later
  change to test membership is an amendment that
  re-freezes the whole benchmark (§3.3).

## Scale honesty (§3.5)

The measured yields fall short of the census guidance
for both tracks, and the shortfall is the construction's
headline finding. The entire verified inventory is 43
T3 image joins; there is no T1 sign-alignment and no T2
line-transcription material on file at all, and register
is unrecorded, so the 43 cannot even be divided between
the cursive track (guidance: on the order of 800
transliterated lines) and the hieroglyphic track
(guidance: a few thousand boxed signs). **No evaluation
registration may cite this benchmark as sufficient for
either track.** The gap is a kind-2 gap (what we need
that we do not have), with the route the census design
already names: annotation under the census two-pass
protocol over the T3 inventory and the development
corpus's held transliterations, manufacturing line and
box ground truth by alignment, with register assigned
in the same pass. That annotation program is a separate
commission; this construction measures the gap and does
not lower any tier rule to manufacture yield.

## Merge outcome (2026-12-09)

PR #917 merged at `4a21f0f9538e2edefaf6f817f708798f3a95e219`.
GitHub Actions run 48290598551 returned no verdict (all 10
jobs failed in 3–4 seconds, 0 steps executed in total,
verified through the API); the PR landed under the fleet
local-CI substitution on the exact-tree results (full
backend suite 3,101 passed / 0 failed; ledger gate 32
PASS / 0 FAIL / 1 NOT-RUN), with the substitution note on
the PR. The Actions re-run owed for this head joins the
same tracked item as PR #915's landing. The landed
manifest on main re-hashes to the freeze pin above
(`531eba5b…`). The branch and the construction clone were
deleted in the same motion as the merge. Spec 125's
registered work is complete: registration landed (PR
#915) and construction landed with the test freeze
pinned; any recogniser evaluation requires its own later
registration, and performance bars remain reserved to it.
