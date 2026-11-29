# Spec 115 Part 1 — Deliverable A: Source Base

Cognitive-universals constraint layer: published sources actually read for this
draft (web search + page fetch, 2026-11-28), with the exact figures or claims
drawn from each. A figure that could not be sourced from a read source does
not enter the envelope; those gaps are listed in §8.

Conventions: "read" means the page or paper text was fetched and the figure
below was taken from that text. Search-result snippets that were themselves
fetched in full are marked as the fetched page.

---

## 1. Sign-inventory sizes by script type

### S1. Changizi & Shimojo (2005), "Character complexity and redundancy in writing systems over human history"
- Bibliographic: Mark A. Changizi & Shinsuke Shimojo, *Proceedings of the
  Royal Society B* (issue date 2005 Feb 7; received 2004 Aug 9). PMCID
  PMC1634970, PMID 15705551. Read at
  https://pmc.ncbi.nlm.nih.gov/articles/PMC1634970/
- Figures drawn:
  - The census covers "more than 100 writing systems over human history,
    ranging from about 10 to 200 characters, and including numerals, abjads,
    abugidas, alphabets and syllabaries" (abstract and §1). Logographic
    systems (Chinese and other East Asian) were expressly NOT included,
    "where the character and word levels are not cleanly separable."
  - Per-system character counts C from its Table 1 (sampled from Ager's
    Omniglot in conjunction with Daniels & Bright 1996), used here:
    Greek 24; Latin modern 26; Arabic (abjad) 35; Hebrew (abjad) 33;
    Aramaic 22; Cherokee (syllabary) 85; Cypriot (syllabary) 55;
    Linear B (syllabary) 73; Kpelle (syllabary) 88; Meroitic
    (non-hieroglyphic, classed abugida) 23; Devanagari (abugida) 45;
    Ethiopic/Ge'ez (abugida) 40; Khmer (abugida) 68; Korean Hangeul 24;
    smallest entries: numeral systems at 6–10 characters; smallest
    non-numeral entries in the visible table: Hanuno'o (abugida) 16,
    Ancient Berber (abjad) 25, Etruscan 23, Gothic 25.
  - Two cross-system regularities: mean strokes per character ≈ 3
    "independent of the number of characters in the writing system"
    (numerals ≈ 2 excepted); characters are "ca. 50% redundant,"
    independent of system size.
- Use in the envelope: the empirical range of attested non-logographic
  sign inventories (≈10–200 in this census) and the per-type anchor counts
  (alphabets ≈ 21–62 in the table, abjads 22–35, abugidas 16–77,
  syllabaries 52–180). The panel's own measured inventories (Deliverable C)
  are what the numeric bounds are derived from; this source grounds the
  claim that a bounded inventory in this range is the attested human norm.

### S2. "Writing system" survey ranges (reference summary)
- Bibliographic: Wikipedia, "Writing system" (oldid 748679227, fetched via
  search result text). The passage states the standard typological ranges
  attributed to the Daniels & Bright tradition: "Alphabets typically use a
  set of 20-to-35 symbols to fully express a language, whereas syllabaries
  can have 80-to-100, and logographies can have several hundreds of
  symbols."
- Use: corroboration of S1's ranges at survey level. Not used for any
  numeric bound directly.
- Note on Daniels & Bright (1996), *The World's Writing Systems* (Oxford
  University Press): the volume itself is not openly readable online and
  was NOT read for this draft. Its figures enter only as reported inside
  S1 (whose Table 1 was sampled in conjunction with it) and S2. No figure
  is cited to Daniels & Bright directly.

### S3. Script-type comparison table (secondary compilation)
- Bibliographic: LangLibra, "Writing Systems Compared: Alphabets, Abjads,
  Syllabaries" (fetched via search result text, 2026-11-28).
- Figures drawn: alphabet 20–40 symbols; abjad 22–28; abugida 30–50 base
  signs plus vowel marks; syllabary 40–100+; logography "thousands," with
  China's List of Commonly Used Characters in Modern Chinese given as
  3,500 characters (2,500 common + 1,000 secondary common).
- Use: corroboration only; the 3,500 figure is also the learnability anchor
  for the logosyllabic case in §6.

### S4. SAS/Unicode encoding survey chapter (textbook excerpt)
- Bibliographic: excerpt of a SAS Press encoding volume (Chapter 1,
  "Writing Systems, Scripts, and Languages"), fetched at
  http://www.sas.com/storefront/aux/en/spunderstandencode/64410_excerpt.pdf
- Figures drawn: "Alphabets usually consist of about 20 to 40 different
  characters"; syllabaries "usually have between 50 and 200 different
  characters"; logographic scripts "usually contain many thousands of
  characters."
- Use: third corroboration of the same ranges.

### S5. Cypriot syllabary size
- Bibliographic: Haralambous, "The Cypriot font" (CTAN package
  documentation, v1.2, 2009), fetched via search result text: "There are
  55 signs in the Cypriot syllabary" (5 vowel signs + 50 CV signs), based
  on Chadwick (1987). Corroborated by Changizi & Shimojo Table 1
  (Cypriot C = 55).
- Use: the syllabary directly relevant to the Eteocypriot program has an
  attested inventory of 55 signs. No Cypriot-syllabary *text corpus* was
  mechanically obtainable for the panel (see panel.md); the figure enters
  the source base, not the numeric bounds.

### S6. Smallest attested alphabet
- Bibliographic: Wikipedia, "Rotokas alphabet" (fetched via search result
  text): the modern Rotokas alphabet "consisting of only 12 letters" is
  "the smallest alphabet in use today," representing 11 phonemes.
- Use: empirical lower anchor for alphabet inventory size (12). The
  falsifier's sign-level V lower bound is set from the panel (14), which
  sits just above this attested minimum; see statistics-and-envelopes.md.

## 2. Zipfian rank-frequency structure

### S7. Piantadosi (2014), "Zipf's word frequency law in natural language: A critical review and future directions"
- Bibliographic: Steven T. Piantadosi, *Psychonomic Bulletin & Review*
  21(5):1112–1130, 2014. DOI 10.3758/s13423-014-0585-6. Read at
  https://pmc.ncbi.nlm.nih.gov/articles/PMC4176592/
- Figures/claims drawn:
  - "The rth most frequent word has a frequency f(r) that scales according
    to f(r) ∝ 1/r^α for α ≈ 1 (Zipf, 1936, 1949)."
  - Zipf–Mandelbrot form f(r) ∝ 1/(r+β)^α with "α ≈ 1 and β ≈ 2.7."
  - The qualitative structure: "there are few very high-frequency words
    that account for most of the tokens in text … and many low-frequency
    words."
- Use: grounds the zipf_alpha statistic and the expectation α ≈ 1 at word
  level. The panel measures α at both strata; sign-level α is an empirical
  panel quantity, not assumed to equal 1.

### S8. Zipf's law, reference summary with corpus figures
- Bibliographic: Wikipedia, "Zipf's law" (fetched via search result text).
- Figures drawn: in the Brown Corpus (≈1 million words), "the" accounts
  for "nearly 7% of all word occurrences (69,971 out of slightly over 1
  million)"; the Zipf–Mandelbrot parameters a ≈ 1, b ≈ 2.7.
- Use: top-type token share anchor at word level (≈0.07 for the largest
  standard English corpus named here); corroborates S7.

### S9. Reuters-21578 measurement (Manning, Raghavan & Schütze tradition)
- Bibliographic: "Term Statistics: Zipf's Law and Heaps' Law,"
  omnipedia.tech (fetched via search result text), reporting measurements
  on Reuters-21578 (10,788 stories, 1,330,267 tokens, 29,187 terms).
- Figures drawn: middle-rank log-log slope −0.974; "109 terms carry half
  the tokens"; "36 percent of terms occur once" (hapax share 0.36 at
  1.33M tokens); the single word "the" = 5.2% of tokens in this corpus.
- Use: independent measured values for zipf slope, tail concentration, and
  hapax share at a corpus size larger than the panel's; the panel's hapax
  shares at 15k tokens (0.59–0.77) are higher, as expected at smaller N —
  hapax share is N-dependent and the envelope says so.

## 3. Entropy and conditional-entropy structure

### S10. Shannon (1951) and the entropy-rate replication record
- Bibliographic: Claude E. Shannon, "Prediction and entropy of printed
  English," *Bell System Technical Journal* 30(1):50–64, 1951; and
  Moradi et al. / MTurk replication, "Entropy Rate Estimation for English
  via a Large Cognitive Experiment Using Mechanical Turk," read at
  https://pmc.ncbi.nlm.nih.gov/articles/PMC7514546/
- Figures drawn (from the replication paper's text):
  - Shannon's estimate: h = 1.3 bits per character (at context n = 100);
    his reported range in the secondary summary (Kontoyiannis 1997,
    below) is 0.6–1.3 bpc.
  - Cover & King (1978) gambling method: 1.25–1.35 bpc.
  - Brown et al. (1992), word-trigram model on >500M words: 1.75 bpc.
  - Teahan & Cleary (1996), PPM: 1.46–1.48 bpc.
  - Dai et al., Transformer XL on text8: upper bound h = 1.08 bpc.
  - The replication's own final estimate: h ≈ 1.22 bpc, from 172,954
    character predictions.
  - Zero-order maximum for 27 symbols: log2(27) ≈ 4.76 bits; first-order
    (letter-frequency) entropy ≈ 4.03 bits (summary in S11).
- Use: the sequential-dependence fact in its strongest published form —
  the entropy RATE of English (≈1.0–1.35 bpc by human-prediction methods)
  is far below the first-order entropy (≈4.0 bits), so adjacent and
  long-range dependence removes roughly two-thirds to three-quarters of
  the per-character uncertainty. This is what the panel's cond_ratio and
  MI statistics operationalize at bigram order: a stream with no
  sequential dependence (cond_ratio ≈ 1, MI ≈ 0) is outside every
  measured natural system. The panel's bigram-order quantities are
  weaker than the true entropy rate (bigram context only) and are
  labelled as such; no bound uses the 1.0–1.35 bpc rate directly,
  because the harness computes bigram statistics, not entropy rates.

### S11. Kontoyiannis (1997), "The Complexity and Entropy of Literary Styles"
- Bibliographic: I. Kontoyiannis, NSF Technical Report / Stanford
  Statistics term project, 1996/1997. Read at
  https://www.dpmms.cam.ac.uk/~ik355/PAPERS/english.pdf
- Figures drawn: Shannon 0.6–1.3 bpc; Cover & King 1.25–1.35 bpc;
  Brown et al. 1.75 bpc; Teahan & Cleary 1.46–1.48 bpc; the paper's own
  nonparametric estimate 1.77 bpc on a one-million-character Jane Austen
  sample, with the argument that Markov models overestimate because
  "long-range correlations of English text are not captured by Markovian
  models."
- Use: corroboration of S10 and the explicit caveat that bigram-order
  statistics UNDERSTATE natural sequential dependence — so a candidate
  that fails even the bigram-order envelope fails a weak form of the
  constraint, and passing it is correspondingly weak evidence (stated in
  layer.md).

### S12. Coupé, Oh, Dediu & Pellegrino (2019), cross-language information rate
- Bibliographic: "Different languages, similar encoding efficiency:
  Comparable information rates across the human communicative niche,"
  *Science Advances* 5(9):eaaw2594, 2019. DOI 10.1126/sciadv.aaw2594.
  Read at https://pmc.ncbi.nlm.nih.gov/articles/PMC6984970/ and the CNRS
  press summary.
- Figures drawn: 17 languages, 9 families, ≈240,000 syllables from 170
  speakers; information density per syllable ranges 5–8 bits across the
  languages; speech rate trades off against density so that all 17
  languages "encode similar average information rates (~39 bits/s)"; the
  authors root the phenomenon "in the human neurocognitive capacity."
- Use: the owner's binding constraint in published form — across very
  different languages, per-unit information and rate sit in a narrow
  band set by shared cognition. This motivates an envelope (a band, not
  a point) as the layer's shape. Speech-rate figures themselves do not
  enter the text statistics.

## 4. Duality of patterning

### S13. Hockett (1960) via the duality literature
- Bibliographic: Charles F. Hockett, "The Origin of Speech," *Scientific
  American* 203:88–96, 1960; André Martinet, *Éléments de linguistique
  générale*, 1960 (double articulation). Read through: "Double
  articulation," Wikipedia (fetched via search result text); Verhoef et
  al. (eds.), "New perspectives on duality of patterning: Introduction
  to the special issue," *Language and Cognition* 4(4):251–259, 2012,
  at https://pmc.ncbi.nlm.nih.gov/articles/PMC3935606/ ; Sandler et al.,
  "The gradual emergence of phonological form in a new language,"
  *Natural Language & Linguistic Theory* 29:503–543, 2011 (fetched PDF
  text).
- Claims drawn:
  - Duality of patterning is "the property of human language that enables
    combinatorial structure on two distinct levels: meaningless sounds
    can be combined into meaningful morphemes and words, which themselves
    could be combined further" (Verhoef et al. 2012). Hockett (1960)
    proposed it as a design feature of all human languages.
  - Sandler et al.: "Duality of patterning, which is found in all known
    spoken languages … is the existence in a linguistic system of two
    levels of combinatorial structure"; the counterexample pressure case
    is Al-Sayyid Bedouin Sign Language, a full language in which a
    phonological (meaningless-unit) level "has not yet emerged" — i.e.,
    the one documented near-exception is a young sign language still
    developing the level, not a mature system without it.
  - Hockett's mechanism (quoted in Sandler et al. from Hockett 1960,
    p. 95): as the number of distinct meaningful elements grows, holistic
    signals "inevitably come to be more and more similar to one another
    in sound," and there is "a practical limit … to the number of
    distinct stimuli that can be discriminated" — duality is the escape
    from that limit.
- Use: the structural universal behind the inventory statistics. Its
  observable consequence for a sign-sequence corpus: meaningful units
  (words/texts) are built by RECOMBINING a bounded inventory of
  meaningless signs, so the inventory stays small while the set of
  distinct sequences stays open — measured by V, ttr, hapax_share and
  heaps_beta jointly. A one-sign-per-meaning system (no recombination)
  must grow its inventory with its vocabulary; that is violation (ii).

## 5. Type-token growth (Heaps/Herdan)

### S14. Heaps's law, reference summary + textbook ranges
- Bibliographic: Wikipedia, "Heaps's law" (fetched via search result
  text); the law is Heaps (1978), also Herdan's law (Herdan 1960).
- Figures drawn: V_R(n) = K n^β; "With English text corpora, typically K
  is between 10 and 100, and β is between 0.4 and 0.6."
- Use: grounds the heaps_beta statistic at word level. NOTE: the panel's
  measured word-level β at 15k tokens is 0.66–0.79 (see validation.md) —
  higher than the textbook range, because β fitted over short prefixes
  is inflated (most early tokens are new types). The envelope therefore
  uses the PANEL's β range at matched corpus sizes, not the textbook
  range; the discrepancy is filed in validation.md as a finding about
  corpus-size matching, not silently absorbed.

### S15. Reuters Heaps fit
- Bibliographic: same omnipedia.tech page as S9.
- Figures drawn: Heaps fit on Reuters-21578 M = 17.6 · T^0.527, "1.2
  percent high at full size"; extrapolations from the first tenth
  overshoot by 28% — direct evidence that β/K fits are size-dependent.
- Use: corroborates the size-matching caveat in S14.

## 6. Learnability: inventories humans actually learn

### S16. Jōyō kanji (Japanese general-use list)
- Bibliographic: "List of jōyō kanji," Wikipedia (fetched via search
  result text), reporting the official table of Japan's Agency for
  Cultural Affairs.
- Figures drawn: the jōyō list "currently consists of 2,136 characters"
  (2010 revision, up from 1,945); 1,026 kyōiku kanji are taught in
  elementary school (grades 1–6: 80+160+200+202+193+191), the remaining
  1,110 in secondary school.
- Use: the largest sign inventory a state schooling system requires
  EVERY literate adult to learn is ≈2,136 (kanji, a logosyllabic
  inventory). Together with S3's 3,500 common-use Chinese characters,
  this sets the empirical learnability region for sign inventories:
  attested learned inventories top out in the low thousands, and only
  for morpheme-bearing characters supported by years of schooling.

### S17. Chinese common-use characters
- Bibliographic: as S3 (LangLibra compilation): China's List of Commonly
  Used Characters in Modern Chinese = 3,500 characters (2,500 common +
  1,000 secondary common).
- Use: corroborates S16's region from the Chinese side. The full
  historical Chinese character inventory (tens of thousands in
  dictionaries) is NOT a learned-inventory figure and is not used as
  one; the panel's Chinese corpus (Analects) itself shows V = 1,341
  types at 15,917 tokens.

### S18. Small-inventory learnability floor
- Bibliographic: S1 (Changizi & Shimojo census: non-numeral systems from
  16 characters up) and S6 (Rotokas 12 letters).
- Use: no attested community writing system in the read sources uses
  fewer than 12 signs for a full language. A 2-sign system (violation v)
  is two orders of magnitude in per-sign information below the attested
  floor and is rejected by the entropy bounds, not by an assumed rule.

## 7. Program-internal sources (pins, not publications)

- Indus profile of record: Spec 110 revision execution record
  (clone specs/110-obfuscation-hypothesis/records/revision-execution-
  2026-11-27.md): Indus derivation set 1,336 sequences, 5,611 tokens,
  372 types; corpus pin custody spec105, SHA-256 84476daa… (file
  indus-derivation.json; verified on tower 2026-11-28: sha256
  84476daa3a1d9ded33ee7c3eeaffb29fac0290ecf3507873206d4d60ac8b948b).
- Meroitic pinned build: same record — 376 sequences, 28,734 tokens,
  31 types after damage-marker handling; custody spec105 meroitic.json,
  SHA-256 a8f551e5cc5264decbc2c01d7ee924740245ce8cbeca6b4b7f776e88a3920fb7
  (verified on tower 2026-11-28). The harness reproduces 28,734 tokens
  and 31 types from that file exactly (panel.md).
- Meroitic sign count 23 (S1, Table 1, "Meroitic (non-hieroglyphic)"),
  and the Kovetsky build transliteration map (kovetsky-src
  data/transliteration_map.md, read on tower): the standard
  transliteration has 23 signs (Rilly & de Voogt 2012 Table 1.1); the
  corpus ASCII convention splits some signs, which is why the pinned
  build's token alphabet has 31 types. Both counts are filed; the panel
  uses the pinned build as-is.

## 8. What could NOT be sourced (excluded from the envelope)

- Daniels & Bright (1996) as a primary read: not openly available; used
  only as reported by S1/S2 (see S2 note).
- A published cross-language census of WORD-level vocabulary sizes or of
  positional-restriction rates: no read source gives one. The
  pos_confined_share and word-level bounds therefore rest on the panel's
  own measurements alone and are labelled panel-derived in
  statistics-and-envelopes.md.
- A published numeric range for bigram mutual information across
  languages: not found in the read sources. MI bounds are panel-derived;
  the published grounding for the sequential-dependence family is the
  entropy-rate record (S10/S11), which the bigram statistics
  operationalize at weaker order.
- Egyptian hieroglyphic / cuneiform inventory counts from a read primary
  survey: not obtained. The logosyllabic family is grounded by Chinese
  (S3, S16, S17 + panel) only.
