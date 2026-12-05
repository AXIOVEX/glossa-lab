# Spec 120 — Formative-rival control inventory (2026-12-04)

**Kind:** filed artefact of Spec 120's registration.
The machine-readable inventory, with per-control
apparatus, evidence notes and corpus profiles, is
`control-inventory-2026-12-04.json` in this directory
(SHA-256 to be read from the landed file). Sources of
record: the gold lexicon (`gold_lexicon.json`, SHA-256
`a7d0b0a9ea0ce0a0bdc6648025bf3661126073df252750cb72109b09b87fbb99`)
and the gold morphology (`gold_morphology.json`,
SHA-256 `c5dc8f3479e81a270a3ee68a9f602c125dcc1211c5fa8b1f8091e56b4bf8a5b8`)
in tower custody; corpus `inscriptions.jsonl` SHA-256
`1e91e3a0c52626482bc4015b597df862e7818602dab48a7e870240ab2e567bc4`.
Counting basis: spec.md §3 (368 distinct texts, 335
development / 33 held, exact-token matching under
norm_form, example phrases excluded entirely).

## 1. Lexical controls (12) — Pass A category = gold lexicon category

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

Pooled development occurrences: **631**. Every entry's
qualifying apparatus is in the JSON (Rilly 2016 in
every case, with Rilly & de Voogt 2012 and earlier
sources as filed there). mte carries the gold
inventory's C-1 caution (a size/age-descriptor reading
in earlier lists against the lexicon's "child"); the
lexicon entry governs at this freeze, per the gold
inventory freeze's adjudication. ste carries C-3 (the
published gloss is itself Rilly's refinement to
"tutor"). nbr is a single-source entry (C-11) and an
Egyptian loan (nbw) — retained as a content lexeme;
its loan status is contact evidence, not a category
objection.

## 2. Formative controls (10) — Pass A category = gold morphology function

| Form | Function (as published) | Confidence | Dev occ. | Held occ. |
|---|---|---|---|---|
| -l | singular determiner (article) | certain | 37 | 13 |
| -leb | plural determiner (article) | certain | 3 | 0 |
| -b- | plural marker inside determiner/pronouns | certain | 4 | 0 |
| -se | genitive "of" | certain | 23 | 4 |
| -te | locative "in, at" | certain | 30 | 1 |
| -i | vocative on divine names | certain | 21 | 2 |
| -o | copula, singular | certain | 14 | 2 |
| -lowi | predicative ending of epitaph clauses | certain | 9 | 1 |
| -kwi | copula, plural | certain | 1 | 0 |
| qo-wi | presentative with personal names | certain | 16 | 3 |

Pooled development occurrences: **158**. Apparatus per
entry is in the JSON (Rilly 2016 and Rilly & de Voogt
2012 in the main; Griffith 1911 where filed).

## 3. Auxiliary template controls (not counted toward §1/§2)

**Proper-name template (8),** from the gold lexicon's
deity and place entries: wos (dev 180, held 15), sorey
(4 / 0), amni (12 / 2), amnpte (3 / 1), apedemk (1 / 1),
bedewe (0 / 0), tolkte (0 / 0), qoreti (0 / 0). Pooled
development 200, of which wos (with its vocative wosi)
is 180 — the template is dominated by one theonym's
invocation profile; that dominance is registered here,
not hidden, and the smoothing of spec.md §4 applies.
amni/amnpte are one related-entity cluster (gold
C-7) and are not two independent recoveries; they are
template mass only. The three place names contribute
no exact-token occurrences on this basis (D-9).

**Formula-fragment template (4):** tedḫe (dev 1),
terike (3), yetmde (2) — the filiation/relationship
predicates of the epitaph formula, certain in both the
lexicon and the morphology — and -kete (8 / 2), the
plural imperative/optative ending of the funerary
benediction verbs, rated **probable** in the morphology
(D-8: the only non-certain control in the inventory;
it is auxiliary template mass, not a §2 control).
Pooled development 14 — thin, and registered as thin:
the formula template is the weakest of the four, and
§4's bar is applied to it unchanged.

## 4. Two-pass review — disagreements registered (D-1…D-10)

Pass A is the source's own category (§§1–2). Pass B
re-derived every assignment from the gloss/function
text under spec.md §2's rule. Agreements are not
listed; every disagreement or collision is:

- **D-1 — qo (gold #8, "this (demonstrative)", category
  *other*).** Pass B classifies a demonstrative as a
  function word, not a content lexeme. qo is therefore
  **excluded from both control sets**; the construction
  qo-wi is retained as a formative control (§2) with
  its bare qo counting form excluded (§3 of spec.md),
  because the token qo is the demonstrative itself.
- **D-2 — wide / wi collision.** wide's filed variant
  wi is homographic with the emphatic formative -wi.
  Category (lexical, "brother") stands in both passes;
  the counting form wi is excluded. wide's dev count
  falls from 37 (with wi) to 2 (wide only) — the
  collision, not the lexeme, carried the larger number.
- **D-3 — -lowi is composite.** Pass A files one
  morphology entry; Pass B reads its own function text
  (determiner -l + copula -o + emphatic -wi) as a
  composite formative. Retained as a formative control,
  flagged composite; it is not independent of -l and
  -o in the strong sense, and the inventory counts it
  toward the 10 with that flag on its face.
- **D-4 — qo-wi is composite.** Demonstrative + copula
  presentative construction; retained as a formative
  control, flagged composite (see D-1).
- **D-5 — l- homography (gold C-6).** The lexicon's
  verbal stem l- "give" and the morphology's determiner
  -l are distinct entries for homographic forms. l-
  "give" is **excluded** from the lexical controls
  (its stem is not separable in the corpus; the token
  l there is the article); -l the determiner is the
  formative control. No pass merges them.
- **D-6 — ant/at collision (gold C-8).** ant "priest"
  lists at among its variants while at "bread" is a
  headword. at is retained as a lexical control with
  the collision on its face (its filed evidence is the
  benediction-B context at mẖe); ant is not a control
  in either set.
- **D-7 — st/ste near-homography (gold C-9).** st
  "foot" (dev 0 on this basis) is excluded; ste is
  retained. No skeleton-based conflation is used
  anywhere in this inventory.
- **D-8 — -kete confidence.** Probable, not certain
  (morphology). Auxiliary formula-template mass only.
- **D-9 — zero-occurrence name controls.** bedewe,
  tolkte, qoreti have zero exact-token occurrences on
  this basis in both partitions. They remain sourced
  controls (their identity is not in question); they
  contribute no template mass beyond smoothing.
- **D-10 — defects found in the source apparatus
  (filed here, not silently worked around).**
  (a) The gold lexicon's filed `corpus_token_count`
  values do not reproduce as exact-token counts on
  this corpus (at filed 3129 vs 155 exact-token in all
  368 texts; qo filed 9493 vs 52; yetmde filed 7266 vs
  2): they were taken on some wider matching basis the
  lexicon does not state. The JSON carries each
  control's filed count beside this study's count;
  this study uses its own basis only.
  (b) The gold files' `corpus_form` spellings use
  capital E/S transcription (atE, wES, SEre) that never
  occurs in the inscriptions text as held (zero tokens
  contain a capital E): matching on corpus_form alone
  would count nothing. This study's matching rule
  (spec.md §3) therefore unions headword, variants and
  corpus form under norm_form.

## 5. Independence statement

Lexical controls are 12 distinct headwords from 12
distinct gold entries, no two sharing a stem (the
amni/amnpte cluster is in the auxiliary name set, not
here, and is flagged there). Formative controls are 10
distinct morphology entries; two are flagged composite
(D-3, D-4) and one bound-internal (-b-), and those
flags stand on the count's face. No control appears in
two sets. The candidate forms of spec.md §4 appear in
no control set (sorey's filed variants include asorey,
a candidate: sorey is a name-template control, and its
variant counting forms are carried in the JSON with
that overlap visible; the template is fitted on
development profiles only, and the overlap is a
template-side fact registered here — execution must
report the name template's sorey-variant mass beside
any soreyi outcome).

*Filed by an AI agent (Muse, via Muse) at the
direction of Tristen Pierson, per constitution sec. VI.*
