# Spec 123 Stage B — execution record, 2026-12-07

Executed by the main session under the owner's clearance of
2026-12-07 (reaffirmed 18:31 ET for the Spec 123 landings).
Executor: `records/stage-b-execution-2026-12-07.py`, which consumes
only the filed Stage A results, asserts the KC-2 pins, and applies
the registered §6/§7 decision procedure mechanically. Filed output:
`records/stage-b-results-2026-12-07.json`.

## Outcome

Stage A admitted no channel to Stage B (TH-1 exhibits: CL 0.100,
CT 0.059, PR/AR/ST not constituted; TH-2 eligible sets frozen at
CL 8, CT 11, PR 15, AR 13, ST 22). Stage B therefore runs in no
channel and lands as per-channel design findings:

- CL: NOT ADMISSIBLE (eligible 8, exhibit rate 0.100).
- CT: NOT ADMISSIBLE (eligible 11, exhibit rate 0.059).
- PR: NOT ADMISSIBLE (eligible 15, exhibit not constituted).
- AR: NOT ADMISSIBLE (eligible 13, exhibit not constituted).
- ST: NOT ADMISSIBLE (eligible 22, exhibit not constituted).

TH-3 (the Stage B recovery bar) is reached for no channel, there
being no admissible channel to run.

## Arms test (Part V)

NO ADOPTION. Both TH-4 conditions are unmet: no arm could be
generated or scored, because the arms population over admissible
channels is empty; and there is no single-channel baseline to beat,
because no channel ran. The benchmark reports the per-channel
design findings above and no composite result (rule A, TH-6: no
cross-channel pooling outside the arms test).

## Kill criteria

KC-5: the bar is unmoved; no threshold was adjusted at any point
in Stage A or Stage B. KC-6: the seal is preserved; no sealed or
held-out text was touched by either stage.

## Reproduction (TC-123-06)

The Stage B execution was re-run on 2026-12-07 and its output is
byte-identical to the first run (`stage-b-results-2026-12-07.json`).
For the no-run path this is the reproduction the test case
requires: the filed Stage B record re-derives exactly from the
filed Stage A record and the registered decision procedure.
TC-123-06 PASS.

## What this closes, and what it does not

Spec 123 closes as a benchmark whose audit stage found that none
of the five registered evidence channels can currently express the
gold inventory at the registered admissibility floor. That is a
finding about the channels and the supplies behind them, not a
verdict on any candidate reading, and no anchor's standing moves.
The gap the audit names is supply: the PR, AR, and ST channels have
no deterministic recovery procedure over their context-only
supply, and the CL and CT channels recover one correspondence
each. Any successor design begins from those filed rates.
