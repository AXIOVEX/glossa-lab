# Spec 124 — Formative-rival control inventory (2026-12-07)

**Kind:** filed artefact of Spec 124's registration.
The machine-readable inventory, with per-control
apparatus, evidence notes and corpus profiles, is
`control-inventory-2026-12-07.json` in this directory
(SHA-256 `b5b58e300964bfb8f3a11db334a7ae7b9a6eca16d8f7cf93fc55b177276d98e0`),
built by `build_inventory.py` in this directory from
the pinned custody files. Sources of record: the gold
lexicon (`gold_lexicon.json`, SHA-256
`1215f194be37d3c03c22638a0710e55f4e5d80bc306b6fbd61b42ea7cc0c4055`)
and the gold morphology (`gold_morphology.json`,
SHA-256 `644a148d55adb1a72d2179cffebc9357fd14f3e750b34b5c54ce9cb5f943362d`)
in tower custody
(`glossa-custody/spec097/meroitic-kovetsky-src/data/`,
the post-audit pins of 2026-12-05); corpus
`inscriptions.jsonl` SHA-256
`1e91e3a0c52626482bc4015b597df862e7818602dab48a7e870240ab2e567bc4`.
Counting basis: spec.md §3 (368 distinct texts, 335
development / 33 held, exact-token matching under the
operative `norm_form`, example phrases excluded
entirely). **Every one of the 82 lexicon entries and
every one of the 26 morphology entries is accounted
for** in this inventory: as a counted control, a
tier-2 filing, an auxiliary template control, or a
registered exclusion with its cause (§7 and the JSON's
`excluded_register`).

The eligibility and independence clauses E-1..E-7 are
registered in spec.md §2. In brief: a counted control
is a distinct gold entry (E-1), rated *certain* in the
source of record (E-2), placed in its class by both
review passes (E-3), not a source-stated composite and
not a bound-internal component (E-4), carrying no live
counting-form collision (E-5), with at least one
development occurrence on the registered basis (E-6),
in a class the registered eligibility rule admits
(E-7). Entries failing only E-2 at *probable*
confidence, and meeting every other clause, are filed
as tier 2: on the record, never counted.

## 1. Lexical controls (15 counted) — Pass A category = gold lexicon category

| Form | Gloss (as published) | Category | Confidence | Dev occ. | Held occ. |
|---|---|---|---|---|---|
| ato | water | noun | certain | 160 | 11 |
| at | bread | noun | certain | 148 | 7 |
| mẖe | abundant, plenty | adjective | certain | 272 | 17 |
| mlo | good | adjective | certain | 24 | 1 |
| kdi | woman | noun | certain | 5 | 1 |
| lẖ | great, elder | adjective | certain | 6 | 1 |
| mk | god, deity | noun | certain | 2 | 1 |
| wide | brother | kinship | certain | 2 | 0 |
| mte | child | kinship | certain | 8 | 0 |
| ste | mother (tutor) | kinship | certain | 1 | 1 |
| sem | wife | kinship | certain | 2 | 0 |
| nbr | gold | noun | certain | 1 | 0 |
| abr | man | noun | certain | 2 | 0 |
| asr | meat, animal | noun | certain | 4 | 0 |
| tewiseti | adoration | noun | certain | 6 | 0 |

Pooled development occurrences: **643**; pooled held
**40**. The first twelve are Spec 120's filed set;
abr, asr and tewiseti are the audit-completed
additions of Spec 120's amendment B-1, whose completed
pooled figure (643) this inventory reproduces exactly.
The remaining B-1 candidates (kdite, mkdi, ked) are
registered exclusions (§7): kdite and mkdi carry zero
occurrences on this basis, ked is a verb and also
carries zero exact-token occurrences. Apparatus per
entry is in the JSON (Rilly 2016 in every case, with
Rilly & de Voogt 2012 and earlier sources as filed
there). Carried cautions: mte carries the gold
inventory's C-1 caution; ste carries C-3; nbr is a
single-source entry (C-11) and an Egyptian loan,
retained as a content lexeme (its loan status is
contact evidence, not a category objection); at is
retained with the C-8 collision on its face (D-124-6);
wide's counting form wi is excluded (D-124-5).

## 2. Formative controls (8 counted) — Pass A category = gold morphology function, except qo (D-124-1)

| Form | Function (as published) | Source file | Confidence | Dev occ. | Held occ. |
|---|---|---|---|---|---|
| -l | singular determiner (article) | morphology | certain | 37 | 13 |
| -leb | plural determiner (article) | morphology | certain | 3 | 0 |
| -se | genitive "of" | morphology | certain | 23 | 4 |
| -te | locative "in, at" | morphology | certain | 30 | 1 |
| -i | vocative on divine names | morphology | certain | 21 | 2 |
| -o | copula, singular | morphology | certain | 14 | 2 |
| -kwi | copula, plural | morphology | certain | 1 | 0 |
| qo | demonstrative "this" | lexicon (category *other*) | certain | 48 | 8 |

Pooled development occurrences: **177**; pooled held
**30**. Spec 120's filed ten are re-derived here as
follows: seven of them (-l, -leb, -se, -te, -i, -o,
-kwi) are counted; -b- is excluded under E-4
(bound-internal, D-124-7 in the register below is the
lexicon-side caution; the exclusion itself is §7);
-lowi and qo-wi are excluded under E-4 (the source's
own function texts state their compositions). qo,
which Spec 120 excluded from both sets (its D-1),
is counted here under D-124-1. The class is short
of the registered floor of 10: **the shortfall of 2
is gap G-124-1 (§5), filed, not padded.**

## 3. Formative tier 2 (3 filed, NOT counted)

| Form | Function | Confidence | Dev occ. | Held occ. |
|---|---|---|---|---|
| -ḫ(e) | verbal dative / object pronoun, 3rd sg. | probable | 13 | 1 |
| -kete | plural imperative/optative ending of the benediction verbs | probable | 8 | 2 |
| kelw | conjunction "and, also" (lexicon, category *other*) | probable | 1 | 0 |

Each meets every clause except E-2. Tier-2 entries
are not controls: they fit no template, enter no
self-check and no null pool. They are filed so the
gap's closers (§5) have named objects. -kete's class
placement is D-124-4; kelw's is D-124-2.

## 4. Auxiliary template controls (not counted toward §1/§2)

**Proper-name template (13),** from the gold lexicon's
deity and place entries at *certain* confidence, with
the B-1 completion (akine, arome, atiye, npte, pilqe,
omitted by Spec 120 with no registered reason, are
included): wos (dev 180, held 15), sorey (4 / 0),
amni (12 / 2), amnpte (3 / 1), apedemk (1 / 1),
bedewe (0 / 0), tolkte (0 / 0), qoreti (0 / 0),
akine (0 / 0), arome (0 / 0), atiye (0 / 4),
npte (0 / 0), pilqe (0 / 2). Pooled development 200,
pooled held 25. The template is dominated by wos
(180 of 200 development occurrences, the theonym's
invocation profile); that dominance is registered
here, as in Spec 120, and §4's smoothing applies.
amni/amnpte are one related-entity cluster (gold
C-7), template mass only. The zero-development
entries contribute literally nothing to the fitted
template — no mass and no smoothing, smoothing being
per feature category (audit C-4) — and are filed so
the template set is the complete certain deity/place
population, not a selection.

**Formula-fragment template (3):** tedḫe (dev 1,
held 0), terike (3 / 0), yetmde (2 / 0) — the
filiation/relationship predicates of the epitaph
formula, certain in both gold files (D-124-3).
Pooled development 6, **pooled held 0**. Spec 120's
formula set also carried -kete; Spec 124 files -kete
as formative tier 2 (D-124-4), so this template is
thinner than Spec 120's, and the consequence is
stated on the face of the design: at the §5
self-check's registered applicability threshold
(pooled held ≥ 10) the formula template is **not
applicable**, and under the F-9 rule of spec.md §5
no candidate may be filed supported under R-FORMULA
in the execution this registration governs.

## 5. Gap G-124-1 — the formative shortfall (named, with its closers)

The counted formative inventory is **8** against the
registered floor of 10. The gold files of record
contain no further entry that meets clauses E-1..E-7:
the remaining morphology entries are source-stated
composites (-lowi, qo-wi, ps-), a bound-internal
marker (-b-), a formless construction
(juxtaposition), debated entries (-yte, -ke, p-,
-se (each)), or probable entries failing a further
clause (-wi, -w, m-, -bḫ(e), -te (imperative)). The
shortfall is a property of the gold files of record,
not of the counting. It closes only by certification
from outside this inventory:

1. **Acquisition (in transit).** Rilly 2010, *Le
   méroïtique et sa famille linguistique* — the
   Spec 102 acquisition, expected in custody around
   2026-12-16 — carries the full published morphology
   from which further formatives can be certified
   into the gold files at *certain* confidence by a
   gold-file amendment under the custody discipline.
2. **Expert adjudication (outstanding).** The
   program's letter to Claude Rilly (sent 2026-11-22,
   no reply on record) asks the anchor questions; an
   expert ruling raising a tier-2 entry (-ḫ(e),
   -kete, kelw) or a debated postposition (-ke,
   -yte) to certain standing closes the gap by
   certification, never by relabelling in this
   inventory.
3. **Our own experiment (registered route).** A
   distributional nomination pass over the full
   joined corpus (the structure-induction machinery)
   nominates candidate formatives not in the gold
   morphology; each nomination is then certified or
   rejected against Rilly 2010's published morphology
   (closer 1) before it may enter the gold files by
   amendment and be counted in a rebuilt inventory.
   The test registered here certifies none of its own
   controls: certification always comes from the
   published grammar or the expert route.

Under spec.md §7 (KC-1 successor), the X2 execution
does not open until the counted formative inventory
reaches 10 by one of these closers and the inventory
is re-filed by amendment. The lexical class (15) and
both auxiliary sets are complete as filed.

## 6. Two-pass review — disagreements registered (D-124-1…D-124-11)

Pass A is the source's own category (the gold
lexicon's grammatical category for lexicon entries;
the gold morphology's function for morphology
entries). Pass B re-derives each assignment from the
entry's gloss/function text under spec.md §2's rule
(a referential content gloss is a content lexeme; a
grammatical function — determination, case, copula,
vocative, demonstrative, conjunction, pronoun,
verbal ending — is a formative; a filiation or
relationship predicate of the epitaph formula is a
formula fragment). Agreements are not listed; every
disagreement, collision, or divergence from Spec
120's filing is:

- **D-124-1 — qo (lexicon, "this (demonstrative)",
  category *other*).** Pass B classifies a
  demonstrative as a formative. Spec 120's D-1
  excluded qo from both sets because the construction
  qo-wi was retained there as the formative control.
  Spec 124 does not count qo-wi (E-4: its function
  text states the composition), so the demonstrative
  itself is the available control and is counted as
  a formative, with its counting forms {qe, qo}
  (qo-wi's own counting form qo stays excluded in
  qo-wi's register entry, which is not a control).
- **D-124-2 — kelw (lexicon, "and, also", category
  *other*, probable).** Pass B classifies a
  conjunction as a formative; confidence probable
  files it at tier 2, not counted.
- **D-124-3 — tedḫe, terike, yetmde.** Pass A
  (lexicon) files all three as kinship; Pass B reads
  their function texts (filiation predicate for the
  mother; filiation predicate for the father;
  relationship predicate) as formula fragments of
  the epitaph formula. Filed as the formula template
  (as in Spec 120), from their lexicon entries; their
  morphology entries are the same items (see the
  JSON's cross-reference).
- **D-124-4 — -kete.** Pass A (its morphology
  function text) is a grammatical verbal ending, a
  formative; Spec 120 filed it as formula template
  mass. Spec 124 files it as formative tier 2
  (probable, not counted): the function text is a
  verbal ending, and its formula association is
  contextual (the benediction verbs it ends), not
  categorial. The formula template is correspondingly
  the three predicates only (§4).
- **D-124-5 — wide / wi and -wi.** The token wi is
  homographic between wide's filed variant and the
  emphatic formative -wi. wi is excluded from wide's
  counting forms (wide dev 2, not 37+); -wi is not
  counted: it is probable (E-2), and its only counting
  form is the ambiguous token (E-5).
- **D-124-6 — ant/at collision (gold C-8).** ant
  "priest" lists at among its variants while at
  "bread" is a headword. at is counted as a lexical
  control with the collision on its face; ant is a
  title and sits in no control set, so no counted
  template consumes the ambiguous tokens from ant's
  side. ant's own profile on this basis (dev 165)
  is mostly at-tokens and is filed in no set.
- **D-124-7 — l- homography (gold C-6).** The
  lexicon's verbal stem l- "give" and the morphology's
  determiner -l are distinct entries for homographic
  forms. l- is excluded (verb, E-7); its apparent
  profile (dev 12) is the determiner's token mass.
  -l the determiner is the formative control. No pass
  merges them.
- **D-124-8 — st/ste near-homography (gold C-9).**
  st "foot" is excluded (the caution, and zero
  occurrences on this basis); ste is counted. No
  skeleton-based conflation is used anywhere in this
  inventory.
- **D-124-9 — -leb composition question.** -leb's
  internal structure is plausibly -l with the plural
  element, but the source of record does not state
  the composition — contrast -lowi, qo-wi and ps-,
  whose function texts state theirs. Under E-4 as
  registered (source-stated composition), -leb is
  counted, with this note on its face; the execution's
  reporting duties (spec.md §6) require the outcome
  record to state the formative template's composition
  including this question.
- **D-124-10 — -ke and -yte.** What is debated in
  the sources is the direction of the relation they
  mark, not their category as locative postpositions.
  E-2 (certain-only) nevertheless excludes them: the
  registered eligibility does not distinguish
  category-certainty from reading-certainty. Filed as
  considered-and-excluded, and named in G-124-1 as
  certification candidates.
- **D-124-11 — sorey / candidate overlap (the F-2
  premise, corrected).** The candidate is **asoreyi**;
  sorey's counting forms are {asorey, asori, sere,
  sorey, sori}, **none of which is a candidate form**
  (Spec 120's inventory §5 misidentified the variant
  asorey as a candidate; its amendment B-4 corrected
  the premise). There is no exact-token path by which
  a candidate occurrence enters the name template.
  The reporting duty itself is carried into spec.md
  §6 with the corrected premise: the execution must
  report the name template's sorey-variant mass
  (development 4, held 0, as filed here) beside any
  soreyi outcome.

## 7. Exclusion register (summary; full register with causes in the JSON)

49 lexicon entries and 14 morphology entries are
registered exclusions, each with its clause and cause
in the JSON's `excluded_register`. By clause: E-2
confidence (probable or debated) is the largest single
cause; E-7 class eligibility removes the titles (10),
the verbs, and the deity/place classes from the
lexical count (they feed the name template at certain
confidence); E-4 removes -b-, -lowi, qo-wi and ps-;
E-6 removes kdite, mkdi and st (zero mass); E-5
removes -wi. No entry is excluded silently, and no
excluded entry contributes to any template.

## 8. Independence statement

Lexical controls are 15 distinct headwords from 15
distinct gold entries, no two sharing a stem (the
amni/amnpte cluster is in the auxiliary name set, not
here, and is flagged there). Formative controls are 8
distinct entries from two gold files, each satisfying
E-1..E-7; the two composites and the bound-internal
marker of Spec 120's ten are excluded, not flagged
into the count. Tier-2 filings are not controls and
are counted nowhere. No control appears in two sets.
No candidate form of spec.md §4 appears in any control
set (D-124-11 states the sorey position with the
corrected premise). The formative class does not meet
the registered floor of 10; that shortfall is gap
G-124-1 (§5), and under spec.md §7 the X2 execution
waits on its closers.

*Filed by an AI agent (Muse, via Muse) at the
direction of Tristen Pierson, per constitution sec. VI.*
