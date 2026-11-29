# Spec 115 Part 1 — Deliverable C (panel): Panel Provenance

All panel corpora were prepared mechanically by `harness.py` (same
directory). Raw files are in `panel_raw/` with SHA-256 hashes below,
hashed on tower-compute 2026-11-28. Project Gutenberg's main site was
returning HTTP 503 (maintenance) during this work; Gutenberg texts were
taken from the GITenberg GitHub mirrors of the same Gutenberg editions,
and the Latin text from the program's own custody copy. That
substitution is recorded here, not hidden.

Caps: sign stratum — sequences accumulated in corpus order until ≥
30,000 tokens; word stratum — until ≥ 15,000 tokens. Statistics were
also computed on the 5,611-token prefix of every member (validation.md).

## Sign stratum

| Member | Source | Preparation | seqs | tokens N | types V |
|---|---|---|---|---|---|
| latin-sign | Caesar, *De Bello Gallico*, Gutenberg #218, program custody copy `glossa-custody/spec107/de-bello-gallico-gutenberg-218.txt`, SHA-256 84ac8411841a4d8f5f4a49b6a2cd1f466917c6a5af72916d5e0b2b1ecb2f659c | Gutenberg boilerplate stripped; sentences split on [.!?]; words = [A-Za-z]+ lowercased; sequences = words, tokens = letters | 5,096 | 30,000 (cap) | 24 |
| greek-sign | Homer, *Iliad*, Perseus Digital Library TEI (canonical-greekLit, tlg0012.tlg001, Monro & Allen edition), `panel_raw/greek_iliad.xml`, SHA-256 cd74db353d411844774d7a6b5d870084967e6f7b082a30ea5be86f9e164bd71b | verse lines `<l>` taken in order; words split on whitespace; NFD-normalized, combining marks dropped, lowercased, letters α–ω kept; sequences = words, tokens = letters | 6,199 | 30,000 (cap) | 25 |
| hebrew-sign | Westminster Leningrad Codex, Genesis, via openscriptures/morphhb (`wlc/Gen.xml`), `panel_raw/hebrew_Gen.xml`, SHA-256 0526e5c9a5fb4d907847645f954ed3d1268fa69decbd872056cedd2668d86449 | `<w>` word elements in order; base letters only (niqqud/cantillation combining marks excluded by construction); final forms mapped to their base letters (ך→כ, ם→מ, ן→נ, ף→פ, ץ→צ); sequences = words, tokens = letters | 8,014 | 30,000 (cap) | 22 |
| arabic-sign | Qur'an, Tanzil "simple-clean" text via risan/quran-json (`data/tanzil/simple-clean.json`), `panel_raw/arabic_tanzil.json`, SHA-256 c073e908f5ca16978328652d38648e65c15c69f4ea15c5392056c226339eacfa | verses in chapter/verse order; words split on whitespace; combining marks and tatweel (ـ) removed; letters in the range ء–ي kept; sequences = words, tokens = letters | 7,030 | 30,004 | 36 |
| japanese-kana-sign | Natsume Sōseki, *Wagahai wa Neko de Aru* (I Am a Cat), Aozora Bunko card 000148 file 789 (ruby edition, Shift-JIS zip), `panel_raw/japanese1.zip`, SHA-256 6545750b89ee2c57f215a65079eeab56ee7c997373b7b86e5b00ae74fe69208f | ruby annotations 《…》 and ｜ removed; only hiragana, katakana and ー kept (kanji dropped, so the token stream is the syllabary/mora stream of the text); sequences = sentences split on 。！？, minimum length 2 | 1,170 | 30,005 | 139 |
| chinese-char-sign | *Lunyu* (Analects), chinese-poetry/chinese-poetry repo (`论语/lunyu.json`), `panel_raw/chinese_lunyu.json`, SHA-256 bc336a3839706377892719db44c48a09794a493190535a42bf1c7d4c4233e96c | paragraphs in order; sentences split on 。！？; tokens = Han characters (U+4E00–U+9FFF); whole text used (below cap) | 1,283 | 15,917 | 1,341 |
| meroitic-sign | Program's pinned Meroitic build, custody `spec105/meroitic.json`, SHA-256 a8f551e5cc5264decbc2c01d7ee924740245ce8cbeca6b4b7f776e88a3920fb7 (matches the Spec 110 record pin a8f551e5…) | entries → lines → word-forms; damage marker "." removed (the Spec 110 registered handling); sequences = word-forms, tokens = transliteration signs. Reproduces the record exactly: 28,734 tokens, 31 types (376 texts → 5,195 word-form sequences) | 5,195 | 28,734 | 31 |

Notes on the sign panel:
- Meroitic is in the panel as a KNOWN system at the script level: the
  script was deciphered (Griffith), so its sign sequences are ground
  truth even though the language is not understood. Its 31 token types
  are the pinned build's ASCII transliteration alphabet; the standard
  transliteration has 23 signs (sources.md §7) — the build splits some
  signs in its ASCII convention. The panel uses the build as pinned.
- Sequence units differ by corpus in the way the material naturally
  segments: word-forms for the alphabetic/abjad/Meroitic members,
  sentences for kana and Chinese (whose word segmentation is not
  mechanically given). This heterogeneity widens dup_rate and
  pos_confined_share bounds; it is disclosed in
  statistics-and-envelopes.md §4 rather than normalized away.
- Cypriot syllabary: no mechanically preparable transliterated corpus
  was obtainable (the known Cypriot-Greek inscription corpus is not
  openly downloadable in machine-readable transliteration). The
  syllabary family is covered by Japanese kana; the Cypriot inventory
  figure (55 signs) is in sources.md S5.

## Word stratum

| Member | Source | Preparation | seqs | tokens N | types V |
|---|---|---|---|---|---|
| latin-word | same custody text as latin-sign | sequences = sentences, tokens = word forms lowercased | 629 | 15,010 | 4,640 |
| english-word | Mary Shelley, *Frankenstein*, Gutenberg #84 via GITenberg (`Frankenstein_84/84.txt`), `panel_raw/english_frankenstein.txt`, SHA-256 63905aed2ed77e597845305ff6730cb4d01851d5f321ce1904d4691685f70514 | boilerplate stripped; sentences split on [.!?]; tokens = [A-Za-zÀ-ÿ]+ lowercased | 621 | 15,027 | 3,226 |
| german-word | Franz Kafka, *Die Verwandlung*, Gutenberg #22367 via GITenberg (`Die-Verwandlung_22367/22367-8.txt`), `panel_raw/german.txt`, SHA-256 fe91c871104780ce5a8fe3e12e79b757f6fb5ffa28ed83d6186e618fb3bf344a | as english-word | 507 | 15,028 | 3,059 |
| meroitic-word | Kovetsky build open inscriptions, `kovetsky-src/data/inscriptions.jsonl`, SHA-256 1e91e3a0c52626482bc4015b597df862e7818602dab48a7e870240ab2e567bc4 (matches Spec 112's pinned source hash 1e91e3a0…) | `open_text` of each inscription (396 open readings; 389 yield clean word sequences); tokens = whitespace-separated forms matching [A-Za-z]+ (forms containing the "." damage marker dropped whole); sequences = inscriptions; whole corpus (below cap) | 389 | 5,517 | 2,402 |

Note on meroitic-word: its type count is high (2,402 types / 5,517
tokens) because Meroitic word forms in the editions carry rich
inflection and many proper names, and the corpus is small. It is a real
known-system measurement and it widens the word envelope (notably
hapax_share and ttr) — the alternative, excluding the program's own
control system from its stratum, would be worse. Filed here so the
coordinator sees the effect.

## Failed fetch attempts (recorded, not used)
- gutenberg.org direct: HTTP 503 (site maintenance) from both the VM
  and tower-compute, 2026-11-28.
- risan/quran-json `dist/` paths and chinese-poetry `json/` paths from
  the repos' older layouts: 404; the current layouts were discovered
  through the GitHub contents API and the successful fetches above are
  the ones used. The 14-byte 404 placeholder files were removed from
  the panel inputs (they remain visible in fetch_log.json).
- Aozora card 000035 file 1569: 404; not used.
Full attempt log: `panel_raw/fetch_log.json`.
