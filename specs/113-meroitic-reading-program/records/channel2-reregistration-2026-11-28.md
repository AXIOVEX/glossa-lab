# Spec 113 — Channel 2 re-registration: the site-normalisation design (2026-11-28)

**Second wave of Spec 113 (spec.md §7), Channel 2
(geography and find context): the re-registration of
the channel under a revised design, as the W2 record's
own diagnosis named it and as kill criterion KC-1
requires (C113-11: the response to a failed preflight
is a revised design under a new registration, never a
lowered floor). The first registration closed the
channel as filed when its preflight failed leg F2 by
0.0006 (site-profile TVD 0.1506 against the floor
≤ 0.15), with the diagnosis on the record: the
published site strings are raw provenance strings, so
single cemeteries fragment into one-text cells while
the heads agree closely. This re-registration's FIRST
element is therefore the site-normalisation table of
§1 — built from the published provenance record,
frozen and filed before any re-run. The floors are
NOT lowered (§3), and the scoring floor of the first
registration stands unchanged (§4). The preflight is
run under this record's design pin and its outcome is
filed in §6 verbatim against the floors. If it fails
again, the channel closes as filed again; no third
design is attempted in this wave.**

## 1. First element: the site-normalisation table

Built by `records/channel2-normalisation-table-builder.py`
from the W2 metadata join of record
(`glossa-custody/spec113/channel2-join-2026-11-28/metadata-join.json`,
SHA-256 `8a86aad565ab273cddd45fd80b2e7b7c1f6b6a7556558eda2774fc0dd8bbf679`,
itself built from the pinned Kovetsky build, commit
`145af083…`, inscriptions source SHA-256 `1e91e3a0…`).
The table covers every distinct raw provenance string
in the join: **93 raw strings → 27 normalised sites**.
Frozen in custody at
`glossa-custody/spec113/channel2-normalisation-2026-11-28/site-normalisation-table.json`,
SHA-256 `bb5a3be4be4c868cb554fb1c68ad4c9164c8f216cab2dbb8b035cd5c0eace650`,
with its manifest. Every row carries the raw string,
the normalised site, the rule that produced it, and a
note sourcing the decision. The rules, fixed here
before the re-run:

- **R1 — head-of-string.** The site named before the
  first comma of the published provenance string,
  verbatim. Sub-site qualifiers after the comma
  (cemetery, tomb, temple, building, collection
  notes) are stripped by the rule, not by judgement
  per string. This is the rule the diagnosis
  prescribed: "Meroe, middle cemetery, tomb 307"
  (9 texts) and its sibling strings are Meroe.
- **R2 — parenthetical alias governs.** Where the
  head is a modern or administrative label and the
  string itself gives the site in parentheses:
  "Wadi Halfa (Buhen), …" → Buhen; "Napata (Gebel
  Barkal or Merawi: …)" → Gebel Barkal (the string's
  first-named alias; the Merawi alternative is noted
  in the table, not chosen silently); "Adaye
  (Sedeinga), …" → Sedeinga.
- **R3 — city alias.** "Meroe City, …" → Meroe: the
  string's own head names the city site of Meroe.
- **R4 — spelling variant.** "Dakkah (from
  W. E. Crum)" → Dakka, the spelling of the join's
  other Dakka strings.
- **R5 — hearsay stated site.** "Said to be from
  Dakka …" → Dakka, flagged hearsay in the table:
  mapped to its stated site, not treated as certain.
- **R6 — no site of record.** Purchase strings (the
  Borchardt/Luxor group, whose head string states
  the find-place is not known; the Schäfer/Aswan
  purchase), provenance-unknown and
  provenance-not-stated strings, and the join's
  "(none)" map to the single cell "(no site of
  record)". A place of purchase or of obtaining is
  not a find-place and is never promoted to one. One
  not-stated string carries Griffith's onomastic
  link of its names to Naga: an editorial inference,
  recorded in the table's note, which does not
  govern the mapping.

## 2. What does not change

The join, the control set, and the metadata-alone
reconstruction are exactly the first registration's:
the 368 distinct texts under exact-text
deduplication; control set C = the 138 distinct texts
carrying the Class B invocation (a token `woSi` and a
token `Soreyi` or `aSoreyi`); reconstruction M = the
239 distinct texts of kind funerary; object bucketing
by the first registration's registered keyword rule,
applied identically to C and M. The ONLY change from
the first registration is the site field: F2 is
computed over normalised sites (§1) instead of raw
provenance strings. F1 and F3 do not touch the site
field and are recomputed unchanged as a check.

## 3. Floors (not lowered)

The preflight passes iff all three hold, exactly as
first registered: **(F1)** coverage
|C ∩ M| / |C| ≥ 0.90; **(F2)** site-profile agreement
— total variation distance between C's and M's site
distributions ≤ 0.15, now over the normalised sites
of §1; **(F3)** object-profile agreement — TVD
between C's and M's object-bucket distributions
≤ 0.20. Failure on any leg closes the channel as
filed under KC-1, with the failing leg and the
counted shortfall on the record.

## 4. The scoring design (unchanged, not executed here)

When a future act scores candidates under this
re-registration, the statistic and its floor are the
first registration's, unchanged: per-form context
terms over the site and kind families, each with its
label-permutation null (labels permuted within
text-length strata, B = 999), contributions capped at
the family's null 99th percentile before weighting;
**a candidate signal is structure only if its pooled
Δ exceeds its null's 99th percentile AND Δ ≥ 0.05
absolute** — the floor set against Spec 109's Indus
null of record (pooled Δ 0.00888 against a null p99
of 0.03371, which fails both legs by construction).
Context terms are additive evidence for other
channels' scoring, never a margin of their own, and
never a gloss (C113-5).

## 5. Harness and pin

Harness of record: `records/channel2-reregistration-harness.py`.
It refuses to run the preflight without `--design-pin`
carrying this record's SHA-256 as filed before the
run, and it reads the normalisation table by the hash
of §1. Output in custody at
`glossa-custody/spec113/channel2-reregistration-preflight-output.json`.
The Otten corpus is not read.

## 6. Preflight outcome

**Design pin:** SHA-256 of this record as filed before
the run: `490d0fe77623e8aa9506cc80deaf6a9a673f0aa235f660d00d41801fbfe125f1`.
Normalisation table SHA-256
`bb5a3be4be4c868cb554fb1c68ad4c9164c8f216cab2dbb8b035cd5c0eace650`
(read by the harness by hash; a mismatch refuses the
run). Kovetsky inscriptions source recomputed to
`1e91e3a0c52626482bc4015b597df862e7818602dab48a7e870240ab2e567bc4`,
matching the pin. Harness output in custody at
`glossa-custody/spec113/channel2-reregistration-preflight-output.json`.

| Leg | Floor | Measured | Result |
|---|---|---:|---|
| F1 coverage | ≥ 0.90 | 1.000 (138 of 138) | PASS |
| F2 site-profile agreement (normalised) | TVD ≤ 0.15 | **0.1403** | PASS |
| F3 object-profile agreement | TVD ≤ 0.20 | 0.0106 | PASS |

**Verdict: the Channel 2 preflight PASSES under the
re-registered design, all floors unchanged.** For
comparison, the first registration's F2 over the raw
strings measured 0.1506; F1 and F3 recompute
identically (1.000; 0.0106 — object buckets unchanged:
control altar 92, stela 44, table 2; population altar
159, stela 74, table 4, other 2), as §2 requires.

**The normalised profile, for the record.** Control
set C (138 texts): Karanog 85, Faras 27, Shablul 15,
(no site of record) 6, Meroe 2, Dakka 1, Medik
(parenthetical fragment, below) 1, Wadi es-Sabu' 1.
Metadata population M (239 texts): Karanog 130,
Faras 42, Meroe 29, Shablul 19, (no site of record) 8,
Sedeinga 2, and single texts at Amâra (Pezeme),
Ba'sa (fragment, below), Dakka, Dakka (Pselchis),
Dangêl (Dungeil), Medik (fragment, below), Naga,
Umm Soda, Wadi es-Sabu'. Full-join normalised counts
(368 texts): Karanog 131, Faras 82, Meroe 49, Naga 24,
Shablul 19, Philae 17, (no site of record) 10, Buhen 7,
Gebel Barkal 4, Musawwarat es-Sufra 3, Sedeinga 2,
and the singletons of the table. Rule usage over the
93 rows: R1 ×72, R6 ×8, R3 ×7, R2 ×4, R4 ×1, R5 ×1.

**Residual fragmentation, disclosed.** The mechanical
R1 rule (first comma) is not a perfect site parser,
and its residue is filed, not hand-corrected after
the run: Medik remains in two cells ("Medik (hamlet
of Aqeba" and "Medik (from the filling of a pit grave
cleared by Firth at Aqeba", one text each in the full
join; the second is the control/population cell
above); Dakka remains in three cells (Dakka proper;
"Dakka (Pselchis)"; "Dakka: isolated table-shaped
hill south of Gebel Abu Dirwa" — the colon-headed
strings R1 does not split); one Faras text sits in a
"Faras (MacIver" fragment (a comma inside a
parenthesis). These residues stand in the frozen
table exactly as the rule produced them; the pass
was measured with them in place, and no post-hoc
merge was applied to reach it.

**State after this record.** Channel 2 stands
re-registered with its preflight passed: the scoring
design of §4 is licensed for future acts under this
registration, at its unchanged floor. Whether
Channel 2's terms are admitted to the W3 design is,
under that record's own terms, a separate amendment
act, not a consequence of this pass, and none is
filed here. No corpus candidate was scored, and no
standing moved.

**AI disclosure:** executed by an AI agent (Muse,
via Muse) at the direction of Tristen Pierson,
2026-11-28.

---

## Round S dated note — the normalisation redefined the site estimand; the scoring statistic is licensed-but-unproven as a detector (2026-11-29)

Appended 2026-11-29 under the Round S adjudication
(`specs/091-anchor-comparison-integrity/records/coscientist-sweep-adjudication-2026-11-29-round-s.md`,
findings S-RT-M11 and S-RT-M12, unit S-M-3). The original
record stands unedited; the re-registered pass stands as
a separate outcome from the first registration's closure.

1. **The estimand changed between registrations
   (S-RT-M11).** No numerical threshold was lowered: the
   floors are unchanged. But the normalisation table
   redefined the site quantity being measured — F2 is
   computed over normalised sites instead of raw
   provenance strings — and for a common deterministic
   coarsening of categories, total variation cannot
   increase, so a reduction after coarsening is not
   independent evidence of improved detection. The table
   was frozen before the re-run, and the head-of-string
   rule (R1) is the rule the first registration's
   diagnosis prescribed; the rules were therefore
   prospective to the re-run but designed after the
   failure (F2 0.1506 against the 0.15 floor) and its
   margin were known, and R1 is precisely the rule that
   repairs the known failure driver. Any summary saying
   "floors unchanged" or "floors NOT lowered" without
   this estimand statement is incomplete; PROGRAM-STATE's
   phrasing is qualified accordingly in the Round S
   landing.
2. **The detector has never run on a positive control
   (S-RT-M12).** The executed preflight checks coverage
   and metadata-profile agreement (F1/F2/F3). It does not
   exercise the later candidate-signal statistic
   (pooled Δ ≥ 0.05 ∧ > p99) on a known positive, and
   that floor derives solely from the Spec 109 Indus
   failure (0.00888 against p99 0.03371). The pass is
   therefore **licensed-but-unproven as a detector**:
   metadata-profile conformance, not demonstrated
   sensitivity at Δ = 0.05 and not measured false-positive
   behaviour on Meroitic inputs. Before any detector
   validation is claimed, an appropriately registered
   positive/negative control result for the actual
   scoring machinery is required; none is commissioned
   by this note.

**AI disclosure:** appended by an AI agent (Muse, via
Muse) at the direction of Tristen Pierson, 2026-11-29.
