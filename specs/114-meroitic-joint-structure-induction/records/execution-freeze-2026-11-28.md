# Spec 114 — Execution freeze (2026-11-28)

The frozen implementation for the Spec 114 preflight and induction,
committed before any computation under this freeze.

## Frozen files

- `records/execution-harness.py` — SHA-256
  `cd53a82a3fc6fb9f044ffab499ae845abaa0faf6896bcbace6612c9012167b12`.
  Self-contained: the carried Spec 112 revision constructions are copied
  in and marked CARRIED (copied from the frozen Spec 112 revision
  harness, SHA-256
  `3fc79e2c2f09141a8350310e1ab89ba7be9ceda088b7b42edd73ff3cb85575c8`);
  the joint machinery is marked JOINT. Subcommands: pins / extract /
  fixtureproofs / preflight / induce, with the refusal discipline —
  preflight refuses without a passing fixtureproofs file; induce refuses
  without a filed PASS IN FULL verdict.
- `records/execution-verify.py` — SHA-256
  `b6536c39e767e454758c2e24265854b8817817ffb3517696364f89368b4997a7`.
  The independent verifier for TC-114-05: recomputes the P-1 median and
  per-form agreements, the P-2 matches, entropies and name-slot maximum,
  and the P-3 precision and ratios from the filed outputs, against
  independently extracted ground truth; shares no code with the harness
  beyond the corpus pins.

## Design constants as frozen

Form level: roles STEM then AFFIX; positional seeding only (no EM);
β = 2.0 nats per span; add-0.1 smoothing; at most 4 spans per form;
distinct-host support ≥ 2 per role for multi-character spans; at least
two spans whenever a legal split exists. Text level: Ω = 8.0
order-violation cost; γ = 1.0 skip cost per skipped slot index;
C_FILL = 3.0 per FILLER unit, FILLER transparent to order; W_EVID = 6.0;
W_CONTENT = 1.0. Seeds carried: token shuffle 20261128, character
shuffles 20261128 and 20261129, fixtures 20261130.

## Pins verified at the freeze

`pins` reproduces Spec 112's census exactly; `extract` output is
byte-identical to Spec 112's filed ground-truth sets (SHA-256
`a9e30b54a6f477683e9ac9dc352b7c51390803b536fbbb91a3b2620f67a0149a`,
1,719 forms) — TC-114-02 and TC-114-03 PASS. The verifier's independent
boundary rule agrees with the harness extract on 1,719/1,719 forms and
its independent label rule on 210/210 texts with 95 labeled (development
validation on filed data, before the freeze).

## Run order under this freeze

1. `fixtureproofs` — the registered fixture proofs; a gated failure
   closes the study at the fixture gate (KC-1) and no preflight runs.
2. `preflight` — exactly once.
3. `execution-verify.py` over the filed outputs (TC-114-05).
4. `induce` — only on a filed PASS IN FULL verdict (TC-114-06); outputs
   to tower custody `glossa-custody/spec114/`.
