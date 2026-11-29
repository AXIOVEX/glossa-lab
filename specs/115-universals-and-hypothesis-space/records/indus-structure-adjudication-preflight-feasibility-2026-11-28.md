# Spec 115 Part 3 — Preflight feasibility determination

Filed 2026-11-28. Question: can the conformance preflight
registered in `design.md` §4 be met on existing data and
machinery, and which legs of the §3 batteries are
constructible now? Method: the records read first-hand
(Spec 110 revision registration, revision control
validation, revision execution, correction-2026-11-28;
Round Q adjudication §1 and its Indus red-team passage;
Spec 105 spec §3.1; Spec 106 spec), the frozen rev2 harness
inspected as code, custody inputs hash-verified, and small
probe computations run under probe seeds
(`s115p3-probe-*`, 21501+, 21511) in
`probe_feasibility.py` / `probe-output.json` in this
directory. **Probes are feasibility checks, not
adjudication runs and not the registered preflight.** All
probe figures below are labelled PROBE.

## Verdict in one line

**The preflight CAN be constructed and, on probe evidence,
met on existing data and machinery.** All three legs
(PF-0, PF-1, PF-2) are constructible now with the frozen
rev2 harness and custody inputs as they stand; no new
data and no new machinery are needed for the preflight
itself. The preflight harness is delivered as
`preflight.py` in this directory. Of the adjudication
batteries, B2 and the site leg of B3 and two legs of B4
are constructible now; B1's inventory-matched leg (B1-b)
needs one named piece of new machinery; B3's object-type
leg and B4's grouping leg are NOT constructible on
existing data (evidence below) and are filed
INDETERMINATE in advance in the design.

## Preflight legs, one by one

### PF-0 (machinery identity) — constructible now

- The frozen harness is present and hash-verified:
  `specs/110-obfuscation-hypothesis/records/
  obfuscation-harness-rev2.py`, SHA-256 `c5e31913…`
  (full pin in design.md §2), matching the revision
  control validation record. It imports as a library
  (generator, `family_a_stats`, `t_shuf`, loaders) under
  `/tmp/glossa-venv-113/bin/python` (system python3 also
  present; the harness is stdlib-only).
- PROBE P0: recomputing the filed corpus from custody
  `spec105/indus-derivation.json` (SHA-256 `84476daa…`,
  verified) through the frozen `family_a_stats` gives
  A3 = 0.5970562957575319 and A4 = 2.5244670474068203 —
  bit-identical to the filed raw output
  (`spec110-rev/raw-output-rev2.json`, SHA-256
  `64e21aa9…`, verified). Supplementary check in the
  same probe: proper I(X;Y) from the same bigram table
  = 1.7506039593 bits, matching Round Q's 1.750603959.

### PF-1 (detection on planted T-SHUF) — constructible now

- Machinery exists: the frozen generator (`synth` /
  `build_profile_corpus` at the Indus profile) and the
  frozen `t_shuf` transformation (rev2 registration
  §4.6, seed family 11501+`i`; the preflight uses fresh
  seeds 31501+`i`).
- Precedent on the record: rev2 gate leg G-A-STRUCT
  passed 5/5 at the Indus profile (revision control
  validation record).
- PROBE P1 (5 fresh-seed corpora, probe seeds): T-SHUF
  A3 = 0.5481, 0.5541, 0.5477, 0.5574, 0.5519 — 5/5
  above the filed band maximum 0.4540770886977486.

### PF-2 (no false fire on planted natural corpora) — constructible now

- Precedent on the record: rev2 false-positive panel
  filed structure fires at 0 of 12 (gate output
  `fp.struct = 0`, read first-hand).
- PROBE P1 (same 5 corpora, untransformed): A3 =
  0.4286, 0.4330, 0.4370, 0.4470, 0.4424 — 0/5 above
  the band maximum.
- Cost: the entire probe script (P0–P4, including 10
  synthetic corpora at the Indus profile) ran in 2.9 s
  elapsed. The registered 20-replicate preflight is
  minutes-scale at worst on this machinery.

## Battery legs

### B1 observation-unit — partially constructible; one named new-machinery leg

- B1-a (Latin re-segmented): constructible now. The
  Latin text is in custody (`spec107/de-bello-gallico-
  gutenberg-218.txt`), the frozen `load_latin` exists,
  chunking is trivial machinery. PROBE P2: one replicate
  of the Latin letter stream chunked to the exact Indus
  length multiset gives A3 = 0.8447 — far above the
  filed band and above the Indus corpus's own 0.5971 —
  and T-SHUF on that chunked corpus raises it further
  to 0.9574 (PROBE). Read with the design's caveat:
  Latin's realized inventory is 26 letters, not 372,
  and Latin read as fixed words sits at A3 = 0.7936
  (PROBE, whole-text word sequences) against its own
  filed per-quarter synthetic bands of [0.7390, 0.7980]
  (gate output, read first-hand) — i.e. at the top of
  its band, exactly as Round Q describes. The probe
  shows the battery discriminates; it is not a B1 run.
- B1-c (Meroitic re-segmented): constructible now.
  Custody `spec105/meroitic.json` (SHA-256 `a8f551e5…`,
  verified) and the frozen `load_meroitic` exist. Not
  probed; no figure claimed.
- B1-b (inventory-matched non-fixed-word generator):
  **needs new machinery.** Inspection: Specs 105/106
  contain no executable natural-writing generator.
  Spec 105's stage-1 execution is the dataset build
  (the strip rule), and Spec 106's spec states of
  itself "methodology, framework specification, and
  baseline templates only. No instance is spawned" —
  its templates are axiom templates, not generators.
  The only natural-writing generator on the record is
  the frozen `ProfileLang`, whose stem lexicon is
  precisely the fixed-word mechanism under challenge.
  Named new machinery: a `ProfileLang` variant with
  stem-tuple reuse disabled (positional classes and
  affix-like units only), registered with its constants
  before any run. Small, bounded, and buildable from
  the frozen code — but it does not exist today, so
  the design's B1 rule prices its absence explicitly.

### B2 length (matched-multiset) — constructible now

- All machinery is the frozen statistics plus chunking /
  re-composition utilities of the kind probed. PROBE
  P2: on the same Latin letter stream, changing only
  the length composition (Indus multiset vs uniform
  length-10) moved A3 from 0.8447 to 0.8695 (Δ =
  0.0248) — composition moves A3 measurably with the
  stream held fixed, and the battery's comparisons are
  computable as registered. (Δ on this probe is below
  the excursion gap 0.1430; whether any composition
  move reaches the gap is the battery's question, not
  the probe's.)

### B3 genre — site leg constructible now; object-type leg NOT constructible

- Site leg: the frozen `load_indus` join supplies site
  labels; the five floor-meeting strata of record
  (≥300 tokens, ≥30 texts) are the Family B strata.
  PROBE P3, per-stratum A3 by the frozen function
  (no stratum bands computed — not a B3 run):
  Mohenjo-daro 0.5030 (491 texts / 2,070 tokens),
  Harappa 0.4784 (393 / 1,664), Lothal 0.3486
  (91 / 376), Dholavira 0.3108 (79 / 332), Kalibangan
  0.3072 (87 / 376). Stratum A3 values are computable
  today at the registered floors; stratum-matched
  bands use the frozen generator as in B2.
- Object-type leg: NOT constructible on existing
  data. Evidence, measured 2026-11-28:
  `phase100_full_corpus.json` carries
  `object_type = "?"` for all 1,670 of 1,670
  translations, and the source file
  `indus_corpus_2.csv` records `form = seal_*` for all
  1,670 artifacts — there is no object-type variation
  to stratify on. (The source's `iconography` column
  varies, but it is annotation the derivation build
  never carries, and iconography is not object type;
  substituting it would be a new design, not this
  battery.) Filed INDETERMINATE in advance in
  design.md §3 B3.

### B4 editorial construction — two legs constructible, one sanity leg, one NOT constructible

- The build's documented choices (Spec 105 spec
  §3.1, read first-hand): four-column strip (`form`,
  `seal_id`, `position`, `letters`); artifacts ordered
  by `seal_id` ascending; streams ordered by
  `position` ascending; one line, one group per
  artifact (the file records no lines and no
  grouping); reserve = index `i mod 5 = 4`. **The
  build documents no reading-direction, segmentation,
  or normalisation variants.**
- V-REV (position order reversed): constructible now
  from the documented position choice. PROBE P4:
  reversed Indus sequences give A3 = 0.7581 — the
  excursion survives reversal in the probe (it grows,
  because A3's conditional entropy is directional).
  Probe only; the battery's rule is the design's.
- V-FULL (derivation + reserve): constructible now.
  Custody `spec105/indus-reserve.json` present,
  SHA-256 `bfbe79cb…`; measured census 334 artifacts,
  1,391 tokens (derivation 1,336 / 5,611; combined
  1,670 / 7,002, matching the Spec 105 recorded
  census).
- V-ORD (artifact order): pooled A3 is order-invariant
  by construction; registered as a machinery sanity
  leg in the design.
- V-GROUP (segmentation/grouping variant): NOT
  constructible. Measured on the derivation set:
  1,336 artifacts, 1,336 lines, 1,336 groups (group
  lengths 2–8, sum 1,336) — there is no recorded
  grouping to vary. Filed INDETERMINATE in advance in
  design.md §3 B4.

## Bottom line for the coordinator

- Preflight: constructible and probe-supported on
  every leg; harness delivered (`preflight.py`,
  seeded `s115-adj-pf-nat-{1..20}` / T-SHUF 31501+`i`,
  pin-checking, verdict written to JSON with payload
  exit code to match). A smoke test at --replicates 3
  was run by this draft to prove runnability; its
  output is a smoke test, not the preflight verdict.
- The one new-machinery item in the whole design is
  B1-b (the no-stem-reuse generator variant). The two
  not-constructible sub-legs (B3 object type, B4
  grouping) are data absences, not machinery gaps,
  and the decision rule reads every outcome with them
  attached.
