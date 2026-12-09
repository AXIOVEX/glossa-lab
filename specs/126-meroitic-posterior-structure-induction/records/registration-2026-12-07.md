# Registration record — Spec 126 (2026-12-07)

Spec: `specs/126-meroitic-posterior-structure-induction/` — Meroitic
Posterior Structure Induction: segmentation, recurrent partials,
positional classes, and the numerical subsystem over the joined corpus,
under a real-corpus deciphered-control preflight. Branch
`spec-126-registration`; build of record: `origin/main` at `cda65e2b`
(the Spec 128 execution landing). This is standing part (2) of the
forward plan's five discovery parts (structure induction), in its
completion form under the owner's commission of 2026-12-07 (the full
analysis program across the corpus; WS-4 of the afternoon commission).
Registration only: no output exists, nothing was scored, and no
standing moved. The closures of Specs 112 and 114 stand exactly as
filed.

## The commission and the successor condition

Spec 114's claim C114-5 states that a further successor design is a new
registration on a new owner commission, outside that registration. The
owner's commission of 2026-12-07 in the Glossa-Lab chat (do all of the
commissioned analyses, cross language and context checks under similar
families included) is that commission; the prepared design record is
`hidden_files/commission-2026-12-07-pm/ws4-spec126-record.md` in the
goal's record tree, and its holdings bind this drafting: the fourth
design; the first under a new commission; the three failed statistic
families excluded as filed; the floors carried verbatim, never lowered;
the Q-M-1 calibration stated; the genuinely new information is the full
joined corpus of record and a real-corpus-shaped deciphered control in
the preflight. Execution in this worktree runs under the owner's
clearance given in the Glossa-Lab chat on 2026-12-07 18:31 ET ("Go
ahead with the worktree execution for Specs 125, 126, 127, 129 and the
Spec 123 landings").

## What was registered

- `spec.md` — §1 the study (four targets); §2 the corpus pinned (the
  joined corpus of record: 368 texts re-derived from the pinned
  inscriptions source reproducing the filed 335/33 split, the
  witness/attestation layer at its artifact pins, the Otten stream as
  filed since Spec 112; seal discipline over the 434 sealed and 33
  held-out texts; the post-audit gold morphology pin; the Latin
  control bytes pinned); §3 the design (posterior segmentation under a
  Chinese-restaurant inventory prior with Gibbs sampling and the
  median-probability filing rule, every constant fixed at drafting;
  partial proposals under the carried τ and shuffle constructions;
  positional-class slot induction with the positional-rank alignment;
  the numerical subsystem as its own target, its license the G2
  precedent plus a filed control measurement, no Meroitic floor);
  §4 the fixture proofs (carried builders; the joint design's text
  contrasts not carried, with the reason stated); §5 the preflight
  (P-0 the deciphered control, gated, ahead of P-1/P-2/P-3 at Spec
  112's floors carried unchanged, under this design's constructions);
  §6 non-interference with Specs 102/109/113; §7 the execution
  sequence; §8 kill criteria KC-1..KC-6; §9 the bound on what the
  study can show.
- `claims.md` + `aee-claims.json` — claims C126-1..C126-7.
- `plan.md`, `tasks.md` (T001..T012), `test-cases.md`
  (TC-126-01..06).
- `records/tc126-checks.py` — the executable registration-time checks.
  Result at registration: **ALL PASS** (78 checks): TC-126-01 (package
  form), TC-126-03 (design and gate form), and the pin half of
  TC-126-02 — every custody pin of §2 recomputes from the objects
  themselves (inscriptions `1e91e3a0…`, gold morphology `644a148d…`,
  gold lexicon `1215f194…`, mero-corpus `b7f3350c…`, join artifacts
  `b731c7dd…` / `3de92a48…`, Latin control `84ac8411…`, 169,899 bytes,
  byte-identical to the Spec 107/109 control of record).
- `records/aee-assessment-2026-12-07.json` — the AEE after-plan
  assessment, filed byte-identical to the generated assessment
  (`aee-after_plan-20261207T234944Z.json`, SHA-256 prefix
  `4ebbc5dc…`).

## Drafting corrections from development measurement

Two corrections were made to the package after its first commit,
from measurements taken during harness development (fixtures and
custody objects only; no ground truth was scored), and are filed
here so the registration's history is complete:

1. **Ground-truth re-extraction delta.** Re-extracting the ground
   truth by Spec 112's filed construction over the post-audit gold
   morphology pin of record (`644a148d…`) yields 1,917 forms, not
   the filed 1,719: the audit of 2026-12-05 corrected corpus_form
   values the extraction consumes (the -o, -le, and -lewi entries,
   lowercase e for the pre-audit file's capital E), collapsing the
   E/o stream duplicates (suffix union 24 → 20 strings; 465 forms
   added, 267 removed, 141 changed against Spec 114's filed
   extract). spec.md §2, §3.7, and §5 and TC-126-02 were corrected
   to state the delta and its cause on their faces; the floors are
   unchanged, and the freeze record will restate the delta before
   the preflight runs. The first drafting of §2 said the audit
   corrected only fields the extraction does not consume; the
   measurement disproved that sentence and it was replaced.
2. **Control seed registry.** spec.md §5 leg (ii) now names all
   four control shuffle/sampler seeds (20261213–20261216) as the
   frozen harness implements them.

## AEE

`run_aee.py assess --phase after_plan` over the seven claims (run
over the corrected bundle of the drafting-corrections note above):
outcome
**iterate** — 7 claims assessed, 32 failure modes found, all seven
claims below the 0.70 confidence threshold and draft-capped at
gather_evidence/iterate (FR-2.3), 14 residual unknowns recorded. The
adapter wrapper exited 2 because its append to the AEE epistemic
ledger was refused on the pre-existing inconsistency in that ledger
(the ledger file was not modified), as in the Spec 120, 123, and 124
cascades; the tower's `aee` launcher carries a stale interpreter path
from a retired venv, so the assessment ran through a shim invoking
the same installed `aee` package from the current `glossa-ci` venv,
exactly as in those cascades. The assessment's own outcome is
unaffected: iterate is the recorded outcome of record for draft-stage
claims in this program.

## Intake and cascade

The claims intake and the full registration cascade are recorded in
`records/registration-cascade-2026-12-07.md`, executed over fresh
main in landing order (PRs #905 and #908 precede this registration in
the merge order; the cascade figures are taken against the ledger
state those landings produce).
