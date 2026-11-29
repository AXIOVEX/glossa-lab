# F-era claims intake — execution record (2026-11-28)

## 1. The act and its authority

This record registers and executes the intake commissioned in response to
substantive finding 1 of the spec-kit + AEE currency audit of 2026-11-28
(`spec-kit-aee-currency-audit-2026-11-28.md` in this directory), which
reported 45 bundle claims across 14 F-era specs as never intaken into the
claims ledger. The owner approved the intake in the Glossa-Lab chat on
2026-11-28 ("Intake the 45 F-era claims into the ledger"). The intake was
executed the same evening from the dedicated clone
`spec-fera-intake-20261128` on tower-compute, at base main `993094ce`
(merge of PR #832).

## 2. The census as executed

The population was re-derived independently of the audit, twice: first by
entry ID (bundle claim IDs with no ledger entry of that ID), which
reproduced the audit exactly — 45 claims, the same 14 specs, the same
per-spec counts — and then by proposition, which is the level the
ledger's own rules govern (D-B: one canonical entry per proposition).
The proposition-level census found that **every one of the 45 claims is
already canonical in the ledger**: its proposition fingerprint matches an
existing claim entry, and the claim's own bundle records (both
`claims.json` and `aee-claims.json`) are named in that entry's `sources`
with role `evidence_instance` — 90 source references over the 45 claims.
They were intaken at the ledger's construction (migration
`migration-2026-11-01-stage1`), whose bundle grouping was global: where
two specs state the same proposition — the standing case for these
successor specs, which restate their predecessors' claims — the earlier
spec's record became the canonical representative and the later spec's
record was preserved as an evidence instance of the same entry. A
full-coverage check over all 1,914 bundle records in the repository
found zero records that are neither a ledger entry's own record nor
named in an entry's sources: no bundle proposition is unrepresented in
the ledger.

The audit's count is therefore accurate as an entry-ID count and
inaccurate as a statement about the ledger's contents: what these 45
claims lack is an entry carrying their own spec's ID, and D-B forbids
creating one for a proposition that is already canonical.

## 3. Standing and falsifiers

Every one of the 45 claims stands at status `draft`, stage `created` —
in its bundle and in its canonical entry alike; the intake changes no
standing. Every one of the 45 carries a falsifier in its bundle
(`falsification_tests`), and every bundle falsifier text is already
carried in its canonical entry's falsifier union (verified claim by
claim: 45 of 45 covered, 0 uncovered). There are no falsifier-absent
claims in this population, so no falsifier state had to be recorded
as absent and none was invented.

## 4. Execution through the intake machinery

The intake was executed through the program's sanctioned bundle-import
route (`tools/ledger/import_bundle.py`, Spec 086 intake route 2), once
per spec, at intake date 2026-11-28, after a pre-check confirmed that
all 200 proposition groups in the 14 specs carry fingerprints already
present in the ledger (so the route could only return its
already-canonical verdict, never a partial write). Result, per spec
(appended / already canonical / propositions):

- `035-pred-2026-010-scoring`: 0 appended, 15 already canonical, 15 propositions
- `036-pred-2026-011-scoring`: 0 appended, 15 already canonical, 15 propositions
- `038-pred-2026-007-full-population`: 0 appended, 14 already canonical, 14 propositions
- `043-pred-2026-007-registry-frame`: 0 appended, 16 already canonical, 16 propositions
- `053-yadav-zipf-controls`: 0 appended, 15 already canonical, 15 propositions
- `062-arm-a-precision-calibration-repair`: 0 appended, 15 already canonical, 15 propositions
- `063-sign821-identification-successor`: 0 appended, 15 already canonical, 15 propositions
- `064-sign297-concordance-successor`: 0 appended, 15 already canonical, 15 propositions
- `065-s1-s5-heading-successor`: 0 appended, 15 already canonical, 15 propositions
- `067-f1-enlarged-join`: 0 appended, 15 already canonical, 15 propositions
- `068-yadav-zipf-controls-successor`: 0 appended, 14 already canonical, 14 propositions
- `071-hunt-sky-signs-successor`: 0 appended, 13 already canonical, 13 propositions
- `074-hunt-opening-signs-repaired-surface`: 0 appended, 13 already canonical, 13 propositions
- `078-projected-constraint-bridge-redesign`: 0 appended, 10 already canonical, 10 propositions
- **Total: 0 appended, 200 already canonical, 200 propositions**

Zero entries were appended. That is the machinery's verdict, not a
shortcut around it: `append_entry` refuses a proposition whose
fingerprint is already in the ledger (`DuplicatePropositionError`, D-B),
and `validate_ledger` treats a shared fingerprint as an error, so 45
further entries for these propositions cannot exist in a valid ledger.
The ledger file is byte-identical before and after the execution
(SHA-256 `0e0f25419788fdd0da4d4a79f27e3ead5cabcec811d561d2dbbc5583e064eb55`,
1,180 lines), and the working tree was clean after every import run.

## 5. Cascade on the executed result

- `validate_ledger`: **PASS** — 1,180 lines; entries by kind: annotation
  31, claim 1,130, reclassification 19; claims by population: bundle
  1,107, extracted 23; falsifier coverage 1,121 of 1,130 (bundle
  population 1,107 of 1,107); errors: none.
- Ledger gate (`check_ledger_gate.py --all`): **PASS** — 32 PASS / 0 FAIL
  / 1 NOT-RUN (V7 lossless regeneration, which runs only under `--regen`;
  the same profile the audit filed). V8 settling canonicals reproduce
  under the gate's own route (the pin re-derivation leg): the pin set is
  unchanged, its last entry re_derivations[38] (the Spec 113 registration
  act) standing. V10 program-map equivalence passes: the program map
  byte-equals the gate's recomputation and its stamp is fresh against
  the current ledger.
- Canonical ledger hash: unchanged at
  `0e0f25419788fdd0da4d4a79f27e3ead5cabcec811d561d2dbbc5583e064eb55`.
  No new pin arises from this act, because the ledger did not move.

## 6. Disposition

The audit's substantive finding 1 is discharged on this evidence. The
45 claims stand in the ledger as they have stood since 2026-11-01: as
evidence instances of their canonical entries, at draft / created,
with their falsifiers carried in those entries' falsifier unions. The
intake the owner approved was run in full through the program's own
machinery; the machinery's answer is that there is nothing to append.
No existing entry, standing, verdict, or bundle was changed by this
act. The F-era stage-field artifact (audit finding 2) is untouched,
as commissioned.

## 7. The population, claim by claim

For each claim: its bundle text verbatim (the claim's source of record),
its bundle falsifier verbatim, and the canonical ledger entry in which
it stands as an evidence instance. Standing for every claim below:
status `draft`, stage `created`, in bundle and canonical entry alike.

### Spec 035-pred-2026-010-scoring (1 claim(s))

#### 035-pred-2026-010-scoring/F035-C13

- Canonical entry: `032-pred-2026-006-harappa-breakdown/F032-C10` (this claim's records in
  `claims.json` and `aee-claims.json` are named in its sources,
  role `evidence_instance`)
- Bundle text (verbatim): "The verdict wording claims only the site-withholding independence the registration specified."
- Bundle falsifier (verbatim): "Any Spec 035 outcome statement claiming lineage independence, or omitting the small-set caveat from its first paragraph, defeats this claim."

### Spec 036-pred-2026-011-scoring (3 claim(s))

#### 036-pred-2026-011-scoring/F036-C02

- Canonical entry: `035-pred-2026-010-scoring/F035-C02` (this claim's records in
  `claims.json` and `aee-claims.json` are named in its sources,
  role `evidence_instance`)
- Bundle text (verbatim): "The success criterion is the registered one: at least 70% of the trained INITIAL signs show a Harappa start rate of at least 0.40."
- Bundle falsifier (verbatim): "Any Spec 036 product that reports a 1-of-2 (or lower) share as meeting the criterion, or that applies any bar other than 70% at 0.40, defeats this claim."

#### 036-pred-2026-011-scoring/F036-C04

- Canonical entry: `035-pred-2026-010-scoring/F035-C04` (this claim's records in
  `claims.json` and `aee-claims.json` are named in its sources,
  role `evidence_instance`)
- Bundle text (verbatim): "No withheld content is opened before step 0 reproduces the trained set exactly."
- Bundle falsifier (verbatim): "Any Spec 036 execution that proceeds to scoring without an exact step-0 reproduction of the pool, the class census, the unscreened set, and the screen outcome defeats this claim."

#### 036-pred-2026-011-scoring/F036-C10

- Canonical entry: `035-pred-2026-010-scoring/F035-C10` (this claim's records in
  `claims.json` and `aee-claims.json` are named in its sources,
  role `evidence_instance`)
- Bundle text (verbatim): "The score is the share of trained signs whose Harappa start rate is at least 0.40."
- Bundle falsifier (verbatim): "Any Spec 036 product whose share is computed on anything other than the withheld Harappa sequences, or with a start rate defined otherwise than initial occurrences over total occurrences through counterpart glyphs, defeats this claim."

### Spec 038-pred-2026-007-full-population (1 claim(s))

#### 038-pred-2026-007-full-population/F038-C09

- Canonical entry: `036-pred-2026-011-scoring/F036-C12` (this claim's records in
  `claims.json` and `aee-claims.json` are named in its sources,
  role `evidence_instance`)
- Bundle text (verbatim): "The per-sign table published with the outcome carries no criterion."
- Bundle falsifier (verbatim): "Any Spec 038 outcome that omits an enumerated sign from the table, or attaches a criterion to the table, defeats this claim."

### Spec 043-pred-2026-007-registry-frame (1 claim(s))

#### 043-pred-2026-007-registry-frame/F043-C13

- Canonical entry: `032-pred-2026-006-harappa-breakdown/F032-C09` (this claim's records in
  `claims.json` and `aee-claims.json` are named in its sources,
  role `evidence_instance`)
- Bundle text (verbatim): "The per-sign table is published with the outcome as a descriptive record."
- Bundle falsifier (verbatim): "An outcome under this spec published without the per-sign table defeats this claim."

### Spec 053-yadav-zipf-controls (1 claim(s))

#### 053-yadav-zipf-controls/F053-C13

- Canonical entry: `048-parpola-fish-family-profiles/F048-C10` (this claim's records in
  `claims.json` and `aee-claims.json` are named in its sources,
  role `evidence_instance`)
- Bundle text (verbatim): "The headline outcome of an execution is exactly one of the outcome words frozen in spec section 6."
- Bundle falsifier (verbatim): "the outcome record's headline word must be derivable from the gate record and the per-system table by spec sections 4.3-4.5, and its paragraph must match section 6's form for that class"

### Spec 062-arm-a-precision-calibration-repair (6 claim(s))

#### 062-arm-a-precision-calibration-repair/F062-C07

- Canonical entry: `061-arm-a-precision/F061-C07` (this claim's records in
  `claims.json` and `aee-claims.json` are named in its sources,
  role `evidence_instance`)
- Bundle text (verbatim): "Gate 0.3 reproduces the recorded distribution summary exactly."
- Bundle falsifier (verbatim): "the claim is falsified if gate 0.3 under this spec uses any standard weaker than exact equality, or if the calibration step alters any gate 0.3 input"

#### 062-arm-a-precision-calibration-repair/F062-C08

- Canonical entry: `061-arm-a-precision/F061-C08` (this claim's records in
  `claims.json` and `aee-claims.json` are named in its sources,
  role `evidence_instance`)
- Bundle text (verbatim): "The Arm A population reproduces exactly before any precision quantity is computed."
- Bundle falsifier (verbatim): "the claim is falsified if any precision quantity is computed in a run whose gate 0.2 did not pass exactly"

#### 062-arm-a-precision-calibration-repair/F062-C09

- Canonical entry: `061-arm-a-precision/F061-C09` (this claim's records in
  `claims.json` and `aee-claims.json` are named in its sources,
  role `evidence_instance`)
- Bundle text (verbatim): "The computation runs exactly two scenarios."
- Bundle falsifier (verbatim): "the claim is falsified if any run computes a scenario other than the two stated, or any output omits the simulation label"

#### 062-arm-a-precision-calibration-repair/F062-C10

- Canonical entry: `061-arm-a-precision/F061-C10` (this claim's records in
  `claims.json` and `aee-claims.json` are named in its sources,
  role `evidence_instance`)
- Bundle text (verbatim): "Trial resolution is strict exclusion of the 0.01 margin in the scenario's direction."
- Bundle falsifier (verbatim): "the claim is falsified if any trial with a touching or non-excluding bound is recorded as resolving"

#### 062-arm-a-precision-calibration-repair/F062-C11

- Canonical entry: `061-arm-a-precision/F061-C11` (this claim's records in
  `claims.json` and `aee-claims.json` are named in its sources,
  role `evidence_instance`)
- Bundle text (verbatim): "Each scenario's target is the smallest total added-inscription count at a qualifying grid point."
- Bundle falsifier (verbatim): "the claim is falsified if any reported target is not the smallest qualifying total, or its per-site integers do not sum exactly to it"

#### 062-arm-a-precision-calibration-repair/F062-C12

- Canonical entry: `061-arm-a-precision/F061-C12` (this claim's records in
  `claims.json` and `aee-claims.json` are named in its sources,
  role `evidence_instance`)
- Bundle text (verbatim): "The computation searches only the frame the freeze fixes."
- Bundle falsifier (verbatim): "the claim is falsified if any quantity is computed outside the frozen frame, if gate 0.5-R does not precede every trial, or if any construction other than the frozen one is used at run time"

### Spec 063-sign821-identification-successor (1 claim(s))

#### 063-sign821-identification-successor/F063-C11

- Canonical entry: `056-sign821-recovery/F056-C11` (this claim's records in
  `claims.json` and `aee-claims.json` are named in its sources,
  role `evidence_instance`)
- Bundle text (verbatim): "A recovered claim enters the lifecycle at the created stage with status untested."
- Bundle falsifier (verbatim): "inspection: any Spec 063 product that stages a recovered claim above created, marks it other than untested, or reports a test result for it falsifies compliance with this requirement"

### Spec 064-sign297-concordance-successor (7 claim(s))

#### 064-sign297-concordance-successor/F064-C02

- Canonical entry: `046-horned-tiger-concordance/F046-C02` (this claim's records in
  `claims.json` and `aee-claims.json` are named in its sources,
  role `evidence_instance`)
- Bundle text (verbatim): "The record under test is the fragment the_archaeology_and_epigraphy_of_indus_w_27f45a68_sign_val_0002."
- Bundle falsifier (verbatim): "recompute the section 2 pins and read the claim record and the Phase-104 entry for this claim_id; any mismatch in the quoted wording, status, or rule falsifies this statement and voids the draft's basis"

#### 064-sign297-concordance-successor/F064-C04

- Canonical entry: `046-horned-tiger-concordance/F046-C04` (this claim's records in
  `claims.json` and `aee-claims.json` are named in its sources,
  role `evidence_instance`)
- Bundle text (verbatim): "A non-concurrence outcome is recorded under the spec section 5.2 mapping with CONSENSUS-level prominence."
- Bundle falsifier (verbatim): "if the outcome record of a non-consensus run lacks the mapped outcome word, the quoted disagreement (where D >= 1), or equal prominence, that record falsifies compliance with this requirement"

#### 064-sign297-concordance-successor/F064-C05

- Canonical entry: `046-horned-tiger-concordance/F046-C05` (this claim's records in
  `claims.json` and `aee-claims.json` are named in its sources,
  role `evidence_instance`)
- Bundle text (verbatim): "Execution closes at step 0 before any identification work begins on a step-0 gate failure."
- Bundle falsifier (verbatim): "each gate's check is itself the test: the execution record must show every step-0 verdict, with each list's HELD or CITABLE-with-locator accounting and the reference-producibility verdict, before the first identification act, or the run is non-compliant on its face"

#### 064-sign297-concordance-successor/F064-C09

- Canonical entry: `046-horned-tiger-concordance/F046-C09` (this claim's records in
  `claims.json` and `aee-claims.json` are named in its sources,
  role `evidence_instance`)
- Bundle text (verbatim): "Each list row carries one scored state from the AGREE / DISAGREE / SILENT set."
- Bundle falsifier (verbatim): "each row's verbatim quote (or recorded silence) at its locator either satisfies its scored state under these definitions or it does not; any reader can re-score the four rows from the published quotes alone"

#### 064-sign297-concordance-successor/F064-C10

- Canonical entry: `046-horned-tiger-concordance/F046-C10` (this claim's records in
  `claims.json` and `aee-claims.json` are named in its sources,
  role `evidence_instance`)
- Bundle text (verbatim): "The per-sign concurrence state comes from the spec section 5.2 mapping over the four scored rows."
- Bundle falsifier (verbatim): "the stated state must be derivable from the four published rows by this mapping alone; a state that requires any fact outside the rows falsifies the outcome record"

#### 064-sign297-concordance-successor/F064-C11

- Canonical entry: `046-horned-tiger-concordance/F046-C11` (this claim's records in
  `claims.json` and `aee-claims.json` are named in its sources,
  role `evidence_instance`)
- Bundle text (verbatim): "The concordance delivery is the machine-readable file concordance-297.json in this spec directory."
- Bundle falsifier (verbatim): "schema inspection at delivery: the file exists on every terminal outcome, parses, carries exactly the section 6 fields, four rows for the one sign (or the closure block), and its concurrence state equals F064-C10's mapping of its own rows"

#### 064-sign297-concordance-successor/F064-C13

- Canonical entry: `046-horned-tiger-concordance/F046-C13` (this claim's records in
  `claims.json` and `aee-claims.json` are named in its sources,
  role `evidence_instance`)
- Bundle text (verbatim): "Every outcome product carries the spec section 8 reporting elements."
- Bundle falsifier (verbatim): "an outcome product lacking any named element - in particular a product that states the result without the QUALIFIED status, or without the step C statement - or carrying a headline wording not among section 5.3's forms, falsifies compliance"

### Spec 065-s1-s5-heading-successor (3 claim(s))

#### 065-s1-s5-heading-successor/F065-C07

- Canonical entry: `057-five-sources-heading/F057-C07` (this claim's records in
  `claims.json` and `aee-claims.json` are named in its sources,
  role `evidence_instance`)
- Bundle text (verbatim): "An occurrence of 'positional analysis' anchors a passage only if it is in heading form."
- Bundle falsifier (verbatim): "read each judged occurrence on a row against the section 5.1 rule; an anchored passage whose occurrence is not in heading form, or a heading-form occurrence judged a non-heading, falsifies the claim"

#### 065-s1-s5-heading-successor/F065-C09

- Canonical entry: `057-five-sources-heading/F057-C09` (this claim's records in
  `claims.json` and `aee-claims.json` are named in its sources,
  role `evidence_instance`)
- Bundle text (verbatim): "Each source receives exactly one outcome."
- Bundle falsifier (verbatim): "count the accounting table's rows and outcomes; anything other than two rows each carrying exactly one outcome from the set falsifies the claim"

#### 065-s1-s5-heading-successor/F065-C11

- Canonical entry: `057-five-sources-heading/F057-C11` (this claim's records in
  `claims.json` and `aee-claims.json` are named in its sources,
  role `evidence_instance`)
- Bundle text (verbatim): "Each recovered claim enters the claim set through the program's intake at the created stage."
- Bundle falsifier (verbatim): "read the intake record for each recovered claim and its created-stage claim id on the row; a recovered claim with no intake record, or one entered at any other stage, falsifies the claim"

### Spec 067-f1-enlarged-join (11 claim(s))

#### 067-f1-enlarged-join/F067-C02

- Canonical entry: `059-f1-object-join/F059-C02` (this claim's records in
  `claims.json` and `aee-claims.json` are named in its sources,
  role `evidence_instance`)
- Bundle text (verbatim): "STUDY-SPEC-024/F1 stands SETTLED - SUPPORTED on its recorded numbers: Mantel-Haenszel common odds ratio 2.384, 95% CI [1.847, 3.077], permutation raw p 0.0001, family Benjamini-Hochberg q = 0.00015, with Phase-141 leave-one-site-out stability (every dropped-site odds-ratio interval excluding 1)."
- Bundle falsifier (verbatim): "recompute SHA-256 of reports/phase136_results.json (11a07413...) and read the CMH statistic, raw p, and odds-ratio values; read the combined Stage 2 report's family table (F1 q = 0.00015, SUPPORTED) and Phase-141's LOSO table; any mismatch falsifies this statement and voids the draft's basis"

#### 067-f1-enlarged-join/F067-C03

- Canonical entry: `059-f1-object-join/F059-C03` (this claim's records in
  `claims.json` and `aee-claims.json` are named in its sources,
  role `evidence_instance`)
- Bundle text (verbatim): "The original join's joined share is 2,895 of 5,679 lineage rows (51.0%)."
- Bundle falsifier (verbatim): "gate 0.2 is the operational test: re-running the frozen concordance rule on the pinned layer and catalogue must reproduce 5,679 / 2,895 / 2 / 2,782 exactly, or the run stops INVALID and this statement's basis is impeached"

#### 067-f1-enlarged-join/F067-C04

- Canonical entry: `059-f1-object-join/F059-C04` (this claim's records in
  `claims.json` and `aee-claims.json` are named in its sources,
  role `evidence_instance`)
- Bundle text (verbatim): "The step-0 gate bar is a joined share of at least 61.0%."
- Bundle falsifier (verbatim): "the gate-0.4 comparison is mechanical from the published census: any execution that proceeds to a primary quantity with a joined share below the operative bar falsifies compliance, on its face"

#### 067-f1-enlarged-join/F067-C05

- Canonical entry: `059-f1-object-join/F059-C05` (this claim's records in
  `claims.json` and `aee-claims.json` are named in its sources,
  role `evidence_instance`)
- Bundle text (verbatim): "The enlarged join is built through object identifiers only."
- Bundle falsifier (verbatim): "the join census is published by resolution class (exactly-one / zero / more-than-one); a joined row whose resolution cannot be traced to an object identifier in the Phase-130-validated dataset falsifies the join's construction"

#### 067-f1-enlarged-join/F067-C07

- Canonical entry: `059-f1-object-join/F059-C07` (this claim's records in
  `claims.json` and `aee-claims.json` are named in its sources,
  role `evidence_instance`)
- Bundle text (verbatim): "Execution stops before any enlarged-set quantity is computed on any step-0 gate failure."
- Bundle falsifier (verbatim): "each gate's check is itself the test: the execution record must show every gate's verdict, in order, before the first enlarged-set quantity, or the run is non-compliant on its face"

#### 067-f1-enlarged-join/F067-C08

- Canonical entry: `059-f1-object-join/F059-C08` (this claim's records in
  `claims.json` and `aee-claims.json` are named in its sources,
  role `evidence_instance`)
- Bundle text (verbatim): "On the enlarged object-ID-joined set, the within-site seal/tablet difference in TERMINAL14 endings replicates at comparable size."
- Bundle falsifier (verbatim): "run the section 4 primary: if the adjusted q is at or above 0.05, or the odds-ratio interval does not lie entirely above 1.5, this hypothesis is not supported - WEAKENED if the interval excludes 1.0 with q below 0.05, NOT REPLICATED otherwise"

#### 067-f1-enlarged-join/F067-C09

- Canonical entry: `059-f1-object-join/F059-C09` (this claim's records in
  `claims.json` and `aee-claims.json` are named in its sources,
  role `evidence_instance`)
- Bundle text (verbatim): "The falsifier fires if the enlarged set's odds-ratio interval includes 1.0."
- Bundle falsifier (verbatim): "the verdict assignment is mechanical from the recorded quantities; any verdict not following this claim's conditions from the run's numbers falsifies the outcome record"

#### 067-f1-enlarged-join/F067-C10

- Canonical entry: `059-f1-object-join/F059-C10` (this claim's records in
  `claims.json` and `aee-claims.json` are named in its sources,
  role `evidence_instance`)
- Bundle text (verbatim): "The primary test on the enlarged set is Phase-136's frozen test unchanged."
- Bundle falsifier (verbatim): "gate 0.2 plus flow reproduction is the operational check: the enlarged run's flow table must show the frozen steps in order with every exclusion counted, and its parameters must equal the frozen ones recorded in reports/phase136_results.json"

#### 067-f1-enlarged-join/F067-C11

- Canonical entry: `059-f1-object-join/F059-C11` (this claim's records in
  `claims.json` and `aee-claims.json` are named in its sources,
  role `evidence_instance`)
- Bundle text (verbatim): "The gate-passed, estimable outcome is assigned by the mapping of spec section 5 alone."
- Bundle falsifier (verbatim): "the outcome record's verdict word must be derivable from the published q, point estimate, and interval by this claim's rules alone"

#### 067-f1-enlarged-join/F067-C12

- Canonical entry: `059-f1-object-join/F059-C12` (this claim's records in
  `claims.json` and `aee-claims.json` are named in its sources,
  role `evidence_instance`)
- Bundle text (verbatim): "If the enlarged set passes the gate but fails the frozen estimability rule, the outcome is NOT ESTIMABLE."
- Bundle falsifier (verbatim): "the eligibility and estimability computations are published with the outcome; a p-value or verdict word attached to a set failing the rule falsifies the outcome record"

#### 067-f1-enlarged-join/F067-C14

- Canonical entry: `059-f1-object-join/F059-C14` (this claim's records in
  `claims.json` and `aee-claims.json` are named in its sources,
  role `evidence_instance`)
- Bundle text (verbatim): "Every gate-passed outcome reports the leave-one-site-out rerun descriptively."
- Bundle falsifier (verbatim): "an outcome product lacking the LOSO table or either covariate comparison falsifies compliance; a product using LOSO to change the verdict word falsifies the boundary"

### Spec 068-yadav-zipf-controls-successor (1 claim(s))

#### 068-yadav-zipf-controls-successor/F068-C03

- Canonical entry: `053-yadav-zipf-controls/F053-C02` (this claim's records in
  `claims.json` and `aee-claims.json` are named in its sources,
  role `evidence_instance`)
- Bundle text (verbatim): "yadav_2009_arxiv_manual_001 stands strongly supported on its recorded test."
- Bundle falsifier (verbatim): "recompute SHA-256 of glossa-indus/claims/extracted_claims/yadav_2009_arxiv.json (904766238d4aec8fecf0a01dc7c8935689f378e31062485edc699874a36847a3) and read manual_001's status, stage, evidence string, and falsification condition; any mismatch falsifies this statement and voids the draft's basis; inspection at close that only the dated append was added"

### Spec 071-hunt-sky-signs-successor (1 claim(s))

#### 071-hunt-sky-signs-successor/F071-C04

- Canonical entry: `070-hunt-opening-signs-successor/F070-C04` (this claim's records in
  `claims.json` and `aee-claims.json` are named in its sources,
  role `evidence_instance`)
- Bundle text (verbatim): "The falsifier of the tested claim is its own recorded falsification condition."
- Bundle falsifier (verbatim): "if the primary returns a ratio at or below 1.0 and the headline is not NOT SUPPORTED, compliance is falsified on inspection of the outcome record"

### Spec 074-hunt-opening-signs-repaired-surface (5 claim(s))

#### 074-hunt-opening-signs-repaired-surface/F074-C02

- Canonical entry: `070-hunt-opening-signs-successor/F070-C02` (this claim's records in
  `claims.json` and `aee-claims.json` are named in its sources,
  role `evidence_instance`)
- Bundle text (verbatim): "The claim without_kings_or_conquests_the_indus_scr_ce9d98cc_manual_003 stands IN QUESTION."
- Bundle falsifier (verbatim): "recompute and re-read the claim record at the freeze: a standing or falsification condition differing from this claim's statement is a freeze finding, recorded, not silently absorbed"

#### 074-hunt-opening-signs-repaired-surface/F074-C03

- Canonical entry: `070-hunt-opening-signs-successor/F070-C03` (this claim's records in
  `claims.json` and `aee-claims.json` are named in its sources,
  role `evidence_instance`)
- Bundle text (verbatim): "Animal signs are enriched among Shakti's opening-strong signs."
- Bundle falsifier (verbatim): "run section 4: if R1 is at or below 1.0, or the primary exact test cannot reject equality, the hypothesis is not supported under the precedence of F074-C10; if R1 is at least 1.5 with p below 0.05 but R2 is at or below 1.0, the outcome is INCONCLUSIVE, not SUPPORTED"

#### 074-hunt-opening-signs-repaired-surface/F074-C04

- Canonical entry: `070-hunt-opening-signs-successor/F070-C04` (this claim's records in
  `claims.json` and `aee-claims.json` are named in its sources,
  role `evidence_instance`)
- Bundle text (verbatim): "The falsifier of the tested claim is its own recorded falsification condition."
- Bundle falsifier (verbatim): "if the primary arm returns R1 at or below 1.0 or p at or above 0.05 and the headline is not NOT SUPPORTED, compliance is falsified on inspection of the outcome record"

#### 074-hunt-opening-signs-repaired-surface/F074-C06

- Canonical entry: `070-hunt-opening-signs-successor/F070-C06` (this claim's records in
  `claims.json` and `aee-claims.json` are named in its sources,
  role `evidence_instance`)
- Bundle text (verbatim): "The positional classes are derived on the Shakti corpus under the recovered Phase-43 battery rules."
- Bundle falsifier (verbatim): "inspect the derivation record against section 2: any threshold, floor, order, or rule differing from the stated battery, or any product describing a baseline as restored from Phase-43, falsifies compliance"

#### 074-hunt-opening-signs-repaired-surface/F074-C11

- Canonical entry: `070-hunt-opening-signs-successor/F070-C11` (this claim's records in
  `claims.json` and `aee-claims.json` are named in its sources,
  role `evidence_instance`)
- Bundle text (verbatim): "The comparison inventory U is every sign with at least 30 occurrences in the primary population."
- Bundle falsifier (verbatim): "a share computed over an inventory not enumerated at gate 0.5, or a unicorn set named after a test quantity exists, falsifies compliance on inspection of the gate record"

### Spec 078-projected-constraint-bridge-redesign (3 claim(s))

#### 078-projected-constraint-bridge-redesign/F078-C04

- Canonical entry: `076-projected-constraint-corpus-model/F076-C04` (this claim's records in
  `claims.json` and `aee-claims.json` are named in its sources,
  role `evidence_instance`)
- Bundle text (verbatim): "A-FRAME: the pinned frame construction is the attested corpus for this register; a necessity binds completions of that frame's language-as-attested and is re-derived, not carried over, when the frame changes."
- Bundle falsifier (verbatim): "a register entry stated without its frame pin, or carried across a frame change without re-derivation, falsifies this claim"

#### 078-projected-constraint-bridge-redesign/F078-C05

- Canonical entry: `076-projected-constraint-corpus-model/F076-C05` (this claim's records in
  `claims.json` and `aee-claims.json` are named in its sources,
  role `evidence_instance`)
- Bundle text (verbatim): "A-DIR: the stored sequence order is the reading order for positional labels — initial is the first stored token, final the last, a one-token sequence's token is SOLO."
- Bundle falsifier (verbatim): "a register entry or pilot check whose positional labels do not follow the stored order under this convention falsifies this claim"

#### 078-projected-constraint-bridge-redesign/F078-C07

- Canonical entry: `076-projected-constraint-corpus-model/F076-C07` (this claim's records in
  `claims.json` and `aee-claims.json` are named in its sources,
  role `evidence_instance`)
- Bundle text (verbatim): "A-KEY: Registry v2 is the identity relation between frames and witnesses; the 13 duplicated Mahadevan ids of Spec 073's accounting are ambiguous for joins through mahadevan_ids until resolved on the record; the pilot frame performs no such join, so no pilot-frame row is excluded and attested members of the 13 carry a join-ambiguity flag."
- Bundle falsifier (verbatim): "a pilot derivation that joins through mahadevan_ids, or a register entry for an attested member of the 13 without its join-ambiguity flag, falsifies this claim"
