# Spec 116 — Registration (2026-11-30)

This record files the registration of Spec 116, Eteocypriot
Generation Attack: a hypothesis census extension, an Iron Age
Cyprus context assembly, a brute-force generator over the
admissible families, and a conformance preflight that runs
before any real-corpus output is scoreable. It registers the
study and executes no search. No standing, verdict, anchor, or
tally in any program is moved by this registration.

## 1. The commission

The owner, Tristen Pierson, commissioned this study in the
Glossa-Lab chat on 2026-11-30 (12:03 ET): a brute-force attempt
on Eteocypriot decipherment, assuming it could be a coded
language for obfuscation or something else, with a full context
assembly across all variables — time period, DNA, people
movement, architecture, politics, culture, wars, government,
laws, religion, agriculture, nomadic vs settled — preflight
first. In the same exchange the owner argued that the
2026-11-27 obfuscation precedent survey covers the attested and
recognized record only, so destruction and mis-recognition
biases make absence of precedent a prior, not a closure; the
program conceded the point in the chat and files it in the
census extension (Part A) as the commission's epistemic basis.

The registration sits under the owner's discovery governance
of 2026-11-27 (programs exist to solve; generation and
adjudication stay separate; every generator passes a
conformance preflight on known ground truth before its
undeciphered output is scoreable; ranked candidates are never
proclaimed results; kill-criterion discipline — revise the
search design, never the bar; the governance is core to VEXA)
and his focus rulings of 2026-11-28 (Meroitic the sole active
front; Eteocypriot reopened as a parallel secondary front).
This study is Eteocypriot-front work under the reopening; it
touches no Meroitic or Indus surface.

## 2. What is registered

- The objective and design (spec.md §§1–10): a measured,
  per-family identifiability bound at the frozen corpus's
  exact size, and licensed candidates where a family earns
  them. A decipherment is not an output of this study under
  any outcome.
- Part A, the census extension
  (`records/hypothesis-census-extension-2026-11-30.md`):
  families F1 PLAIN-UNKNOWN, F2 PLAIN-KNOWN, F3 CIPHER (five
  scheme classes; subtype 3M registered as not executable at
  one stratum), F4 MIS-CATEGORIZATION (FRM, MIX, NOT), F5
  SUBSTRATE (registered; not executable, §4 below), each with
  predictions, kill evidence, and a bounded parameter space,
  extending Spec 115 Part 2's Eteocypriot census without
  replacing it.
- Part B, the context assembly
  (`records/context-assembly-2026-11-30.md`): constraint and
  priors only, on the Spec 113 constraint-channel model. It
  fixes admissibility; it supplies and scores nothing.
- Part C, the generator (spec.md §5): the fit functions, the
  closed convention set {ID, D1, D2}, the closed scheme set
  {SUB, TRN(a), TRN(b), NUL, HOM, SUB+TRN}, the F1/F4
  statistics, the search budget (20,000 proposals × 8
  restarts, geometric schedule T 2.0 → 0.05), the penalty
  (2 nats per free choice), the smoothing (add-0.1), and the
  provenance every candidate carries.
- Part D, the conformance preflight (spec.md §6): construction
  of the Greek pool and of every control kind, the
  cross-family guard, R = 20 replicates per cell, and the
  three frozen bars — identification ≥ 18/20, median recovery
  ≥ 0.80, strict separation (minimum true-replicate fit above
  maximum false-positive fit) — with the symmetric forms for
  F4-MIX and F4-NOT as spec.md §6.5 states them.
- Part E (spec.md §7): real-corpus runs only for licensed
  families; candidates filed as candidates; the ICS 196
  anchor diagnostic reported, never scored.

## 3. Pins

- Frozen corpus source:
  `specs/096-eteocypriot-program/corpus/corpus.json`, SHA-256
  `2954283d6250803d25c98679174e2e534cb7a2c11e57b10711f9873198d23597`.
  Derivation per spec.md §2 (Spec 110's), measured at this
  registration: 11 sequences, lengths
  [2, 3, 5, 4, 3, 6, 10, 7, 7, 2, 5], 54 tokens, 32 types.
  The 11 sequences are ICS 196's 11 segments; the Androkles
  sides and the sealed ICS 194/195 and ICS 193 material
  contribute no segment under the derivation, and ICS 217
  (stratum `control-greek-syllabic`) is the Greek control
  inscription, not corpus.
- IG XV 1 harvest (custody
  `glossa-custody/spec109/cypro-minoan-comparanda-2026-11-28/`):
  index `ig-xv-1-bbaw-dse/harvest-index.csv`, SHA-256
  `ffe657af3047acaccc72492182bec1df17e3673652019debb1d45ea765aa9326`
  (594 lines: header + 593 entries; entry IG XV 1, 150 is
  malformed at source and is excluded by the cleaning rule if
  its edition text yields no kept word, and counted either
  way). Custody note SHA-256
  `26d54c2cd46b25bfb249388931d5456119c0ee1468de8b37c056d88b6465b0d6`.
- Sign lists (same custody assembly):
  `derived-sign-list-cypriot-U10800.csv`, SHA-256
  `914761d3f569efb52f990c26ef4dcb75b6c676c7f33c535fce27a3ad5e3045f0`
  (55 signs; the pool inventory and the transliteration value
  set derive from its Unicode names, CYPRIOT SYLLABLE X → the
  value spelled by X in lower case);
  `derived-sign-list-cypro-minoan-U12F90.csv`, SHA-256
  `1afcc6f81e09ce7a566ca398dcaa56729cd2a1ad3e0ff2477eb1d6bb02a435df`
  (99 signs; filed for F5's record — no correspondence table
  is derived from the two lists, per §4).
- spec.md as registered: SHA-256
  `14cc915160ed765ddbc1c80252c011ea7894937a8246729b6537cb371263a4ee`.

## 3a. Preparation measurement (pool feasibility)

In preparation, and before this registration was finalized,
the §6.2 pool construction was measured against the custody
harvest (a feasibility probe only: no fit, no search, and no
verdict of this study derives from it). Under the registered
cleaning the harvest yields, before the ICS 217 excerpt is
added: 474 entries used, 25 excluded as Eteocypriot-titled,
1 malformed at source (IG XV 1, 150), 880 words, 2,258 tokens,
54 of 55 values attested. The measurement also corrected the
verification's form: a first-draft lexical diagnostic set
(`te-o-i`, `a-ne-te-ke`, `a-po-lo-ni`, each ≥ 3) fails on this
fascicle — those forms occur 1, 1, and 0 times — not because
the pool is not Greek (the king-word genitive `pa-si-le-wo-se`
occurs 15 times) but because fascicle 1 (Amathus, Kourion,
Marion) is fragment- and name-driven and its common function
words are rare. The registered verification is therefore
morphological (spec.md §6.2): token and attestation floors,
the king-word genitive, and the -wo-se genitive signature
(measured: 17 distinct whole words, 45 tokens). The probe
scripts were scratch (/tmp on the execution host) and are not
study records; the execution landing re-derives every figure
under the harness and files them as its own.

## 4. Determinations made at registration

- **Executable language set: Ancient Greek (Cypriot dialect),
  alone.** It is the one admissible language with a pinned,
  machine-usable syllabic training corpus in custody (the
  §3 harvest). The context assembly's determination table
  grades the other candidates for presence and admissibility,
  and its grades stand as filed: Phoenician — admissible,
  NOT EXECUTABLE (present at Kition from the 9th c. BC, but
  written in its own alphabet and no pinned corpus in
  custody); a Cypro-Minoan-descended substrate language and
  an otherwise unknown language — admissible, NOT EXECUTABLE
  (no training corpus can be built; they are carried by F5
  and F1 respectively); an Anatolian language, Egyptian, and
  Hurrian — NOT ADMISSIBLE and not executable (no attested
  presence of the language on Cyprus in the period, on the
  assembly's retrieved record). Every non-executable or
  inadmissible language produces no output under this
  commission. These are determinations on the retrieved
  evidence, not judgments about what was spoken in every
  Cypriot household.
- **F5 SUBSTRATE: registered, not executed.** Its
  distinguishing prior needs a pinned Cypro-Minoan ↔ Cypriot
  correspondence table; none exists in custody and none can be
  derived mechanically (Cypro-Minoan values are unattested).
  Its cells close NOT EXECUTED — NO PINNED PRIOR at the
  harness build. Building the table is a scholarly act for a
  future registration, named in the census extension as the
  datum that makes F5 executable.
- **F3 subtype 3M (bounded-register cipher): registered, not
  executed.** The frozen corpus has one stratum; no register
  contrast exists to search. Recorded in the census extension.
- **D1 on the real corpus: not applicable.** The corpus record
  carries no word boundaries; D1 cells run in the preflight
  (whose controls carry boundaries) and D1 files no Part E
  candidate. Recorded in spec.md §5.2.

## 5. Cell table and seeds

Cells (c is the seed block index). Control-generation seed for
cell c, replicate r (r = 0..19): **116001 + 1000·c + r**. The
search RNG seed for any preflight run over a control corpus is
that corpus's generation seed + 700000. Part E search seeds:
**116901 + j**, j = 0..9, one per seed-run over the real
corpus, per licensed family.

| c | cell | true controls | statistic |
|---|------|------------------------------|-----------|
| 1 | F1 | isolate-generator corpora | boundary F1; DL gain |
| 2 | F2-ID | Greek windows, identity | penalized LM fit |
| 3 | F2-D1 | Greek windows under D1 | penalized LM fit |
| 4 | F2-D2 | Greek windows under D2 | penalized LM fit |
| 5 | F3-SUB | Greek windows under SUB | penalized LM fit |
| 6 | F3-TRN(a) | Greek windows, reversed | penalized LM fit |
| 7 | F3-TRN(b) | Greek windows, position-permuted | penalized LM fit |
| 8 | F3-NUL | Greek windows with nulls inserted | penalized LM fit |
| 9 | F3-HOM | Greek windows, homophone-split | penalized LM fit |
| 10 | F3-SUB+TRN | Greek windows, SUB ∘ reversal | penalized LM fit |
| 11 | F4-FRM | formula-generator corpora | DL ratio |
| 12 | F4-MIX | mixed Greek/isolate corpora | attribution |
| 13 | F4-NOT | Greek windows, 2 tally sequences | flagged set |

False-positive controls per cell: 20 (10 iid pool-unigram
corpora, 10 global permutations of true windows), same seed
formula with r = 20..39. Guard runs: the F2/F3/F4 searches over
the cell-1 isolate corpora, search seed as above. F4-FRM's
false-positive set is as spec.md §6.5 provides (Greek windows
serve as its prose controls in place of 10 of the 20, namely
the 10 permutation corpora are replaced by 10 unmodified Greek
windows; the iid corpora stand) — the separation statistic is
then computed against that set, and the execution record
states the composition on its face.

## 6. Execution order

1. This registration and the claims cascade; Parts A and B
   filed in the registration landing.
2. Harness build in a follow-up worktree off the merged
   registration; pool construction and its §6.2 verification
   (a stop condition, KC-1); preflight execution with
   timestamped progress (progress lines at least every 60 s
   naming cells completed of cells total); per-cell verdicts
   filed from the raw outputs with payload exit codes.
3. Part E for licensed families, or the closure record if
   none is licensed (KC-2).
4. PROGRAM-STATE updated at each landing.

## 7. Terms of this filing

No search has run. No candidate exists. The bars of spec.md
§6.5 are frozen by this record: any change to a bar, a scheme
class, the convention set, the pool rule, or the seed formula
after this filing is an amendment with its own record, and
work executed under an unregistered design voids C116-1.
Nothing in this registration states or implies that any family
will pass, that the corpus is or is not any family's object,
or that a decipherment is near. The study's success condition
is a measured bound, honestly filed, whichever way it falls.

*Filed 2026-11-30. This record was executed by an AI agent
(Muse, via Muse) at the direction of Tristen Pierson,
per constitution sec. VI.*
