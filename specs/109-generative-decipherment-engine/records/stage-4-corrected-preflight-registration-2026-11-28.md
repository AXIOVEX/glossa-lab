# Spec 109 — Stage 4 Corrected Preflight Registration (2026-11-28)

**A revision study of one control construction of the
Stage 4 preflight (Part 5), registered and executed as
records inside this spec's records/ directory, on the
convention of `records/g1-revision-registration-2026-11-27.md`:
no new spec number, no claims-ledger movement, and the
discipline that the revision is of the design, never of
any bar.** Filed before any computation under it. The
original Stage 4 code, freeze, preflight, outcome, and
close records are preserved unedited; the Round Q
addenda record is preserved unedited. Nothing in this
study's records carries licensing language, resolves
or presumes
OD-O-2, or states or implies any standing for
the Eteocypriot program as a whole.

## 1. The defect and the qualification it answers

The Stage 4 freeze (`records/stage-4-freeze-2026-11-27.md`,
SHA-256 `80ec9c9f5cdd0a3f362d1c2679277ec967f899d2fea541e3e5769d0c36d216dd`)
specifies the clause S shuffle control at §6, verbatim:
"the same run with the planted derived spellings' sign
labels permuted by a fixed derangement per corpus; the
shuffle median must be < 0.5 × the right median".

The Round Q addenda
(`records/stage-4-round-q-addenda-2026-11-28.md`, SHA-256
`da187ac3544f6b47d4f272b7dca6328e61cd64e267616affe80300b515b7f25a`)
§(a) (row Q-E-1) establishes that the executed
construction does not deliver that property: in
`stage-4-harness.py` the label list is shuffled once
(PRNG seeded from sha256(seed_string + "-shuffle")) and
rotated once if any fixed point exists; that does not
guarantee a derangement and no final check is
performed. The reconstructed fixed points are:
replication 1 lo, so (so IS an active planted anchored
label); replication 2 none; replication 3 none;
replication 4 o, ma, mi; replication 5 re. Three of the
five executed shuffle controls are therefore not the
registered derangements. The verifier
`stage-4-verify.py` repeats the same construction, so
its agreement verified reproducibility of the reported
figures, not the missing property — a shared verifier
gap, as the addendum files it.

The qualification of record, as filed by the addendum
and carried since by the program's dispositions, is:
**numerical floors met on the executed controls; the
registered derangement construction not met.** This
study answers that qualification, and only that
qualification. It is a control-conformance defect, not
proof that a correctly deranged control would fail the
recovery threshold; whether it would is exactly what
this study measures.

## 2. The single design correction

The shuffle control's per-corpus mapping is a **true
derangement of the 35-label synthetic pool**
(`SYNTH_LABELS` of the filed harness), constructed by
**rejection sampling from the same seeded PRNG stream
the original used**: the PRNG is seeded from
sha256(seed_string + "-shuffle") exactly as the
original construction seeded it (the same seed strings
`spec109-s4-synth-1..5`, the same seed derivation, the
first 16 hex digits of the digest as the integer seed),
and successive shuffles of the 35-label list are drawn
from that one stream until a shuffle with **zero fixed
points** is drawn; that shuffle is the corpus's mapping.
Before any scoring, each mapping is **mechanically
verified to have zero fixed points**; a mapping failing
that check is a STOP, filed, and no figure is produced
from it. The five mappings and their draw counts are
filed in the raw output.

Nothing else changes. In construction, everything else
is byte-identical to the original preflight:

- **The same five synthetic corpora**: the same seed
  strings `spec109-s4-synth-{1..5}`, the same builder
  (the filed harness's own construction code, imported
  at its pin), the same admission rule (construction
  assertions, `-try{n}` rebuilds filed; the original
  admitted all five on their first attempts).
- **The same generator**: `stage-4-harness.py`'s
  generator code unchanged — the corrected harness
  imports the filed harness (SHA-256
  `c9776d3e88bf86a127b8f7b863086b9dbfd386575e6dc513ddb1508210d44a53`)
  and runs its derivation, alignment, variant, ranking,
  and recovery code; no generator figure is computed by
  new generator code.
- **The same clause N**: the filed anchor facts, exact
  reproduction, 9 checks.
- **The same floors**: clause S median recovery
  **≥ 0.80**; shuffle median **< 0.5 × the right
  median**; clause N **9/9 exact**. No floor moves.
- **The same two-implementation agreement requirement**:
  a corrected verifier
  (`records/stage-4-corrected-verify.py`) independently
  constructs the derangements by the registered rule of
  this section, verifies the harness's filed mappings
  are true derangements, and recomputes every figure of
  the corrected preflight from the pinned sources and
  the custody corpora. A disagreement between the two
  implementations is a STOP, filed; no outcome is filed
  on disagreed figures.

## 3. Express scope limit

**The ranking is NOT re-run.** The ranked candidate set
of `records/stage-4-outcome-2026-11-27.md` and the
**RANKING NULL** verdict stand regardless of this
study's outcome. The derangement defect touches only
the clause S controls; the ranking's own permutation
null (freeze §5: uniform permutations of the filed
35-mark development inventory, B = 999, seed 109401) is
a different construction, already independently
reproduced by Round Q (the addendum §(a) files the
reproduction: distribution 0: 888, 1: 3, 2: 107, 4: 1
over 999 permutations; 99th percentile 2; observed top
score 2). This study produces no output on any
undeciphered material: clause N reproduces the filed
anchor facts of Specs 096 and 104, and clause S runs on
synthetic corpora only.

## 4. Outcomes, stated in advance

- **PASS in full** (clause N 9/9 exact; clause S median
  recovery ≥ 0.80; shuffle median < 0.5 × the right
  median on the corrected derangements; the two
  implementations in agreement): the outcome filing
  records that **the Stage 4 preflight conformance is
  met in full on the corrected controls**, restoring
  the conformance the qualification suspended. The
  qualification's history stands unedited in the Round
  Q addenda; this study edits no earlier record.
- **FAIL** (any floor missed on the corrected controls,
  or a two-implementation disagreement): **the
  qualification hardens as filed** — numerical floors
  met on the executed controls; the registered
  derangement construction not met — and the corrected
  run's figures are filed as the evidence.

No other outcome language is permitted. No floor moves
under any outcome, and no standing, verdict, or tally
in any program moves under any outcome of this study:
in particular RANKING NULL stands either way (§3).

## 5. Claim determination

No new claim is intaken for this study, and the claims
ledger does not move in its landing, on the
g1-revision-registration pattern: this study asserts no
new proposition — it re-executes one registered control
under its registered construction, at the registered
floors, and files the result. The preflight conformance
test is re-run for the corrected control in the close
record, as the revision convention files it.

## 6. Provenance

Corrected harness: `records/stage-4-corrected-harness.py`;
corrected verifier: `records/stage-4-corrected-verify.py`
(executed pins carried in the outcome record). Raw
output and synthetic corpora to custody under
`glossa-custody/spec109/stage-4/corrected-preflight-2026-11-28/`,
never committed; the outcome record
(`records/stage-4-corrected-preflight-2026-11-28.md`)
carries the figures, the five mappings' verification
evidence, and the custody pins. Custody terms hold as
in the original stage: custody files uncommitted,
statistics and records only.

**AI disclosure:** executed by an AI agent (Muse, via Muse)
at the direction of Tristen Pierson, per constitution sec. VI.
