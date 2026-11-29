# Spec 109 — Stage 4 Corrected Preflight Close Record

**Date:** 2026-11-28. **Scope closed:** the corrected
Stage 4 preflight study registered at
`records/stage-4-corrected-preflight-registration-2026-11-28.md`
— the re-execution of the Stage 4 preflight's clause S
shuffle control under the freeze §6's registered
construction (a fixed derangement per corpus), answering
the Round Q addenda §(a) qualification. The study's
filings: the registration (committed before any
computation), `records/stage-4-corrected-harness.py`,
`records/stage-4-corrected-verify.py`,
`records/stage-4-corrected-preflight-2026-11-28.md`
(the outcome record), and this close record.

## 1. Preflight conformance, re-run for the corrected control (PASS)

TC-109-07's preflight leg, re-run for this study by the
independent corrected verifier
(`records/stage-4-corrected-verify.py`, SHA-256
`c6ef1a5096d7e8e2915ef94909e77cff47bbd64309015086b7fcbd60b52cc057`):
**PASS, 51/51 checks, payload exit 0** (run log in
custody, SHA-256 `b8dd7b6a…`). What it establishes:

- Every pin holds: corpus, freeze, original harness,
  registration, and the corrected harness pin filed in
  the raw output.
- Clause N recomputes 9/9 exact from the pinned corpus
  by the verifier's own derivation and alignment code.
- The five synthetic corpora are the original
  preflight's corpora: the verifier's own builder,
  re-run from the registered seeds, reproduces each
  custody corpus exactly, and each equals the original
  stage's custody corpus byte for byte.
- The five shuffle mappings are true derangements:
  independently constructed by the registered rejection
  rule (draw counts 3 / 4 / 1 / 3 / 2), equal to the
  harness's filed mappings, and machine-checked to have
  zero fixed points, per corpus.
- Every figure recomputes: right recoveries 1.000 ×5,
  shuffle recoveries 0.333 / 0.167 / 0.167 / 0.167 /
  0.167, medians 1.000 and 0.167, both at the frozen
  floors; the filed outcome is the mechanical
  consequence of the recomputed figures.
- The scope limit held mechanically: the corrected raw
  output contains no ranking, no null, and no verdict
  over undeciphered material; the language scan over
  this study's records returned zero hits.

## 2. Trace and standing discipline

The landing diff is confined to this spec's records
(the registration, the corrected harness, the corrected
verifier, the outcome record, this close record). No
file of the original Stage 4 execution — freeze,
harness, verifier, preflight, outcome, close, raw
output — is edited; the Round Q addenda record is
unedited, and the qualification's history stands in it.
No gate is altered; no standing, verdict, tally,
anchor, or ledger row in any program changed; no claim
moved (the registration §5 determination: no new claim,
no claims-ledger movement). Nothing was deposited or
published. OD-O-2 stands where it stood: this study's
records neither resolve nor presume it, and carry no
licensing language.

## 3. Kill criteria evaluated (spec.md §9)

1. **Null yield at the frozen bar** — not engaged by
   this study; it fired for Part 5 at the original
   ranking and stands (RANKING NULL, preserved by the
   registration's scope limit and by this close).
2. **Preflight failure** — not fired for the corrected
   control: clauses N and S are met at the unchanged
   floors on the corrected construction, the two
   implementations in agreement.
3. **Control failure** — the defect this study answers
   was a control-conformance defect of construction,
   filed at Round Q; on the corrected construction the
   control behaves as registered (shuffle median 0.167
   against the right median 1.000, bound 0.500). Not
   fired.
4. **Gate dependence** — not engaged in this study.
5. **Integrity tripwire** — not fired. All pins were
   verified fail-closed before use; the derangements
   were mechanically verified before any scoring; the
   design was registered and committed before any
   computation under it; no floor moved; custody terms
   held throughout (custody files uncommitted,
   statistics and records only).

## 4. Part state after this study

- **Part 5 (candidate ranking): EXECUTED; verdict
  RANKING NULL** — unchanged. Its preflight now stands
  as: numerical floors met on the executed controls,
  and, on the corrected controls of this study, the
  Stage 4 preflight conformance is met in full (the
  outcome record's pre-stated language). The ranked
  candidate set stands as filed; any further ranking
  requires a new freeze under the registration's
  discipline, and none is commissioned by this study.
- Parts 1–4: untouched by this study; their states
  stand as last filed.

## 5. Custody table

Custody root: tower
`glossa-custody/spec109/stage-4/corrected-preflight-2026-11-28/`
(never committed).

| File | SHA-256 |
|------|---------|
| stage-4-corrected-raw-output-2026-11-28.json | `25d5d4ce952b8334e7f932971701b8f97f2aa426ea6f8b07e539deb29c09a1a0` |
| synth-1.json | `eceb00529f27f3603e41f353c21deb3f45c96282afa2c4c9ec383371995ecbf7` |
| synth-2.json | `a649eaa9151b8fdb873ef37457030b614abb2a0938d016e6b5c760acadf987b7` |
| synth-3.json | `f12626dda3777efe277fbc769114df43a1ba3b273b91dc3dfba28bcf30ce5f70` |
| synth-4.json | `4f1bcafcd9ee518d6cfc15e3c0cdd8dd75017efe1235d9c1579f6638db604012` |
| synth-5.json | `ffce817e22e19525b85b6f3912fe56afaf505ba9264633556af3869a8513e340` |
| corrected-harness-run.log | `aacf8b50e5e1979b95681c6cc02c43d54b436aaf229c8220bf155a38869d0007` |
| corrected-verify-run.log | `b8dd7b6a02941c2769c11aed8b18de1d6fe31f90a3e0dfca18e93f412c2f6232` |

The synth hashes equal the original Stage 4 custody
table's, as the same-builder / same-seed construction
requires; the verifier's independent rebuild agrees.

**AI disclosure:** executed by an AI agent (Muse, via Muse)
at the direction of Tristen Pierson, per constitution sec. VI.
