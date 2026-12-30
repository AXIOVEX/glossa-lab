# Adjudication — the six Holdat motif claims that did not reproduce as worded (2026-12-29)

The separate adjudication act that C100-4 registers: the
Spec 100 rerun changes no standing and no register value
by itself, and any consequence for the anchor register
goes through an adjudication act citing the outcome
record. Executed 2026-12-29 under the owner's
remaining-items commission of 2026-12-29 22:19 EST ("Do
all what remains"), item 3. This act adjudicates; it does
not amend the anchors register (section 4 states why and
what the follow-on act is).

## 1. The claims and where they are registered

Thirteen motif-exclusivity claims stand in the `basis`
strings of anchor records in
`backend/reports/INDUS_FINAL_ANCHORS.json` (the anchors
register; raw SHA-256
`58db9baf65cfd6ea076af862e70d5185e724283812874cd783212ddeb39abbd8`,
586,289 bytes, 287 records), each of the form "Exclusive
to <animal> seals (lift > 5.0); PDR <reading> = <animal>".
They are register text, not ledger claims; no ledger
standing is moved by this act, and Spec 100's own claims
(C100-1 to C100-7) are not adjudicated here.

## 2. The outcome record

The Phase C1 verification (2026-12-28) recomputed all
thirteen claims against the joined Holdat iconography
record (1,670 seals; the motif census and the Parpola
side both complete, joined on iconography motif IDs),
with lift = a·N / ((a+b)·(a+c)), N = 1,670, a = seals
carrying both the sign and the motif, b = seals carrying
the sign and not the motif. Seven claims reproduced
exactly; six reproduced with differences; none was
unreproducible. Outcome record: the Glossa-Lab goal
record `hidden_files/expansion-phase-c1-2026-12-28/holdat-fragment.md`
with `holdat-iconography/verification-13-motif-claims.json`,
custody copies at tower
`glossa-run/expansion-c1-holdat-iconography-2026-12-28/`.

## 3. Verdicts

The rule applied, stated once for all six: where the
claim's operative assertion (exclusivity) verifies and
only the reported figure is wrong, the claim **stands on
its substance and its wording is corrected to the
measured value**; where the operative assertion itself is
falsified, the claim **is contradicted as worded**, and
any weaker restatement is a new claim for a future
registration, not a correction of this one.

**The zebu three — exclusivity verified, figure corrected.**
M057 (PDR māṭu = zebu bull): a = 18, b = 0, lift 4.81.
M062 (PDR erutu = zebu bull): a = 28, b = 0, lift 4.81.
M073 (PDR kōṉ = zebu bull): a = 25, b = 0, lift 4.81.
On all three, exclusivity holds exactly (b = 0: the sign
occurs on no seal without the motif); the filed figure
"> 5.0" is false on the joined record — the measured lift
is 4.81 (the lift is identical across the three because
the motif marginal is shared). **Verdict, each: the claim
stands on exclusivity; its wording is corrected to the
measured value.** Corrected wording of record, each:
"Exclusive to zebu bull seals (lift 4.81)".

**M006 (PDR puli = tiger) — exclusivity falsified.**
a = 4, b = 11, lift 6.19. The lift leg holds as filed
(6.19 > 5.0), but the sign stands on 15 seals of which
only 4 carry the tiger: exclusivity, the claim's operative
assertion, is falsified by 11 counterexamples. **Verdict:
the claim as worded is contradicted.** The measured
association is on the record (lift 6.19 over a 4-of-15
tiger carriage); a lift-only restatement would be a new
claim.

**M013 (PDR nakaram = gharial) — both legs fail.**
a = 3, b = 20, lift 3.40. The sign stands on 23 seals, 3
with the gharial; lift 3.40 is not > 5.0. **Verdict: the
claim as worded is contradicted.**

**M080 (PDR vēṅkai = tiger) — both legs fail.**
a = 3, b = 16, lift 3.66. The sign stands on 19 seals, 3
with the tiger; lift 3.66 is not > 5.0. **Verdict: the
claim as worded is contradicted.**

## 4. Register application — the named follow-on act, not executed here

Applying these verdicts to `INDUS_FINAL_ANCHORS.json`
(the three corrected wordings; the contradiction state of
M006, M013, M080) is an anchors-register amendment, and it
is **not** executed inside this act, for two recorded
reasons:

1. The anchors register is a pinned settling input. Any
   byte change obliges the full re-derivation discipline
   (the Spec 130 pattern: a dedicated amendment act with
   canonical re-derivation and pin succession), which is
   a scoped act of its own, not a by-product of an
   adjudication.
2. Spec 100's registered gate C100-6 stands: the
   deposit/execution trigger on Holdat-derived labels is
   William Miller Sr's reply to the 2026-11-20 permission
   letter, and no reply is on record (the program's reply
   watch is current through 2026-12-29). The Phase C1
   verification ran as an internal records computation
   under its own commission; rewriting the register of
   record on the same labels is a further act on gated
   material.

Until that act runs, this record is the adjudication of
record for the six claims: any use of the register that
turns on these six basis strings reads them as adjudicated
here — the zebu three as exclusive at lift 4.81, M006,
M013 and M080 as contradicted as worded. The verdicts do
not themselves move any anchor's reading or confidence;
what follows for the three contradicted anchors' classes
is decided in the same follow-on act, on C100-4's terms.
