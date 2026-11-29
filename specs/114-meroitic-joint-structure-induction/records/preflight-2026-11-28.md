# Spec 114 — Preflight verdict record (2026-11-28)

Execution under the freeze at `records/execution-freeze-2026-11-28.md`
(harness SHA-256
`cd53a82a3fc6fb9f044ffab499ae845abaa0faf6896bcbace6612c9012167b12`).
The fixture proofs ran first and passed in full
(`records/fixture-output.json`; TC-114-04 PASS). The preflight then ran
exactly once (`records/preflight-output.json`). The independent verifier
recomputed every verdict figure from the filed outputs
(`records/verify-output.txt`): 17/17 AGREE, exit 0 — TC-114-05 PASS.

## Verdict figures against the frozen floors

- **P-1 — FAILED.** Median boundary F1 = **0** over the 1,719 pinned
  ground-truth forms; the floor is ≥ 0.80. Distribution: 1,335 forms at
  F1 0; 293 exact (F1 1); 56 at 2/3; 33 at 1/2; 2 at 2/5.
- **P-2 — FAILED.** Slot-sequence match **37/95 = 0.389** under the
  registered path statistic; the floor is ≥ 0.90 (86 of 95). The
  name-slot sub-leg held: the name (presentation) slot's filler entropy
  is 9.490 bits, strictly the greatest of the six slots (closing 7.344,
  filiation1 4.730, filiation2 2.296, invocation 1.522, offering 0.640).
  Slot yield 6 of 6 on the real corpus; the token-shuffle control yields
  2 of 6.
- **P-3 — FAILED.** Precision **1/3 = 0.333**; the floor is ≥ 0.80.
  τ_joint = 13; 12 proposals (de, ke, li, lowi, owi, qowi, tE, te, to,
  wi, ye, yeqowi), of which 4 are in the reference suffix inventory (li,
  lowi, te, wi). The character-shuffle proposal ratio is 1/12 = 0.083,
  inside the ≤ 0.20 cap; the slot-yield ratio is 2/6 = 1/3, above the
  ≤ 0.20 cap — the conjunction fails on precision and on the slot-yield
  leg.

**Verdict: the preflight did not pass in full. All three legs failed.**
Under the registration (spec.md §6, KC-1) the induction does not run and
the study closes as filed. No corpus output is scoreable.

## Mismatch structure (filed from the preflight output)

P-2's 58 mismatches, classified against the labeled sequences: 34 are
order-only (the realized path departs from the template order with the
same slot set — the dominant pattern places closing material before the
offering); 14 realize an extra slot (filiation1, through the span-start
paradigm rule); 9 miss a labeled slot (filiation2); 1 is extra+missing.
The path statistic records the realized order rather than projecting it
away, which is the behaviour Q-M-2 required; on this corpus the realized
order departs from the label construction's template order in over a
third of the labeled texts.

## Reading under the Q-M-1 calibration

The reference labels are rule-constructed and P-3 precision is inventory
membership (C114-6). This outcome is a failure of this design on the
pinned inputs and the operational references — the third consecutive
structure-induction design to fail the same frozen floors (Spec 112 as
registered, Spec 112 as revised, and now the joint successor). It is not
a corpus-wide information limit, and no standing, verdict, or
decipherment tally moves.

## Disclosed incidents

- The first filed fixture-proofs launch and the first preflight launch
  each died at argument parsing (the harness's subcommands take their
  output paths as arguments); no computation ran in either. The launches
  were re-made with the registered argument forms; the preflight itself
  ran exactly once.
- The harness's induction gate checks the verdict file for a literal
  full-pass string. This record is written without that literal string,
  and the gate's refusal was demonstrated live against this record
  (TC-114-06). The weakness is filed here: any file quoting the
  harness's own verdict line would satisfy the substring check, so the
  gate is a discipline aid, not a proof; the operative fact is that no
  induction was run and no induction output exists.
