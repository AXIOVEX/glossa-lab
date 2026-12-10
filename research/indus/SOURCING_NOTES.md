# Sourcing notes — archaic Kannada cognate column

This revision replaces the earlier draft with a **conservative, source-checked subset**
and records, per row, where each Kannada form is attested.

## What changed from the previous version
- Dropped the ~236 LOW-confidence rows (including the `kur`-default fillers). Kept the
  **HIGH + MEDIUM** readings only → 161 rows.
- Split every row into **`LEXICAL`** (a real Kannada word proposed as a cognate) vs
  **`SIGN-VALUE`** (a syllabic/grammatical phonetic value used in rebus; *not* an
  independent lexical cognate). Only `LEXICAL` rows carry dictionary citations.
- Added two citation columns, filled **only where positively verified** (blank, never
  guessed, otherwise).

## Citation policy
- **Kittel** (Ferdinand Kittel, *A Kannada–English Dictionary*, 1894) is the **primary
  attestation** for each Kannada form. Pages were confirmed by exact-headword lookup on
  the DSAL digital Kittel. Where the 1894 headword uses older orthography (e.g. `ಒನ್ದు`
  for `ಒಂದು`, `ಏೞ್` for `ಏಳ್`, `ಬಿಲ್ಲು` for `ಬಿಲ್`) the `s.v.` form shown is Kittel's.
  Coverage: **104 / 116** lexical rows.
- **DEDR** (Burrow & Emeneau, *A Dravidian Etymological Dictionary*, 2nd ed. 1984) is
  used only as **comparative confirmation of antiquity**, and a number is given **only
  where the entry was read on live DSAL and its Kannada cognate + sense matched**.
  Coverage: **53 / 116** lexical rows (31 distinct entries).

## Correction of inherited DEDR numbers
The DEDR numbers carried over from the upstream `anchor_table.csv` were re-checked against
DSAL and several did **not** resolve to the cited entry; they have been **discarded** rather
than propagated. Examples found on DSAL:

| Form | Previously cited | Correct DEDR (DSAL) |
|------|------------------|---------------------|
| `pul` grass | 4336 | **4300** |
| `vēṅkai` tiger | 5500 | **5521** |
| `mūkku` nose | 5009 | **5024** |
| `vāy` mouth | 5243 | **5352** |
| `mīṉ` fish/star | 4839 | **4885** |
| `mā` beast | 4751 | **4780** (and 4786 'great') |

## A note on DEDR indexing
DEDR headwords are indexed on the **Tamil** reflex, so Kannada-divergent forms
(e.g. `ಬಿಲ್`/Ta. *vil*, `ಆನೆ`/Ta. *yāṉai*, `ಮನೆ`/Ta. *maṉai*) are only locatable via the
Tamil cognate. Those were filled only when the cognate set was positively confirmed;
otherwise the Kittel attestation stands alone. For proto-Dravidian reconstructions beyond
DEDR's scope, cf. Bh. Krishnamurti, *The Dravidian Languages* (Cambridge, 2003).

## Sources
- DSAL digital Kittel: https://dsal.uchicago.edu/dictionaries/kittel/
- DSAL digital DEDR (Burrow & Emeneau): https://dsal.uchicago.edu/dictionaries/burrow/
