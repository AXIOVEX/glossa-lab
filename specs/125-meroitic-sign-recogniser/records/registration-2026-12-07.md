# Spec 125 — Registration record (2026-12-07)

## What was registered

Spec 125, Meroitic Sign Recogniser: the construction of
an image–text benchmark on the joined corpus, and the
design of the two-track recogniser that any later
evaluation will measure against it. The study executes
workstream WS-3 of the owner's commission of 2026-12-07
(afternoon) in the Glossa-Lab chat ("Do all of these"),
under the owner's clearance of 2026-12-07 18:31 ET for
worktree execution on Specs 125, 126, 127, and 129 and
the Spec 123 landings; it is Phase 3 of the program's
rolling forward plan. The registered objects are the
pinned join artifacts of the corpus join (RT-M1) and
the corpus of record: texts-full.csv `b731c7dd…`,
objects-full.csv `3a34bfb9…`, join-summary.json
`e66da727…`, page-accounting-full.csv `4009b876…`, and
inscriptions.jsonl `1e91e3a0…` (651 REM keys; partitions
CORPUS_DEVELOPMENT 137 / HELDOUT 13 / RESERVE 67 /
CANDIDATE_NEW_SEALED 434; 1,102 attestation records;
368 texts, 335 development / 33 held-out; 41
candidate-grade Object rows; 18,612 page units).
Construction (§3): the universe is the join's
CORPUS_DEVELOPMENT attestation records; tiers T1–T5
are assigned by the verification carried on file, with
demotion to T4 by default; splits are grouped by
object and by witness family under the closure rule;
test membership and the manifest hash are pinned
before any training exists; the construction-integrity
gates G-C1..G-C5 are set at drafting, with no
performance figure among them; §3.5 states the scale
honestly against the census guidance. Recogniser
design (§4): cursive line-level CTC with the
language-model stages off; hieroglyphic detection and
classification over the 23 classes with explicit
reading order; the ŷ_visual / ŷ_assisted two-output
contract (rescoring restricted to the visually
admissible set; the prior never introduces an
unsupported sign); abstention first-class, never
prior-filled; sign error rate and calibration as the
metrics of record; the two tracks evaluated
separately; a conformance preflight before any
scoreable output on new material. Performance bars
are expressly reserved to the first evaluation
registration; the gates proposed in the commissioning
analysis (50 held-out inscriptions, SER ≤15%/≤25%,
precision ≥98%) are recorded as proposed and are not
adopted. Recogniser output under this design is
pre-annotation for human adjudication, never the
transcription of record.

## What the registration does not do

It constructs no benchmark, trains no model, and
produces no recogniser output. It moves no standing:
Spec 097's, Spec 119's, and Spec 123's records stand
exactly as filed. The protected partitions (the 33
held-out texts, the validation reserve, the 434 newly
acquired sealed texts) are excluded from every tier
and every split by rule and were not opened. The 41
Object rows enter as grouping keys only and stay
candidate-grade; no Object row is promoted.

## Package

`specs/125-meroitic-sign-recogniser/` — spec.md,
claims.md (C125-1..C125-7), plan.md, tasks.md
(T001–T009), test-cases.md (TC-125-01..TC-125-04),
aee-claims.json, records/ (tc125-01-package-form.py,
tc125-02-package-pins.py, tc125-03-04.py, the AEE
assessment, the registration cascade record, this
record, history-ledger.md).

## Test cases at registration

All four registration test cases pass (payload exit 0
each), executed in the worktree of record over the
pinned custody objects, and re-executed at the
landing base (`7a518933`, the Spec 129 execution
landing) with the same result:

- TC-125-01 — package form.
- TC-125-02 — object pin reproduction: all six pins
  verify byte-exact; every filed figure of §2
  reproduces from the pinned files.
- TC-125-03 — construction and design form.
- TC-125-04 — consequence and non-interference form.

The four cases were re-executed again at the final
landing base (`973d53a1`, the Spec 126 registration
landing) with the same result.

## AEE assessment

Outcome **iterate**; 7 claims assessed; 32 failure
modes; all 7 claims draft-capped below the 0.70
confidence threshold. Filed byte-identical at
records/aee-assessment-2026-12-07.json, SHA-256
`dc15e1f8acbb2cd4c31a365e65707a0c5278b64dc778d9071e266739e338f113`.
The engine's epistemic-ledger append refusal ("line
17: previous_hash mismatch") is the pre-existing
inconsistency also seen in the Spec 120, 123, 124,
128, and 129 cascades; the ledger file is unmodified
and the refusal is not the assessment's verdict. The
assessment ran through the shim invoking the same
installed `aee` package from the current `glossa-ci`
venv (the tower's `aee` launcher carries a stale
interpreter path); the adapter's generated `.specify/`
files were removed after the assessment copy was
filed, following Spec 128's cascade practice.

## Dependency and merge order

Benchmark construction follows as T009 under a
follow-up branch off this merged registration, on
this registration's terms; no training runs under
any task of this spec. The package was authored and
TC-verified on 2026-12-07; the registration cascade
was interrupted that evening by a platform
execution-risk notice (filed in the WS-3 execution
record) and was completed on 2026-12-09 under the
owner's direction. The cascade was first executed
over origin/main at `7a518933` (the Spec 129
execution landing) and PR #915 opened; before it
landed, the Spec 126 registration merged (PR #914,
main at `973d53a1`), taking the next ledger state
and re_derivations[50]. Under the ordering rule the
cascade was re-executed over that head, taking
re_derivations[51]; the cascade record carries both
passes with their figures.
