# Spec 126 execution — close record (KC-1)

Branch `spec-126-execution` in the retained worker clone,
off the merged registration (origin/main `973d53a1`, PR
#914). Freeze commit `c005cc94`: harness SHA-256
`b207e262cf50df9ac7598db1e540a4e4f21ab4a251cc9356ea16b3ef461fac68`,
verifier SHA-256
`499d9e6a9cf71f90893283171655664ff0efbbe285bf5483f5621eb46611198d`,
filed at `records/execution-freeze-2026-12-07.md`.

## T010 — fixture proofs, as run

`execution-harness.py fixtureproofs` over the frozen
harness, output filed at
`records/execution-2026-12-07/fixture-proofs.json`
(SHA-256
`1bf18280154b3c387a71ea28c123349736e29dcf93b0e7e0abc0c493281ccc16`).
A second run reproduced the filed output byte-for-byte.

- (a) one-part proof: **PASS** — easy 2 of 2,193 filed
  one-part; hard 10 of 2,485; both under the 5% cap.
- (b) median boundary F1: easy **2/3**, hard **2/5** —
  gate 0.80, **FAIL** on both fixtures.
- (c) ambiguous fixture: suffixed median F1 **1/2** —
  gate 0.80, **FAIL**; bare-form isolation 384 of 448
  filed.
- P-3 analogue (development statistic): 38 proposals at
  τ = 2, precision 8/19.

**FIXTURE PROOFS PASS: False.** The figures equal the
development measurements filed at registration (WS-4
record §4) exactly, as they were required to: the frozen
harness is the development harness, hash for hash.

## Refusals

- `execution-harness.py control` was invoked against the
  filed proofs and refused, verbatim: "REFUSED: the
  fixture proofs did not pass in full; the control does
  not run and the study closes as filed (KC-1)" (exit 2).
  No control record exists.
- The preflight refuses by construction: its registered
  input is a passing P-0 control record, and none exists.
  T011 did not run.
- The induce path (T012) never ran. **No Meroitic
  computation of any kind was performed by this
  execution; the seal was never approached.**

## Closure

**The study closes at the fixture gate under KC-1**, as
registered. The design finding stands as filed at
registration: the fixture gate is passable (Spec 114's
design scores median F1 1.0 on the same fixtures), and
this posterior family does not pass it at any registered
setting — the unigram inventory prior prefers
syllable-sized parts on syllable-structured data, the
posterior concentrates on gold and stem-internal
boundaries alike, and no filing threshold up to 0.9
changes the median. The bar was not moved, the design
was not retrofitted toward the excluded families, and
no claim standing moves. A successor design is a new
commission's business, as C114-5's discipline and the
kill criteria state.
