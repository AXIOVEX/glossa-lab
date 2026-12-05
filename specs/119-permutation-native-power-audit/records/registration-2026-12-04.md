# Spec 119 — Registration (2026-12-04)

This record files the registration of Spec 119, the
Permutation-Native Power Audit of the Spec 097
Stage 4.2 affiliation test (RT-M2): synthetic
correspondences injected through the matching
machinery into the real ASJP comparator pools, the
frozen `perm_p` machinery run per replicate, and
P(pass) and P(S ≤ S_obs) read from the permutation
distribution directly. It registers the study and
executes no part of it: at registration, no replicate
has been run, no form has been injected, and neither
question has been answered. No standing, verdict,
anchor, tally, or bar in any program is moved by
this registration.

## 1. The commission

The owner, Tristen Pierson, commissioned this
registration and its execution in the Glossa-Lab
chat on 2026-12-04 (23:42 ET): RT-M2, Phase 2 item 1
of the program's rolling forward plan (census §12
entry RT-M2; red-team finding M-10), through the
standing spec-kit + AEE flow, following the Spec
117/118 registrations as the templates for form.
Registration lands first, as its own PR; the
execution follows as a second PR, exactly as
registered.

## 2. What is registered

- **The question** (spec.md §1): over synthetic
  worlds in which a specified number of the frozen
  test's 12 concepts truly correspond, at a specified
  correspondence strength, injected into the real
  ASJP comparator pools — with what probability does
  the frozen Stage 4.2 test pass, and with what
  probability does it return a statistic at or below
  the one it actually returned? The audit exists
  because OD-15's θ bounds ride on a
  homogeneous-binomial law its own Round D annotation
  withdraws as a description of the frozen test
  (M-10); until this audit's execution lands, the
  binomial bounds are cited only as model-conditional.
- **The frozen machinery and pins** (spec.md §2):
  Spec 097's Stage 4.2 vocabulary test exactly as
  frozen in freeze v2 §4 — the 182-form vocabulary
  from the gold lexicon (SHA-256 `a7d0b0a9…`), the
  12 scored concepts, the ASJP pools from custody
  forms.csv (SHA-256 `4ee30b77…`; R1 NES 374 forms,
  R2 Afroasiatic 496 forms, each over 100 concepts),
  the skeleton match rule, the statistic S, and
  `perm_p` at B = 10,000 shuffling across all 100
  pool concepts — imported unchanged from the
  published pipeline of record (SHA-256 `2320efb2…`);
  the bar p < 0.01 AND S ≥ 5, unmoved; the filed
  observations (R1 S = 4, p = 0.032596740325967405;
  R2 S = 1, p = 0.824017598240176).
- **The (k, r) injection parameterisation**
  (spec.md §3; the ChatGPT M4 elaboration as
  adjudicated 2026-12-04): k designated concepts per
  replicate drawn uniformly without replacement;
  each designated correspondence realised with
  probability r; exactly one synthetic comparator
  form added per designated concept — the realised
  form constructed so the frozen `match()` scores it,
  the unrealised form verified non-matching — so
  injection acts through the matching machinery into
  the pools, never into the statistic. The frame is
  prospective (designation drawn fresh per replicate),
  where OD-15 §4's prototype conditioned on the
  executed lists.
- **The grid** (spec.md §4): 2 pools × k ∈ {0, 3, 6,
  9, 12} × r ∈ {0.50, 0.75, 1.00} = 30 cells, 500
  replicates per cell, 15,000 replicates; the
  quarter shares of n = 12 and the OD-15 frame's
  three strengths, so the native results stand
  cell-by-cell against the binomial frame's rows.
- **The replicate protocol** (spec.md §5): derived
  seeds only (injection 119000000 + π·1000000 +
  c·1000 + j; perm 219000000 + π·1000000 + c·1000 +
  j); per-cell outputs P(pass), P(S ≤ S_obs), the
  mean and full histogram of S_rep, Monte Carlo
  errors, and every replicate filed machine-readably.
- **The gate and the decision frame** (spec.md §6):
  the reproduction gate before any replicate (the
  filed S and p reproduced exactly, the pins
  verified); Question A — exclusion of the specified
  strong Afroasiatic model (R2, k = 9, r = 1.00) iff
  P(S ≤ 1) < 0.05; Question B — compatibility of the
  specified moderate NES model (R1, k = 6, r = 0.75)
  iff P(S ≤ 4) ≥ 0.05, compatibility as
  non-exclusion, never affiliation.
- **Kill criteria** (spec.md §8): KC-1 machinery
  reproduction failure; KC-2 inexpressible cell;
  KC-3 pin mismatch; KC-4 replicate shortfall. An
  inexpressible cell is a finding about the
  machinery, never a redesign to improvise.

## 3. Verification at registration

- TC-119-01 package form: PASS (payload exit 0).
- TC-119-02 machinery and pins form, with the
  custody hash legs executed on tower-compute:
  PASS (payload exit 0).
- TC-119-03 injection construction, run on
  tower-compute against the frozen machinery:
  PASS (payload exit 0) — for every one of the 12
  scored concepts the realised construction is
  scored by the frozen `match()`, the unrealised
  construction is scored against no Meroitic form
  of its concept, both uninjected pools reproduce
  the filed S (R1 4, R2 1), and an injected pool
  differs from the real pool by exactly k forms.
- TC-119-04 grid and decision-frame form: PASS
  (payload exit 0).
- TC-119-05 non-interference (form leg): PASS
  (payload exit 0); the tree-diff leg is executed
  in the cascade record.
- AEE assessment: filed at
  records/aee-assessment-2026-12-04.json; its
  figures are carried in the cascade record.

## 4. The interleave

This registration's cascade and the Spec 122
registration cascade ran concurrently in the
standing landing clone and interleaved on the
shared claims ledger and settling store. Under the
coordinator's sequencing order of 2026-12-04, this
registration finishes its cascade and lands first,
carrying the combined ledger (1,233 lines, both
intakes) and the combined store state; the Spec 122
package files were not touched, and its cascade
sequences after this landing. The full accounting
is in the cascade record.

*Registered by an AI agent (Muse, via Muse) at the
direction of Tristen Pierson, per constitution sec. VI.*
