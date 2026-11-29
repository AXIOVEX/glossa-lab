# Spec 115 Part 3 — Adjudication execution (T101)

Executed 2026-11-29 (overnight 2026-11-28/29 ET) under the
registration of `indus-structure-adjudication-design-
2026-11-28.md`: the four batteries of its §3, run in the
registered order on the registered seeds, closing under
the frozen decision rule of its §5. The conformance
preflight of design §4 PASSED in full before this run
(`indus-structure-adjudication-preflight-execution-
2026-11-28.md`: PF-0, PF-1 20/20, PF-2 0/20), so decision
rule row 0 does not apply. Raw output:
`indus-structure-adjudication-batteries-output.json`
(SHA-256
`fff3767fcdf8811b841f86d985650948c5a10dfb38900dbde19c1e895381ea71`),
produced by `indus-structure-adjudication-batteries.py`
(SHA-256
`22fa8aa61e8258712b91aa2af75741dbe9fb6d9dfc37ec4d0ada06fc88f3bcc6`),
registered run of 20 replicates, elapsed 9.6 s on
tower-compute, payload exit 0. All custody and harness
pins of design §2 verified at run time; the run's own
machinery-identity guard recomputed the filed Indus A3
bit-identically (deviation 0.0).

The quantity adjudicated is A3 alone, exactly as the
design registers it. A4 enters no rule and is reported
nowhere in this record as a measurement: it is the
derived display value `H_all(1 − A3)` of design §0/§1,
algebraically linked to A3, never bigram mutual
information and never a second measurement.

## The outcome (design §5, row 2)

**EXPLAINED BY [observation-unit mismatch, length under
matched multiset]**, with the indeterminate leg filed as
an open scope limit (B3's attribution leg, §4 below).

Battery verdicts: B1 EXPLAINS; B2 EXPLAINS;
B3 INDETERMINATE; B4 DOES NOT EXPLAIN.

What this establishes, in the design's own row 1/2 terms:
the named registered alternatives suffice to produce the
excursion. What it does not establish: that either
alternative is what historically happened, and anything
about encryption or intent in either direction. The
candidate is discharged as a candidate. No outcome of
this adjudication moves any standing, verdict, or tally
by itself; the filing goes to the program's existing
gates, as the Spec 110 filing did.

## 1. B1 — Observation-unit battery: EXPLAINS

Reach bar (registered): a family reaches iff ≥ 10 of its
20 replicates have A3 ≥ the Indus level
0.5970562957575319.

- **B1-a CHAR-SEG** (Latin letter stream, word boundaries
  discarded, chunked to a seeded shuffle of the exact
  Indus length multiset; stream offset advancing 5,611
  letters per replicate, wrapping): **reach 20/20**, A3
  range [0.8360, 0.8579].
- **B1-c MER-CHUNK** (Meroitic character stream, spaces
  discarded, chunked the same way): **reach 20/20**, A3
  range [0.7043, 0.7983].
- **B1-b SEG-SYNTH** (the inventory-matched leg; new
  machinery registered before any run in
  `indus-structure-adjudication-b1b-machinery-2026-11-29.md`,
  code `indus-structure-adjudication-seg-synth.py`
  SHA-256
  `c1184ec1ee04d35089b28921fab6b50d0c0ed1011a16c0f3927db07e8a6432db`;
  validation PASS in full on the registered validation
  seeds — V1 profile exactness, V2 no stem reuse
  (stem_draws = |used_stems| in every build), V3
  inventory, V4 class discipline, V5 determinism;
  output `indus-structure-adjudication-b1b-validation-
  output.json`, SHA-256
  `31c75811aa6c9156d20912c3c95493dd948ce19b0a3e31a7b7ac8f0ec021a101`):
  **reach 0/20**, A3 range [0.4981, 0.5106], stem draws
  per corpus 1,681–1,722, every draw a tuple never before
  drawn as a unit in its corpus.

The registered EXPLAINS condition is met by its second
clause: both independent real non-fixed-word systems
reach Indus level, with the inventory caveat filed
alongside the outcome (B1-a reads a 26-letter inventory
and B1-c a 31-type inventory against the Indus 372; only
B1-b is inventory-matched). The inventory-matched leg's
own result stands on the record beside the verdict: a
no-stem-reuse system at the exact Indus profile produces
A3 in [0.4981, 0.5106] — above the filed band maximum,
below Indus level in all 20 replicates. The battery's
explanation is carried by the two real-system legs under
their caveat, not by the synthetic leg.

## 2. B2 — Length battery (matched multiset): EXPLAINS

**B2-a (natural-stream re-composition).** Executor's
construction, filed as the design requires (the prefix
and its multiset hash are the run's to file): per stream,
the prefix is the largest P ≤ 5,611 with P ≡ 0 (mod 30)
(the uniform length-10 and length-3 compositions' joint
divisibility), P a subset sum of the Indus length
multiset, and P a prefix sum of the stream's native
composition. The α composition's length multiset is one
fixed sub-multiset of the Indus lengths summing to P
(deterministic subset-sum reconstruction in filed order),
shuffled per replicate under the registered seeds; β and
γ are the uniform compositions of the same prefix (they
admit no shuffle, so their 20 replicates coincide); δ is
the stream's own segmentation of the prefix (its 20
replicates likewise coincide). All four compositions
chunk the identical prefix; the token multiset is held
exactly fixed within the leg.

- Latin: P = 5,400 (α sub-multiset of 1,289 lengths);
  prefix SHA-256
  `8681746362046a7e8cc081447debd191cf74b8b2c4de87f38391ba98ea235dc4`,
  multiset SHA-256
  `bead2aa7eb7beed7a172415c5b9dad4175696720ba1f4ee3dab0e6cf6ff67d12`.
  Median A3: α 0.8481, β 0.8530, γ 0.8458, δ 0.7786.
  Largest pairwise median move 0.0744 (β vs δ), below the
  excursion gap 0.1429792070597833. Directional condition
  not met (no composition's median sits in the filed band
  range).
- Meroitic: P = 4,050 (α sub-multiset of 968 lengths);
  prefix SHA-256
  `2b08718bec67987e9434ffaeedaa03ef8bd760cfc62fb4320c7248e98170ef4d`,
  multiset SHA-256
  `c5260267a1e65853e8fba8adbe0818b31e75a34691182bf47cb2fffefb842eeb`.
  Median A3: α 0.8086, β 0.8153, γ 0.8046, δ 0.8073.
  Largest pairwise median move 0.0107. Directional
  condition not met.

**B2-b (generator length perturbation).** Construction
filed: each composition is a frozen `ProfileLang` build
at its transformed length multiset under the same seed
strings `s115-adj-b2b-{1..20}`, so composition is the
only moving part — halved = every length ≥ 2 halved
rounded up, doubled = every length doubled. Median A3:
exact Indus multiset 0.4374 (inside the filed band, as
the band's own construction requires); **halved 0.3948 —
below the band minimum** 0.42953676548293834; **doubled
0.5377 — above the band maximum** 0.4540770886977486.
Under the registered rule, B2-b's median A3 leaves the
band under a length perturbation alone, in both
directions. That clause fires: **B2 = EXPLAINS** (length
under matched multiset), on the B2-b leg; the B2-a legs
do not explain (all moves below the gap, no directional
placement).

**B2-c (machinery check).** The Indus token multiset
globally permuted (seeds 32501+{1..5}) and re-chunked
under the Indus length multiset: A3 = 0.7159, 0.7185,
0.7157, 0.7082, 0.7043 — above the band maximum on all
five replicates, as the leg requires. The battery's
machinery sees a length/order effect.

## 3. B4 — Editorial-construction battery: DOES NOT EXPLAIN

- **V-REV** (each artifact's stream reversed): A3 =
  0.7581 — the excursion survives reversal (it grows;
  A3's conditional entropy is directional).
- **V-FULL** (derivation + reserve recombined): A3 =
  0.6112 over the full recorded corpus (1,670 sequences,
  7,002 tokens, census as filed) — the excursion is not
  an artefact of the `i mod 5 = 4` partition.
- **V-ORD** (artifact order permuted, seed 32511 of the
  battery-transformation base): machinery sanity leg,
  PASS. The pooled unigram and bigram counters of the
  permuted corpus are identical integer objects to the
  filed corpus's (the construction-level invariant the
  leg registers); the frozen function on the permuted
  list reads 0.5970562957575317, a deviation of
  2.22e-16 from the filed value, inside the design's §1
  machinery-identity tolerance of 1e-12. The deviation is
  floating-point summation order in the entropy
  accumulation (counter insertion order changes under
  permutation); it is filed here so the leg's reading is
  on its face.
- **V-GROUP**: INDETERMINATE in advance, as filed (the
  derivation set carries one line and one group per
  artifact; the source file records no grouping). It
  does not block the battery and is a standing scope
  limit of this verdict.

Neither constructible variant brings A3 into the filed
band; both keep it above the band maximum. **B4 = DOES
NOT EXPLAIN** (editorial construction).

## 4. B3 — Genre battery (site leg): INDETERMINATE

The five floor-meeting strata of record (≥ 300 tokens
and ≥ 30 texts, from the frozen `load_indus` join), each
against its own stratum band (20 frozen-generator corpora
at the stratum profile):

| Stratum | Texts | Tokens | V0 | A3 | Stratum band | Excursions |
|---|---|---|---|---|---|---|
| Mohenjo-daro | 491 | 2,070 | 277 | 0.5030 | [0.3674, 0.3912] | yes |
| Harappa | 393 | 1,664 | 249 | 0.4784 | [0.3599, 0.3819] | yes |
| Dholavira | 79 | 332 | 104 | 0.3108 | [0.2867, 0.3664] | no |
| Kalibangan | 87 | 376 | 122 | 0.3072 | [0.2855, 0.3438] | no |
| Lothal | 91 | 376 | 109 | 0.3486 | [0.3103, 0.3769] | no |

The excursion pattern is mixed: two strata excursion
against their own bands, three do not. Attribution leg
(pooled A3 against the filed pooled band maximum
0.4540770886977486): minus Harappa 0.5638; minus
Mohenjo-daro 0.5545; **minus both excursioning strata
0.4917 — still above the band maximum.**

Rule reading, stated plainly because the observed
pattern is not one of the three patterns design §3 B3
enumerates verbatim: the EXPLAINS condition fails on its
attribution clause (removing the excursioning strata
does not bring pooled A3 to or below the band maximum);
the DOES NOT EXPLAIN conditions also fail (the excursion
is not uniform across scoreable strata, and it is not
the case that no stratum excursions). The battery
therefore cannot return either verdict as registered,
and is filed **INDETERMINATE, failing leg: the B3
attribution leg** — the genre alternative was testable
in pattern and failed at its registered attribution bar.
Under §5 this leg is an open scope limit of the row 2
outcome: it is recorded as not having been needed for
the explanation, not as having been refuted. The
object-type sub-leg stands INDETERMINATE in advance, as
filed (no object-type variation exists in the source
data), and is a second standing scope limit of this
battery.

## 5. Verification

An independent verifier (`indus-structure-adjudication-
verify.py`, SHA-256
`8eb4607e35ebff96b8f47504a90b2adc7abd39416bb14e01a270114774c7c35c`),
importing neither the battery harness nor its rule code,
ran in a separate process: **PASS**, payload exit 0
(output `indus-structure-adjudication-verification-
output.json`, SHA-256
`83e662255a5ea39a8ee63ddb2d96a3068bc9b9d2ca12423140810bef559114c4`).

- Rule re-derivation from the filed per-replicate values
  alone: B1 EXPLAINS, B2 EXPLAINS, B3 INDETERMINATE,
  B4 DOES NOT EXPLAIN, §5 row 2 — agreement on all five.
- Spot recomputation from custody, bit-exact on all
  nine: the filed Indus A3; B1-a replicate 1; B1-c
  replicate 1; B1-b replicate 1 (including its stem-draw
  count); B2-b exact-composition replicate 1; the
  Mohenjo-daro stratum A3 and its band replicate 1;
  B2-c replicate 1; V-REV; V-FULL.

## 6. Scope limits carried forward

- B3's attribution leg (above): the genre alternative is
  neither established nor refuted at its registered bar;
  its pattern (two of five strata excursioning against
  their own bands) is on the record.
- B3's object-type leg and B4's grouping leg:
  INDETERMINATE in advance on existing data, as filed in
  the design; rows of §5 are read with them attached
  (design §7).
- B1's explanation rests on the two real-system legs
  under the inventory caveat; the inventory-matched
  synthetic leg did not reach, and its measured range is
  filed in §1.

## 7. Files of this act

- `indus-structure-adjudication-b1b-machinery-2026-11-29.md`
  — the B1-b machinery registration (committed and pushed
  before the validation run and before any battery run).
- `indus-structure-adjudication-seg-synth.py` — SEG-SYNTH.
- `indus-structure-adjudication-b1b-validation-output.json`
  — the validation run (PASS).
- `indus-structure-adjudication-batteries.py` — the
  battery harness.
- `indus-structure-adjudication-batteries-output.json` —
  the registered run's raw output (all per-replicate
  values).
- `indus-structure-adjudication-verify.py` and
  `indus-structure-adjudication-verification-output.json`
  — the independent verification (PASS).
- This record.

---

## Round S dated addendum — qualifications carried beside the outcome (2026-11-29)

Appended 2026-11-29 under the Round S adjudication
(`specs/091-anchor-comparison-integrity/records/coscientist-sweep-adjudication-2026-11-29-round-s.md`).
The filed outcome above is not edited; the disputes,
recommendations and referrals live in the adjudication
record. This addendum carries the material qualifications
beside the quotable outcome, as S-RT-U20 and S-I-7 require.

1. **B1 (S-RT-U12/U16, S-I-3).** B1's operational EXPLAINS
   stands under its frozen rule. Its interpretation is
   qualified: sufficiency is shown at unmatched inventory
   only. The inventory-matched leg B1-b's realised
   inventory is ≤ 325 types by construction — 56 types are
   reserved to an affix pool reachable through only 9
   positions (its filed validation reports 316–319 realised
   types against the Indus 372) — and B1-b reached 0/20.
   The native-composition controls at 0.7786 / 0.8073
   already exceed the Indus level, so a leg's reaching does
   not attribute the crossing to boundary removal. B1 does
   not establish isolated, matched-inventory causal
   sufficiency.
2. **B2 (S-RT-U19, S-I-6).** B2-b's local leaves-band clause
   fires as written, but the leg's compositions hold 5,611 /
   3,116 / 11,222 tokens (from the public length histogram)
   and therefore cannot be one token multiset, against §3's
   governing sentence ("all comparisons hold the token
   multiset exactly fixed within each leg; any leg that
   cannot hold it fixed is void, not reinterpreted") and
   against the design's own incompatible recipe
   prescription. The doubled median (0.5377) also
   under-produces the excursion by 0.0594 (about 70% of the
   gap). B2's admissibility is REFERRED to the owner as an
   author decision (void vs recipe-precedence waiver); the
   consequences are stated in the adjudication record.
   No verdict in this record changes unless the owner rules.
3. **B3 (S-RT-U17/U18, S-I-4/S-I-5).** The adjudication
   record states both constructions of the frozen rule and
   the round's recommendation (the residual construction;
   B3 INDETERMINATE stands), and REFERS the ruling to the
   owner because a filed verdict's meaning was disputed on
   the record. The mixture/composition reading of B3's
   pattern is a named untested lead, not an identified
   mechanism: the five displayed strata hold 1,141 texts /
   4,818 tokens; 195 texts / 793 tokens are subfloor or
   unassigned and form 42.25% of the post-removal
   remainder, so the remainder comparison does not isolate
   pooling among the named strata.
4. **V-ORD (S-RT-U22, S-I-7).** The leg's frozen text says
   "exactly; any deviation voids". The filed PASS rests on
   identical integer counters with a 2.22e-16 summation-order
   artifact. The original clause and the deviation are
   preserved here and in the adjudication record; the
   construction is REFERRED for the owner's narrow
   ratification. It establishes no general tolerance waiver.

**AI disclosure:** appended by an AI agent (Muse, via
Muse) at the direction of Tristen Pierson, 2026-11-29.
