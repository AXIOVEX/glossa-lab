# Spec 129 execution record — 2026-12-07

Executed exactly as registered, in the worker clone at
`/home/tpierson/.syncyard/worktrees/glossa/spec129-cross-family-checks-2026-12-07/clone`,
by `records/execution-2026-12-07.py` over the pinned custody objects
(all pins verified before any scoring; a pin mismatch would have
exited under KC-2 — none occurred). Results filed at
`records/execution-results-2026-12-07.json`. TC-129-05: a full
re-run reproduces the filed results byte-for-byte (PASS).

Outcomes on the face: **PF-0 PASS. M-1 closed as a filed design
finding (its conformance preflight is unsatisfiable as registered).
M-2 executed in full. M-3 closed as a filed design finding (its
conformance preflight fails on one anchor's homography in the frozen
gold data).** No bar was moved; no failed preflight was repaired
mid-execution; the two closures are the registered discipline
working as registered, and each carries its mechanism and the
successor-design consequence below.

## PF-0 — frozen-machinery reproduction: PASS

Spec 119's gate values reproduced exactly through the frozen
pipeline: R1 S = 4, p = 0.032596740325967405; R2 S = 1,
p = 0.824017598240176 (seed 20261120, nperm = 10000). The machinery
every method depends on is intact.

## M-1 (family → Meroitic) — CLOSED, design finding F-129-1

PF-1 failed, so M-1 produced no scoreable output, as registered.
The planted leg's reading: statistic **2.5**, null 99th percentile
**2.5**, normalized Δ 0.204. The statistic 2.5 is the maximum the
M-1 statistic can attain at S = 6 (all six hits anchor-mapped:
6 − 6 × 7/12 = 2.5), and the permutation null attains the same
maximum with probability ≈ 0.0076 per draw (7 of 924 label draws),
so at B = 999 the nearest-rank 99th percentile lands on the maximum
itself. TH-2 requires the statistic to **exceed** the 99th
percentile strictly; a maximal planted signal therefore ties the
bar and cannot pass. The balanced leg behaved as required
(statistic −0.5, no pass). Finding F-129-1: the registered M-1
conformance control is unsatisfiable at S = 6, B = 999 under the
strict-exceedance rule. A successor registration should plant at an
S whose attainable maximum clears the null's attainable tail, or
register a ≥ rule with a stated tie treatment. The question M-1
posed (does each family's hit pattern concentrate on the
anchor-mapped concepts beyond its Spec 119 prior?) is **not
answered** by this execution; it is not answered negatively either.
No M-1 claim is scored, supported, or opposed by this spec.

## M-2 (Meroitic → family) — EXECUTED

Preflights: PF-2 PASS and PF-1 M-2 PASS (planted rate 0.3488
against null p99 0.1860, Δ 0.2447; the all-"zzzz" control returned
rate exactly 0, and no anchor skeleton starts with z, as asserted).
Population: 86 unquarantined entries, 9 anchors, 21 languages, all
NES (the supply asymmetry is the register's first entry, D-129-1:
no unquarantined Afroasiatic supply exists, so this direction runs
for NES only; the quarantined contact pool entered no scored
population).

- **Leg 1, propagation verification: 20 violations of 86 entries.**
  abr carries 16 entries filed under concept PERSON against the
  registered expectation MAN (from the anchor's gold gloss through
  the frozen CONCEPT_MAP route), none flagged concept-adjacent;
  qo carries 4 entries filed under THIS where the route yields no
  expectation for the anchor's gloss ("this (demonstrative)" is not
  in CONCEPT_MAP), none flagged. asr's 6 FLESH entries are filed as
  adjacent supply under their concept_adjacent flags, as
  registered. The violations are a property of the pool/machinery
  join as filed; they are reported, not repaired.
- **Leg 2, entry-level match rate: R = 0.1163 (10 of 86).** Hits
  concentrate in ato (9 of 24) and st (1 of 5); every other scored
  anchor has none. TH-2 is **not passed** (null p99 0.1279;
  Δ 0.0463 against the 0.05 floor). Under the registered asymmetry
  rule the rate is recorded as supply and match facts only; it is
  not corroboration of NES affiliation in any wording, and the
  concentration in ato is a match fact, not a finding for the
  family.
- **Disagreement register (rule B), 8 entries as filed in the
  results JSON:** D-129-1 the supply asymmetry above; D-129-2..8
  absence-against-prior-mass findings for the seven scored anchors
  with entries but no hit: abr (23 entries), asr (6), kdi (5),
  ked (6), l- (7), mlo (6), qo (4). Wording disclosure: the filed
  statements say "the NES prior places its mass on the basic
  frame"; the registered prior is uniform over the scored frame
  (§3), which is the basis on which all seven filings stand. Under
  a narrower reading of §6's "a class the prior covers" (classes
  represented in the 12-concept anchor mapping, basic only), the
  asr filing (cultural class) would not stand; the other six stand
  under either reading. The results JSON is unedited; this note is
  the correction of record.

## M-3 (language ↔ context) — CLOSED, design finding F-129-2

PF-3 failed, so M-3 produced no scoreable output, as registered.
The longest-form leg passed (the longest gold form is tewiseti and
attributes to tewiseti) and the negative control passed (40
unrelated-token texts attribute nothing). The planted-recovery leg
failed on exactly **1 of 40 anchors: at**. Mechanism, verified
against the pinned lexicon: the gold entry for **ant** carries the
variant **"at"**, which the frozen folding maps to the same string
as the anchor **at**'s citation form. Under the registered
longest-prefix rule a tie across anchors is ambiguous and excluded,
so the synthetic at-text attributes to no anchor and the
all-40 recovery bar fails. Finding F-129-2: the registered M-3
control set presupposes that every anchor's citation form is
uniquely attributable; the frozen gold data falsifies that for the
at/ant pair. A successor registration must handle the homography
in its control set (exclude the anchor with the tie disclosed, or
register a tie-break rule). The context-channel questions M-3
posed are **not answered** by this execution. The Spec 127
dependency never bound: M-3 closed at its own preflight before the
fallback supply was reached.

## Kill-criteria and disclosure checklist

- KC-1 quarantine: intact. The 55 quarantined entries (all 50
  contact, 5 proto-form comparative) entered no scored population;
  the contact pool was read only for its pin.
- KC-2 pins: all verified (lexicon, corpus, pipeline, three pool
  files and SOURCES.md, the Spec 119 grid in-repo). PF-0 is the
  machinery proof.
- KC-6 seal: intact. No held-out, reserve, or sealed text entered
  any population; M-3 never ran, and partition()'s held set was
  never materialized by the scored code.
- KC-7 bounds: nothing in this execution revises Spec 119's
  answers or Spec 123's admissibility outcomes; both were consumed
  as inputs only.
- PF-2 construction disclosure: the registered control presupposed
  a pool clean under the leg-1 rule; the pool as filed carries the
  20 natural violations above, so an exact-3 control on the raw
  copy is undefined. The control ran on the 66-entry subset passing
  leg 1 as filed, with disagreements planted at subset indices 10,
  40, 65, and returned exactly those 3. The scored leg-1 run files
  the natural violations themselves. This is a registration defect
  found by the execution (the registration presupposed what the
  data falsified) and is filed here, not silently absorbed.
- RNG discipline: the scored streams Random(12901), Random(12902),
  Random(12903) were consumed exactly in the registered order by
  the scored statistics alone; preflight controls ran on dedicated
  streams Random(12911) and Random(12912). (M-1's and M-3's scored
  streams were never consumed, their methods having closed at
  preflight.) TH-3's operationalization, registered in the
  execution plan, was never reached because M-1 did not score.

## What this execution settles and what it does not

Settled as filed facts: the frozen machinery reproduces Spec 119
exactly (PF-0); the comparanda pool's concept join carries 20
propagation violations against the registered expectations (M-2
leg 1); the NES entry-level match rate over the anchor frame is
0.1163 and does not pass TH-2 (M-2 leg 2); seven scored anchors
show absence against prior mass (register). Not settled: M-1's
concentration question and M-3's context questions, both closed at
their preflights with the design findings above. Nothing here is
evidence for or against NES or Afroasiatic affiliation beyond what
Spec 119 already filed; rule A binds every wording in this record.
