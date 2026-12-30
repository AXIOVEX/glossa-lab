# R-6 claims registration — Spec 109 (2026-12-30)

Registration of the two claims of study R-6 (the Indus
transcription priority table, Co-scientist card 6) into
the AEE claims ledger as draft claims, through the
sanctioned further-bundle route (the Phase C2 pattern
of Spec 102, PR #939; instanced for studies R-1 and R-2
by PRs #952 and #953): a new bundle file,
`claims-r6.json` in this spec's folder; the intaken
bundle `aee-claims.json` is not amended.

Owner basis: the R-6 execution commission of 2026-12-30
(the owner's "Do all the items we can do now",
2026-12-30 07:45 EST), and the owner's plain-words
approval to process the cloned glossa-lab repo content
on tower (Glossa-Lab chat, 2026-12-30 09:09 EST:
"Approve processing the cloned glossa-lab repo content
on tower"). Registration of record: the goal record
`coscientist-cards-dispositions-complete-2026-12-29.md`
§6. Execution: design
`records/r6-indus-priority-design-2026-12-30.md`
(committed before any computation, commit 5de3353d);
the first execution stopped at the design's
identification gate
(`records/r6-indus-priority-results-2026-12-30.md`,
PR #954); the four source ledgers were then retrieved
into Spec 109 custody (goal record
`r6-ledger-retrieval-2026-12-30.md`) and the study was
re-executed as the direct records join the
registration describes, results
`records/r6-indus-priority-reexecution-2026-12-30.md`,
scripts `records/stage1_gate.py`,
`records/stage2_join.py`, `records/xlsx_reader.py`,
machine outputs `records/r6-reexecution-gate-2026-12-30.json`,
`records/r6-reexecution-join-2026-12-30.json`,
`records/r6-reexecution-sign-ranking-2026-12-30.csv`,
`records/r6-reexecution-queue-2026-12-30.csv`.

- **C109-10** — registered claim R6-1: ranking signs by
  the number of pair labels their re-transcription
  could change, discounted by template repetition,
  concentrates the risk: the top 10 signs account for a
  majority of at-risk pair-label instances. Falsifier
  as registered. Executed outcome filed as evidence
  (identification gate identifies exactly on every
  figure against the retrieved ledgers; at-risk set 51
  edges; the six impact signs P060, P147, P013, P050,
  P145, P120 are the top 10's only impact carriers;
  union share 51/51 = 1.000): the claim stands
  **SUPPORTED** on the executed test. No standing is
  set by this registration; adjudication is a separate
  act.
- **C109-11** — registered claim R6-2: every queued
  item is source-linked to its object witnesses in the
  held ledgers. Falsifier as registered. Executed
  outcome filed as evidence (the join's queue of 7
  objects and 13 token requests meets all 12 context
  targets; every one of the 13 token requests verifies
  mechanically against the held slots ledger): the
  claim stands **not falsified (PASS)** on the executed
  test. No standing is set by this registration;
  adjudication is a separate act.

Test case TC-109-R6-01 (in `test-cases.md`) carries
the reproduction check for the filed outcome. The
intake and gate cascade for this registration is
recorded in `records/r6-intake-cascade-2026-12-30.md`.
