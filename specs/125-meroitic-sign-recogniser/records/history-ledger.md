# History ledger — Spec 125

## 2026-12-07 — Registration

Spec 125 (Meroitic Sign Recogniser) registered under WS-3 of the
commission of 2026-12-07 (afternoon), under the owner's clearance
of 2026-12-07 18:31 ET. Package at
`specs/125-meroitic-sign-recogniser/`: spec.md, claims.md
(C125-1..C125-7), plan.md, tasks.md (T001–T009), test-cases.md
(TC-125-01..TC-125-04), aee-claims.json, records/.

Design in one paragraph: over the pinned join artifacts
(texts-full.csv `b731c7dd…`, 651 REM keys; objects-full.csv
`3a34bfb9…`; join-summary.json `e66da727…`;
page-accounting-full.csv `4009b876…`) and the corpus of record
(inscriptions.jsonl `1e91e3a0…`, 368 texts, 335 development / 33
held-out), the §3 construction draws its universe from the
join's CORPUS_DEVELOPMENT attestation records (137 development
keys; 1,102 attestation records over the 517 non-protected
texts), tiers every item T1–T5 by the verification carried on
file with demotion to T4 by default, forms grouped splits by
object and witness family under the closure rule, and freezes
the test membership and the manifest hash before any training
exists; the construction-integrity gates G-C1..G-C5 carry no
performance figure. The §4 recogniser design runs two tracks
(cursive line-level CTC with the language-model stages off;
hieroglyphic detection and classification over the 23 classes)
under the ŷ_visual / ŷ_assisted two-output contract: rescoring
is restricted to the visually admissible set, abstention is
first-class and never prior-filled, sign error rate and
calibration are the metrics of record, and performance bars
are expressly reserved to the first evaluation registration.
The 41 Object rows are candidate-grade grouping keys only; the
protected partitions are excluded from every tier and split by
rule. Machine output under this design is pre-annotation,
never the transcription of record.

Registration test cases TC-125-01..04 all PASS. AEE assessment:
iterate, 7 claims, 32 failure modes, all draft-capped below
0.70.

The cascade ran in two passes: first over the Spec 129
execution landing (ledger 1,260 → 1,267, pin [50]), then —
after the Spec 126 registration landed first and took that
ledger state and pin — re-executed over the Spec 126 landing.
Ledger: 1,267 → 1,274 lines; 1,217 → 1,224 claims; canonical
SHA-256 `02fdb90a…` →
`ea3e5d9be45c547f4b523daa48860cc45527debc49ed1acb22a93b1819268f79`.
Settling canonical pin refreshed at re_derivations[51]; the
T405 pair and materialization re-executed over the grown ledger
with result blocks equal to the superseded generation in every
block except run and pins; assignment sets unchanged
(incumbent 94, full-register 286, H003 out of frame). The
superseded generation departed the run store under run-defs v3
§7.1. Program map: 1,224 claims · 128 studies · 29 unjudged ·
0 judgment calls. Evidence map: 1,873 elements, 1,747 edges;
falsifier census 1,215 of 1,224.

Registration commit: `1f4e2435d781357e3632436e4c4ae0c102ade171`.
Local gates over the final registration tree: as recorded in
the cascade record (census, full backend suite under the CI
invocation, closing ledger gate). Construction follows as
T009 under a follow-up branch off the merged registration.
