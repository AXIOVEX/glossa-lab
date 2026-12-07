# Spec 128 — Registration record (2026-12-07)

## What was registered

Spec 128, Eteocypriot Candidate Ranking: the fifth standing discovery
component (discovery governance of 2026-11-27) for the Eteocypriot
front. It registers a conformance-preflighted generation-and-ranking
run over the frozen Eteocypriot corpus's one scoreable text, ICS 196
(9 segments, 54 signs), under Spec 116's licensed F1 candidate form
(PLAIN-UNKNOWN) and Spec 116's exact statistic, search profile, and
bars, with three stated design revisions (the amended corpus object,
the restart-best ranking protocol, and the preflight isolate
composition admitting stem+stem+stem+ending) — each stated on the
face of the spec; none touches a bar.

The frozen corpus is `specs/096-eteocypriot-program/corpus/corpus.json`,
corpus_id `eteocypriot-pilot-corpus`, version 1.2.0, SHA-256
`130f5d3a7a3a0ca1b4f6e52be4730f1aee27f5b830b83e1461583e334a44aff8`,
6 records. The corpus derivation registered in §3 of the spec yields
exactly ICS 196's 9 segments (lengths [2, 3, 12, 6, 10, 7, 7, 2, 5]);
the Androkles texts carry no Eteocypriot sign stream at this freeze
(gap G-1); ICS 217 enters only as the Greek control through the §5.1
sign inventory; ICS 194-195 and ICS 193 stay sealed and unopened.

## What the registration does not do

It does not move any standing. Spec 109's Stage 4 RANKING NULL, Spec
116's closure (F1 licensed at the superseded profile; F2/F3/F4
unlicensed; F5 never executed), Spec 101's C101-1, Spec 110's NOT
TESTABLE AT THIS POWER, and the frozen study's "Too Thin to Test"
verdict all stand as filed. A ranked candidate, if the preflight
passes and any candidate clears the admission line, is generator
output only; adjudication is reserved to the frozen gates of Specs
091/096/101 under a new freeze (KC-5).

## Package

`specs/128-eteocypriot-candidate-ranking/` — spec.md, claims.md
(C128-1..C128-7), plan.md, tasks.md (T001–T009), test-cases.md
(TC-128-01..TC-128-04), aee-claims.json, records/ (the three TC
scripts, the AEE assessment, the registration cascade record, this
record, history-ledger.md).

## Test cases at registration

All four registered test cases pass (payload exit 0 each):

- TC-128-01 — package form.
- TC-128-02 — corpus derivation reproduction: the pin verifies; the
  §3 derivation yields exactly the 9 segments / 54 signs with the
  anchors at segments 4 and 5; the sealed-field access guard is clean
  (no `attested_forms_only` read anywhere in the derivation path).
- TC-128-03 — design form (frozen profile, bars, seeds, kill criteria
  present and consistent).
- TC-128-04 — consequence / non-interference (no prior standing moved;
  no sealed material opened).

## AEE assessment

Outcome **iterate**; 7 claims assessed; 31 failure modes; all 7 claims
draft-capped below the 0.70 threshold at this stage. Filed
byte-identical at `records/aee-assessment-2026-12-07.json`, SHA-256
`0c983ea6de0de6c25d2ccf0b796207e012fb400b19a80ac932356496905cb761`. The engine's
epistemic-ledger append refusal ("previous_hash mismatch") is the
pre-existing inconsistency also seen in Spec 123's cascade; the ledger
file is unmodified by the assessment, and the refusal is not the
assessment's verdict.

## Landing

Registration commit `b00a69caebd16df78ad3e5dae95b7b328065a73c`
(package, taxonomy, grown ledger, refreshed canonical, re-filed Stage
4 comparison, three new run records, assignment sets, program map,
matrix). Departures, the legacy-index completion act, the evidence
map regeneration, the census pins, and this record land in the
closing commit of the registration branch. Local gates over the final
tree: census 114 passed / 0 failed (four rounds); full backend suite
under the CI invocation 3,114 passed / 0 failed / 30 skipped / 1
deselected; closing ledger gate as recorded in the cascade record.
The cascade figures are in
`records/registration-cascade-2026-12-07.md`. PR and per-job CI
figures are recorded in the commission record
(ws6-spec128-record.md) once read.
