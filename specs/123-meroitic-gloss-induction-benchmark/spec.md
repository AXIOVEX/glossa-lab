# Spec 123 — Meroitic Gloss-Induction Successor Benchmark:
the two-stage expressibility audit and blind recovery
benchmark over the frozen gold inventory, with the
Part V constraint-based arms test as candidate
architecture

**Status: REGISTERED 2026-12-06. Registration only: this
landing fixes the benchmark's two stages, its four
governing rules, its thresholds, its consequence map,
and its kill criteria in advance. Neither stage is
executed here; Stage A and Stage B run under follow-up
execution landings on this registration's terms, and no
standing, verdict, anchor, or tally is changed by this
registration.**

## 1. Objective and commission

This registration is the successor registration of the
forward plan's Phase 2 item 3 (RT-M3): the expressibility
audit design, then the successor registration, drafted
and landed through the spec flow with the two-stage
preflight, the source-quarantine rule, the
channel-attribution rule, and the LLM-contamination rule
built in. Spec 121 landed the Stage A design and its
first execution (the expressibility audit of record,
2026-12-04) as a records-only landing; its history
ledger states the successor registration follows as its
own landing. This is that landing.

The inputs this registration consumes were built under
the owner's commission of 2026-12-06 (the comparanda
pools and corpus join commission, Glossa-Lab chat,
2026-12-06 04:42 ET): the RT-M4 comparanda pools and the
RT-M1 full corpus join, each closed the same day with
its record filed. Per-anchor comparandum sourcing and a
detection-rate exhibit on known correspondences are
registration requirements (M-12/RT-M3); both are built
into §§3 and 6 below. The Part V constraint-based arms
test is the candidate architecture (§6), presupposing
RT-M4's pools, which now exist.

**Boundary, stated on the face.** This registration
executes neither stage. It generates no candidate
reading, scores nothing, and proclaims no recovery. A
generator's output under this registration is a ranked
candidate set with margins, never a proclaimed reading;
standings move only through the program's existing
frozen gates. The sealed validation reserve (REM
1327–1379) is not touched, and the 434 newly acquired
sealed texts of §2 enter Stage A only as adjudication
objects (§3): they remain sealed against induction,
profiling, and scoring under every outcome.

## 2. The objects and the pins

**The gold inventory of record.** The 40-item
operational benchmark as frozen 2026-12-04 (the gold
inventory freeze): gold-lexicon entries rated *certain*
whose apparatus cites Rilly 2016 or Rilly & de Voogt
2012, enumerated abr, kdi, ato, ked, l-, mlo, st, qo
(basic 8); wos, sorey, amni, amnpte, apedemk (gods 5);
qore, ktke, pqr, ant, apote, pelmos, ssor (titles 7);
bedewe, tolkte, qoreti (places 3); kdite, ste, wide,
sem, mte, yetmde (kinship 6); at, asr, nbr, mk, mkdi,
tedḫe, terike, tewiseti, lẖ, mẖe, kisri (cultural/other
11). The lexicon of record is the gold lexicon in Spec
097 custody (`glossa-custody/spec097/meroitic-kovetsky-src/data/gold_lexicon.json`),
SHA-256
`1215f194be37d3c03c22638a0710e55f4e5d80bc306b6fbd61b42ea7cc0c4055`
(the post-audit pin of 2026-12-05), on which the freeze
rule was re-run mechanically at the pools build and
reproduced exactly the 40 anchors. The freeze's twelve
cautions (C-1…C-12) are carried into every stage: no
silent upgrades, no silent resolutions.

**The Stage A audit of record.** Spec 121's
expressibility audit
(`specs/121-meroitic-gloss-induction-successor/records/stage-a-expressibility-audit-2026-12-04.md`):
measured coverage against the freeze's 87 in-principle
marks — CL 8 of 10, CT 14 of 21, PR 14 of 17, AR 13 of
13, ST 21 of 26 (70 marks); 35 of 40 anchors with at
least one channel present; direct-lookup flags 40 of
40; pool ambiguity as filed there. That audit measured
the supply as it stood on 2026-12-04, before the RT-M4
pools existed. Stage A under this registration (§3)
re-measures coverage over the frozen pools of record;
the 2026-12-04 figures are the baseline it is compared
against, not its result.

**The comparanda pools of record (RT-M4).** Tower
custody `glossa-custody/comparanda-pools-2026-12-06/`,
built 2026-12-06 against the 40 anchors, SHA-256 pins:
contact-pool.json
`958c8c5d6cad64e9a76ed8c064eda7cb08149d973dd50e86148940a341cd13a6`;
comparative-pool.json
`bb88c9ec0f028d9d0933207079784ed3bdd67ce5da39e180a6f900a8ac0be0fe`;
coverage.json
`06411aa0dfe3700af66a2a1eb25fbb465902b0399e42e7c70fb83b0584084581`;
SOURCES.md
`64bc753aac1bafdabf5abf23fda801669817652570f50ba58e07b3007f39e72a`
(the .tsv renderings and build_pools.py are pinned in
the pools record). Measured coverage as filed: CT
(contact) — 19 of the 21 in-principle anchors carry at
least one stated equation; the 2 exceptions are named:
**apedemk and qore carry no stated donor form in any
custody source and are CT-uncovered-by-form** in this
registration (§6 carries them so in the exhibit). CL
(comparative) — all 10 in-principle anchors carry at
least one entry; the ASJP frame covers exactly the 8
basic anchors, kdite and apedemk only by proto-form
entries. 7 anchors (tolkte, yetmde, asr, tedḫe, terike,
lẖ, mẖe) carry no entry in either pool; all seven are
marked only in the PR / AR / ST channels and are
outside RT-M4's two channels, not pool failures.
**Quarantine flags: 55 of 141 pool entries** (all 50
contact entries and all 5 proto-form entries) are
flagged `quarantine: true` in the pools as built; the
86 ASJP rows are unflagged. Rilly & de Voogt 2012
appears in the pools only as a bibliographic citation
inside the lexicon's apparatus — design source only
(OD-14), no text reproduced, no entry sourced from it.

**The joined corpus of record (RT-M1).** The full
corpus join of 2026-12-06 (tower custody
`corpus-join-2026-12-04/work/fulljoin/`): page units
accounted 18,612 of 18,612; 651 distinct suffixed REM
keys; key classification 137 corpus-development, 13
held-out-class, 67 reserve-class, **434 candidate-new**
(the last entering the NEWLY ACQUIRED SEALED partition);
1,102 attestation records over 517 distinct texts, no
protected page contributing a line; `texts-full.csv`
SHA-256 `b731c7dd4c50725a40f3…` (75,192 bytes; full pin
in the join record's artifact-pins.json). Genre/stratum
for the 434 candidate-new texts is not in the screening
data — the join record's gap G-C names it as
adjudication work for this registration's Stage A. The
join's honest limit is carried on this registration's
face: new texts do not raise the Stage 4.2 statistic's
power (ceiling n = 12 concepts); the join buys
attestations, out-of-genre contexts, and validation
material, and no power claim is made from it here.

**The channels.** Five, as in the freeze's
expressibility map: CL (comparative lexical), CT
(contact linguistic), PR (prosopographic), AR
(archaeological), ST (structural). The PR, AR, and ST
channels draw their supply from the joined corpus of
record and the program's context channel; the CL and CT
channels draw theirs from the pools of record. A
channel's supply is frozen at Stage A execution; no
supply is added mid-benchmark.

## 3. Stage A — the expressibility audit (execution scope)

Stage A is executed by an **independent adjudicator**:
the adjudicating pass is separate from any generation
pass, and no candidate is generated in Stage A. For
each gold target and each channel marked in-principle
for it in the freeze's map, the adjudicator determines
whether the correct answer is present in the lawfully
sourced candidate supply of record (§2), and files:

- **Coverage C**, per channel: the count and identity
  of anchors whose correct answer is present in that
  channel's supply, against the in-principle marks
  (CL 10, CT 21, PR 17, AR 13, ST 26), and the delta
  against the 2026-12-04 baseline (CL 8, CT 14, PR 14,
  AR 13, ST 21) with its reason per anchor.
- **Pool ambiguity**, per channel: the size of the
  rival set each recovery competes against (for CL, the
  pool's concept count and the true concept's form
  count; for CT, the etymon's own corpus spread; for
  PR/AR/ST, the attestation spread), in the form the
  2026-12-04 audit filed it.
- **Direct-lookup flags**: an anchor whose meaning is
  stated outright by a supply source carries the flag
  for that source; **direct-lookup-flagged sources are
  excluded from the induction benchmark's supply for
  that target** (§5, rule Q). The gold lexicon of
  record states every anchor's meaning outright: it is
  flagged for all 40 targets and is the adjudication
  label source of record, never candidate supply.

**The 434-text adjudication.** Stage A's scope
includes the genre/stratum adjudication of the 434
NEWLY ACQUIRED SEALED texts: from the join's notices
and witness metadata, each text receives a genre and
stratum verdict or is filed UNDETERMINED with its cause
stated. This adjudication is metadata work over the
notices; it reads no sealed text into any corpus, and
no adjudicated text enters any channel supply,
induction corpus, or scoring population by virtue of
this adjudication. The texts remain NEWLY ACQUIRED
SEALED until a later registered designation names a
use in advance.

**Stage A output and the freeze.** Stage A files its
audit record (coverage C, ambiguity, flags, the
434-text adjudication table, per-anchor sourcing from
the pools of record) and **freezes the eligible set**:
per channel, the anchors whose correct answer is
present in that channel's supply. The frozen eligible
set, the frozen supplies, and the frozen pins are the
only inputs Stage B may consume. Stage A scores
nothing, generates no candidate, and moves no standing.

## 4. Stage B — the blind recovery benchmark (execution scope)

Stage B runs over the frozen eligible set only, per
channel, blind: the generation pass sees the channel
supply and the target forms, never the adjudication
labels, and the scoring pass is separate from the
generation pass.

- **Generation** is deterministic extraction and
  ranking over whitelisted records only (§5, rule L):
  the whitelisted records are the frozen supplies of
  §2 as Stage A froze them, enumerated in the Stage A
  record. No other record, corpus, or model knowledge
  enters generation for the confirmatory benchmark.
- **Scoring** is per channel and per anchor: a recovery
  is the generation pass ranking the correct answer
  first for that anchor from that channel's supply.
  Recoveries are counted per channel and read only
  under §5 rule A (channel attribution) and the
  thresholds of §7.
- **The null** is the label-permutation null of the
  program's registered convention (Spec 118): a
  channel's recovery count is read against the null's
  **99th percentile** at **B = 999** permutations, with
  the absolute margin floor **Δ ≥ 0.05** over the null
  mean (TH-3, §7).
- **The arms test** (§6) runs inside Stage B as its
  candidate architecture, on the same frozen inputs,
  under the same null discipline.

Stage B files, per channel: the ranked candidate sets
with margins, the recovery count, the null summary, and
the verdict the thresholds produce. A channel that
fails its bar is filed as a finding about the search
and the information available — the search design is
revised under a later registration, never the bar
(§9, KC-5).

## 5. The four governing rules (frozen at registration)

- **Rule Q (source quarantine).** Any source stating a
  target's meaning is quarantined from generation for
  that target. In the pools of record, 55 of 141
  entries are already flagged `quarantine: true` and
  are adjudication and custody material only for their
  targets. The gold lexicon of record is quarantined
  from generation for all 40 targets. A recovery shown
  to rest on a quarantined source for its target is
  void (KC-1).
- **Rule A (channel attribution).** A recovery counts
  only toward the claim its channel can support: a CT
  recovery supports a contact-equation claim for that
  anchor, a CL recovery a comparative claim, a PR/AR/ST
  recovery only the claim form its channel's evidence
  type carries, as the Stage A record states per
  channel. A recovery filed under a claim its channel
  cannot support is void (KC-3). Cross-channel
  composites are scored only by the arms test of §6,
  never by summing single-channel recoveries.
- **Rule L (LLM contamination).** For the confirmatory
  benchmark, generation is deterministic extraction and
  ranking over whitelisted records; no language-model
  generation, completion, or ranking enters it. Any
  non-deterministic or non-whitelisted step in a
  confirmatory run voids the run (KC-4). Exploratory
  model-assisted work, if any is ever proposed, is a
  separate registration and its output is never
  confirmatory evidence here.
- **Rule D (direct-lookup exclusion).** A source
  carrying a direct-lookup flag for a target (§3) is
  excluded from the induction benchmark's supply for
  that target, however it entered custody. The flag
  records a property of the benchmark, not a defect in
  the source: flagged sources remain adjudication and
  custody material.

## 6. The detection-rate exhibit and the Part V arms test

**Detection-rate exhibit (registration requirement,
M-12/RT-M3).** Before any Stage B run in a channel, the
execution files the channel's detection-rate exhibit:
the generation machinery of §4 run over that channel's
**known correspondences** — correspondences established
independently of this benchmark (for CT, the anchors
with a stated equation in the pools of record, the
TLA-attested donor forms among them; for CL, the 8
ASJP basic anchors and the 2 proto-covered anchors; for
PR/AR/ST, the correspondences the Stage A record
names) — measuring the rate at which the machinery
recovers the known answer. **apedemk and qore are
carried in the CT exhibit as CT-uncovered-by-form**:
no donor form is stated for either in any custody
source (pools record gap G-3), so no CT detection is
possible for them and the exhibit states that on its
face rather than scoring an absence. A channel whose
exhibit falls below TH-1 (§7) is NOT ADMISSIBLE to
Stage B; the inadmissibility is filed as a design
finding, and the channel's Stage B does not run.

**The Part V constraint-based arms test (candidate
architecture).** The arms test is this benchmark's
candidate architecture for cross-channel recovery: arms
are constraint combinations over the channels
(propagation from established anchors and positional
classes, per the program's discovery governance), each
arm generating ranked candidates over the frozen
eligible set and scored by held-out predictive
likelihood against its label-permutation null. An arm
is adopted as the benchmark's architecture only under
TH-4 (§7): it beats its null at the registered bar
**and** beats the best single-channel baseline. Absent
that, the benchmark reports the single-channel results
and files the arms outcome as no-adoption. Generation
and adjudication stay separate in the arms test as
everywhere in this registration: arms propose ranked
candidates with margins; the frozen gates dispose.

## 7. Thresholds (registration decisions, set at drafting)

These thresholds are registration decisions, set at
drafting from the record — the Spec 118 null
conventions, the Stage A measurements of record, and
the pools' measured coverage — and from no other
source. Each is flagged for the owner in the landing
report.

- **TH-1 (detection-rate admissibility).** A channel
  is admissible to Stage B only if its detection-rate
  exhibit recovers at least **one half (≥ 0.50)** of
  its known correspondences, over an exhibit of at
  least **5** known correspondences in that channel.
- **TH-2 (minimum eligible set).** Stage B runs in a
  channel only if the channel's frozen eligible set
  holds at least **5 anchors**; below that, the
  permutation null at TH-3's bar cannot certify a
  result and the channel is filed as below-floor, a
  design finding.
- **TH-3 (Stage B verdict bar).** A channel's recovery
  count supports its claim only if it exceeds the
  label-permutation null's **99th percentile**
  (**B = 999**) **and** the recovery rate exceeds the
  null mean rate by **Δ ≥ 0.05** absolute (the Spec 118
  floor conventions, carried unchanged).
- **TH-4 (arms adoption).** An arm is adopted only if
  its held-out predictive score exceeds its
  label-permutation null's **99th percentile**
  (**B = 999**) with **Δ ≥ 0.05**, **and** exceeds the
  best single-channel baseline on the same held-out
  material. Otherwise no adoption is filed.
- **TH-5 (Stage A completeness).** Stage A is complete
  only when every one of the 40 anchors is adjudicated
  for every channel marked in-principle for it, and
  every one of the 434 sealed texts carries a
  genre/stratum verdict or an UNDETERMINED filing with
  its cause. Stage B does not open on an incomplete
  Stage A.
- **TH-6 (reading discipline).** Channel verdicts are
  read per channel at TH-3's bar as stated; no
  cross-channel pooling of recovery counts is permitted
  outside the arms test, and no threshold in this
  section is adjusted after Stage A opens.

## 8. Sequencing and closure

- **Registration landing (this PR).** The package
  (spec.md, claims.md, plan.md, tasks.md, test-cases.md,
  aee-claims.json), the AEE assessment, the TC-123
  checks executed over the package and the pins, the
  claims intake (C123-1..C123-7) and the full
  registration cascade, the history-ledger entry.
- **Stage A execution landing (a follow-up PR).** The
  independent adjudication of §3 over the frozen
  supplies, the 434-text genre/stratum adjudication,
  the detection-rate exhibits of §6, and the frozen
  eligible set, filed as records of this spec; TC-123-05
  executed.
- **Stage B execution landing (a follow-up PR).** The
  blind benchmark of §4 over the frozen eligible set,
  the arms test of §6, per-channel verdicts under §7,
  filed as records of this spec; TC-123-06 executed.
- **Closure.** The study closes when both execution
  landings are filed. Any threshold revision is a new
  registration or an amendment under the program's
  amendment discipline, never a mid-benchmark change.

## 9. Non-interference

This registration moves no standing, verdict, anchor,
tally, frequency, denominator, or floor anywhere in
the program. Spec 118's filed outcome stands; Spec
121's Stage A record stands as the baseline of record;
Spec 097's standings are untouched; the gold inventory
freeze is consumed as filed, not amended; the pools and
the join are consumed at their pins, not modified; the
sealed validation reserve (REM 1327–1379) is not
touched; the 434 newly acquired sealed texts remain
sealed as §3 states; no paper is changed and nothing
is deposited. PROGRAM-STATE.md is not edited by this
leg.

## 10. Kill criteria

- **KC-1 (quarantine breach).** A recovery shown to
  rest on a source quarantined for its target under
  rule Q is void; if the breach is systematic, Stage B
  closes as failed and the breach is filed as the
  outcome.
- **KC-2 (pin mismatch).** If any object of §2 at
  execution differs from its pin (the lexicon, either
  pool file, coverage.json, texts-full.csv), the stage
  does not run; the mismatch is reported and the object
  re-pinned by amendment before any adjudication or
  generation.
- **KC-3 (channel-attribution breach).** A recovery
  filed under a claim its channel cannot support under
  rule A is void: it is removed from its channel's
  count, the count restated, and the breach recorded.
- **KC-4 (contamination).** Any non-deterministic or
  non-whitelisted step in a confirmatory Stage B run
  voids the run in full; the run is re-executed from
  the frozen inputs or the benchmark closes as failed.
- **KC-5 (bar discipline).** A channel or arm that
  fails its §7 bar is filed as a finding about the
  search and the information available. The bar is
  never moved to fit a result; a revised search design
  is a new registration.
- **KC-6 (seal breach).** Any use of a validation
  reserve text, a held-out text, or a newly acquired
  sealed text beyond the metadata adjudication of §3
  — in generation, profiling, or scoring — kills the
  benchmark: the affected stage closes as failed and
  the breach is filed as the outcome.

*Registered by an AI agent (Muse, via Muse) at the
direction of Tristen Pierson, per constitution sec. VI.*
