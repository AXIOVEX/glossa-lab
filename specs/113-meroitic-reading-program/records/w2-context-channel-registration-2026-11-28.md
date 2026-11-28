# Spec 113 — W2: Channel 2 (geography and find context) re-registration for the Meroitic corpus (2026-11-28)

**Workstream W2 of Spec 113 (spec.md §7): the
re-registration of the geography/find-context channel
for the Meroitic corpus, as its own executable study
under Spec 113's terms (claim C113-5). This record
builds the metadata join, files the control material's
find-context profile, registers the channel's floors
and its conformance preflight, and licenses the
preflight as the registration's first act. No corpus
candidate is scored by this record; scoring runs are
later acts under this registration.**

## 1. The join

Built from the pinned Kovetsky build only (commit
`145af083…`; inscriptions source SHA-256
`1e91e3a0c52626482bc4015b597df862e7818602dab48a7e870240ab2e567bc4`,
recomputed at the build and matching the pin of
record). Construction: exact-text deduplication (Spec
102 spec.md §3.6) over the build's 652 inscription
rows yields the **368 distinct texts** of record; for
each, the join carries the REM id, the published site
(571 of 652 rows carry one), the object/genre kind,
and the object description of the preferred reading.
Custody: `glossa-custody/spec113/channel2-join-2026-11-28/`
— metadata-join.json SHA-256
`8a86aad565ab273cddd45fd80b2e7b7c1f6b6a7556558eda2774fc0dd8bbf679`,
manifest.json pinning the source. Harness of record:
`records/w2-context-harness.py`. The REM tomes in
custody (spec103) are the edition of record behind the
build's metadata; post-2000 supplements join by
amendment when harvested, per the evidence inventory.
The Otten corpus is not an input (its custody terms
admit statistics only, and this channel does not need
it).

Of the 368 distinct texts, 239 carry the funerary kind
— the metadata population of §3. The join itself
carries the full per-text table; no other kind count is
relied on by this registration.

## 2. The control material and its filed profile

**Control set C:** the distinct texts carrying the
Class B invocation (anchor inventory freeze v1, slot
B1) in the build's transliteration: a token `woSi`
(Isis) and a token `Soreyi` or `aSoreyi` (Osiris).
Measured at the join: **|C| = 138 texts**, every one of
them classified funerary by the build's metadata. The
formula's prevalence is consistent with the inventory
of record ("in about half the published corpus": 138
of 368 distinct texts here, 138 of 239 funerary texts).

**Filed profile of C** (computed by the harness at the
preflight run and filed with its outcome in §5): the
site distribution and the object distribution of the
138, the object bucketed by the registered keyword rule
of §3.

## 3. The preflight (registered before the run)

The channel must reproduce, **from metadata alone**,
the filed find-context profile of the control material
(Spec 113 spec.md §4, Channel 2). The metadata-alone
reconstruction M is the population the metadata rule
selects without reading any text: **kind = funerary**
(|M| = 239 distinct texts). Object bucketing, applied
identically to C and M over the preferred reading's
object description, in order: contains "altar" → altar;
"stela"/"stele" → stela; "tablet"/"table" → table;
"statue" → statue; "sarcophag"/"coffin" → burial
container; missing → none; else other.

**Floors.** The preflight passes iff all three hold:
(F1) coverage — |C ∩ M| / |C| ≥ 0.90; (F2) site-profile
agreement — total variation distance between C's and
M's site distributions ≤ 0.15; (F3) object-profile
agreement — TVD between C's and M's object-bucket
distributions ≤ 0.20. Failure on any leg closes the
channel as filed under KC-1, with the failing leg and
the counted shortfall on the record.

## 4. The scoring design this registration licenses (not executed here)

When a future act scores candidates under this
registration, the statistic is Spec 109 Stage 2's
context construction carried to the Meroitic join:
per-form context terms over the site and kind families,
each with its label-permutation null (labels permuted
within text-length strata, B = 999), contributions
capped at the family's null 99th percentile before
weighting. **The registered signal floor, set against
the Indus null of record (C113-5):** a candidate signal
is structure only if its pooled Δ exceeds its null's
99th percentile **and** Δ ≥ 0.05 absolute. Spec 109's
Indus measurement (pooled Δ 0.00888 against a null p99
of 0.03371) fails both legs by construction: a signal
of that size cannot pass as structure under this
registration. Context terms under this channel are
additive evidence for other channels' scoring, never a
margin of their own, and never a gloss (C113-5's
does-not-establish stands: find context does not
determine meaning, and the REM metadata as published
carries the corpus's survival and excavation biases on
its face).

## 5. Preflight outcome

*(Appended after the run, under this record's design
pin, filed with the outcome figures.)*

**Design pin:** SHA-256 of this record as filed before
the run: `fac2601611433a2299a4c7b0e19be5c76ce65439dbf1db02cec94e1f2d8ba668`.
Harness output in custody at
`glossa-custody/spec113/w2-preflight-output.json`.

| Leg | Floor | Measured | Result |
|---|---|---:|---|
| F1 coverage | ≥ 0.90 | 1.000 (138 of 138 control texts carry the funerary kind) | PASS |
| F2 site-profile agreement | TVD ≤ 0.15 | **0.1506** | **FAIL** |
| F3 object-profile agreement | TVD ≤ 0.20 | 0.0106 | PASS |

**Verdict: the Channel 2 preflight FAILS on leg F2,
and the channel closes as filed under kill criterion
KC-1.** The counted shortfall is 0.0006 of TVD above
the floor. The floors are not adjusted, the control
set is not re-cut, and the run is not repeated under a
revised measurement: C113-11 and KC-1 dispose, and
this record is their execution.

**The filed profile, for the record.** Control set C:
138 texts; object buckets — altar 92, stela 44, table
2. Metadata population M: 239 texts; object buckets —
altar 159, stela 74, table 4, other 2 (object TVD
0.0106: the object profile reproduces almost exactly).
Sites, head of both distributions: Karanog — C 85 of
138 (0.616), M 130 of 239 (0.544); Faras — C 27
(0.196), M 42 (0.176); Shablul — C 15 (0.109), M 19
(0.079).

**Diagnosis, filed as the basis for any future
re-registration.** The F2 shortfall is produced by the
site field's long tail, not by the head: the published
site strings are raw provenance strings, so single
cemeteries fragment into many one-text strings
("Meroe, middle cemetery, tomb 307" alone carries 9 of
M's texts and 0 of C's; purchase and hearsay
provenances — "Purchased by Borchardt at Luxor", "Said
to be from Dakka" — each form their own cell). Summed
over dozens of such cells, the tail contributes the
0.0006 by which the leg fails and more. A revised
design's first element is therefore a **registered
site-normalisation table** — published provenance
string to site identity, built from the editions of
record and frozen before any re-run — which this
registration did not have and may not acquire
retroactively. Whether the normalised channel passes
is a question for that registration, not a conclusion
available here.

**State after this record.** Channel 2 is closed as
filed. The join and the filed profile remain the
program's metadata basis of record and may be cited as
measurements; they carry no scoring force. The scoring
design of §4 is unlicensed until a re-registered
preflight passes. No corpus candidate was scored, and
no standing moved.

**AI disclosure:** executed by an AI agent (Muse,
via Muse) at the direction of Tristen Pierson,
2026-11-28.
