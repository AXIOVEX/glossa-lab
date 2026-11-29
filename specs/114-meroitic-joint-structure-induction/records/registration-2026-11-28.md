# Spec 114 — Registration record (2026-11-28)

Spec: `specs/114-meroitic-joint-structure-induction/` — Meroitic Joint
Structure Induction: the Q-M-2 successor design to Spec 112.

## 1. Commission

The owner's never-idle order of 2026-11-28 (21:13 ET): the program must
never sit idle behind a single gate, a rolling forward plan is a standing
deliverable, and the Q-M-2 successor structure-induction design is
commissioned as its own spec. Q-M-2 is Round Q's accepted ledger row for
the Meroitic paper's Co-scientist review (filed at
`specs/091-anchor-comparison-integrity/records/coscientist-sweep-adjudication-2026-11-28-round-q.md`
§3): a conditional successor design direction — joint, role-conditioned,
order-sensitive, with an actual path statistic, fixture/null contrasts, a
fixed complexity control, and an ablation against the uncoupled design —
adopted as a design direction only, its discharge condition an
owner-adjudicable design proposal stating objective, priors, actual path
statistic, fixture/null contrasts, complexity control, evaluation
separation, and its dependence on Q-M-1. Spec 112's closure condition
governs: a future attempt requires a genuinely different design, and the
floors are never lowered. This registration is that proposal, executed.

## 2. The design as registered

One semi-Markov machinery at two levels; a parse assigns every unit a
role, and segmentation and role assignment are chosen jointly by exact
Viterbi over spans (spec.md §3–§4).

- Form level (P-1/P-3): roles STEM (exactly one, first) then AFFIX (zero
  or more); structural transitions fixed; span emissions estimated by
  positional seeding only (proper-prefix occurrences seed STEM,
  proper-suffix occurrences seed AFFIX; whole-span occurrences are never
  counted); per-span penalty β = 2.0 nats carried from both Spec 112
  designs; add-0.1 smoothing; at most 4 spans per form; a multi-character
  span is a candidate only with distinct-host support ≥ 2 in its role; a
  parse at or above the length floor has at least two spans whenever a
  legal split exists.
- Text level (P-2): units are tokens, except a token whose form-level
  parse contains two paradigm-marker spans, which splits into two role
  units in span order; roles are the six slots plus FILLER; transitions
  fixed structurally from the template order with a soft order-violation
  cost Ω = 8.0, a skip cost γ = 1.0 per skipped slot index, and FILLER at
  C_FILL = 3.0 per unit, transparent to order (transitions computed
  between consecutive non-FILLER roles). The lexical evidence layer
  (frame pair, offering anchor and family, paradigm markers) is carried
  from the Spec 112 revision's grammar induction, but paradigm
  membership is redefined through the joint form parse: a token bears a
  paradigm only if a span of its top-1 parse starts with the marker and
  is not the whole token.
- The path statistic (the Q-M-2 statistic): a text's induced sequence is
  the distinct slot roles of its parse in realized first-occurrence
  order, FILLER excluded. The P-2 match rule requires that sequence to
  equal the template order restricted to the labeled present slots, with
  every labeled slot realized.
- P-3: proposals are the distinct final AFFIX spans (length ≥ 2) of top-1
  joint parses of pooled development forms with residual length ≥ 3, at
  distinct-residual support ≥ τ_joint, where τ_joint is derived on the
  character-shuffled null corpus by the carried rule (seed 20261128);
  the second shuffle leg uses seed 20261129, carried.
- Complexity control (fixed): the role inventories (2 form roles, 7 text
  roles), the transition masks and costs, and the maximum span count are
  fixed structurally; the model's only learned quantities are the two
  role-conditional span-count tables and their length tables; every
  other constant is fixed before any run and chosen on fixtures only.
- Evaluation separation: design development used fixtures and non-verdict
  corpus statistics only (Spec 112's filed development statistics reused
  as filed); the preflight ground-truth sets are touched only by the
  frozen harness's single preflight run; the verifier recomputes the
  verdict figures from the filed outputs with independent implementations
  of the scoring rules.

## 3. Floors carried unchanged (spec.md §6)

P-1 median boundary F1 ≥ 0.80 over the pinned 1,719 ground-truth forms;
P-2 slot-sequence match ≥ 90% of the 95 labeled texts with the name slot
the highest-variance slot; P-3 precision ≥ 0.80 AND character-shuffle
proposal ratio ≤ 0.20 AND slot-yield ratio ≤ 0.20 (the revision freeze's
conjunction). The ground-truth sets, label construction, and slot-yield
definitions are carried byte-identical from the Spec 112 revision freeze
(harness SHA-256
`3fc79e2c2f09141a8350310e1ab89ba7be9ceda088b7b42edd73ff3cb85575c8`).

## 4. Development history (fixtures and filed statistics only)

- dev1 (first joint implementation): discarded. With no recurrence floor
  on role spans, one-character stems plus hapax affixes won parses and
  one-span parses outscored gold splits by ~5 nats — the whole-form
  degeneracy returning through the STEM door. The two structural rules of
  §3.1 (distinct-host support ≥ 2 per role; at least two spans whenever a
  legal split exists) are the registered answers.
- dev2 (grid over EM rounds {0, 3, 10} × β {1.0, 2.0, 3.0}): median
  boundary F1 = 1.0000 on the easy, hard, and ambiguous-suffixed fixtures
  at every grid point, with zero one-span top-1 parses on the easy and
  hard fixtures. β had no effect on any fixture median; β = 2.0 is
  carried as the standing value. EM re-estimation made no difference to
  any median and slightly worsened the ambiguous bare-form isolation, so
  EM was removed from the design: estimation is positional seeding only.
- dev3 (ablation + P-3 analogue): the uncoupled frozen revision
  segmenter scores median F1 1.0000 on both form fixtures with zero
  one-span parses. The joint P-3 analogue on the hard fixture: τ = 7, 16
  proposals, all 16 in the planted inventory (precision 1.0); the
  character-shuffle leg proposes 6, ratio 3/8 = 0.375 — above the
  preflight cap. The design was NOT altered in response: the analogue is
  registered as a filed contrast (fixture proof (f)), and the
  preflight's carried shuffle legs on the real corpus remain the
  pass/fail gates, as they were in both Spec 112 executions.
- dev4 (text level): a first version with hard order transitions could
  not register a reversal at all, and free FILLER transitions laundered
  order violations. The final design (soft Ω, order-transparent FILLER)
  matches the planted sequence on 224/224 forward, 24/24 repeat, and
  24/24 optional texts at every γ in {0.5, 1.0, 2.0}, and on reversed
  texts the anchored subsequence is fully reversed in 48/48, where the
  uncoupled arm's reported sequence is a grammar-order projection
  (anchored-reversed 0/48). γ = 1.0 is the middle grid value.
- Ambiguous endings: on the ambiguous fixture's bare forms, the top-1
  parse isolates the suffix-like ending as its final span in ~30% of
  cases under both designs. Registered as a filed contrast, no gate: in
  that fixture population the ending is final exactly in the bare forms,
  so it behaves distributionally like a suffix there, and the operational
  reference construction itself (longest-suffix matching) would label
  such an ending as a suffix — the leg measures disagreement with the
  reference as much as design quality.

## 5. Test cases at registration

- TC-114-01 (package form): PASS, run in the registration worktree
  2026-11-28 (payload exit 0).
- TC-114-02 (corpus pins): PASS — the frozen harness's `pins` run
  reproduces Spec 112's census exactly (368 distinct Kovetsky texts, 335
  development, 210 funerary of 4+ tokens; Otten 18,090 lines, 16,176
  development distinct lines; distinct development forms 2,015 Kovetsky /
  1,734 Otten / 3,532 pooled; every pin hash OK).
- TC-114-03 (ground-truth byte-identity): PASS — the harness's `extract`
  output is byte-identical to Spec 112's filed ground-truth sets:
  SHA-256 `a9e30b54a6f477683e9ac9dc352b7c51390803b536fbbb91a3b2620f67a0149a`,
  1,719 forms.
- TC-114-04 (fixture proofs), TC-114-05 (two-implementation agreement),
  TC-114-06 (induction gating): executed with the execution landing; the
  fixture proofs were smoke-run pre-freeze in the development directory
  and passed in full (all five gated proofs; figures filed with the
  execution freeze record).

## 6. AEE assessment

Filed at `records/aee-assessment-2026-11-28.json`: outcome **iterate**,
schema 1.0, methodology 2.1, 7 claims assessed, 29 failure modes, 14
residual unknowns, all 7 claims draft-capped below the 0.70 threshold —
the expected posture for a registration whose verdicts do not yet exist.
Run under aee 1.6.0 (the engine of record for Specs 112 and 113) in a
dedicated venv; an earlier run under the cascade venv's aee 1.5.3 was
discarded in full before any of its artifacts were committed, and the
cascade record discloses it.

## 7. What the measures mean (Q-M-1 calibration, C114-6)

The reference labels are rule-constructed (longest-suffix matching plus
the filiation and theonym rules); per-form independent warrant is absent
and is marked absent. P-3 "precision" is membership in the reference
suffix inventory, not demonstrated morphemes. A pass licenses this
design's induction run and nothing else; it is not evidence about the
Meroitic language beyond agreement with the operational reference, and a
failure is a failure of this design on the pinned inputs, not a
corpus-wide information limit.

## 8. Non-interference

Spec 102, Spec 109 Stage 5, and Spec 113 are untouched; no vocabulary is
supplied to any of them; no gloss or meaning is assigned anywhere in this
study (C114-7).
