# Spec 124 — Control Inventory, Gap-Closure Amendment Filing (2026-12-28)

## What this filing is

This is the T010 re-filing of the Spec 124 control inventory on the
landing of gap **G-124-1** closer 1 (acquisition: Rilly 2010).
It amends `control-inventory-2026-12-07.md` / `.json` in exactly one
respect: the three tier-2 entries certified at *certain* confidence
from Rilly 2010's published morphology by gold-file amendment under
the custody discipline — **-ḫ(e)**, **-kete** (gold morphology) and
**kelw** (gold lexicon) — move from the tier-2 filing to the counted
formative class. Every other section of the inventory is as filed on
2026-12-07 and is not restated here except by figure. The machine
artefact of this filing is `control-inventory-amendment-2026-12-28.json`,
built by `build_inventory_amendment-2026-12-28.py`; the certification
and amendment of record is `gap-closure-amendment-2026-12-28.md`.

**Basis.** The counting basis of spec.md §3 is unchanged (corpus
`inscriptions.jsonl`, exact-text dedup, 368 distinct texts, 335
development / 33 held; pipeline-v2 `tokens_of`; exact-token matching
against `norm_form`; the same four excluded counting forms; the same
partition). The corpus pin is unchanged (SHA-256
`1e91e3a0c52626482bc4015b597df862e7818602dab48a7e870240ab2e567bc4`).
The gold pins move with the amendment: gold lexicon
`1215f194be37d3c03c22638a0710e55f4e5d80bc306b6fbd61b42ea7cc0c4055`
→ `783273c390782e955d61e964e72204f285bb11e1de39600e7c9c2d724142d835`;
gold morphology
`644a148d55adb1a72d2179cffebc9357fd14f3e750b34b5c54ce9cb5f943362d`
→ `a9759ef2d1181d29d70a1d2c8957b97e84b291510fb910d99dbd6cdec02d7af7`.
The parsed diff of the gold files is confined to the three certified
entries (verified; see the amendment record §4).

## 1. The amended formative class (11 counted)

| Form | Function | Confidence | Counting forms | Dev occ. | Held occ. |
|---|---|---|---|---|---|
| -l | singular determiner (article) | certain | l, le, li | 37 | 13 |
| -leb | plural determiner (article) | certain | lb, leb | 3 | 0 |
| -se | genitive "of" (analytic genitive) | certain | s, se | 23 | 4 |
| -te | locative "in, at" | certain | te | 30 | 1 |
| -i | vocative | certain | i, yi | 21 | 2 |
| -o | copula, singular | certain | e, o | 14 | 2 |
| -kwi | copula, plural | certain | kwi, lebkwi | 1 | 0 |
| -ḫ(e) | verbal dative / object pronoun, 3rd sg. | certain (certified 2026-12-28) | kx(e), x, x(e), xe | 13 | 1 |
| -kete | plural imperative/optative ending of the benediction verbs | certain (certified 2026-12-28) | kes, kese, kete | 8 | 2 |
| qo | demonstrative "this" (lexicon; D-124-1) | certain | qe, qo | 48 | 8 |
| kelw | conjunction "and, also" (lexicon; D-124-2) | certain (certified 2026-12-28) | kelw, kelwe | 1 | 0 |

Pooled formative development **199**, pooled held **33** (as filed
2026-12-07: 177 / 30 over 8 controls). The three certified entries
carry the profiles they were filed with at tier 2 (-ḫ(e) 13 / 1,
-kete 8 / 2, kelw 1 / 0); no profile changed, because the corpus and
the counting forms did not change — only the entries' confidence,
and with it their eligibility under E-2.

## 2. Tier 2 (0 filed)

The tier-2 filing is empty. Its three entries are counted above.
Tier-2 status in this inventory was always "filed so the gap's
closers have named objects"; the objects are now disposed of by
certification, on the evidence stated in the amendment record.

## 3. Everything else, as filed

- Lexical controls: 15, pooled development 643, pooled held 40 —
  unchanged.
- Proper-name template controls: 13, pooled development 200,
  pooled held 25 — unchanged.
- Formula template controls: 3 (tedḫe, terike, yetmde), pooled
  development 6, pooled held 0 — unchanged. -kete was never in this
  set under Spec 124 (D-124-4); its certification changes nothing
  here, and R-FORMULA remains not applicable at the §5 self-check
  threshold, as registered.
- Candidates (spec.md §4): profiles identical to the 2026-12-07
  filing (soreyi 137/10, asoreyi 23/2, xolkete 23/1, pxolkete 20/0,
  xolkte 16/2, wisi 10/0).
- Exclusion register: 49 lexicon and 14 morphology exclusions,
  identical, each with its clause and cause. No excluded entry was
  promoted, and no counting-form exclusion was added or removed;
  the registered set of four stands.
- Two-pass disagreements D-124-1…D-124-11 stand as registered;
  D-124-2 (kelw) and D-124-4 (-kete) are the placements under which
  two of the certified entries are counted, and D-124-10 (-ke, -yte)
  stands: neither is certified by this amendment (amendment record §3).

## 4. Gap and gate state (restated under T010)

- **G-124-1 is closed** by closer 1. The counted formative inventory
  is **11** against the registered floor of 10.
- **KC-1 clears.** The amended inventory has been re-verified
  (TC-124-02 re-executed over both the original and the amended
  filings; amendment record §5). The X2 execution landing (T011)
  is now commissionable as the separate follow-up landing the
  registration prescribes; this amendment does not execute it and
  does not commission it.
- No claim standing changes: C124-1..C124-6 stand as filed (they
  describe the registration as filed), and no AEE ledger entry is
  made or altered by this amendment.

## 5. Independence statement (amended)

Formative controls are 11 distinct entries from two gold files,
each satisfying E-1..E-7 on the amended gold files of record; the
three certified entries are counted on the same clauses and the
same basis as the original eight, with no counting form shared
between any two counted controls or with a measurement-set
candidate (verified in the amendment record §3). No control appears
in two sets. The lexical class and both auxiliary sets are complete
as filed.

*Filed by an AI agent (Muse, via Muse) at the direction of
Tristen Pierson, per constitution sec. VI.*
