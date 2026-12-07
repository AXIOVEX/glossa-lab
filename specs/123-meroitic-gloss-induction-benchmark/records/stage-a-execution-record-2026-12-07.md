# Spec 123 Stage A — execution record, 2026-12-07

Executed by the main session under the owner's clearance of
2026-12-07 (morning clearance extended to WS-1, reaffirmed 18:31 ET
for the Spec 123 landings). Executor:
`records/stage-a-execution-v2-2026-12-07.py`, the v1 Stage A script
with the corrected segmentation-aware probe and nothing else
changed in the adjudication mechanics. The v1 script and its
first-pass outputs are preserved in this directory under
`stage-a-execution-2026-12-07.py`, `stage-a-results-firstpass-2026-12-07.json`,
and `stage-a-434-adjudication-firstpass-2026-12-07.csv`.

## Pins (KC-2)

Every pinned object verified at execution: the gold lexicon, the
gold morphology file, `inscriptions.jsonl`, both comparanda pools,
coverage.json, SOURCES.md, and texts-full.csv all hash-match their
registered pins (the results JSON carries the per-object got/want
table; all match true).

## The corrected probe

The v1 probe decided presence by exact-token matching and so
missed every form the corpus writes only inside joined or suffixed
tokens. The v2 probe folds development-partition tokens as in v1
and attributes each token by longest-prefix match against the
folded forms and registered variants of every entry of the gold
lexicon of record; the remainder is recorded with every match, so
each presence call is auditable token by token. Presence is
decided by this probe alone, except the freeze's non-separability
cells (mkdi ST, l- ST), which stay absent on their registered
cause, and folded forms shorter than two letters, which are not
probe-decidable. The full rule is stated in the v2 script's
docstring and in the results JSON under `probe_rule`.

## Coverage (development partition, trusted channels)

| channel | v2 | first pass | 2026-12-04 baseline |
|---|---|---|---|
| CL | 8 of 10 | 8 of 10 | 8 |
| CT | 11 of 21 | 11 of 21 | 15 (see discrepancy) |
| PR | 15 of 17 | 13 of 17 | 14 |
| AR | 13 of 13 | 10 of 13 | 13 |
| ST | 22 of 26 | 19 of 26 | 21 |

The corrected probe changes only the PR, AR, and ST sets, the
three channels whose first-pass figures were defective. CL and CT
coverage is unchanged.

Disclosed discrepancy, carried from the morning record: Spec 121's
audit summary files CT coverage as 14, but its per-anchor table
parses to 15 (the delta text counts pqr as CT-absent while pqr
carries no CT mark in the freeze map). The baseline of record here
is the per-anchor table.

## The 2026-12-04 baseline, filed as measured under an unreproducible probe

The v2 script mechanically re-derives the worked example:
exact-token matching of abr over all rows of the pinned
`inscriptions.jsonl` yields 3 tokens / 1 text, against the
2026-12-04 audit's filed 7 tokens / 5 texts. The audit's probe
counts are therefore not reproducible from the pinned file by
their stated method. The 2026-12-04 baseline is filed as measured
under an unreproducible probe; it remains the delta baseline of
record, and no v2 presence determination rests on it.

## Exhibits (TH-1: admissibility at recovery at least 0.50 over at least 5 known correspondences)

- CL: 1 of 10 known correspondences recovered (0.100) — NOT ADMISSIBLE.
- CT: 1 of 17 stated equations recovered (0.059), with apedemk and
  qore carried as CT-uncovered-by-form — NOT ADMISSIBLE.
- PR, AR, ST: exhibits NOT CONSTITUTED (context-only supply; no
  deterministic recovery procedure exists under rule L) — NOT
  ADMISSIBLE.

## Freeze (TH-5)

Eligible sets frozen at CL 8, CT 11, PR 15, AR 13, ST 22. The set
admissible to Stage B is empty. The arms population is empty.

## The 434 sealed texts

Genre and stratum adjudication reproduced exactly: 103
ADJUDICATED (funerary 5, stela 30, offering table 14, ostracon 34,
graffito 19, amulet or seal 1) and 331 UNDETERMINED, each with its
cause filed in `stage-a-434-adjudication-2026-12-07.csv`. The seal
is preserved (KC-6): no sealed text was opened, scored, or read
beyond its filed metadata adjudication.

## Reproduction (TC-123-05)

The v2 execution was re-run in full on 2026-12-07 and both output
files are byte-identical to the first v2 run
(`stage-a-results-2026-12-07.json`, `stage-a-434-adjudication-2026-12-07.csv`).
TC-123-05 PASS for the record as filed here.
