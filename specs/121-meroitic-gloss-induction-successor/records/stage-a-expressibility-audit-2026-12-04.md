# Spec 121 — Stage A expressibility audit (2026-12-04)

**Kind:** adjudication record; Stage A of the successor
gloss-induction design (forward plan Phase 2 item 3;
gap RT-M3). Executed 2026-12-04 on tower-compute under
the owner's commission of 2026-12-04 23:42 ET. This
audit scores nothing, ranks nothing, and generates no
candidate reading for any anchor. It measures whether
the correct answer for each of the 40 gold anchors is
present in the lawfully sourced candidate supply that
exists today.

**Landing choice, stated.** Stage A is filed as its
own records landing, the first landing under this
spec's directory, before the successor registration
lands as a separate PR. Reason: the registration's
thresholds and eligible population are derived from
this audit's numbers, so the audit must stand on main
as a citable record before the registration that
consumes it; the repo's convention of dated records
landings under a spec's `records/` (Spec 117 execution
landing, Spec 096 amendment landing) is the form
followed.

## 1. Method — what "supply today" means, per channel

The adjudicator is this pass. Adjudication-side sources
(the gold lexicon's apparatus, the gold-inventory
freeze of 2026-12-04) supply labels only; under the
successor design's source-quarantine rule they are
quarantined from generation for every target they
state (see the direct-lookup flag, §4).

- **CL — comparative lexical.** Present iff the filed
  comparanda of record (`comparanda.json`, Spec 113
  Channel 1 assembly, the ASJP-frame pools Spec 118's
  preflight consumed; R1 pool = OLD_NUBIAN, NOBIIN,
  DONGOLESE_NUBIAN, KUNUZ_NUBIAN, MEIDOB_NUBIAN, NARA;
  R2 pool = COPTIC, LATE_EGYPTIAN, MIDDLE_EGYPTIAN,
  AKKADIAN, BIBLICAL_HEBREW, AMHARIC, HAUSA) contain at
  least one form for the anchor's concept. Measured
  mechanically on tower-compute from the filed file.
- **CT — contact linguistic.** Present iff an attested
  contact-language equation for the anchor (an Egyptian
  or Demotic etymon, per the apparatus) is seekable in
  the Egyptian comparison corpus in custody (TLA
  Earlier/Late Egyptian and Demotic, AES; CC BY-SA;
  29,762 TLA + 26,473 AES sentence records, lemmatised).
  Greek-only equations (Hesychius, Greek transcriptions)
  are marked absent: no Greek corpus is in custody.
  A substring probe over the TLA Late Egyptian and
  Demotic sentence files was run as a check; its counts
  are reported where the transliteration is ASCII-safe
  (nfr, nbw, mrw, ntr, jmn) and are not treated as
  evidence of absence where TLA transliteration uses
  Unicode signs the probe cannot match (3st, Wsir,
  hm-ntr, wpwtj, mr-msa, ss) — for those, presence rests
  on the corpus's lemmatised coverage of the lexeme
  class, and lemma-level verification is registered as
  part of RT-M4 pool construction, not assumed here.
- **PR — prosopographic.** Present iff the held corpus
  and apparatus identify the anchor in named-person,
  genealogy, or office material today: the anchor's
  form is attested in the held corpus (probe below)
  and its apparatus names identifiable individuals,
  genealogies, or office-holders.
- **AR — archaeological.** Present iff the anchor's
  form is attested in the held corpus in context-bearing
  material (offering tables, temple inscriptions and
  graffiti, proskynema, labels, provenance equations)
  named in its apparatus.
- **ST — structural.** Present iff the anchor's form is
  attested in the held corpus inside a recurrent
  construction (formula, filiation, relationship,
  invocation, title-sequence, epithet) that the held
  corpus itself supplies today. An anchor whose stem
  is not separable in the corpus (l-, caution C-6)
  is absent however strong its other channels are.

**Attestation probe.** Token counts over the held
corpus of record (`inscriptions.jsonl`, 652 rows, 368
distinct texts; tokenisation `[\s.]+`, exact token or
form-plus-hyphenated-suffix match, lexicon forms and
variants, case-folded), run on tower-compute
2026-12-04. Known probe limits, carried on the face:
prefix inflation for short forms (ant, at counts
include compounds and, for at, ato-initial tokens);
zero returns for tedḫe, mẖe, kisri, kdite, mkdi are
probe results under the lexicon's transcription —
the apparatus states corpus presence for tedḫe
(filiation clauses) and kisri (one repeated text),
so those five zeros are recorded as "not demonstrated
by the probe", and the affected channels are marked
absent for today because no separable supply was
demonstrated, with the artefact named. That is the
conservative direction: it can only lower coverage.

## 2. Per-anchor results

Channels: P = present in today's supply, – = absent.
Att = probe tokens / distinct texts. CL forms =
true-concept forms in R1 / R2 pools. DL = direct-
lookup flag (§4): Y for every anchor.

| # | Form | Gloss | CL | CT | PR | AR | ST | Att | CL forms | CT etymon / note |
|---|------|-------|----|----|----|----|----|-----|----------|------------------|
| 1 | abr | man | P | – | – | – | P | 7/5 | 2/3 | — |
| 2 | kdi | woman | P | – | – | – | P | 18/16 | 2/2 | Greek kandē only; no Greek corpus in custody |
| 3 | ato | water | P | – | – | P | P | 196/182 | 8/8 | Greek Asta- only |
| 4 | ked | kill, slay | P | – | – | – | P | 1/1 | 2/2 | — |
| 5 | l- | give | P | – | – | – | – | 109/87* | 3/3 | *token l is the article (C-6); ST absent |
| 6 | mlo | good | P | P | – | – | P | 74/57 | 2/3 | Egyptian nfr ideogram equation; probe 827 lines |
| 7 | st | foot, feet | P | – | – | P | P | 16/13 | 2/3 | — |
| 8 | qo | this | P | – | – | – | P | 111/96 | 2/3 | — |
| 9 | wos | Isis | – | P | – | P | P | 203/175 | — | Egyptian 3st (probe Unicode-limited) |
| 10 | sorey | Osiris | – | P | – | – | P | 185/166 | — | Egyptian Wsir (probe Unicode-limited) |
| 11 | amni | Amun | – | P | P | P | – | 28/25 | — | Egyptian Jmn; probe 8 lines |
| 12 | amnpte | Amun of Napata | – | P | – | P | – | 33/23 | — | Egyptian Jmn-Npt (C-7 cluster with amni) |
| 13 | apedemk | Apedemak | – | – | – | P | – | 5/3 | — | no Egyptian etymon stated; CL etymology is lexicon-stated only, not in filed pools |
| 14 | qore | ruler, king | – | – | P | – | P | 35/29 | — | titulature equivalence, no lexical etymon |
| 15 | ktke | queen-mother | – | P | P | – | – | 3/3 | — | Egyptian kntky rendering |
| 16 | pqr | prince | – | – | P | – | P | 14/14 | — | — |
| 17 | ant | priest, prophet | – | P | P | – | – | 391/200* | — | Egyptian hm-ntr loan (probe Unicode-limited; *prefix-inflated) |
| 18 | apote | envoy | – | P | P | – | – | 10/10 | — | Egyptian wpwtj loan (probe Unicode-limited) |
| 19 | pelmos | general | – | P | P | – | – | 14/10 | — | Egyptian p3-mr-msa loan (probe Unicode-limited) |
| 20 | ssor | scribe | – | P | P | – | – | 12/12 | — | Egyptian ss loan (probe Unicode-limited) |
| 21 | bedewe | Meroe | – | P | – | P | – | 2/2 | — | Egyptian Mrw.t; probe 27 lines |
| 22 | tolkte | Naga | – | – | – | P | – | 4/4 | — | provenance equation at Naga itself |
| 23 | qoreti | Qurta | – | – | – | P | – | 1/1 | — | Greek transcription only for CT; AR provenance present |
| 24 | kdite | sister | – | – | – | – | – | 0/0 | — | CL cognates lexicon-stated only (Proto-Nubian *kedidi, Proto-Nara *kadete), not in filed pools; probe zero |
| 25 | ste | mother (tutor) | – | – | P | – | P | 7/5 | — | C-3: tutorship reading carried |
| 26 | wide | brother | – | – | P | – | P | 56/49 | — | — |
| 27 | sem | wife | – | – | P | – | P | 16/13 | — | — |
| 28 | mte | child | – | P | P | – | P | 17/14 | — | Egyptian child determinative in Napatan names; C-1 descriptor rival carried |
| 29 | yetmde | relative | – | – | P | – | P | 31/18 | — | C-2: exact degree debated |
| 30 | at | bread | – | – | – | P | P | 363/196* | — | *prefix-inflated (ato-initial tokens) |
| 31 | asr | meat, animal | – | – | – | P | – | 12/11 | — | — |
| 32 | nbr | gold | – | P | – | P | – | 1/1 | — | Egyptian nbw loan; probe 20 lines; thin supply (1 text) |
| 33 | mk | god, deity | – | P | – | – | P | 12/11 | — | Egyptian ntr flag-sign equation; probe 140 lines |
| 34 | mkdi | goddess | – | – | – | – | – | 0/0 | — | compositional only (mk + kdi); no separable supply demonstrated |
| 35 | tedḫe | born of (mother) | – | – | – | – | – | 0/0 | — | probe zero (transcription artefact named in §1); apparatus states filiation presence, not demonstrated separably today |
| 36 | terike | begotten by (father) | – | – | P | – | P | 28/27 | — | — |
| 37 | tewiseti | adoration | – | P | – | P | P | 6/6 | — | Demotic loan; proskynema openings |
| 38 | lẖ | great, elder | – | – | – | – | P | 13/13 | — | epithet constructions only |
| 39 | mẖe | abundant, plenty | – | – | – | – | – | 0/0 | — | probe zero (transcription artefact named in §1); benediction-only distribution not demonstrated separably today |
| 40 | kisri | Caesar | – | – | – | – | – | 0/0 | — | Greek Kaisar transcription; no Greek corpus in custody; probe zero (C-5) |

All 40 rows carry DL = Y (§4).

## 3. Measured coverage C, against the in-principle map

| Channel | In-principle (freeze §5) | Measured today | Delta and its reason |
|---------|--------------------------|---------------|----------------------|
| CL | 10 | **8** | kdite and apedemk rest on etymologies stated inside the lexicon entries; the filed ASJP pools never contained them |
| CT | 21 | **14** | 7 in-principle marks have no seekable equation in custody: kdi, ato (Greek-only routes), qore, pqr (no lexical etymon), apedemk (no etymon stated), qoreti, kisri (Greek transcriptions; no Greek corpus in custody) |
| PR | 17 | **14** | kdite, tedḫe, kisri: no separable attested supply demonstrated by the probe today |
| AR | 13 | **13** | all 13 present; nbr and qoreti are single-text thin |
| ST | 26 | **21** | l- not separable (C-6); kdite, mkdi, tedḫe, mẖe not demonstrated separably by the probe |
| **Marks total** | **87** | **70** | |
| **Anchors with ≥1 channel** | 40 | **35** | kdite, mkdi, tedḫe, mẖe, kisri have no channel present today |

**Pool ambiguity.** CL: each pool ranks 100 concepts;
the true concept carries only 2–8 forms per pool
(ato 8/8 is the richest; the other seven anchors
2–3 forms), so a CL recovery competes against 99
rival concepts per pool. CT: the etymon is a single
equation per anchor, but the etymon's own corpus
spread is the ambiguity — nfr matches 827 TLA lines,
ntr 140, mrw 27, nbw 20, jmn 8 (probe counts,
ASCII-safe forms only). PR/AR/ST: ambiguity is the
attestation spread in the table (a form in 175–200
texts is formula-carried and weakly discriminating;
a form in 1–3 texts is thin supply, not low
ambiguity to celebrate).

## 4. Direct-lookup flag

**40 of 40 anchors are direct-lookup flagged.** The
gold lexicon of record states every anchor's meaning
outright; it is therefore quarantined from generation
for all 40 targets under the successor design's
source-quarantine rule, and no induction benchmark
may use it (or any source stating a target's meaning)
as candidate supply for that target. The flag records
a property of the benchmark, not a defect in the
lexicon: the lexicon remains the adjudication label
source of record.

## 5. The Rilly & de Voogt 2012 appendix (design source only)

The appendix lexicon in Spec 102 custody is a design
source only under OD-14 terms and was not used as
supply anywhere in this audit. Labelled implication
for future pool construction (RT-M4): its presence in
custody means the wider Nubian/Nara and contact pool
construction has a lawful design bibliography in hand
— which comparanda to seek, per anchor — without any
redistribution; pools built under RT-M4 must be
assembled from the underlying lawful sources, not
extracted from the appendix.

## 6. What Stage A does not do

Stage A scores nothing, generates no candidate
reading, and moves no standing. Stage B (the blind
recovery benchmark) is not executed by this record;
it runs later, only under the landed Spec 121
registration, over the eligible population this audit
measures (35 anchors with at least one channel
present; per-channel subsets CL 8, CT 14, PR 14,
AR 13, ST 21), and only for channels whose pools are
built and frozen by then.

**AI disclosure:** executed by an AI agent (Muse, via
Muse) at the direction of Tristen Pierson, per
constitution sec. VI.
