# Gold amendment — yireqe provenance enrichment (2026-12-29)

Governance act over the Spec 097 gold files, executed
2026-12-29 under the owner's remaining-items commission of
2026-12-29 22:19 EST ("Do all what remains"), item 4. The
act discharges the named residue of the 2026-12-29
adjudication of the yirege/yireqe candidate (PR #942;
`specs/102-meroitic-fresh-affiliation-test/records/adjudications-2026-12-29.md`
section 2): the gold yireqe entry's Rilly 2010 source line
still read "pages as reported in Lipiński 2011" although
the program holds the book firsthand. That adjudication
retained the reading yireqe and closed the correction
candidate; this act changes provenance only.

## The enrichment

In `gold_lexicon.json` (Spec 097 custody,
`glossa-custody/spec097/meroitic-kovetsky-src/data/`), the
yireqe entry's first source (Claude Rilly, 2010, *Le
méroïtique et sa famille linguistique*) was enriched from
its secondhand form to the firsthand form the kelw entry
already carries:

- `publication`: "Peeters (Afrique et Langage 14), pages
  as reported in Lipiński 2011" → "Peeters (Afrique et
  Langage 14)".
- The `url` field pointing at the Lipiński 2011 review PDF
  was removed from this source (the firsthand citation
  does not route through the review; the review remains
  the entry's second source, unchanged).
- A `note` was added, on the kelw pattern: fiche 42
  (p. 147) prints the headword yirege, glossed « sud »,
  the sense established by Griffith 1912, pp. 12–13 (the
  Kharamadoye inscription); the gold form yireqe renders
  the book's g as q under the gold files' transliteration
  convention (adjudication of 2026-12-29, PR #942); cited
  at first hand from the acquired copy (Spec 102
  acquisition, custody 2026-12-16), superseding the
  earlier secondhand citation via Lipiński 2011.

Firsthand basis, verified for this act against the Phase A
extraction of the held copy
(`glossa-custody/spec102/rilly-2010-extraction-2026-12-28/data/section33_fiches.jsonl`):
fiche 42, headword "yirege", gloss « sud », printed p. 147,
restituted pronunciation [irok*(o)], sense source Griffith
1912, pp. 12–13 — the same page Lipiński 2011 reported.

## Verification

Parsed-diff verification against the pre-amendment file:
exactly one entry differs (yireqe); within it, exactly the
first source object, in the three changes above. The
entry's form, variants, gloss, category, confidence
(*probable*), evidence note, corpus forms, and counts
(0 tokens) are unchanged, as is every other entry. The
pre-amendment file is preserved in custody at
`glossa-custody/spec097/gold-amendment-yireqe-provenance-2026-12-29/gold_lexicon.pre-amendment.json`,
hash-verified against the prior pin.

## Pin effect

- `gold_lexicon.json`: SHA-256
  `783273c390782e955d61e964e72204f285bb11e1de39600e7c9c2d724142d835`
  → `d07a5936fd41d9d3f9de4515eba709780a1384546deb5ad3861ee8abbf745e62`.
- `gold_morphology.json`: unchanged, `a9759ef2…7af7`.
- Corpus (`inscriptions.jsonl`): unchanged, `56a615e3…91`.

Census of the prior lexicon pin's citations: every
citation stands in a dated record of a past act (the
Spec 124 execution records of 2026-12-28 and the Spec 102
adjudication records of 2026-12-29), where it states the
pin as it stood at that act; those records are not
rewritten. No live code or test pins the lexicon file.

Named residue, not executed: the same secondhand wording
("pages as reported in Lipiński 2011") survives in 44
further source lines across the gold lexicon (a census of
this act, by string count). Those entries were not before
the adjudication that named this residue, and their
enrichment is a separate act if the program wants it;
yirewke's parallel provenance in particular was expressly
not decided by the PR #942 adjudication.
