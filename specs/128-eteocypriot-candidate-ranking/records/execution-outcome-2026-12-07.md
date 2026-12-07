# Spec 128 — Execution outcome record (2026-12-07)

Execution landing (T009), executed exactly as registered in spec.md
§§3, 5, 6, 7. Harness: `harness/s128.py` (SHA-256
`7fc3ed9e20b8520560100a3b07895f4c5abf3508a2526666cd8145e5b0ec3338`).
Raw outputs filed under `records/execution-2026-12-07/`:
`preflight-replicates.json` (SHA-256
`8b49e740ec795c09b155a5f92398e83f1cd60ef8c3cc946ae21d6af7446ec909`),
`preflight-verdict.json` (SHA-256
`8a2ca724ead13db328610735c5f1a819e999029b87758bc1d6c7ee0e8487a3a9`),
`ranked-candidates.json` (SHA-256
`f0439660a661c7255d3f759d5a213ca1a2d80aa5225e3cb41a50ffc413463ad9`).

## Gates before any search (KC-1, KC-3)

- Corpus pin asserted: `specs/096-eteocypriot-program/corpus/corpus.json`
  SHA-256 `130f5d3a7a3a0ca1b4f6e52be4730f1aee27f5b830b83e1461583e334a44aff8`,
  corpus_id `eteocypriot-pilot-corpus`, version 1.2.0.
- The §3 derivation, executed under the sealed-field access guard,
  yields exactly ICS 196's 9 segments, lengths [2, 3, 12, 6, 10, 7,
  7, 2, 5], 54 signs; the guard recorded no `attested_forms_only`
  read (KC-3 silent). The corpus file is unmodified by this
  execution (no diff on the landing branch).
- The §5.1 sign inventory measures **38 types**: the union of the
  scoreable stream's types and the ICS 217 excerpt's types, taken
  from the pinned corpus file.

## Harness conformance check

Spec 128's search carries Spec 116's operationalization exactly
(§5.2). Before the preflight ran, the harness's per-restart annealer
was verified against Spec 116's own `search_f1` (in-tree at
`specs/116-eteocypriot-generation-attack/harness/s116.py`) on two
corpora at their registered search seeds: the scoreable stream at
the Part C run-0 seed (both fit −43.046892926781055, boundaries
identical) and true replicate 0 (both fit −13.778977284168775,
boundaries identical). Equivalence PASS; the per-restart
bookkeeping the ranking protocol requires does not disturb the
registered search.

## Part B — conformance preflight: PASS

All 40 controls at the frozen profile (9 sequences / 54 tokens),
generated and searched under the registered seeds (§6.2) and the
registered search (§5.2). Per-replicate records are filed in
`preflight-replicates.json`; the figures of record:

- **Recovery**: per-replicate morpheme-boundary F1 over the 20 true
  replicates ranges 0.6286 to 1.0000 (two replicates below 0.80
  individually: reps 10 and 19); the **median is 0.9210**, at or
  above the frozen 0.80 bar.
- **Separation**: true-replicate best fits range −21.4107 to
  +17.1225; false-positive best fits range −50.7192 to −33.0247
  (iid: −49.2633 to −43.7108; permutation: −50.7192 to −33.0247).
  The minimum true fit (−21.4107) strictly exceeds the maximum
  false-positive fit (−33.0247): **separation margin +11.6140 nats**.
- **Verdict: PASS** on both bars. The **admission line** is the
  minimum true-replicate penalized fit: **−21.4107 nats**. The
  generator (Spec 116's F1 PLAIN-UNKNOWN form under the §5 statistic
  and search) is licensed at this freeze's profile; Part C ran under
  the same commission, with the identical harness and the Part C
  seeds.

## Part C — the ranking run: Outcome B

Ten runs × 8 restarts over the scoreable stream (seeds 128901–128910;
80 restart slots). The restart-best candidates collapse by cut set
to **2 distinct candidates**:

| rank | fit | margin to next | margin to admission line | provenances |
|------|-----|----------------|--------------------------|-------------|
| 1 | −43.0469 | 1.2176 | −21.6362 | 79 of 80 restarts |
| 2 | −44.2645 | — (last) | −22.8538 | 1 of 80 restarts |

The full candidate records (cut sets, segmentations, ending
inventories, per-run/restart provenance, data pins) are filed in
`ranked-candidates.json`. The search converges almost completely on
this stream: 79 of 80 restarts, across all 10 run seeds, return the
rank-1 cut set.

**Anchor diagnostic** (reported, never scored; §7): both candidates
split both anchored segments after the initial *a* — segment 4 as
[*a* | *ri-si-to-no-se*], segment 5 as [*a* |
*ra-to-wa-na-ka-so-ko-o-se*] — leaving the remainder of each anchored
segment whole as one morpheme.

**Outcome B — NO ADMITTED CANDIDATE AT THIS FREEZE.** No candidate
reaches the admission line; the best candidate sits 21.6362 nats
below it, and inside the filed false-positive fit range (its fit is
of the order the stream's own sign frequencies produce under the
null controls). The ranked set is filed below the line with its
margins, as §7 requires. The frozen study's verdict **"Too Thin to
Test" stands**. No candidate is a reading (KC-5); no standing,
verdict, anchor, or tally anywhere in the program moves; adjudication
was not reached and nothing in this outcome asks for it.

## The gaps, as registered (§7)

- **G-1 (witness growth, our own route).** The Androkles pair
  carries no Eteocypriot sign stream in the frozen corpus. What
  would change it: a held Eteocypriot side for either inscription —
  the Steele second-reader letter (sent 2026-11-23, unanswered) for
  Androkles A, and the Karnava squeeze images for the surviving
  Amathus texts, orderable through the IG archive's request form
  (route opened by the BBAW reply of 2026-12-07; our request for the
  form is sent). Either landing is intake under its own record and a
  corpus amendment under the owner's adjudication, never this
  study's act.
- **G-2 (corpus growth, the owner's act).** ICS 193 and ICS 194-195
  sit sealed in the frozen corpus. Unsealing them, or admitting new
  Amathus material, would grow the scoreable stream. Both are the
  owner's decisions; this study neither requests nor performs them.

## Kill criteria

KC-1 silent (pin and derivation yield verified before any search).
KC-2 not engaged (the preflight passed). KC-3 silent (the seal was
never touched; the derivation guard recorded no sealed-field read).
KC-4 silent (no design change: the harness implements the registered
statistic, search, control generation, seeds, and bars; the one
operator-level choice the registration leaves open — the
per-restart bookkeeping — is proven conformance-neutral by the
equivalence check above). KC-5 observed throughout (candidates are
filed as generator output with margins; none is presented as a
reading).

## Closure

The study closes under §8 with this outcome record: registration
landed (PR #906), execution landed by this PR, the preflight passed
and filed, the ranked set filed under Outcome B, and "Too Thin to
Test" standing as the corpus's verdict at this freeze. No outcome
re-opens any prior study.
