# Spec 116 — Execution Record (2026-11-30)

Execution of the registered design (spec.md §§1–10, registration record
records/registration-2026-11-30.md) in the worktree
`~/.syncyard/worktrees/glossa/spec116-exec-20261130` on tower-compute,
branch `spec-116-execution` off origin/main at `6fe7f1c2`, under the
owner's per-instance go-ahead naming that worktree (Glossa-Lab chat,
2026-11-30, ~13:05 ET). The execution-risk flag did not re-trip under the
named clearance. Environment: Python 3.12.3, tower-compute (32 cores;
the preflight ran 16 workers alongside another program's job). No design
change was made: bars, scheme classes, languages, pool rules, seeds and
budgets are exactly as registered. The frozen corpus and frozen
transcription stand; the IG XV 1,7 divergence remains HELD and was not
adopted, used, or scored anywhere in this execution.

## 1. Pool verification (KC-1) — PASS; the stop condition does not fire

The harness (harness/s116.py, `build_pool` / `verify_pool`) implements
the §6.2 cleaning exactly as written: plain itertext of each harvest
entry's edition div, no element exclusions. Derived figures, filed at
records/execution-outputs-2026-11-30/pool.json:

- 593 harvest entries total; 25 excluded as Eteocypriot-titled; 1
  malformed at source; 470 used; 97 used entries yielded no kept word;
  598 words dropped whole.
- Harvest stream: 809 words, 2,065 tokens. ICS 217 Greek excerpt: 16
  words, 66 tokens. Pool: 825 words, 2,131 tokens.
- Syllabary values attested: 54 of 55. King-word `pa-si-le-wo-se` as a
  whole word: 14 occurrences. Genitive signature: 17 distinct whole
  words ending in (wo, se): 42 tokens.
- Pool SHA-256: cbb2bcbd0e65f0327e380603ae53bc40a915815f2a73f36d234e53c8cf648f22.

All four verification clauses pass with margin (2,131 ≥ 1,500;
54 ≥ 50; 14 ≥ 3; 17 ≥ 8). KC-1 does not fire.

Delta against the registration §3a preparation measurement, stated as
§3a itself anticipates ("the execution landing re-derives every figure
under the harness and files them as its own"): the scratch probe
reported 474 entries used, 880 words, 2,258 tokens, king-word 15,
genitive signature 45 tokens. An extensive variant search during
execution (itertext variants, `<hi>`-skip, dot handling, line-break-
aware extraction, apparatus inclusion) reproduced none of the probe's
six figures jointly. The harness follows the registered cleaning text
exactly; the probe's scripts were scratch and are not study records.
The delta changes no verification outcome: the pool passes under both
derivations.

## 2. Harness, operationalizations, and repairs

Harness files (SHA-256 at execution):

- s116.py — 0306262aa42fcc7c4c1b46904ad20b89896b4de70f8c2f86bf68a547a85d80de
- run_pool.py — 1a5c8e1cb203ce2962753ba916d80193e37d5897a05da2020284fc3063274a02
- run_preflight.py — f589314db18030c621462c93aca3ba216462c397869c3c8a381ab86f33269323
- run_verdicts.py — 3d28b74d6c39e422bce1bbed4223783d15c330154157e0549f211145396cec81
- run_parte.py — 05238f6ef0f8e561033ddf7d0698d533b403f147eb493faf36925ed81751e53b

Operationalizations the registration leaves open, fixed in the harness
before the preflight ran and filed here: one generation RNG
`random.Random(gen_seed)` per control with draws in a fixed documented
order per cell; one search RNG `random.Random(gen_seed + 700000)` per
(cell, control) consumed across the family's schemes in the registered
order [ID, D1, D2] / [SUB, TRN-A, TRN-B, NUL, HOM, SUB+TRN]; restart 0
of each annealer starts from the identity/empty state, restarts 1–7
random; ties for the top candidate broken by scheme order; the scoring
LM is trained on the pool stream with the control window's span removed
(bigrams never cross the cut), V = the 54 attested inventory values for
smoothing, non-inventory signs (`[sa]`, `?`) at the smoothing floor and
fixed points under all schemes; SUB permutations act on the full pool
inventory; D1 controls are drawn by extending the window span
word-by-word until 54 post-deletion survivors (boundaries recorded in
enciphered coordinates); false-positive replicates are replicates
20–39 of each cell with generation seed `gen_seed(cell, rep)` (iid for
20–29, global permutation of the paired true replicate for 30–39, with
the registered exceptions: cell 11's permutation half replaced by
unmodified Greek windows; cells 12/13 use 20 unmodified Greek windows,
stated on their verdicts' face); the MIX/NOT cells' admission and guard
forms are the filed operationalizations in run_verdicts.py; the F1
description-length statistic and the FRM template statistic are as
implemented in s116.py (`_f1_stats`, `_frm_eval`) under the registered
definitions.

Four harness repairs were made during execution. None changes a
registered bar, scheme class, language, pool rule, seed, or budget;
each is a defect repair in machinery the registration leaves to the
harness, and each was in place before the units it affects produced any
output:

- R1 (isolate generator): the inventory of 8 stems and 4 endings is
  redrawn until every length in the frozen length vector is realizable
  as stem+ending or stem+stem+ending. Without the guard, the registered
  composition loop never terminates for the substantial minority of
  draws whose stem/ending lengths cannot sum to some required length
  (length 2, for example, needs a length-1 stem and a length-1 ending).
  The registered distributions are unchanged; only inventories that
  cannot produce a corpus of the frozen shape at all are excluded.
- R2 (formula generator): the same guard for the 3-template inventory
  (every length realizable by some template with some filler choice);
  without it the instantiation loop never terminates for the majority
  of draws.
- R3 (decode accuracy): a cross-scheme candidate on a NUL control takes
  the filed alignment form (1 − Levenshtein/len(true)) against the
  control's true token stream. Without the branch, accuracy computation
  for such candidates demanded a segment-structured truth the NUL cell
  does not carry and raised KeyError.
- R4 (MIX screen): a sign absent from the pool stream (an isolate
  control may use the one pool-unattested syllabary value) takes the
  add-α floor of the registered background unigram model instead of
  raising KeyError.

First preflight run (for the record): 511 of 540 units completed, 29
errors, all from the R3/R4 defects (all 20 cell-8 true replicates; 5
cell-12 true replicates; 4 guard replicates). That run's outputs were
discarded in full; its progress log, error file, and summary are
preserved as preflight-progress-run1-failed.log,
preflight-errors-run1.json, and preflight-summary-run1-failed.json.
After R3/R4 the preflight was re-run entire.

## 3. Preflight run — payload verdict

540 of 540 units, 0 errors, 459 s wall, payload exit code 0 (driver
returns 0 only on a complete, error-free census; the summary at
preflight-summary.json records units_done 540, errors 0). Progress was
logged at least every 60 s naming cells completed of 13
(preflight-progress.log). Raw outputs: cell-01.json … cell-13.json and
guard.json in records/execution-outputs-2026-11-30/.

## 4. Per-cell verdicts against the frozen bars (spec.md §6.5)

Bars per cell: identification ≥ 18/20; median recovery ≥ 0.80 (cell 13:
the bar applies to the mean score); strict separation: minimum
true-replicate fit (or statistic) strictly greater than the maximum
false-positive fit (cells 12/13: the registered symmetric forms).

| Cell | Family–scheme | Ident. | Recovery | Separation | Verdict |
|---|---|---|---|---|---|
| 1 | F1 segmentation | 20/20 | 0.9394 (median boundary F1) | min true −25.5797 > max FP −47.7202 (margin +22.1405) | PASS |
| 2 | F2-ID | 16/20 | 1.0000 | −223.1734 vs −212.5094 (margin −10.6640) | FAIL |
| 3 | F2-D1 | 4/20 | 0.9316 | −216.9059 vs −220.8729 (margin +3.9670) | FAIL (identification) |
| 4 | F2-D2 | 7/20 | 1.0000 | −224.6617 vs −208.5941 (margin −16.0676) | FAIL |
| 5 | F3-SUB | 1/20 | 0.0556 | −230.3370 vs −159.5904 (margin −70.7466) | FAIL |
| 6 | F3-TRN(a) | 13/20 | 1.0000 | −210.4746 vs −148.8763 (margin −61.5983) | FAIL |
| 7 | F3-TRN(b) | 0/20 | 0.4259 | −218.8718 vs −168.7694 (margin −50.1024) | FAIL |
| 8 | F3-NUL | 20/20 | 1.0000 | −200.2714 vs −167.6806 (margin −32.5908) | FAIL (separation only) |
| 9 | F3-HOM | 4/20 | 0.8055 | −201.8018 vs −168.0344 (margin −33.7674) | FAIL |
| 10 | F3-SUB+TRN | 0/20 | 0.0741 | −233.8367 vs −185.2522 (margin −48.5845) | FAIL |
| 11 | F4-FRM | 20/20 | 0.9036 (median slot F1) | min true statistic −1.0793 vs max FP −1.0622 (margin −0.0171) | FAIL (separation only, by 0.0171) |
| 12 | F4-MIX | 16/20 | 0.5455 (median attribution accuracy) | symmetric: 2/20 pure-Greek controls at ≥ 0.80 Greek attribution (bar 18/20) | FAIL |
| 13 | F4-NOT | 4/20 | 0.5250 (mean score) | symmetric: 15/20 pure-Greek controls flag nothing (bar 19/20) | FAIL |

Notes on the shape of the failures, as measured: the F3 cells fail
separation because the family search's noise ceiling on iid and
permuted corpora sits above the weakest true-replicate signal at 54
tokens (the effect is largest exactly where the registration's plan
expected it, in the wide classes SUB and SUB+TRN, whose recoveries are
0.0556 and 0.0741). NUL is identified 20/20 and recovered perfectly
(median 1.0) yet still fails separation. FRM identifies and recovers
and misses separation by 0.0171 of its statistic, the false-positive
side being the unmodified Greek windows the registration substitutes
for that cell. MIX's registered margin (0.5 nats/token over the pool
unigram background) is rarely met even by genuine held-out Greek at
this pool size: the minimum pure-Greek attribution share is 0.0909.
NOT's screen does not flag the pattern-form tally sequences (only the
single-sign form trips the ≥ 0.6 share rule at these lengths).

## 5. Cross-family hallucination guard (spec.md §6.3)

Family admission lines: F2 = −224.6617 (minimum over cells 2–4); F3 =
−233.8367 (minimum over cells 5–10); FRM statistic line = −1.0793. Of
the 20 planted isolate controls, the F2 search attributes 0 at or above
its line (guard PASS, moot: no F2 cell passed); the F3 search
attributes 20 (guard FAIL); the F4 searches attribute 16 under the
filed sub-rules (guard FAIL). Under KC-3 the guard failure alone bars
F3 and F4 regardless of their cells; both families also fail on their
cells.

## 6. Family verdicts and licensing

- F1 PLAIN-UNKNOWN: cell 1 PASS; the guard does not apply to F1.
  LICENSED for Part E.
- F2 PLAIN-KNOWN: no cell passes. NOT LICENSED.
- F3 CIPHER: no cell passes; guard FAIL (KC-3). NOT LICENSED.
- F4 MIS-CATEGORIZATION: no cell passes; guard FAIL (KC-3). NOT
  LICENSED.
- F5 SUBSTRATE: NOT EXECUTED — NO PINNED PRIOR, as registered (no
  pinned Cypro-Minoan↔Cypriot correspondence table exists in custody
  and none can be derived mechanically). Building that table remains
  the named datum that would make the family executable.
- F3 subtype 3M: NOT EXECUTED, as registered (the frozen corpus has
  one stratum; no register contrast exists to search).

## 7. Part E — the real-corpus search (F1 only)

Part E ran for the one licensed family, with the registered Part E
seeds 116901 + j, j = 0..9, over the frozen corpus (11 sequences, 54
tokens, corpus SHA-256
2954283d6250803d25c98679174e2e534cb7a2c11e57b10711f9873198d23597).
All 10 runs converged to a single distinct segmentation, penalized fit
−54.6618. The F1 admission line is −25.5797 (the minimum true-replicate
fit of cell 1). The candidate therefore sits BELOW the line by 29.0821
nats — and below even the false-positive maximum (−47.7202) by 6.9416
nats. Candidates at or above the line: 0 of 10. Under §7 the candidate
is filed as below the line with its fit stated, in
records/execution-outputs-2026-11-30/parte-f1.json, with full
generation provenance (seed, proposals consumed, transformation,
data pins). Its segmentation (morphemes joined by " | ", signs by "-"):

0: a | na
1: ma-to-ri
2: u-mi-e-[sa]-i
3: mu-ku-la-i
4: la-sa | na
5: a | ri-si-to-no-se
6: a | ra-to-wa-na-ka-so-ko-o-se
7: ke-ra-ke-re-tu-lo-se
8: ta-ka-na-?-?-so-ti
9: a | lo
10: ka-i-li-po-ti

The search's best account of the real corpus is near-trivial: six of
the eleven sequences are left whole, and every split is a one-sign
piece (a four times, na twice, lo once). The Spec 115 Part 1 envelope status is
filed on the output's face: NOT TESTABLE — the envelope's own floors
(≥ 1,000 tokens, ≥ 50 sequences) are not met by a 54-token, 11-sequence
corpus, the same status Spec 115 itself returns below its floors; the
candidate is therefore neither passed nor discarded by the envelope.
The ICS 196 anchor diagnostic of §7 applies to F2/F3 candidates only;
no F2/F3 candidate exists. No candidate is a reading; nothing in Part E
moves any standing, which remains with the frozen gates of Specs 091,
096, and 101.

## 8. Closure

The study closes as executed. This is not a KC-2 closure: KC-2 is the
case where every family fails its preflight, and F1 passed. The result
of the study, stated as a bound: at exactly 11 texts and 54 tokens,
generation over the registered families is identifiable only for the
F1 segmentation family under its registered statistic (identification
20/20, median recovery 0.9394, separation margin +22.1405 nats on
planted controls), and on the real corpus that family admits no
candidate — its best segmentation scores below the family's own
admission line and below the noise controls' maximum. For F2, F3, and
F4 the per-cell identification, recovery, and separation figures in §4
are the measured identifiability bound at this corpus size. No bar was
revised (KC-4): any retry requires a registered amendment revising the
search design, never the bar. Claims C116-1..C116-8 stand as intaken;
this record is the execution they registered. No standing, verdict,
anchor, or tally in any other spec is moved by this execution.

## 9. Output inventory

records/execution-outputs-2026-11-30/: pool.json; cell-01.json …
cell-13.json (40 rows each: 20 true, 20 false-positive); guard.json
(20 rows); verdicts.json; parte-f1.json; preflight-progress.log;
preflight-summary.json (540/540, 0 errors, 459 s); and the preserved
first-run record set preflight-progress-run1-failed.log,
preflight-errors-run1.json, preflight-summary-run1-failed.json.
SHA-256 of verdicts.json:
8342be64e1c48b6f3c4e370c0b15846603a032032916e7bd915b8e8c58b2f3f5.
SHA-256 of parte-f1.json:
493a1ade73462ebf78b0ea3c2b5b912bc49b2414dbd5f4eaa99f90841b648a10.
