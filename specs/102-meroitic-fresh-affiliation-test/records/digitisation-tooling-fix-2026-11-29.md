# Spec 102 — Digitisation Tooling Fix: Independence Enforced, Builder Tokenisation Quarantined (2026-11-29)

**Label: PRE-FREEZE MACHINERY REPAIR.** This record files the code fix
referred out of Round S: findings S-RT-R18 and S-RT-R19 of the red team
and unit S-M-8 of the Meroitic Co-scientist session, adjudicated at
section 8 of `specs/091-anchor-comparison-integrity/records/coscientist-sweep-adjudication-2026-11-29-round-s.md`
("REFERRED to the separate tooling act"). Executed in the owner-cleared
clone `round-s-tooling-fix-20261129` on tower-compute (clearance given
by the owner in the Glossa-Lab chat, 2026-11-29: "Clear work inside
round-s-tooling-fix-20261129"), on base main `22860323` (merge of
PR #846). This fix changes no gate, no floor, and no registered term
of Spec 102: the registration text, G-1 and G-2 are untouched, no gate
ran on any data, nothing was frozen, and no Meroitic form was scored.

## 1. The defects as found

1. **Independence recorded, not enforced (S-RT-R19, High).**
   `is_checked(row)` tested only `adjudication_state`/
   `adjudicated_form` and `check_pass_state`/`first_pass_state`. It
   never read `same_pass_flag`, `first_pass_transcriber`, or
   `check_pass_checker`: a row with `same_pass_flag = True` and
   `check_pass_state = agree` was CHECKED and entered the vocabulary.
   The registration (section 5.3) requires same-pass work to be
   marked, not silently passed; the mark existed, its consequence
   did not.
2. **The same list twice passed the check pass (S-RT-R19 / S-M-8).**
   `check_pass(pass_a, pass_b)` diffed two lists; nothing verified
   the lists came from different passes or people. The same list
   submitted twice returned zero disagreements and a full checked
   set. The CLI compounded it: its row normalisation stripped the
   identity and check metadata (transcriber, checker, states,
   same-pass flag) before comparison, so the CLI path could compare
   strings but could not certify the check protocol at all.
3. **An undocumented state was accepted (S-RT-R19).** `is_checked`
   accepted `first_pass_state = "extracted_partial_checked"`, a
   value absent from the schema's enum for that field
   (`pending | transcribed | complete`) — the partial run's bridge,
   sitting in the production checked rule.
4. **The builder transported the extraction's tokenisation
   (S-RT-R18, Medium).** `build_vocabulary` copied each input row's
   `form_norm` into the output entry and computed
   `single_token_entry_count` from `form_norm` when present, falling
   back to the raw form only when it was absent. The output format
   (`spec102-gold-lexicon-form-v1`) thus had a slot that transported
   whatever tokenisation an upstream process supplied, and a
   counting rule that preferred it — with `form_norm` nowhere
   defined (who produces it, by what rule, from which field). The
   Meroitic session's boundary is carried: this was a future
   token-count/provenance hazard, not a demonstrated quarantine
   breach; no partial vocabulary entered a gate and nothing froze.
5. **Three further builder defects (S-M-8).** The builder never
   invoked `validate_workbook_row`: a row the validator rejects
   (for example a page outside its section range) was still emitted
   in normal mode. A nonempty `adjudicated_form` overrode the
   transcribed form even with `adjudication_state = "none"`.
   Duplicate entry IDs silently collapsed in the check-pass
   dictionaries, hiding a row rather than reporting a conflict.

## 2. The fix

In `specs/102-meroitic-fresh-affiliation-test/tools/`:

**`digitisation_tools.py`**

- `is_checked` now enforces independence on the agree path: the
  schema enums hold (`check_pass_state` in {agree, checked_agree},
  `first_pass_state` in {transcribed, complete} — the undocumented
  `extracted_partial_checked` is no longer accepted), `same_pass_flag`
  (boolean or string form) must not be set, and the recorded
  `first_pass_transcriber` and `check_pass_checker` must both be
  present and different. The adjudication path is unchanged: a
  same-pass row is checked only when an adjudication is recorded
  (`adjudication_state = adjudicated` with an adjudicated form), as
  the schema already provided.
- `check_pass` refuses the same list submitted as both passes: it
  raises `ValueError` when the two arguments are the same object or
  have identical contents. Per entry, agreement between two passes
  that record the same transcriber is reported under
  `independence_failures` and never enters `checked_entry_ids`.
  Duplicate entry IDs inside a pass are reported under
  `duplicate_entry_ids`, excluded from comparison and from the
  checked set — reported, never silently collapsed.
- `validate_workbook_row` additionally rejects any
  `first_pass_state`, `check_pass_state`, or `adjudication_state`
  value outside the schema enums.
- `build_vocabulary` runs `validate_workbook_row` on every row:
  invalid rows are excluded with reason `invalid_workbook_row` and
  their errors listed, in both normal and partial mode (partial mode
  is labelled and unscored, but it is not a validation bypass).
  Duplicate entry IDs are excluded with reason
  `duplicate_entry_id`. The emitted form is the adjudicated form
  ONLY when an adjudication is recorded; otherwise the transcribed
  form. `form_norm` is not copied into the output and is not used
  for any count: `single_token_entry_count` is computed from the
  emitted form itself by whitespace split, the builder's stated
  tokenisation rule.
- The CLI `check-pass` path no longer strips identity or check
  metadata: workbook fields survive normalisation into the
  comparator, and a refused comparison exits nonzero with the
  refusal stated.

**`transcription_workbook_schema.json`** (documentation-level only;
the schema id `spec102-transcription-workbook-v1` and every field
definition are unchanged)

- `checked_rule` restated as the rule now enforced, including the
  independence conjuncts and the rejection of undocumented states.
- The `same_pass_flag` note now states its enforced consequence.
- A `form_norm_provenance` entry defines `form_norm`: not a workbook
  field; produced upstream by the custody extraction's normalisation,
  by that extraction's own tokenisation of the extracted form;
  extraction-side diagnostic metadata only; the builder neither
  carries it into the vocabulary file nor uses it for any count; a
  future freeze that wants a different token basis must pin it in
  the freeze record.

**`test_digitisation_tools.py`** — ten regression tests added, one
per defect class (section 3). One fixture-construction change: the
three pre-existing check-pass tests now build their second pass with
a `row_b` helper (a different transcriber, the first pass's
transcriber as checker), because two identical lists from one
transcriber are precisely what the repaired harness refuses. Every
pre-existing assertion is unchanged.

## 3. Fixture evidence

Run on tower-compute, 2026-11-29, on the fixed code:

- Digitisation fixture suite: **17 of 17 PASS** — the 7 original
  tests (planted discrepancy classes 8/8 caught, clean pair checked,
  gloss/concept separation, page-range validation, checked-only
  builder, builder edge cases, partial-mode labelling) plus 10 new
  regression tests: same list twice refused (same object and
  identical copy); same-transcriber pair reported as an independence
  failure and not checked; same-pass flag not checked unless
  adjudicated; transcriber must differ from checker (and both must
  be recorded); undocumented `first_pass_state` rejected by
  `is_checked`, by the validator, and by the builder; builder
  ignores `form_norm` (the S-RT-R18 counterexample — raw form
  "aa bb" with legacy `form_norm` "aabb" — now counts as it reads:
  not single-token, and no `form_norm` key in the output); builder
  excludes invalid rows with reasons; adjudicated form used only on
  a recorded adjudication; duplicate entry IDs excluded and
  reported in both the builder and the check pass; the CLI path
  preserves identity fields and refuses a same-file comparison.
- **Every one of the 10 new tests fails on the pre-fix code**
  (verified individually against `digitisation_tools.py` at
  `22860323`) and passes on the fixed code. The extended suite as a
  whole fails on the pre-fix code at the first defect it reaches.
- Spec 102 fixture suite (`tools/test_execution_machinery.py`):
  **13 of 13 PASS** on the fixed tree. This is a fix-time re-run,
  NOT the freeze-time re-run: the execution registration's
  precondition (fixture suite re-run filed with the freeze) remains
  owed at the Spec 102 freeze and is not discharged by this record.

## 4. Behaviour changes on future runs, stated plainly

- The partial custody run filed 2026-11-28 stands exactly as filed:
  its output is custody-held, hash-pinned in its own record, and was
  not re-run or altered here. Two of its filed figures are
  basis-bound to the pre-fix builder and are superseded as the
  builder's behaviour, not as history: the 111 single-token count
  was computed on the extraction's `form_norm` tokenisation (as the
  2026-11-28 record itself states), and its rows were not put
  through workbook validation. Any future partial re-run under the
  fixed builder derives token counts from the emitted forms and
  excludes rows failing workbook validation, with the reasons
  listed in the output.
- No other filed result is affected: no gate has ever consumed the
  defective paths (the defects were pre-freeze, the book has not
  arrived, and the vocabulary builder's only real-data run is the
  labelled partial run above).

## 5. File hashes after the fix

- `digitisation_tools.py` SHA-256 `ca381d5ac3a10bbc1e8714ca52c2f6f8859f09eaef4ec32c354dcd8d45dd82c4`
- `test_digitisation_tools.py` SHA-256 `75ade96d640db02f6ff5739da2afca8dc848f31b4b69a51b2837533d9470b922`
- `transcription_workbook_schema.json` SHA-256 `f21e6d96d6eff6ffb84eed72cc127fedefd67903de94db3412b11e6f7615be90`

(Pre-fix hashes are filed at section 6 of
`records/digitisation-tooling-2026-11-28.md`.)

**AI disclosure:** executed by an AI agent (Muse, via Muse) at the
direction of Tristen Pierson, per constitution sec. VI.
