# Spec 118 — Meroitic Gloss Induction over the Whole
Corpus, Scored by the Context Channel, Validated on
the Sealed Reserve

**Status: REGISTERED 2026-12-03. Registration only:
this landing fixes the study's generation design, its
three scoring channels and their separation, its
generator conformance preflight, its frozen bars, and
its three-closure validation on the sealed reserve.
No gloss is induced, no candidate is generated, and
no reserve text is touched by this registration.**

## 1. Objective and commission

The owner's commission of 2026-12-03 in the Glossa-Lab
chat (Phase C of the major commission of that day):
register — do not execute — the Meroitic
context-channel gloss-induction study.

This study is **discovery part 4** of the owner's
discovery governance of 2026-11-27 (registered as a
standing program component in the program record and
in VEXA, the source of truth for how the programs
work): *Meroitic gloss induction* — distributional
induction of candidate glosses against the candidate
language families, scored under held-out discipline.
Its scoring channel is **discovery part 3**, the
context channel (site, material, and find-context
data plus seal and text iconography joined to sign
distributions as a scoring channel for candidates),
as constituted for Meroitic by Spec 113 (its Channel
2, re-registered 2026-11-28 with its frozen
site-normalisation table, and its W3 gloss-induction
design as amended, including the §10 I-4 integration
rule). This spec is a new, self-contained registration
of the study at whole-corpus scope with its
validation carried on the sealed reserve; where its
design differs from Spec 113 W3's (corpus basis,
validation material), this spec governs its own
execution only and amends nothing in Spec 113 or
Spec 102.

## 2. Generation (fixed in advance)

**Corpus basis — the entire held Meroitic corpus:**
the REM tomes as referenced in the program's custody
records (Leclant et al., tomes I–III, REM 0001–1278,
in custody under Spec 103), the Kovetsky index
(MikeKovetsky/meroitic at `145af083…`, data CC BY 4.0;
the 652-row REM-keyed inscription index), and the
sweep witnesses held in program custody, in each case
under its own custody terms. The sealed validation
reserve of §6 is **excluded from generation in its
entirety**: it is not an induction corpus, is not
profiled, and is not scored at generation time.

**Method.** Candidate glosses per unknown segment are
produced by constraint propagation from the **39
confirmed anchor lexemes** of the anchor inventory of
record (Spec 097, anchor inventory freeze v1 as
re-sourced by freeze v2; five evidence classes —
A name correspondences, B formula structure, C
numerals, D Egyptian loanwords and titles, E
contextually pinned words; the 39 are the field's
confirmed lexemes of Rilly 2016 and Rilly & de Voogt
2012, carried at freeze record E6) and from the
**funerary formula skeleton** (the Class B templates:
invocation, presentation, filiation, offering,
closing clause). Every generated candidate carries
full generation provenance (generator identity and
pin, search state, seed, data pins), so any result
is replayable.

**Outputs.** Ranked candidate sets with margins,
never proclaimed readings. Generation and
adjudication stay separate: the generator proposes,
the existing frozen gates dispose (the frozen
decide() of §4 for scoring; standings move only
through the gates).

## 3. The three scoring channels, and their separation

Each candidate is scored jointly by three channels.
**The data model keeps the channels separate** —
distinct fields, distinct aggregates, no blended
figure at any point in the pipeline — and §3.3 states
why one of them can never count as family evidence.

### 3.1 (a) The context channel

Object type, material, findspot, period, and
iconography, joined to the candidate's segment
distributions. **All site strings pass through the
registered normalisation tables before any join**
(the frozen site-normalisation table of Spec 113's
Channel 2 re-registration, custody SHA-256
`bb5a3be4be4c868cb554fb1c68ad4c9164c8f216cab2dbb8b035cd5c0eace650`,
93 raw strings → 27 normalised sites, rules R1–R6,
residues included, no post-hoc merge; and any further
registered normalisation table this study's execution
is filed under). The context contribution enters
scoring only under the integration rule of record
(Spec 113 W3 §10): the gloss margin M is computed
without it; the context adjunct A is gated by the
registered floor (pooled Δ above its label-permutation
null's 99th percentile, B = 999, within text-length
strata, **and** Δ ≥ 0.05 absolute), capped per family
at that family's null 99th percentile, charged 2 nats
per contributing form, and reported in the triple
(M, A, M + A). Standing moves only on M; a candidate
that would pass on M + A but not on M is
context-dependent and does not advance. Find context
does not determine meaning (C113-5 stands).

### 3.2 (b) The family-prior lexicon pools, per rival

For each slot, a family-prior lexicon pool is drawn
**under each registered rival separately** — the
affiliation rivals of record (Spec 097 campaign,
freeze v2): **R1** Northern East Sudanic (Rilly);
**R2** Afroasiatic; **R3** isolate / null. The NES
pool serves R1; the Afroasiatic pool serves R2; the
isolate-null rival is **no pool** — the structural-
only baseline against which each pooled run is
measured. The pools are never merged, never averaged,
and never run as one combined prior: a candidate's
score under R1 and its score under R2 are separate
figures on its face, each with its own falsifier as
registered for that rival.

### 3.3 (c) The Egyptian genre-convention channel — contact evidence only

Formula structure, slot expectations, and context
pairings drawn from Egyptian genre convention score
the candidate's fit to the genre it stands in. This
channel is **cultural-contact evidence only**, and it
is **structurally incapable of counting as family
evidence** in the scoring: its output type is a
genre-expectation figure, carried in its own field,
and the family-evidence aggregate reads channels
(a) and (b) only. The reason is stated on the face of
the design: **Egyptian is Afroasiatic. If contact
resemblance to Egyptian were allowed to score as
family evidence, the scoring would smuggle rival
R2's conclusion into the priors** — every Egyptian-
looking formula would silently count for the
Afroasiatic affiliation the study is supposed to
test. Contact is a relation type under search in its
own right (Spec 113 §3, relation type 2); it is
scored as contact, reported as contact, and never
converted into descent.

## 4. Scoring rule and the generator conformance preflight

**Scoring.** A candidate gloss set is adjudicated by
the frozen decide() of record (Spec 098's rule as
consumed by Specs 109 and 113): penalized margin
**≥ 10 nats** against the structural-only rival;
above the permutation null's **99th percentile**
(B = 999, seed 9801); **≥ 5 tokens** per scored form;
**2 nats charged per free choice**. The wrong-family
control of the M-2 / W3 design applies unchanged: the
full induction run against a family the hypothesis
excludes must not produce candidates that pass.

**Conformance preflight — before any scoreable
output.** The generator must recover known ground
truth on the confirmed anchors treated as held-out in
rotation: **leave-one-out over the 39 confirmed
lexemes** — each anchor's gloss withheld in turn from
the candidate supply, the generator run, and the
withheld gloss's filed comparandum required in the
candidate set. **Frozen preflight bar:** the withheld
comparandum ranks in the **top 5 for at least 80% of
the 39 rotations (at least 32 of 39)**, **and** the
aggregate margin over the rotations exceeds the
label-permutation null's **99th percentile**
(B = 999, seed **11801**). A generator that has not
passed this preflight produces **no scoreable
output**. The preflight runs on the anchors only; it
induces no gloss and touches no reserve text.

## 5. What the study may claim

A candidate that passes §4's scoring is a ranked
candidate that has beaten its registered null at the
frozen bar — nothing more, until §6's validation has
run. **No reading is validated by generation or by
scoring.** A claim of a validated reading rests only
on the sealed reserve, under the R-M-13 boundary
(material that any part of a reading's construction
touched cannot be presented as genuinely untouched
validation), and only when all three closures of §6
pass.

## 6. Validation — the sealed reserve, designated for this use

**Designation.** This registration designates the
sealed Round S validation reserve — **REM 1327–1342,
REM 1343–1367, REM 0023F, and REM 1368–1379; 54
entries** (designation act of 2026-11-29,
`specs/113-meroitic-reading-program/records/validation-reserve-designation-2026-11-29.md`)
— **for this validation use only**, in advance of any
construction under this spec, as that act and the
R-M-13 boundary require. Before any validation use,
the identity reconciliation the designation act
requires is performed (against the existing corpus,
without consuming the reserve's texts in
construction); the reconciled entry set, not the raw
54, is the validation population, and the
reconciliation is filed. No other use of the reserve
is authorised by this spec, and the seal otherwise
stands exactly as designated.

**All three closures are required.** No subset
validates.

1. **FORWARD.** Candidates induced **without the
   reserve** predict the reserve texts' slot structure
   and sign distributions. *Frozen bar:* the forward
   prediction score exceeds its permutation null's
   **99th percentile** (B = 999, seed **11802**) **and**
   the penalized margin is **≥ 10 nats** (2 nats per
   free choice, at the rate of §4).
2. **BACKWARD.** From the proposed meanings **alone**,
   expected context pairings are regenerated, and they
   must match the reserve's actual contexts. *Frozen
   bar:* the backward match score exceeds its
   permutation null's **99th percentile** (B = 999,
   seed **11803**) **and** the penalized margin is
   **≥ 10 nats**.
3. **SHUFFLE.** The full pipeline is run with contexts
   deliberately mismatched to texts. *Frozen bar:* it
   must find **no structure** — no shuffle statistic
   reaches its null's 99th percentile or a penalized
   margin of 10 nats. **If the shuffle finds structure,
   the method fails, not the data**: the validation
   closes as failed, and no candidate is validated,
   whatever Forward and Backward read.

## 7. Kill criteria

- **KC-1 (preflight failure).** The generator fails
  §4's frozen preflight bar: it produces no scoreable
  output, and the study returns to search design.
- **KC-2 (closure failure).** Any one of §6's three
  closures fails: no reading is validated under this
  spec. The failure is filed as a finding about the
  search and the information available.
- **KC-3 (channel leakage).** Any execution in which
  the Egyptian genre channel's figure enters a
  family-evidence aggregate, or the rival pools are
  merged or averaged, voids that run in full; the run
  is filed as void, not reinterpreted.
- **KC-4 (reserve breach).** Any use of a reserve
  text in generation, profiling, or scoring before
  §6's validation step voids the validation in full.
- **The discipline that binds all four:** a failed
  closure or a failed preflight **revises the search
  design, never the bar**. Every frozen bar in §§3,
  4, and 6 stands as registered; a negative result is
  filed as a finding about the search. No bar is
  lowered, waived, or re-derived from candidate
  outcomes under this spec.

## 8. Sequencing and closure

- **Registration landing (this PR).** The package
  (spec.md, claims.md, plan.md, tasks.md,
  test-cases.md, aee-claims.json), the AEE assessment,
  the TC-118 checks executed over the package, the
  claims intake (C118-1..C118-8) and the full
  registration cascade, the history-ledger entry.
- **Execution landings (follow-up PRs, each separate).**
  The preflight landing (§4); the generation and
  scoring landing (§§2–4); the validation landing
  (§6, including the identity reconciliation and the
  three closures). Only those landings file results;
  this registration files none.
- **Closure.** The study closes when its validation
  outcome record is filed under §6, or when a kill
  criterion closes it as filed. A negative closure is
  a finding about the search, and the program
  iterates; it is not a verdict on Meroitic.

## 9. Non-interference

This registration moves no standing, verdict, anchor,
or tally anywhere in the program, and executes no
part of the study. Spec 113 W3 stands exactly as
filed and amended (its own firing gate is untouched);
Spec 102 stands as registered; the anchor inventory
stands as frozen; the sealed reserve stays sealed
except for the single designated validation use of
§6, which this registration authorises in advance and
does not perform.

*Registered by an AI agent (Muse, via Muse) at the
direction of Tristen Pierson, per constitution sec. VI.*
