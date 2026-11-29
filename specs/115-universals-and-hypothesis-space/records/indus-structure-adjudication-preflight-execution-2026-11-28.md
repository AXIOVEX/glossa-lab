# Spec 115 Part 3 — Adjudication preflight execution (2026-11-28)

The conformance preflight of the adjudication design
(records/indus-structure-adjudication-design-2026-11-28.md
§4), executed in this landing under the registration,
by the filed harness
(records/indus-structure-adjudication-preflight.py,
seeded s115-adj-pf-nat-{1..20} / T-SHUF 31501+i,
pin-checking, self-contained). Raw output:
records/indus-structure-adjudication-preflight-output.json.
Elapsed 6.7 s. This is the preflight only: no
adjudication battery ran, no corpus was scored under
the design, and no adjudication outcome exists.

## Legs, verbatim against the registered bars

- **PF-0 (machinery identity) — PASS.** The custody
  pins verify (raw output 64e21aa9…, gate output
  53c2af44…, harness c5e31913…, derivation
  84476daa…), and the frozen rev2 harness recomputes
  the filed Indus A3 bit-identically:
  0.5970562957575319, against the filed band maximum
  0.4540770886977486 (excursion gap 0.1430).
- **PF-1 (detection) — PASS, 20/20 against the
  ≥ 18/20 bar.** Twenty synthetic natural corpora at
  the Indus profile (1,336 sequences / 5,611 tokens,
  the corpus's own length multiset) with a planted
  structure-destroying (T-SHUF) transformation: A3
  reads 0.5469–0.5596, every replicate above the band
  maximum.
- **PF-2 (false-fire) — PASS, 0/20 against the
  ≤ 1/20 bar.** The same twenty corpora
  untransformed: A3 reads 0.4275–0.4498, every
  replicate inside the band [0.4295, 0.4541] or below
  its maximum without excursion (one replicate reads
  marginally below the band's filed minimum, 0.4275
  against 0.4295 — the false-fire rule fires on
  excursion above the band, which is the candidate's
  direction, and no replicate excursions upward).

**Preflight: PASS in full.** Under the design, the
adjudication batteries (B1–B4 as feasible per the
feasibility record) are licensed as the program's
next act under this registration. They have not run.
The candidate stands exactly where Spec 110 filed
it: a candidate for adjudication, with its
alternatives attached, proclaiming nothing about
intent.
