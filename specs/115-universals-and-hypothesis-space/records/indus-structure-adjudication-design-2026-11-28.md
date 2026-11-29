# Spec 115 Part 3 — Adjudication design for the Spec 110 Indus A-structure candidate

Draft filed 2026-11-28 (Spec 115, Part 3). Status: DESIGN ONLY.
Nothing in this file is a run, a verdict, or a rescoring. The
preflight harness accompanying this design
(`preflight.py`, same directory) is delivered ready for the
coordinator to execute under this registration; its registered
run has NOT been executed by this draft.

## 0. The candidate, of record

Spec 110's revised battery (`specs/110-obfuscation-hypothesis/
records/revision-execution-2026-11-27.md`) filed for the Indus
corpus (1,336 sequences, 5,611 tokens, 372 types):

- **Family A — SIGNATURE PRESENT (structure pattern).** A3 =
  0.5971, above the Indus-profile control band [0.4295, 0.4541];
  A4 = 2.5245, below its band [4.0246, 4.2679].
- **Family C1** filed the same measurement under a more
  sensitive rule. It is **not an independent finding** and
  carries no separate weight anywhere in this design.
- The filing proclaims nothing about intent. No outcome of
  this adjudication is describable as evidence of encryption
  or intent (§7).

Round Q's correction
(`specs/110-obfuscation-hypothesis/records/correction-2026-11-28.md`,
discharging Q-I-1 of `specs/091-anchor-comparison-integrity/
records/coscientist-sweep-adjudication-2026-11-28-round-q.md` §1)
binds throughout this design:

- The frozen A4 is `H_all − H(Y|X)`. It is **not** bigram
  mutual information. (Proper `I(X;Y)`, recomputed from the
  filed aggregate tables, is 1.750603959 bits.)
- `A4 = H_all(1 − A3)`: A3 and A4 are algebraically linked,
  never two independent measurements. This design therefore
  adjudicates **one** quantity, A3 (§1), and treats A4 as a
  derived display value only.

### 0.1 The registered alternatives, in both orders of record

The original filing's order (revision-execution record):
(1) the corpus's sign sequences are not fixed-word-like in the
generator's stem sense; (2) genre and text-length effects;
(3) editorial sequence construction in the derivation build.

Round Q's adjudication order, which this design follows as
the adjudication of record: **(1) generator/observation-unit
mismatch** — the corpus's sign sequences are not
fixed-word-like in the generator's stem sense (a deciphered
fixed-word corpus, Latin, sits at the top of its own band;
Indus sequences do not repeat sign tuples the way words
repeat); **(2) genre and editorial sequence construction**;
**(3) length effects ONLY under the matched-multiset caveat**
— a length claim is meaningful only when the comparison
holds the sign multiset fixed (the rev2 generator already
matches the sequence-length multiset, so a bare difference
in mean length is not an uncontrolled explanation).

The batteries of §3 are ordered by Round Q: B1
observation-unit, B2 length (matched-multiset), B3 genre,
B4 editorial construction. (Genre and editorial are one
Round Q tier; they are run as separate batteries because
their machinery and failure modes differ.)

## 1. The quantity under adjudication

**A3, the conditional-entropy ratio, exactly as computed by
the frozen harness**: `A3 = H(Y|X) / H_all`, where `H_all`
is the unigram entropy over all tokens and `H(Y|X)` is the
bigram conditional entropy `H_XY − H_X` over the normalized
within-sequence bigram table — the `family_a_stats` function
of `specs/110-obfuscation-hypothesis/records/
obfuscation-harness-rev2.py` (SHA-256
`c5e319137111ca5fc166e8078352dac97251dcbf6b9c268b69a47ef4c85f911f`).

Filed values (custody `glossa-custody/spec110-rev/
raw-output-rev2.json`, SHA-256
`64e21aa9fee930d4b9fd351a5e1c997d8033d5e859afbfab37e7fb6da46a3e79`;
gate output `gate-output-rev2.json`, SHA-256
`53c2af448245003e70f644abbaa949144c5feaa396f4845cc24dfc354d76540c`):

- Indus A3 = 0.5970562957575319 (filed rounded: 0.5971).
- Filed Indus-profile band: A3 ∈ [0.42953676548293834,
  0.4540770886977486] (min/max over 20 synthetic band
  corpora, seeds `spec110r2-band-ind-{1..20}`).
- Excursion gap: 0.5970562957575319 − 0.4540770886977486
  = 0.1429792070597833 above the band maximum.

Rules for the quantity:

- **No rescoring under new definitions.** Every A3 in this
  adjudication is produced by the frozen `family_a_stats`
  (imported, hash-pinned, unmodified) or by an implementation
  proven to reproduce the filed Indus value to within 1e-12
  before any use.
- A4 is reported alongside A3 only as `H_all(1 − A3)`. It
  never enters a decision rule and is never counted as a
  second measurement.
- Supplementary quantities (proper `I(X;Y)` =
  1.750603959 bits for the filed corpus; per-stratum or
  per-variant conditional entropies) may be reported,
  labelled SUPPLEMENTARY. No supplementary quantity can
  substitute for A3 in any decision rule of §5.

## 2. Custody and data pins (verified first-hand 2026-11-28)

| Input | Path | SHA-256 |
|---|---|---|
| Frozen harness rev2 | clone `specs/110-obfuscation-hypothesis/records/obfuscation-harness-rev2.py` | `c5e319137111ca5fc166e8078352dac97251dcbf6b9c268b69a47ef4c85f911f` |
| Filed raw output | custody `spec110-rev/raw-output-rev2.json` | `64e21aa9fee930d4b9fd351a5e1c997d8033d5e859afbfab37e7fb6da46a3e79` |
| Filed gate output | custody `spec110-rev/gate-output-rev2.json` | `53c2af448245003e70f644abbaa949144c5feaa396f4845cc24dfc354d76540c` |
| Indus derivation set | custody `spec105/indus-derivation.json` | `84476daa3a1d9ded33ee7c3eeaffb29fac0290ecf3507873206d4d60ac8b948b` |
| Indus reserve set | custody `spec105/indus-reserve.json` | `bfbe79cb2d2d7c131fb0e2c7cc8004995d36af6c3e4cc5b1cdb5bb5ed29930ff` |
| Indus source file | custody `spec105/sources/indus_corpus_2.csv` | `62d14d2bebf7c2c80d98a2958e75ec52bff3f240ff3f5e85d1f7f40cbe28218e` (the Spec 105 / Spec 100 pin) |
| Meroitic streams | custody `spec105/meroitic.json` | `a8f551e5cc5264decbc2c01d7ee924740245ce8cbeca6b4b7f776e88a3920fb7` |
| Site metadata join | clone `outputs/phase100_full_corpus.json` | filed in gate output as `c2b14e94…` (truncated on the record; the harness re-verifies at run time) |
| Latin control text | custody `spec107/de-bello-gallico-gutenberg-218.txt` | filed in gate record as `84ac8411…` (truncated on the record) |

Derivation build of record: Spec 105 spec §3.1. The build
reads exactly four columns of the source file (`form`,
`seal_id`, `position`, `letters`); artifacts are ordered by
`seal_id` ascending; each artifact's stream is its `letters`
values ordered by `position` ascending; **one line, one
group per artifact (the file records no lines and no
grouping)**; the reserve is artifact index `i mod 5 = 4`
(334 artifacts, 1,391 tokens, measured 2026-11-28), leaving
the 1,336-artifact derivation set. Every other source column
(site, iconography, morpheme and part-of-speech annotation)
is annotation and is never carried into the derivation set.
Site labels reach the rev2 harness only through its
`load_indus` join against `phase100_full_corpus.json`
(exact-sequence match; conflicting or unmatched sequences
carry site = None).

Seed discipline: all seeds in this design live in the
`s115-adj-*` namespace or the numeric bases 31501+ (T-SHUF,
preflight) and 32501+ (battery transformations), disjoint
from the rev2 band seeds (`spec110r2-band-*`), gate seeds
(`spec110r2-ctl-*`), transformation seed bases of the rev2
registration (11001+, 11101+, 11301+, 11401+, 11501+, 11999),
the development seeds (`spec110r-dev*`), and the Part 3
probe seeds (`s115p3-probe-*`, 21501+, 21511).

## 3. The discriminating batteries

Each battery returns exactly one of: **EXPLAINS**,
**DOES NOT EXPLAIN**, **INDETERMINATE** (with the failing
leg named), under its frozen rule below. A battery's rule
is evaluated on A3 only.

### B1 — Observation-unit battery (Round Q alternative 1)

Question: does a natural, unenciphered, non-fixed-word
system at the Indus profile produce A3 in the Indus
corpus's excursion region (above the filed band maximum
0.4540770886977486), up to Indus level (≥ 0.5970562957575319)?

Three generator families, 20 replicates each:

- **B1-a CHAR-SEG (real text, re-segmented).** The Latin
  *De Bello Gallico* letter stream (custody pin above;
  loader `load_latin` of the frozen harness), word
  boundaries discarded, chunked into sequences whose
  lengths are a seeded shuffle of the exact Indus length
  multiset. Replicate seeds `s115-adj-b1a-{1..20}` (each
  replicate also advances the stream offset by 5,611
  letters, wrapping). Inventory is 26 letters — NOT
  inventory-matched to 372; this family is a one-sided
  demonstration leg, read with that caveat on its face.
- **B1-b SEG-SYNTH (inventory-matched, no fixed-word
  stems).** A synthetic generator at the exact Indus
  profile (V0 = 372, exact Indus length multiset) whose
  sequences are built from positional classes and
  affix-like units **without a reusable stem lexicon** —
  no sign tuple is ever drawn twice as a unit. This is
  the one leg requiring new machinery (see the
  feasibility file): a variant of the frozen `ProfileLang`
  with stem-tuple reuse disabled, registered as new
  machinery before any run, its constants filed with its
  code. Seeds `s115-adj-b1b-{1..20}`.
- **B1-c MER-CHUNK (real sign-stream, re-segmented).** The
  Meroitic character stream (custody pin above; `.` damage
  marker excluded, exactly as the frozen `load_meroitic`),
  spaces discarded, chunked to the Indus length multiset
  as in B1-a. Seeds `s115-adj-b1c-{1..20}`. Inventory 31
  recorded types — not inventory-matched; same caveat as
  B1-a.

Frozen rule: a family **reaches** if ≥ 10 of its 20
replicates have A3 ≥ 0.5970562957575319 (Indus level).
B1 = **EXPLAINS** if B1-b reaches, or if both B1-a and
B1-c reach (two independent real non-fixed-word systems at
Indus level, with the inventory caveat filed alongside the
outcome). B1 = **DOES NOT EXPLAIN** if no family reaches
and all three families ran. B1 = **INDETERMINATE** if B1-b
could not be built or validated and at most one of B1-a /
B1-c reaches (the inventory-matched leg is the failing
leg); if neither B1-a nor B1-c reaches and B1-b is
unavailable, B1 = DOES NOT EXPLAIN with the B1-b absence
filed as a scope limit, not as evidence.

### B2 — Length battery (Round Q alternative 3, matched-multiset only)

Question: holding the sign multiset fixed, does
length composition alone move A3 by the excursion gap
(0.1429792070597833) or into the filed band?

Legs (all comparisons hold the token multiset exactly
fixed within each leg; any leg that cannot hold it fixed
is void, not reinterpreted):

- **B2-a Natural-stream re-composition.** For each of the
  Latin letter stream and the Meroitic character stream:
  A3 under (α) the exact Indus length multiset, (β) a
  uniform length-10 composition, (γ) a uniform length-3
  composition, (δ) the stream's native composition (Latin
  word lengths; Meroitic group lengths), each over the
  same truncated token prefix (the largest prefix
  consumable by all four compositions; the prefix and its
  multiset hash are filed with the run). 20 replicates per
  composition (seeded length shuffles / offsets),
  seeds `s115-adj-b2a-{1..20}`.
- **B2-b Generator length perturbation.** Frozen
  `ProfileLang` corpora at the Indus profile under three
  length multisets: the exact Indus multiset; the Indus
  multiset with every length ≥ 2 halved (rounded up,
  remainder tokens dropped from the final sequence); the
  Indus multiset doubled per sequence (two draws of the
  generator per sequence position, concatenated). Same
  generator seeds across compositions (`s115-adj-b2b-{1..20}`),
  so composition is the only moving part.
- **B2-c Multiset-preserving Indus resample (machinery
  check).** The Indus token multiset, globally permuted
  (seeds 32501+`{1..5}`) and re-chunked under the Indus
  length multiset: A3 must rise above the band (order
  destroyed, composition held). This leg validates that
  the battery's machinery can see a length/order effect
  at all; it decides nothing by itself.

Frozen rule: B2 = **EXPLAINS** if, in B2-a, at least one
natural stream's median A3 moves by ≥ the excursion gap
between two compositions, in the direction that places
the Indus-composition value in or above the excursion
region while another composition of the same multiset
sits in the filed band's range [0.42953676548293834,
0.4540770886977486] (band read as a range, applied to a
non-Indus stream only as a scale reference, and filed as
such); or if B2-b's median A3 leaves the band under a
length perturbation alone. B2 = **DOES NOT EXPLAIN** if
all B2-a composition moves are < the excursion gap and
B2-b stays in band under both perturbations. Otherwise
**INDETERMINATE**, failing leg named.

### B3 — Genre battery (Round Q alternative 2, first half)

Question: is the excursion uniform across strata (a
corpus-wide property) or concentrated (a genre property)?

Input of record: Family B's filed site homogeneity
(revision-execution record: observed omnibus JSD 0.1214
against null p99 0.1373 and genre-baseline maximum 0.1494;
the five site strata are as homogeneous as the natural
model's own site splits). Family B tested distributional
homogeneity, not A3; B3 tests A3 per stratum. The two are
consistent inputs, not substitutes.

- **Strata.** Site strata from the frozen `load_indus`
  join. Floor (fixed in advance, carried from the rev2
  family B floors): a stratum is scoreable iff ≥ 300
  tokens AND ≥ 30 texts. On the filed corpus the
  floor-meeting strata are Mohenjo-daro (491 texts /
  2,070 tokens), Harappa (393 / 1,664), Dholavira (79 /
  332), Kalibangan (87 / 376), Lothal (91 / 376).
- **Object-type strata: NOT CONSTRUCTIBLE on existing
  data** (feasibility file: `phase100_full_corpus.json`
  carries `object_type = "?"` for all 1,670 translations;
  the source file's `form` is `seal_*` for all 1,670
  artifacts). This sub-leg is filed INDETERMINATE in
  advance and does not block the site leg.
- **Stratum bands.** Per scoreable stratum, 20 frozen-
  generator corpora at the stratum profile (V0 = the
  stratum's realized inventory, exact stratum length
  multiset), seeds `s115-adj-b3-{stratum}-{1..20}`; the
  stratum band is the min/max of A3 over its 20 corpora.
  A stratum **excursions** iff its A3 exceeds its own
  stratum band maximum.
- **Attribution leg.** Leave-one-stratum-out: pooled A3
  recomputed on the corpus minus each excursioning
  stratum in turn, against the filed pooled band.

Frozen rule: B3 = **EXPLAINS** (genre) iff at least one
scoreable stratum does not excursion, at least one does,
and removing the excursioning strata brings the pooled
A3 to ≤ the filed band maximum. B3 = **DOES NOT EXPLAIN**
iff all scoreable strata excursion (uniform, corpus-wide)
or no scoreable stratum excursions while the pooled
corpus excursions (filed as an aggregation anomaly and
counted as DOES NOT EXPLAIN, with the anomaly named).
B3 = **INDETERMINATE** if fewer than two strata meet the
floor (failing leg: stratum floors).

### B4 — Editorial-construction battery (Round Q alternative 2, second half)

Question: does the excursion survive every registered
variant of the derivation build's sequence construction?

The build (Spec 105 spec §3.1) documents these choices
and no others: token order by `position` ascending;
artifact order by `seal_id` ascending; one line and one
group per artifact because the source file records no
lines and no grouping; a four-column strip with no
normalisation of the recorded marks; the `i mod 5 = 4`
reserve partition. **The build documents no
reading-direction, segmentation, or normalisation
variants.** The battery is therefore scoped to the
variants constructible from the documented choices:

- **V-REV (position order reversed).** Each artifact's
  stream reversed — the constructible form of a
  reading-direction variant. A3 recomputed by the frozen
  function.
- **V-FULL (partition variant).** Derivation + reserve
  recombined (1,670 artifacts, 7,002 tokens): A3 on the
  full recorded corpus, testing whether the excursion is
  an artefact of the partition.
- **V-ORD (artifact order permuted).** Registered
  machinery sanity leg: pooled A3 is invariant under
  artifact order by construction and MUST reproduce
  0.5970562957575319 exactly; any deviation voids the
  battery (machinery failure), it does not reinterpret it.
- **V-GROUP (grouping/segmentation variant).**
  NOT CONSTRUCTIBLE: the derivation set carries exactly
  one line and one group per artifact (measured:
  1,336 artifacts, 1,336 lines, 1,336 groups), because
  the source file records no grouping. Filed
  INDETERMINATE in advance; does not block the battery.

Frozen rule: B4 = **EXPLAINS** (editorial construction)
iff any of V-REV / V-FULL brings A3 into the filed band
[0.42953676548293834, 0.4540770886977486]. B4 = **DOES
NOT EXPLAIN** iff both keep A3 above the band maximum.
B4 = **INDETERMINATE** iff V-ORD fails (machinery) or a
custody input is unavailable at run time (failing leg
named).

## 4. Conformance preflight (runs BEFORE any adjudication scoring)

Registered in full; harness delivered as `preflight.py`
in this directory. The preflight re-uses the filed band
— it estimates no new band — and the frozen machinery
(hash-pinned at load; the run aborts on any pin mismatch).

- **PF-0 (machinery identity).** The harness recomputes
  A3 on the derivation set and requires
  |A3 − 0.5970562957575319| ≤ 1e-12, and verifies the
  SHA-256 pins of §2. Failure = preflight FAIL, no
  further legs run.
- **PF-1 (detection).** 20 synthetic natural corpora at
  the Indus profile (frozen generator, seeds
  `s115-adj-pf-nat-{1..20}`, site labels planted as in
  the rev2 `synth` path), each transformed by T-SHUF
  (within-sequence sign permutation, frozen `t_shuf`,
  seeds 31501+`i`). PASS iff ≥ 18 of 20 transformed
  corpora have A3 above the filed band maximum
  0.4540770886977486.
- **PF-2 (false-fire).** The same 20 corpora
  untransformed. PASS iff ≤ 1 of 20 has A3 above the
  filed band maximum — a stated false-fire rate of at
  most 5% over 20 replicates.
- Preflight = PASS iff PF-0, PF-1, PF-2 all pass. On
  FAIL, the adjudication does not run: the outcome
  filed is NOT ADJUDICABLE (preflight), failing leg
  named (§5). The preflight runs once, on these seeds;
  a failed preflight is revised as a design, never
  re-rolled on new seeds under this registration.

Relation to the rev2 gate, stated for the record: the
rev2 gate already passed G-A-STRUCT 5/5 (T-SHUF detection)
and filed structure false-fires at 0 of 12 panel samples,
on its own seeds. This preflight is the Spec 115
adjudication's own conformance requirement on fresh seeds
at higher replicate counts; it neither replaces nor
re-litigates the rev2 gate.

## 5. Frozen decision rule (stated before any run)

Order of operations: preflight first. If the preflight
fails, no battery is scored. Otherwise B1–B4 are each
scored under §3 and the outcome is read from the table.
The rule is exhaustive: every combination of battery
outcomes maps to exactly one filing.

| # | Condition | Adjudication filed |
|---|---|---|
| 0 | Preflight FAIL (any leg) | **NOT ADJUDICABLE (preflight)** — failing leg named. Establishes: the measurement chain, as registered, did not demonstrate detection-without-false-fire on planted material. Does NOT establish anything about the Indus corpus, in either direction. |
| 1 | ≥ 1 battery EXPLAINS; none INDETERMINATE | **EXPLAINED BY [named alternative(s)]** — every explaining battery is named (observation-unit mismatch / length under matched multiset / genre concentration / editorial construction). Establishes: the named registered alternative(s) suffice to produce the excursion. Does NOT establish that the alternative is what historically happened, and does NOT establish anything about encryption or intent in either direction. The candidate is discharged as a candidate. |
| 2 | ≥ 1 battery EXPLAINS; ≥ 1 INDETERMINATE | **EXPLAINED BY [named alternative(s)]**, with the indeterminate leg(s) filed as open scope limits. Same limits as row 1; the indeterminate legs are recorded as not having been needed for the explanation, not as having been refuted. |
| 3 | No battery EXPLAINS; ≥ 1 INDETERMINATE | **NOT ADJUDICABLE AT THIS POWER** — failing leg(s) named. Establishes: the registered alternatives were not all testable at the registered power on existing data/machinery. Does NOT establish that the candidate survives; an untested alternative is not a refuted alternative. |
| 4 | All four batteries DOES NOT EXPLAIN | **CANDIDATE NOT EXPLAINED BY THE REGISTERED ALTERNATIVES.** Establishes: the excursion survives the four registered alternative batteries at their registered power, under the frozen A3. Does NOT establish encryption, a secrecy regime, deliberate structure destruction, or intent; does NOT establish that the corpus's sequential structure was destroyed by any agent or process; the candidate remains a candidate for the program's existing gates, nothing more, and any further claim needs its own registration. |

No other outcome form is available under this design.
In particular, no outcome is describable as evidence of
encryption or intent, and no outcome moves any standing,
verdict, or tally by itself: the filing goes to the
program's existing gates, as the Spec 110 filing did.

## 6. Floors, replicates, and power (fixed in advance)

- Bands: 20 corpora (the rev2 Indus BAND_N), min/max
  estimator, wherever a new band is built (B3 strata).
  The filed rev2 band is used wherever the filed
  comparison is the question (preflight, B4, B2 read as
  scale reference).
- Replicates: 20 per generator family / composition /
  stratum band; 5 for the B2-c machinery check.
- Floors: strata ≥ 300 tokens AND ≥ 30 texts (B3);
  sequences of length 1 contribute no bigrams and are
  retained exactly as the frozen loader retains them
  (the derivation set's minimum length is 2, measured
  group-length distribution minimum 2 — no length-1
  sequences exist in the filed corpus).
- Detection / false-fire bars: preflight ≥ 18/20 and
  ≤ 1/20 (§4). Battery reach bar: ≥ 10/20 (B1).
- No threshold in this design is adjustable after any
  part of the run has been seen. A failed leg is revised
  as a new design under the program's kill-criterion
  discipline (revise the search design, never the bar).

## 7. What this design cannot do

- It cannot detect or exclude a whole corpus under one
  fixed substitution (label-equivalent to its plaintext;
  the rev2 registration's undetectability limit stands).
- It cannot speak to intent, secrecy, or encryption —
  only to whether the registered natural/editorial
  alternatives suffice to produce the filed excursion.
- B1-a and B1-c carry an inventory caveat (26 and 31
  realized types against the Indus 372); only B1-b is
  inventory-matched, which is why the B1 rule weights it
  as it does.
- The genre battery's object-type leg and the editorial
  battery's grouping leg are not constructible on
  existing data (feasibility file, with evidence). Their
  absence is a scope limit of every outcome in §5 that
  relies on B3/B4 completeness — rows 1–4 are read with
  §3's sub-leg filings attached.

---

## Round S dated addendum — the phase100 pin chain completed; PF-0's actual manifest (2026-11-29)

Appended 2026-11-29 under the Round S adjudication
(`specs/091-anchor-comparison-integrity/records/coscientist-sweep-adjudication-2026-11-29-round-s.md`,
findings S-RT-U13 in part, units S-I-1 and S-I-2). The
original record stands unedited.

1. **The full pin chain for the site metadata join (§2).**
   The §2 table files the metadata's pin truncated
   (`c2b14e94…`). The attack that the execution is only
   eight-character-bound is substantially answered on the
   code: the battery harness
   (`indus-structure-adjudication-batteries.py`) computes
   the full SHA-256 of `outputs/phase100_full_corpus.json`
   and compares it against the pin stored in the gate file
   — a full-hash comparison, not a prefix comparison. The
   chain, completed here: the metadata file's full SHA-256
   is
   `c2b14e94971f438cfd25f24123db975de6c02980e0e425cffb91fbc4de4d578c`,
   matching the printed prefix; the gate file that stores
   the expected pin, custody `spec110-rev/gate-output-rev2.json`,
   is itself pinned in §2 at SHA-256
   `53c2af448245003e70f644abbaa949144c5feaa396f4845cc24dfc354d76540c`;
   and the verification stage is the harness's run-time
   `extra_pins` check, whose filed output
   (`indus-structure-adjudication-batteries-output.json`)
   records `"pins": {"verified": true, "mismatches": []}`.
   No mismatch is demonstrated anywhere in the chain.
2. **PF-0's actual manifest (S-I-1's additional miss).**
   Any statement that PF-0 "verified the §2 pins" overstates
   PF-0. PF-0's filed manifest is four pins (the machinery
   identity check of §4: the A3 recomputation against
   0.5970562957575319 within 1e-12, and the SHA-256 pins
   the preflight harness carries); the fuller pin set,
   including phase100, is verified at battery run time by
   the stage named in (1), not by PF-0. The preflight's
   evidentiary scope is accordingly: statistic sensitivity
   and machinery identity (PF-0/PF-1/PF-2), input
   verification as itemised here, and attribution among
   alternatives **unvalidated** — the preflight conforms
   the A3 statistic's sensitivity to T-SHUF, not the
   adjudication machinery the batteries rely on for
   attribution (S-RT-U11).

**AI disclosure:** appended by an AI agent (Muse, via
Muse) at the direction of Tristen Pierson, 2026-11-29.
