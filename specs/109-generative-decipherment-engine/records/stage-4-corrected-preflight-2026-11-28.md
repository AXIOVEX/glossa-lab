# Spec 109 — Stage 4 corrected preflight record (Part 5)

Filed 2026-11-28. The corrected re-execution of the
Stage 4 preflight under
`records/stage-4-corrected-preflight-registration-2026-11-28.md`
(SHA-256 `9a583551ca0daad23bf7e25399938c4c438b5a5fced37c072b76349fb62f7dc9`,
committed before any computation under it), answering
the qualification filed at Round Q addenda §(a)
(`records/stage-4-round-q-addenda-2026-11-28.md`):
numerical floors met on the executed controls; the
registered derangement construction not met. Execution:
`records/stage-4-corrected-harness.py` (SHA-256
`20de4f93411f532b191b7d8f9e9656d9d22881b6f760fe28dd7f19fc272410d0`),
run on tower-compute 2026-11-29T02:21:42Z, payload
exit 0; the harness imports the filed original harness
(SHA-256 `c9776d3e88bf86a127b8f7b863086b9dbfd386575e6dc513ddb1508210d44a53`,
pin verified fail-closed before any clause ran) and
runs its builder, generator, clause N, and recovery
code unchanged. Raw output in custody at
`glossa-custody/spec109/stage-4/corrected-preflight-2026-11-28/stage-4-corrected-raw-output-2026-11-28.json`
(SHA-256 `25d5d4ce952b8334e7f932971701b8f97f2aa426ea6f8b07e539deb29c09a1a0`),
never committed. The ranking was NOT re-run
(registration §3); this run produced no output on any
undeciphered material beyond clause N's reproduction
of the filed anchor facts.

## Outcome

**PASS in full.** In the registration §4's pre-stated
language: **the Stage 4 preflight conformance is met
in full on the corrected controls**, restoring the
conformance the qualification suspended. The
qualification's history stands unedited in the Round Q
addenda; no earlier record is edited by this study.
The ranked candidate set and the **RANKING NULL**
verdict of `records/stage-4-outcome-2026-11-27.md`
stand regardless, as the registration's scope limit
states: this study touched only the clause S controls.

## Clause N — filed-anchor reproduction: MET, 9/9 exact

The filed harness's derivation and alignment machinery,
run on the pinned corpus alone, reproduces the filed
anchor facts exactly (9 of 9 checks): derived spellings
D(Ἀρίστωνα) = [a, ri, si, to, na] and
D(Ἀριστώνακτος) = [a, ri, si, to, na, ka, to, so];
LCCS(name 1, seg 6) = 4, LCCS(name 2, seg 6) = 4,
LCCS(name 2, seg 7) = 2; pairings A1 (5, 6), A2 (6, 6),
J (6, 7); joint optimum 6. Identical to the original
execution's clause N, as registered.

## Clause S — synthetic recovery on corrected controls: MET

Five synthetic corpora, the same seeds
`spec109-s4-synth-{1..5}`, the same builder, the same
admission rule; each admitted on its first construction
attempt, no rebuilds. The custody corpora are
byte-identical to the original preflight's custody
corpora (SHA-256 eceb0052… / a649eaa9… / f12626dd… /
4f1bcafc… / ffce817e…, matching the Stage 4 close
record's custody table), and the verifier's independent
rebuild from the seeds equals them (close record).

**The corrected derangements.** Per corpus, rejection
sampling from the original's seeded PRNG stream
(sha256(seed_string + "-shuffle")) drew successive
shuffles until one had zero fixed points. Draw counts:
rep 1: **3**; rep 2: **4**; rep 3: **1**; rep 4: **3**;
rep 5: **2**. Each mapping was mechanically verified
to have zero fixed points BEFORE any scoring (the
harness asserts and stops otherwise; none stopped),
and the verifier machine-checked the same property
independently (its checks 13, 21, 29, 37, 45:
fixed_points=[] for all five) and reproduced each
mapping and draw count exactly from the registered
rule. The five mappings are filed in full in the raw
output (custody pin above).

| rep | draws | fixed points | top | recovery | shuffle top | shuffle recovery |
|-----|-------|--------------|-----|----------|-------------|------------------|
| 1 | 3 | none | J | 1.000 | A2 | 0.333 |
| 2 | 4 | none | J | 1.000 | A1 | 0.167 |
| 3 | 1 | none | J | 1.000 | A1 | 0.167 |
| 4 | 3 | none | J | 1.000 | A1 | 0.167 |
| 5 | 2 | none | J | 1.000 | J | 0.167 |

- Right recovery: **median 1.000**, at or above the
  frozen floor of 0.80 — MET.
- Shuffle control (true derangements per corpus):
  **median 0.167**, below 0.5 × 1.000 = 0.500 as the
  freeze requires — MET. Replication 1's corrected
  shuffle recovery (0.333, 2 of 6 planted anchored
  signs) is higher than the defective control's filed
  0.167 for that replication; the median is unchanged,
  and the floor is met on the corrected construction,
  which is the comparison the registration fixes.

## Two-implementation agreement

The corrected verifier
(`records/stage-4-corrected-verify.py`, SHA-256
`c6ef1a5096d7e8e2915ef94909e77cff47bbd64309015086b7fcbd60b52cc057`),
run 2026-11-29T02:21:52Z, payload exit 0: **51/51
checks PASS** — the pins (corpus, freeze, original
harness, registration, corrected harness); clause N
recomputed 9/9; per replication, the corpus rebuilt
from its seed by the verifier's own builder equals the
custody corpus, the original preflight's corpus, and
the harness's filed corpus; right and shuffle
recoveries recomputed exactly; the derangements
independently constructed by the registered rule equal
the filed mappings with the filed draw counts, and are
machine-checked true derangements; the medians and the
floors recompute; the outcome is the mechanical
consequence of the recomputed figures; the corrected
raw output carries no ranking (scope limit verified);
the language scan over this study's records returned
zero hits. No disagreement occurred; no STOP fired.

## Provenance and pins

- Registration:
  `records/stage-4-corrected-preflight-registration-2026-11-28.md`,
  SHA-256 `9a583551ca0daad23bf7e25399938c4c438b5a5fced37c072b76349fb62f7dc9`.
- Corrected harness: `records/stage-4-corrected-harness.py`,
  SHA-256 `20de4f93411f532b191b7d8f9e9656d9d22881b6f760fe28dd7f19fc272410d0`.
- Corrected verifier: `records/stage-4-corrected-verify.py`,
  SHA-256 `c6ef1a5096d7e8e2915ef94909e77cff47bbd64309015086b7fcbd60b52cc057`.
- Raw output (custody, never committed):
  `glossa-custody/spec109/stage-4/corrected-preflight-2026-11-28/stage-4-corrected-raw-output-2026-11-28.json`,
  SHA-256 `25d5d4ce952b8334e7f932971701b8f97f2aa426ea6f8b07e539deb29c09a1a0`;
  run logs beside it (`corrected-harness-run.log`
  aacf8b50…, `corrected-verify-run.log` b8dd7b6a…).
- Payload verdicts: corrected harness exit 0;
  corrected verifier exit 0, 51/51.

**AI disclosure:** executed by an AI agent (Muse, via Muse)
at the direction of Tristen Pierson, per constitution sec. VI.
