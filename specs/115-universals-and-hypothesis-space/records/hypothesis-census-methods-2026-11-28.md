# Spec 115, Part 2 — Methods note

Filed 2026-11-28 with `census.md`. Short, as commissioned.

## How each instrument's power was assessed

Power statements are never estimated in this census; each is one of three
kinds, and the census cell says which:

1. **A registered number.** Where a spec froze its own power arithmetic, that
   number governs: Spec 102's G-1 (≥40 scored concepts, ≥20 outside the
   twelve) and G-2 (≥80% power at θ = 0.30, d = 0.75, permutation-null 99th
   percentile as bar, 4,000 replicates per cell); Spec 098's 10-nat bar and
   2-nat flexibility penalty; Spec 110's registered token floors (N ≥ 1,000
   for Families A/C/D) and gate scores (G-D 3/5, G-INV 3/5); Spec 112's floors
   (F1 ≥ 0.80; slot match ≥ 90%; precision ≥ 0.80, shuffle ≤ 20%); Spec 113's
   channel preflight floors as filed per channel (including Channel 2's
   Δ ≥ 0.05 + null-p99 scoring floor, set against Spec 109's Indus null).
2. **A filed outcome distribution.** Where an instrument has run, its power
   *as demonstrated* is its outcome spread on the record: Spec 098's
   43 UNDECIDABLE / 21 NOT IDENTIFIABLE / 1 pseudo-held-out discrimination
   over 69 signs with an empty genuine-holdout subset; Spec 109 G1's two
   clause-(i) preflight failures (medians 0.772, 0.737 against 0.80) and its
   mixed scale study; Spec 109 Stage 4's RANKING NULL with its full null
   distribution (max-key1 {0: 888, 1: 3, 2: 107, 4: 1}, p99 = 2 = observed);
   Spec 107 M-2's 2-of-5 scoreable items; Channel 1's refusal at coverage 12
   under its forward floor of 40 despite p = 0.0001 control discrimination.
3. **A corpus-size fact.** Where no instrument is registered, power is stated
   as the corpus fact that bounds any instrument: Eteocypriot's 54 tokens
   against Spec 110's 1,000-token floors; Indus's mean text length 4.2;
   Meroitic's 31-type profile. No power figure is extrapolated from a
   neighbouring corpus.

Corrections of record were applied before any power claim was reused:
Spec 110's A3/A4 are one algebraically linked measurement and A4 is not
mutual information (correction 2026-11-28; Q-I-1); Spec 111's grades are read
only under the bounded meanings and auxiliary-assumption notes of its
correction-and-adjudication record (Q-I-2/3/4, Q-E-2/4, and the two
delegated dispositions closing Round Q); Spec 109 Stage 4's preflight is
cited as qualified at Q-E-1/Q-E-3, never as "met in full"; Spec 112's P-3 is
cited as reference-inventory membership per Q-M-1; Spec 102's G-1 shortfall
uses the Round Q arithmetic (≥21 additional outside concepts), not the
superseded "13 outside" framing.

## Sources read first-hand for this census

In the tower clone `~/.syncyard/worktrees/glossa/spec113-reg-20261128`
(read only; no git run, nothing edited): Spec 110
`records/revision-execution-2026-11-27.md` and
`records/correction-2026-11-28.md`; Spec 111
`records/evaluation-2026-11-27.md` (including §8) and
`records/correction-and-adjudication-2026-11-28.md`; Spec 091
`records/coscientist-sweep-adjudication-2026-11-28-round-q.md` (Q-I-1..4,
Q-E-1..4, Q-M-1..2 and the decided dispositions); Spec 113 `spec.md`,
`records/evidence-inventory-2026-11-28.md`, and the Channel 2/3 and W3
records. From the goal files: `PROGRAM-STATE.md` sections for Specs 098, 102,
107, 109, 112 (and the Spec 110/111/113 landings), and
`hidden_files/obfuscation-precedent-survey-2026-11-27.md` in full. External
scholarly claims appear only as the cited records themselves carry them
(Rilly & de Voogt 2012; Rilly 2010, 2011; Griffith 1911; Steele 2013; Ferrara
2012; Masson 1983; Possehl 2002; Darnell 2004; Roberson 2020; Gaudard 2010;
Beaulieu 1992; Lenzi 2008; and the survey's remaining graded sources) — no
external claim rests on this census's own reading of the primary literature,
and none rests on memory.

## The census's own limit

The census enumerates possibility classes and maps which instruments could
ever discriminate them, at what power, on what data. It runs no test, scores
no candidate, and supplies no evidence for or against any class beyond
reporting, at filed scope, what the instruments of record have already filed.
A class marked TESTABLE NOW is a claim about an instrument, not about the
class's truth; a class marked NOT TESTABLE is a claim about the surviving
record, not about the class's falsity. Where the census and a filed record
differ in wording, the filed record governs.

---

## Round S dated note — sequential statistics are a single evidence family (2026-11-29)

Appended 2026-11-29 under the Round S adjudication
(`specs/091-anchor-comparison-integrity/records/coscientist-sweep-adjudication-2026-11-29-round-s.md`,
finding S-RT-U7). The methods note stands unedited.
Sequential statistics computed across Specs 110 and 115
over the same corpora are a **single evidence family**,
not independent confirmations of one another: the two
instruments share corpora, derivations, and in part
machinery lineage, so a result under one instrument and
a result under the other may not be cited as two
independent witnesses. The same sentence is appended to
the universals layer record in this landing.

**AI disclosure:** appended by an AI agent (Muse, via
Muse) at the direction of Tristen Pierson, 2026-11-29.
