# Spec 129 — Cross-Family Checks: bidirectional checks
between the candidate families and Meroitic over the
frozen anchors and the registered pools, with the
context channel consumed under the Spec 127 fallback

**Status: REGISTERED 2026-12-07. Registration only:
this landing fixes the two candidate families, the
per-slot family priors, the three cross-check methods
and their two directions, the conformance preflights,
the thresholds, the disagreement discipline, and the
kill criteria in advance. Nothing is scored here; the
execution runs under a follow-up execution landing on
this registration's terms, and no standing, verdict,
anchor, or tally is changed by this registration.**

## 1. Objective and commission

This registration is commissioned by the owner in the
Glossa-Lab chat, 2026-12-07 13:27 ET ("Do all of
these. And also cross language and context checks
under similar families"), as workstream WS-7 of the
afternoon commission of 2026-12-07. It is the
bidirectional cross-check study the owner's theory of
2026-12-03 specifies: context as a scoring channel,
constraint propagation from established anchors,
family priors assigned per slot, checks run back and
forth in both directions, guarded against circularity
by frozen priors, permutation nulls, and the
disagreement discipline of §4.

The study's place in the program is fixed by its
neighbours. Spec 119 (closed 2026-12-07) measured the
frozen Stage 4.2 test's operating characteristics
natively and answered its two registered questions
about specified injected models. Spec 123 (registered
2026-12-06) tests gloss recovery channel by channel;
its Stage B decision, determined on its exhibits, is
that no channel is admissible (CL and CT below the
detection-rate floor; PR, AR, ST not constituted).
Neither study runs the check this one runs: whether
the two candidate families (Northern East Sudanic and
Afroasiatic) and Meroitic are consistent with each
other when each is used to predict the other, and
whether the context channel agrees with the language
channel when each is read against the other. That is
a consistency question, not an affiliation question.

**Boundary, stated on the face.** This registration
issues no affiliation verdict and no recovery claim.
Its outputs are per-family, per-direction consistency
readings at registered bars, the exhibits those
readings are computed from, and named disagreement
findings where the directions conflict. A consistency
reading is not evidence of affiliation and is never
filed as one; standings move only through the
program's existing frozen gates, and this study
operates none of them. Spec 119's bounds enter as
inputs (§2) and are not reopened (rule N, §4). Spec
123's channel admissibility outcomes enter as inputs
and are not revisited: nothing in this study
rehabilitates an inadmissible channel, because this
study runs no recovery benchmark. The sealed
validation reserve (REM 1327–1379), the 33 held-out
texts, and the 434 newly acquired sealed texts are
not touched under any outcome; the context method
(§7) runs on the 335 development texts only.

## 2. The objects and the pins

**The gold inventory of record.** The 40-item
operational benchmark as frozen 2026-12-04 (the gold
inventory freeze), in its six slot classes: basic 8
(abr, kdi, ato, ked, l-, mlo, st, qo); gods 5 (wos,
sorey, amni, amnpte, apedemk); titles 7 (qore, ktke,
pqr, ant, apote, pelmos, ssor); places 3 (bedewe,
tolkte, qoreti); kinship 6 (kdite, ste, wide, sem,
mte, yetmde); cultural/other 11 (at, asr, nbr, mk,
mkdi, tedḫe, terike, tewiseti, lẖ, mẖe, kisri). The
freeze's twelve cautions (C-1…C-12) are carried into
every method: no silent upgrades, no silent
resolutions. The lexicon of record is the gold
lexicon in Spec 097 custody
(`glossa-custody/spec097/meroitic-kovetsky-src/data/gold_lexicon.json`),
SHA-256
`1215f194be37d3c03c22638a0710e55f4e5d80bc306b6fbd61b42ea7cc0c4055`
(the post-audit pin of 2026-12-05), on which the
freeze rule reproduces exactly the 40 anchors. The
corpus of record is `inscriptions.jsonl` in the same
custody, SHA-256
`1e91e3a0c52626482bc4015b597df862e7818602dab48a7e870240ab2e567bc4`
(368 distinct texts; the development/held partition
is the frozen partition of §7, computed by the frozen
pipeline's `partition()`: 335 development / 33 held).

**The comparanda pools of record (RT-M4).** Tower
custody `glossa-custody/comparanda-pools-2026-12-06/`,
SHA-256 pins: contact-pool.json
`958c8c5d6cad64e9a76ed8c064eda7cb08149d973dd50e86148940a341cd13a6`;
comparative-pool.json
`bb88c9ec0f028d9d0933207079784ed3bdd67ce5da39e180a6f900a8ac0be0fe`;
coverage.json
`06411aa0dfe3700af66a2a1eb25fbb465902b0399e42e7c70fb83b0584084581`;
SOURCES.md
`64bc753aac1bafdabf5abf23fda801669817652570f50ba58e07b3007f39e72a`.
141 entries in total. **Quarantine state (rule Q,
§4): 55 of 141 entries are flagged `quarantine: true`
— all 50 contact entries and 5 proto-form comparative
entries — and stay quarantined under this
registration.** The unquarantined supply is the 86
ASJP comparative entries: over 9 anchors (abr 23,
asr 6, ato 24, kdi 5, ked 6, l- 7, mlo 6, qo 4,
st 5), in 21 languages, over 10 concepts (FLESH,
FOOT, GIVE, GOOD, KILL, MAN, PERSON, THIS, WATER,
WOMAN). Two comparative anchors carry no
unquarantined entry — **apedemk and kdite** (their
only entries are the quarantined proto-form entries)
— and are carried in §6 as uncovered-by-unquarantined-
supply, stated on the face, never scored as absences.
asr's 6 unquarantined entries are all flagged
`concept_adjacent` (concept FLESH against the
anchor's gloss): adjacent supply, handled by the
propagation rule of §6, not direct-concept supply.
The contact pool (50 entries over 30 anchors, donor
languages Egyptian, Greek, Demotic, Latin, and
unstated) enters no scored population under this
registration: it is wholly quarantined, and contact
material enters a scored population only inside a
registered arms test, which this registration does
not open. That exclusion is itself one of this
study's filed facts (§6).

**Family supply asymmetry, registered on the face.**
Every language in the comparative pool is a Northern
East Sudanic language, as the pool was built under
RT-M4; no Afroasiatic language appears in it. The
Afroasiatic leg of the family-to-Meroitic direction
(§5) therefore runs on the R2 pool of record — the
frozen pipeline's Afroasiatic comparator set (COPTIC,
LATE_EGYPTIAN, MIDDLE_EGYPTIAN, AKKADIAN, BIBLICAL_
HEBREW, AMHARIC, HAUSA) over the 12-concept Stage 4.2
frame — and the NES leg runs on both the R1 pool of
record (OLD_NUBIAN, NOBIIN, DONGOLESE_NUBIAN,
KUNUZ_NUBIAN, MEIDOB_NUBIAN, NARA over the same
frame) and, in the reverse direction (§6), the
comparative pool. The two families are therefore
checked on different supply in the reverse direction:
NES on the anchor-frame pool, Afroasiatic not at all
(no unquarantined Afroasiatic anchor-frame supply
exists). §6 files that asymmetry as a supply finding;
it does not repair it by pooling, borrowing, or
reclassifying any entry.

**The frozen machinery of record.** The Spec 097
Stage 4.2 pipeline in the Spec 119 codecheck package
(tower custody `glossa-custody/spec119/codecheck-pkg/pipeline-v2.py`),
SHA-256
`2320efb2fc79cf2fd976ebf24310555bb38c0661ae9674c8ac51add8823843fb`,
imported unchanged: `build_vocab()`, `asjp_forms()`,
`gloss_score()`, `perm_p()`, `match()`, `skeleton()`,
`norm_form()`, `tokens_of()`, `partition()`, and the
`STRATA` kind map. No function is edited, wrapped
into a different statistic, or reimplemented under
this registration; the methods of §§5–7 compose these
functions and state every composition on their face.

**Spec 119's outcome, entered as input.** The
execution outcome of record
(`specs/119-permutation-native-power-audit/records/execution-outcome-2026-12-07.md`,
PR #904, merged 2026-12-07 at `6bb06a4e`): on the
12-concept frame, S = 4 in the R1 (NES) pool and
S = 1 in the R2 (Afroasiatic) pool; Question A — the
specified strong Afroasiatic model (R2, k = 9,
r = 1.00) is EXCLUDED, P(S ≤ 1) = 0.000; Question B —
the specified moderate NES model (R1, k = 6,
r = 0.75) is NOT COMPATIBLE, P(S ≤ 4) = 0.012;
compatibility survives only at weaker settings (R1
k = 6, r = 0.50: 0.078; k = 3, r = 0.75: 0.106;
k = 3, r = 0.50: 0.288; R2 k = 3, r = 0.50: 0.128).
The grid of record is
`records/execution-2026-12-07/cell-summary.json` of
that spec, SHA-256
`b9bfe8788a8abab9e9a8d77e65fc71f4d621ac299702850d971c0e7cd4bdb381`.
These figures are inputs to §3's priors and to §5's
readings. They are not recomputed as findings, not
reinterpreted, and not reopened (rule N, §4; KC-7).

**Spec 123's admissibility outcomes, entered as
input.** As determined on Spec 123's Stage A exhibits
and filed with its execution landing: CL recovers
1 of 10 known correspondences and CT 1 of 17 — both
below TH-1's one-half floor, both NOT ADMISSIBLE to
Stage B; the PR, AR, and ST exhibits are NOT
CONSTITUTED (context-only supply, no deterministic
recovery under rule L), likewise NOT ADMISSIBLE. This
study consumes those outcomes as the standing state
of the channels; its context method (§7) is a
consistency check over context profiles, not a
recovery attempt in any channel, and no outcome of
this study changes any channel's admissibility.

**The joined corpus and the Spec 127 dependency.**
The context channel is Spec 127's registered object.
Spec 127 has not landed at this registration, so —
as the commission's dependency ruling provides —
this study names the dependency and takes the
registered fallback: the context supply is consumed
directly from the corpus join artifacts of record
(the RT-M1 full corpus join of 2026-12-06, tower
custody `corpus-join-2026-12-04/work/fulljoin/`;
`texts-full.csv` SHA-256 `b731c7dd4c50725a40f3…`,
full pin in the join record's artifact-pins.json)
joined to the corpus of record's own kind and site
fields, with text strata assigned by the frozen
pipeline's `STRATA` map (funerary; royal_temple;
document; graffito; other). When Spec 127's frozen
context channel lands, a successor registration may
re-run §7 on its vectors; no outcome of this study
prejudges that run, and this study's context readings
are labelled join-fallback readings wherever filed.

## 3. Per-slot family priors (fixed before scoring)

The priors are derived mechanically from Spec 119's
filed grid by the rule of this section, and are fixed
by this registration before any method runs. No prior
is set from literature, intuition, or any external
proposal.

**Derivation rule.** For a family F, consider the
grid cells of F's pool (R1 for NES, R2 for
Afroasiatic) with k ≥ 3. A cell is *not excluded* at
the registered consistency level if P(S ≤ S_obs) ≥
0.05 in that cell (S_obs = 4 for R1, 1 for R2). The
family's prior bound is the largest expected
detectable-correspondence count k·r over its
not-excluded cells: the strongest signal the filed
observation remains consistent with.

**The bounds as derived.** NES: not-excluded cells
(k = 6, r = 0.50) → 3.00; (k = 3, r = 0.75) → 2.25;
(k = 3, r = 0.50) → 1.50; the bound is **3.0 expected
detectable correspondences over the 12-concept frame
(rate 0.250)**. Afroasiatic: the only not-excluded
cell is (k = 3, r = 0.50) → **1.5 over the frame
(rate 0.125)**. TC-129-03 re-derives both bounds from
the pinned grid by this rule at registration; the
execution consumes the bounds as registered here and
does not re-derive them as a finding.

**Per-slot distribution rule.** The grid resolves no
slot structure, so the prior distributes uniformly
over the scored frame: for any subset of the frame,
the prior expectation is the family bound × the
subset's share of the frame. A concentration of
observed matches beyond the uniform distribution is
measured by §5's statistic as a finding; it never
revises the prior. Priors are upper-bound
consistency statements — a family carrying more
detectable signal than its bound is inconsistent
with Spec 119's filed observation — and are consumed
only through the consistency readings of §§5–6
(TH-3). They are not probabilities of affiliation,
and no reading under this registration converts them
into one.

## 4. The governing rules (frozen at registration)

- **Rule Q (source quarantine).** The 55 quarantined
  pool entries of §2 are adjudication and custody
  material only. No quarantined entry enters any
  scored population, null, or exhibit computation
  under this registration. The gold lexicon of record
  is the adjudication label source (anchor glosses,
  forms, slot classes), never candidate supply. A
  reading shown to rest on a quarantined source is
  void (KC-1).
- **Rule A (attribution of readings).** A reading
  counts only toward the claim its method and
  direction can support: a §5 reading supports a
  family-to-Meroitic consistency statement for that
  family only; a §6 reading supports a
  Meroitic-to-family supply-and-match statement for
  the NES pool only; a §7 reading supports a
  language–context consistency statement for its
  class or stratum only. A reading filed under a
  claim its method cannot support is void (KC-3).
- **Rule L (deterministic generation only).** Every
  computation under this registration is deterministic
  extraction and scoring over the pinned objects of
  §2, under the registered seeds of §9. No
  language-model generation, completion, or ranking
  enters any computation. A non-deterministic or
  non-whitelisted step voids the run (KC-4).
- **Rule B (bidirectional separation).** The two
  directions of each check are computed and read
  separately. Where they disagree, the disagreement
  is filed as a named finding (D-129-1, D-129-2, …,
  in the order the execution encounters them) with
  both readings stated; disagreements are never
  averaged away, never resolved by a composite score,
  and never silently dropped. No composite score
  across directions, families, or methods exists
  under this registration (TH-5; KC-3).
- **Rule N (bounds as inputs).** Spec 119's answers
  and Spec 123's admissibility outcomes are inputs.
  Any output of this study phrased as revising,
  superseding, or re-adjudicating either is void
  (KC-7). Where a reading of this study is in tension
  with an input bound, the tension is filed as a
  disagreement finding under rule B, and the program's
  adjudication routes — not this study — own it.

## 5. Method M-1 — family → Meroitic (the prediction direction)

**Population.** The R1 and R2 pools of record over
the frozen 12-concept frame, consumed through the
frozen machinery exactly as Spec 119 consumed them.

**Computation.** For each family F (NES first, then
Afroasiatic, in this order): (i) recompute S_F and
the per-concept hit map by `gloss_score()` over
`build_vocab()` and `asjp_forms()` for F's language
set — the reproduction requirement of PF-0 (§8)
applies (S_NES = 4, S_AA = 1, or the execution does
not proceed); (ii) map each concept to its slot class
mechanically: a concept is *anchor-mapped* if the
vocab carries for it a gold-lexicon form of one of
the 40 frozen anchors, and takes that anchor's slot
class; otherwise it is *unmapped*. (On the filed
vocab the anchor-mapped concepts are the seven basic
concepts woman, man, foot, kill, give, water, good —
anchors kdi, abr, st, ked, l-, ato, mlo — and the
unmapped concepts are *two, small, *dog, eat, *sun;
the execution files the mapping table as computed
before any statistic is read, and any departure from
this expectation is a pin event under KC-2, not an
execution liberty.) (iii) Compute the anchor-frame
concentration statistic X_F = |hits_F ∩ anchor-
mapped| − S_F × 7/12, and read it against the
hit-label permutation null of §9 (TH-2).

**Readings.** Per family, M-1 files: the hit map
decomposed by concept and slot class (the exhibit);
X_F with its null summary and the TH-2 reading; and
the prior-consistency reading under TH-3 — whether
the family's hit pattern is consistent with the §3
bound (the pattern requires no detectable signal
above the bound) or files a disagreement under
rule B. M-1's readings are consistency statements
about the specified pools and frame. A pass is not
affiliation evidence; a fail is not an exclusion;
neither touches Spec 119's answers (rule N).

## 6. Method M-2 — Meroitic → family (the expectation direction)

**Population.** The 86 unquarantined comparative
entries of §2 (9 anchors, 21 NES languages). No
Afroasiatic population exists for this direction
(the supply asymmetry of §2, filed as this method's
first finding). apedemk and kdite are carried as
uncovered-by-unquarantined-supply: their absence
from the scored population is a quarantine fact,
stated wherever the population is stated.

**Leg 1 — constraint propagation verification.**
The 40 frozen anchors propagate their constraints
over the pool mechanically. For every unquarantined
entry: (i) its anchor is one of the 40; (ii) its
concept equals the anchor's expected concept — the
ASJP concept name (parameters of record, Spec 097
custody `parameters.csv`) of the CONCEPT_MAP value
for the anchor's frozen gloss key — or the entry is
flagged `concept_adjacent` in the pool as built, in
which case it is filed as adjacent supply, not a
violation; (iii) its language is one of the pool's
21. An entry failing (i), or failing (ii) on both
legs, is a propagation violation, filed as a named
finding with the entry's identity, the expected
value, and the filed value. The leg's control is
PF-2 (§8).

**Leg 2 — the entry-level match statistic.** For
every unquarantined entry, hit = any gold form or
variant of its anchor (the lexicon of record)
whose `skeleton(norm_form(·))` matches
`asjp_skel(entry form)` under the frozen `match()`.
File: the entry hit rate R over the 86; the
per-anchor hit indicator (≥ 1 hit among the anchor's
entries) for the 9 anchors; the per-language entry
and hit counts for the 21 languages. Read R against
the form-permutation null of §9 (TH-2).

**The asymmetry rule (registered in advance, binding
on the outcome record's language).** The comparative
pool was built by seeking comparanda for the
anchors, so its coverage is a supply outcome, not
independent evidence. M-2 can therefore speak
against the family expectation but not for it:
coverage or a passing R is recorded as supply and
match facts, never as corroboration of NES
affiliation; an absence where the §3 prior places
its mass (a scored anchor with entries but no hit,
in a class the prior covers) is filed as a
disagreement finding under rule B. The outcome
record's wording is bound by this rule; any wording
beyond it is void under rule A (KC-3).

## 7. Method M-3 — language ↔ context (the bidirectional context check)

**Supply and dependency.** Spec 127 dependency
named; the join fallback of §2 supplies the context
data. The population is the 335 development texts of
the frozen partition (the pipeline's `partition()`
over the corpus of record), each carrying its
stratum from the frozen `STRATA` map (as filed:
funerary 223, document 42, royal_temple 41, graffito
22, other 7 — the execution recomputes and files the
counts it actually consumes). Held-out, reserve, and
sealed texts are outside the population by
construction (KC-6).

**Attribution rule.** Anchor attestation uses the
program's attribution rule of record (Spec 123 Stage
A's corrected probe): development-text tokens
(`tokens_of`, folded by `norm_form`) are attributed
by longest-prefix match against every frozen
anchor's gold forms and variants (folded by
`norm_form`); a token whose longest match is shared
by two or more anchors is ambiguous — excluded from
every class statistic and counted in the ambiguity
tally, which is filed. Per anchor, the execution
files: attested text count, attestation (token)
count, and the stratum distribution of its attested
texts.

**Direction language → context.** Registered
prediction, stated before execution: the titles and
gods classes' attestations concentrate in the
funerary and royal_temple strata; the basic class
disperses. Statistic, per slot class with ≥ 2
attested anchors: the class's dominant-stratum share
(the largest single stratum's share of the class's
pooled attestations), read against the anchor-label
permutation null of §9 (TH-2). Classes below the
floor are filed below-floor, not read.

**Direction context → language.** Statistic, per
stratum with ≥ 10 development texts: the dominant
class share of anchor-attestation events in that
stratum, read against the same null family (TH-2).
Registered prediction: the funerary stratum's
dominant class is titles or gods. The `other`
stratum (7 texts) is below the floor as filed and is
not read.

**Disagreements.** For each (class, stratum) pair
where the class's dominant stratum is that stratum:
if exactly one of the two directions passes TH-2 for
the pair, the pair is filed as a named disagreement
finding under rule B, with both readings stated. A
registered prediction that fails is filed as a
finding in the same register. No pooled
language–context score is computed (TH-5).

## 8. Conformance preflights (before any scoreable output)

Every method is gated on its preflight. A method
whose preflight fails produces no scoreable output:
its execution closes as a filed design finding under
KC-5, and the remaining methods proceed on their own
preflights. Preflight outputs are filed in the
execution record before any scored figure.

- **PF-0 (machinery reproduction; gates all
  methods).** The frozen pipeline, imported unchanged,
  reproduces Spec 119's reproduction-gate values
  exactly at the frozen seed 20261120: R1 S = 4,
  p = 0.032596740325967405; R2 S = 1,
  p = 0.824017598240176 (perm_p at its registered
  nperm = 10000). Any departure is a pin event: the
  execution does not run (KC-2).
- **PF-1 (planted-signal control; gates M-1 and
  M-2).** For M-1's statistic: a synthetic hit map
  over the 12-concept frame with S = 6 hits planted
  entirely on anchor-mapped concepts must pass the
  full TH-2 reading, and a balanced synthetic map
  (S = 6; 3 anchor-mapped, 3 unmapped) must not.
  For M-2's statistic: a copy of the 86-entry pool
  with the first 20 entries in filed order re-formed
  to their anchors' citation forms (planted matches,
  guaranteed hits under the frozen `match()` by the
  construction of §6 leg 2) must pass TH-2, and a
  copy with every entry's form replaced by the fixed
  string `zzzz` (no anchor skeleton begins with z;
  the execution asserts this before the control runs)
  must return a hit rate of exactly 0 and not pass.
- **PF-2 (propagation control; gates M-2 leg 1).** A
  copy of the pool with exactly 3 planted concept
  disagreements (entries in filed order 10, 40, 70,
  their concepts replaced by the fixed string
  `PLANTED-MISMATCH` and their `concept_adjacent`
  flags set false) must yield exactly those 3
  violations from the leg-1 checker, no more, no
  fewer.
- **PF-3 (attribution control; gates M-3).** A
  synthetic text list: one text per anchor carrying
  the anchor's citation form as a token must
  attribute every text to exactly its planted anchor;
  a text carrying the longest gold form in the
  inventory as a token must attribute to that form's
  anchor (the longest-prefix leg); 40 texts of
  unrelated tokens (`zzzz`, `qqqq`) must attribute
  nothing. Any miss fails the preflight.

## 9. Thresholds (registration decisions, set at drafting)

These thresholds are registration decisions, set at
drafting from the record — the Spec 118/123 null
conventions, Spec 119's filed grid, and the pools'
measured coverage — and from no other source. Each
is flagged for the owner in the landing report.

- **TH-1 (preflight bars).** PF-0 exact reproduction;
  PF-1 planted pass and control non-pass as §8
  states; PF-2 exactly 3; PF-3 exact recovery. A
  preflight is pass/fail as stated; there is no
  partial pass.
- **TH-2 (scored-statistic bar).** A statistic
  supports its method's reading only if it exceeds
  its label-permutation null's **99th percentile**
  (nearest-rank: the 990th smallest of B = 999) **and**
  exceeds the null mean by **Δ ≥ 0.05** on the
  statistic's normalized scale (rates as filed; the
  M-1 concentration statistic normalized by the frame
  size 12). The nulls: M-1 — hit labels permuted
  uniformly over the 12 concepts at the family's
  observed S_F; M-2 — entry forms permuted across
  entries preserving per-anchor entry counts (the
  frozen pipeline's perm_p construction, at entry
  granularity); M-3 — anchor class labels permuted
  over attested anchors preserving class sizes. RNG:
  one sequential `random.Random(12901)` stream for
  M-1 (families in the order NES, Afroasiatic), one
  `random.Random(12902)` stream for M-2, one
  `random.Random(12903)` stream for M-3 (classes and
  strata in freeze order), consumed in the order the
  statistics are computed as §§5–7 number them.
- **TH-3 (prior consistency).** A family's readings
  are consistent with its §3 prior iff no reading
  requires detectable signal above the family's
  bound to explain it. A reading that does require
  more files a disagreement under rule B (one per
  family, D-129-F form), never a revision of the
  prior or of Spec 119 (rule N).
- **TH-4 (population floors).** M-1: the frame as
  filed (12 concepts per family). M-2: ≥ 5 scored
  anchors (9 as filed). M-3: ≥ 10 attested anchors
  overall; ≥ 2 attested anchors per class read;
  ≥ 10 texts per stratum read. Below a floor, the
  affected reading is filed below-floor as a design
  finding and no statistic is read for it.
- **TH-5 (no pooling).** Families, directions, and
  methods are read separately. No recovery, hit, or
  share counts are summed or averaged across any of
  those boundaries outside a registered arms test;
  this registration opens none.
- **TH-6 (bar discipline).** No threshold, seed,
  population, or rule in this registration is
  adjusted after the execution opens. A failed bar
  is a finding about the check and the information
  available; a revised design is a new registration.

## 10. Sequencing and closure

- **Registration landing (this PR).** The package
  (spec.md, claims.md, plan.md, tasks.md,
  test-cases.md, aee-claims.json), the AEE assessment,
  TC-129-01..04 executed over the package and the
  pins, the claims intake (C129-1..C129-7) and the
  full registration cascade, the history-ledger entry.
- **Execution landing (a follow-up PR).** PF-0..PF-3,
  then M-1, M-2, M-3 exactly as registered, the
  disagreement register, and the outcome record filed
  as records of this spec; TC-129-05 executed
  (execution reproduction). The execution landing
  intakes no claims unless a method's outcome is
  itself a claim the registration numbers in advance;
  none is.
- **Closure.** The study closes on the execution
  landing. Any threshold revision is a new
  registration or an amendment under the program's
  amendment discipline, never a mid-execution change.

## 11. Non-interference

This registration and its execution move no standing,
verdict, anchor, tally, frequency, denominator, or
floor anywhere in the program. Spec 097 Stage 4.2's
verdict stands exactly as filed; Spec 119's answers
stand as inputs, unaltered; Spec 123's admissibility
outcomes stand; Spec 118's and Spec 121's records
stand; the gold inventory freeze is consumed as
filed, not amended; the pools, the join, and the
corpus are consumed at their pins, not modified; the
sealed validation reserve (REM 1327–1379), the 33
held-out texts, and the 434 newly acquired sealed
texts are not touched; no paper is changed and
nothing is deposited.

## 12. Kill criteria

- **KC-1 (quarantine breach).** A reading shown to
  rest on a source quarantined under rule Q is void;
  if the breach is systematic, the affected method
  closes as failed and the breach is filed as the
  outcome.
- **KC-2 (pin mismatch).** If any object of §2 at
  execution differs from its pin (the lexicon, either
  pool file, coverage.json, the pipeline, the grid,
  the corpus), the affected method does not run; the
  mismatch is reported and the object re-pinned by
  amendment before any computation. PF-0 failure is
  a KC-2 event for every method.
- **KC-3 (attribution / pooling breach).** A reading
  filed under a claim its method cannot support
  (rule A), or any composite across the boundaries
  of TH-5, is void: it is removed, the affected
  filings restated, and the breach recorded.
- **KC-4 (contamination).** Any non-deterministic or
  non-whitelisted step in an execution run voids the
  run in full; the run is re-executed from the frozen
  inputs or the method closes as failed.
- **KC-5 (bar discipline).** A method or preflight
  that fails its §9 bar is filed as a finding about
  the check and the information available. The bar is
  never moved to fit a result; a revised design is a
  new registration.
- **KC-6 (seal breach).** Any use of a validation
  reserve text, a held-out text, or a newly acquired
  sealed text — in any population, null, or exhibit —
  kills the study: the execution closes as failed and
  the breach is filed as the outcome.
- **KC-7 (bounds breach).** Any output revising,
  superseding, or re-adjudicating Spec 119's answers
  or Spec 123's admissibility outcomes is void and is
  removed from the filing; tensions are filed as
  disagreements under rule B only.

*Registered by an AI agent (Muse, via Muse) at the
direction of Tristen Pierson, per constitution
sec. VI.*
