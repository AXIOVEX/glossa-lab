# Gold amendment — secondhand provenance enrichment, 44 lines (2026-12-30)

Governance act over the Spec 097 gold files, executed
2026-12-30 under the owner's commission of 2026-12-30
07:45 EST ("Do all the items we can do now"). The act
discharges the named residue of the 2026-12-29 yireqe
provenance enrichment (PR #949;
`specs/097-meroitic-reproduction-benchmark/records/gold-amendment-yireqe-provenance-2026-12-29.md`):
the secondhand wording "pages as reported in Lipiński
2011" survived in 44 further source lines across the gold
lexicon, every one of them the Claude Rilly 2010 source
(*Le méroïtique et sa famille linguistique*) cited through
the Lipiński 2011 review. The program holds Rilly 2010 at
first hand (Spec 102 acquisition, custody 2026-12-16).
This act changes provenance only.

## Method

Each of the 44 lines was verified against the Phase A
extraction of the held copy
(`glossa-custody/spec102/rilly-2010-extraction-2026-12-28/data/`:
`section33_fiches.jsonl`, `prose_sections.jsonl`,
`section52_entries.jsonl`, `form_gloss_pairs.jsonl`). A line
was enriched only where the extraction of record shows the
entry at the cited page with the corresponding headword
and gloss (headword correspondence under the gold files'
transliteration conventions and the entries' filed
variants, on the yireqe pattern of PR #949). The
enrichment follows the yireqe/kelw pattern exactly: the
source's `publication` becomes "Peeters (Afrique et
Langage 14)", the review-PDF `url` is removed from that
source, and a `note` is added citing the fiche or passage
precisely (fiche number, pages, headword as printed, gloss,
sense source) and the firsthand custody basis. Where a
source already carried a `note` (tbo, tkk), the firsthand
citation was appended to the existing note text, which is
preserved. No entry's form, gloss, category, confidence,
or counts changed; the `pages` field of every source is
unchanged.

## Outcome: 42 enriched, 2 left untouched

| Gold form | Firsthand basis in the held copy | Book headword / gloss | Outcome |
|---|---|---|---|
| abr | Fiche 1 (pp. 114-115) | abr — « homme (mâle) » | Enriched |
| ar | Fiche 2 (pp. 115-116) | ar — « garçon, mâle » | Enriched |
| are- | Fiche 3 (pp. 116-117) | are- — « prendre / recevoir (1), d’où ar-k- piller, razzier » | Enriched |
| aroẖe- | Fiche 4 (pp. 117-118) | arohe — « protéger, garantir, mettre sous sa coupe » | Enriched |
| asr | Fiche 5 (p. 118) | (a)sr — « viande, animal » | Enriched |
| at | Fiche 6 (pp. 118-119) | at — « pain » | Enriched |
| ato | Fiche 7 (pp. 119-120) | ato — « eau » | Enriched |
| tedḫe | Fiche 8 (p. 120) | dhe — « enfanté, enfant d’une mère » | Enriched |
| dime | Fiche 9 (pp. 120-121) | dime — « vache » | Enriched |
| dm- | Fiche 10 (p. 122) | *dm- — « prendre, recevoir (2) (synonyme de are-) » | Enriched |
| terike | Fiche 11 (pp. 122-123) | erike — « engendré, enfant (d’un père) » | Enriched |
| ḫlbi | Fiche 12 (pp. 123-125) | hlbi — « taureau » | Enriched |
| ḫre | Fiche 13 (p. 125) | *hre — « repas / nourriture » | Enriched |
| ẖr | Fiche 14 (p. 126) | hr — « nord » | Enriched |
| kdite | Fiche 16 (p. 128) | kdise — « | kdite soeur » | Enriched |
| ked | Fiche 17 (pp. 128-130) | ked- — « abattre / massacrer » | Enriched |
| l- | Fiche 18 (pp. 130-132) | l- — « donner » | Enriched |
| lẖ | Fiche 19 (pp. 132-133) | 1h — « grand, aîné » | Enriched |
| mẖe | Fiche 20 (p. 133) | mhe — « abondant » | Enriched |
| mlo | Fiche 22 (pp. 133-134) | mlo — « bon, beau » | Enriched |
| mte | Fiche 23 (pp. 134-135) | mte, — « mse enfant, fils / mete cadet(te) » | Enriched |
| nse | Fiche 24 (p. 135) | ns(« — « e) sacrifice » | Enriched |
| pwrite | Fiche 25 (pp. 135-136) | pwrite — « vie » | Enriched |
| qore | Fiche 26 (pp. 136-138) | gore — « souverain » | Enriched |
| sdk | Fiche 28 (pp. 138-139) | sdk — « voyage / retour (< sd-k « voyager, retourner » 2) » | Enriched |
| sem | Fiche 29 (p. 139) | sem — « épouse » | Enriched |
| sḫi | Fiche 30 (p. 139) | Shi — « petit (?) » | Enriched |
| st | Fiche 31 (pp. 139-140) | St — « paire de pieds, pieds » | Enriched |
| ste | Fiche 32 (p. 140) | ste — « | sete parent, tuteur, mère » | Enriched |
| tbo | Fiche 33 (pp. 140-141) | tbo — « deux, second (?) » | Enriched |
| teneke | Fiche 34 (p. 141) | teneke — « ouest » | Enriched |
| tke- | Fiche 35 (pp. 141-142) | tke- — « aimer » | Enriched |
| tkk | Fiche 36 (pp. 142-143) | tkk — « piller, razzier (< #k-k?) » | Enriched |
| tre- | Fiche 37 (pp. 143-144) | tre- — « offrir, faire une offrande » | Enriched |
| wide | Fiche 38 (pp. 144-145) | wide — « frère, sœur (2° sens rare) » | Enriched |
| wle | Fiche 39 (p. 145) | wle — « chien » | Enriched |
| yer | Fiche 40 (pp. 146-147) | yer — « lait » | Enriched |
| yetmde | Fiche 41 (p. 147) | Jyet-mde — « neveu, nièce (au sens large : « cadet dans la lignée féminine ») » | Enriched |
| yirewke | Fiche 43 (pp. 147-148) | yirewke — « est » | Enriched |
| abese | Addendum (p. 411) | abese — « gazelle » (Qasr Ibrim plaquettes REM 1198/1199) | Enriched |
| pete | Addendum (p. 411) | pete — serpent (Qasr Ibrim plaquette) | Enriched |
| abore | Section 5.2, entry 25 discussion (p. 371) | abore — « éléphant » | Enriched |

## Left untouched, with reason

- **mk** (Rilly 2010 source citing p. 153): not verified.
  The book's mk entry is fiche 21 at p. 133 (« dieu »);
  p. 153 in the extraction of record is the section 3.4
  results discussion (Thelwall comparison) and carries no
  mk entry. The cited page does not match the held copy's
  entry, so the line stays secondhand as filed.
- **ms** (Rilly 2010 source citing pp. 192-193, 371-372):
  not fully verified. The pp. 371-372 leg is verified
  (section 5.2 entry 25 discussion, p. 372: "Le mot
  méroïtique Ms désigne un dieu, Mash (ou Masa)"), but no
  extraction of record covers pp. 192-193, so the source
  as a whole cannot be cited at first hand. The line stays
  secondhand as filed.

After this act, the secondhand wording survives in
exactly 2 source lines (mk, ms), by string count.

## Verification

Parsed-diff verification against the pre-amendment file:
exactly 42 entries differ; within each, exactly the one
Rilly 2010 source object, in exactly three field changes
(`publication`, `url` removed, `note` added or appended).
Every entry's form, variants, gloss, category, confidence,
evidence note, corpus forms, and counts are unchanged, as
is every other entry. The pre-amendment file is preserved
in custody at
`glossa-custody/spec097/gold-amendment-secondhand-provenance-2026-12-30/gold_lexicon.pre-amendment.json`,
hash-verified against the prior pin before editing.

## Pin effect

- `gold_lexicon.json`: SHA-256
  `d07a5936fd41d9d3f9de4515eba709780a1384546deb5ad3861ee8abbf745e62`
  → `b8ffe1587ebbc9da2660f71c156820aee463df3d6c72b29442743cce6b760d65`.
- `gold_morphology.json`: unchanged,
  `a9759ef2d1181d29d70a1d2c8957b97e84b291510fb910d99dbd6cdec02d7af7`.
- Corpus (`inscriptions.jsonl`): unchanged,
  `56a615e32eaa312f90752ca50e3fedab011c5a362c5c97aa5a2838d24fa2be91`.

Census of the prior lexicon pin's citations, on the PR
#949 pattern: every citation of `d07a5936…e62` stands in a
dated record of a past act (the PR #949 record itself),
where it states the pin as it stood at that act; those
records are not rewritten. No live code or test pins the
lexicon file. PROGRAM-STATE's gold-pin statements should
carry the new lexicon pin from this act forward.
