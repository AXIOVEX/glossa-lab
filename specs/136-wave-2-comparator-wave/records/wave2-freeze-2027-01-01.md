# Spec 136 — Wave 2 freeze (2027-01-01)

Frozen at registration. Inherited from the Spec 135 battery freeze
(records/battery-freeze-2027-01-01.md in the Spec 135 package),
unchanged: master seed 1352027; 1,000 permutation reps; bar
p < 0.01 two-sided with Bonferroni correction within family across
the tests actually administered; the Battery A/B code path, nulls,
and B1 distance construction are the wave's instruments, applied
identically to every corpus a test touches. Census admission rule,
unchanged: a concrete file URL returning HTTP 200 with document
content, or held custody with a pin; an aggregator OA flag is
never proof; no substitution for an unverified comparator.

## W2-2 — Linear B (PRIORITY 1, promoted per the contingency check)

- Constraint: a deciphered syllabary with known spelling rules
  shows H2/H1 and bigram-ratio values in a band the program
  corpora can be read against, and shows a positional-profile
  difference across at least two genres (tablets vs
  sealings/labels) beyond permutation — the D1(ii) test
  administered where it can be.
- Surface: DAMOS or an equivalently pinned digital Linear B
  corpus; census admission required (stage 1).
- Null: within-text permutation (profile leg); genre labels
  permuted across texts (D1(ii) leg).
- Bar: p < 0.01 Bonferroni-corrected for the genre leg; the
  profile band reported descriptively with its interval.
- Falsifier: if Linear B shows no genre separation under the
  frozen D1(ii) form, D1(ii) is recorded as insensitive at
  syllabic corpus scale and the Indus genre question is closed as
  unadministrable-by-this-instrument rather than left open.

## W2-1 — Cypriot Syllabic Greek (PRIORITY 2)

- Constraint: a deciphered corpus in the same script as
  Eteocypriot, administered identically, exhibits A2/A3 structure
  beyond its nulls at full size; rarefied to 52 tokens it exhibits
  the battery's power envelope at the Eteocypriot surface size.
- Surface: Cypro-Greek syllabic inscriptions (ICS² / Egetmeyer
  repertory / Kyprios Character export), subject to census
  admission. If no file route verifies, this registration does
  not proceed and the gap is re-named with the attempt on record.
- Null: within-text permutation (A2/A3, as frozen); rarefaction
  draws without replacement under the master seed.
- Bar: full-size A2 and A3 each p < 0.01 after Bonferroni; power
  statement = share of 52-token rarefactions whose A3 still
  clears p < 0.01, reported as a number, with the pre-fixed
  reading: if that share is < 0.50, all Eteocypriot A2/A3 null
  verdicts are re-labelled UNINFORMATIVE AT THIS SIZE in the
  closing record (a record act, not a standing change).
- Falsifier: if Cypro-Greek at full size fails A2/A3, the
  battery's syllabic sensitivity is itself falsified and every
  syllabic null verdict in Spec 135 is suspended pending a
  battery audit.

## W2-3 — Linear A (PRIORITY 3, two-stage)

- Stage 1 is a census act only: fetch the lineara.xyz data file;
  verify HTTP 200, document content, pin; cross-count documents
  against GORILA's published count. (Correll Zenodo 25705101
  remains a lead; a paced Zenodo retry may substitute if it
  verifies first, with the same stage-1 checks.)
- Stage 2 (A1–A6 + B1 on the admitted file's Unicode Linear A
  sign sequences, GORILA numbering) registers only on stage-1
  admission; its nulls and bars are as frozen for Battery C.
- Falsifier (stage 1): if the file's document count or sign
  inventory cannot be reconciled with GORILA within a stated
  tolerance, admission fails and the gap is re-named with the
  discrepancy on record — the corpus is not repaired into
  admissibility.

## W2-4 — Cypro-Minoan (PRIORITY 4)

- Constraint: the CM subgroups' (CM1/CM2/CM3) A-profiles are
  separated beyond label permutation only as far as medium and
  site explain; and the pooled CM profile, not any deciphered
  corpus, is the nearest B1 neighbour of the Eteocypriot profile
  among Wave 2 surfaces.
- Surface: Corazza et al. 2022 cleaned corpus (213 inscriptions,
  2,321 syllabograms); census admission required (fetch, pin,
  count-check against the published 213 / 2,321).
- Null: label permutation over pooled texts (B1 form); subgroup
  labels permuted within medium strata for the unity leg.
- Bar: p < 0.01 Bonferroni-corrected, both legs.
- Falsifier: if CM is not Eteocypriot's nearest Wave 2 neighbour
  under B1, the script-lineage expectation for B1 is falsified at
  this scale and B1 distances are thereafter reported as profile
  distances with no lineage reading, in any direction.

## W2-5 — Proto-Elamite (PRIORITY 5)

- Constraint: administered under a pre-registered numeral rule —
  two administrations, numerals-in and numerals-out, both frozen
  before the run — the Proto-Elamite profile's B1 distances to
  Indus and to the admitted cuneiform bulk are reported against
  the same nulls as Battery B.
- Surface: a CDLI Proto-Elamite ATF subset; census admission
  required (the Spec 135 census proved the unblocked CDLI bulk
  excludes it; the admission act must name its file).
- Null: text-label permutation, as frozen.
- Bar: p < 0.01 Bonferroni-corrected.
- Falsifier: if the two numeral administrations reverse the
  distance ordering, the comparison is recorded as numeral-driven
  and no structural conclusion is drawn from either.

## W2-6 — Old Nubian (PRIORITY 6, two-stage)

- Stage 1 (census form): a machine-readable Old Nubian text file
  exists on a verifiable route (DBMNT export or a pinned digital
  edition).
- Stage 2 administers A1–A6 + B1 to Meroitic-dev only on
  admission, and a D2 method-control administration (century
  binning of dated Old Nubian texts) only if dated fields survive
  admission. Nulls and bars as frozen.
- Falsifier: if stage 1 fails, the after-frame gap is re-named as
  an access gap with the routes tried on record, and no substitute
  (e.g. modern Nubian text) is administered — a modern language is
  not a medieval corpus.

## Placeholders (class c) — discipline frozen

C-1 the Meluhhan language; C-2 the pre-Indus/substrate layer
(Para-Munda / "Language X", recorded as contested); C-3 the
language(s) of Cypro-Minoan as distinct from the script; C-4 the
pre-Meroitic Napatan vernacular; C-5 Kassite (gloss-list mirror
only); C-6 the Byblos inferred language (already atlas gap object
GAP-LANG-byblos-inferred). Each enters as a labelled
placeholder/gap object only. A placeholder can carry indirect
evidence, provenance, and the discriminating observation, and
receive hypothesised-contact edges labelled as such. It cannot be
administered a battery measure, supply values, raise any test's
power, convert a contact channel into a family, or move any
claim's standing.

## Held for a later wave / rejected

Held: Phoenician (administers lead L-DLA-11; sequenced after the
Cypriot Syllabic Greek surface exists); East Sudanic lexical
datasets (belong to the Spec 102 successor's own registration,
not this wave); Ancient South Arabian; Brahmi; Elamite subset
(re-derivation from the admitted CDLI bulk; may fold into any
future Battery C extension without new acquisition). Rejected,
with reasons as recorded in the analysis section 5 table: modern
Nubian as an Old Nubian substitute; modern Greek/Cypriot dialect
text; Ugaritic; Hurrian/Urartian as comparators; the Anatolian
atlas-gap languages (Carian named first revisit); the western
atlas-gap languages; the Phaistos/Cretan Hieroglyphic (beyond its
note)/Cascajal/Jiroft/Rongorongo/Voynich/Isthmian/Khitan class;
Dilmun/Gulf seal corpus standalone; Ge'ez; Sumerian as a separate
candidate (already inside the admitted CDLI bulk).
