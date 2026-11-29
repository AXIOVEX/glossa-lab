# Spec-kit + AEE currency audit (2026-11-28)

Commissioned by the owner's order of 2026-11-28 in the
Glossa-Lab chat ("make sure we update spec-kit + AEE
specs and tests and docs to make sure it is fully up to
date"). Audited head: main `4dc35ef1` (merge of PR
#830). The census ran first at `bd5e3332` (merge of
PR #829); the one concurrent landing in between,
PR #830 (Spec 109 Stage 4 corrected preflight,
records only), was re-censused on arrival and is
reflected below and in the Spec 109 correction.
Method: every spec directory in `specs/` (114
directories, 001–113 with historical duplicates and
one gap) checked member by member against the program
record — each spec's own records, the claims ledger
(`glossa-indus/ledger/claims.jsonl`, 1,180 lines), and
the merged PR history. The audit corrects descriptions
to match the record; it moves no standing, verdict,
gate, floor, or registered design, and it edits no
registered text: every correction is an appended,
dated section.

## Verification suites on the audited tree (payload verdicts)

- `tools/ledger/validate_ledger.py`: RESULT PASS,
  exit 0. 1,180 entries (1,130 claim, 19
  reclassification, 31 annotation); falsifier coverage
  1,121 of 1,130 claim entries (bundle population
  1,107/1,107; extracted 14/23 — the nine without a
  falsifier field are the E6-era extracted claims whose
  falsifiers ride their supersession chains, as filed).
- `tools/ledger/check_ledger_gate.py --all`: 32 PASS /
  0 FAIL / 1 NOT-RUN, RESULT PASS, exit 0.
- Freeze gate: `check_freeze_gate.py --all` PASS,
  exit 0; machinery tests 25 passed.
- Ledger-gate teeth battery
  (`backend/tests/test_spec086_ledger_gate.py`):
  67 passed, exit 0.
- Full per-job CI verdicts ride the landing PR of
  this audit (10 jobs); a zero-step or skipped job is
  NO VERDICT under the program's rule and is reported
  as such, never as green.

## Claims and AEE consistency (all 114 spec directories)

For every claim bundle in every spec directory
(`aee-claims.json` plus the supplementary bundles
`claims.json`, `claims-revision.json`,
`claims-m2-reregistration.json` where they exist),
each claim was compared with the ledger's canonical
entry under its `<spec-dir>/<claim-id>` key.

- Zero stage/status mismatches between any bundle and
  the ledger, for every claim present in both.
- The supplementary bundles carry exactly the claims
  absent from `aee-claims.json` in Specs 090
  (C090-17..24), 097 (C097-7..11), 107 (C107-7..11 in
  `claims.json`, C107-12 in
  `claims-m2-reregistration.json`), 110 (C110-7..11),
  and 112 (C112-8..11): package form consistent.
- Every own-spec claim named in any `claims.md` is
  present in that spec's bundle set.
- Specs 001–025 produced no bundle/ledger discrepancy
  under the automated census.

## Corrections landed by this audit (dated appends only)

1. **Spec 109, spec.md §13 (status update).** The head
   status described registration with execution to
   follow; Stages 1, 2, and 4 have executed, the G1
   line has closed after three generators at the same
   floors, and Stage 4's conformance carries the
   Round Q derangement qualification, answered the
   same day by the corrected preflight's PASS in
   full under true derangements (PR #830). The
   append states the executed position with its
   record pointers.
2. **Spec 110, spec.md §9 (correction pointer).**
   The registered design text names A4 "bigram mutual
   information"; Round Q item Q-I-1 established A4 is
   H_all − H(Y|X) and is algebraically linked to A3.
   The append points the spec's reader to
   `records/correction-2026-11-28.md`, which governs
   the identification. Registered text not edited;
   verdicts stand on the quantities as computed. No
   unqualified derangement text exists in Spec 109's
   spec-level documents (checked: the Stage 4
   registration and its qualification live in its
   records, where they belong).
3. **Spec 112, spec.md §9 (status update).** The head
   status asserted no corpus output of any kind
   exists; both preflight executions ran the same day
   and the study closed as filed, with the Round Q
   calibration account filed. The append states the
   executed position.
4. **Spec 113, spec.md §10 (status update).** The
   head status asserted no channel had been executed;
   waves 1–2 executed the same day (Channels 1–3
   preflights passed, Channel 2 closed and
   re-registered and passed, W3 design and admission
   amendment, W4 assemblies, Belmonte custody). The
   append states the standing position.

## Status accuracy, modern era (090–113), per spec

Clean (status line is the adoption/registration act
of record, outcomes in the spec's records, no false
present-tense assertion): 090, 091, 092, 093, 094,
095, 096, 097, 098, 099, 100, 102, 103, 104, 105,
106, 107, 108, 111. Of note: Spec 101's "NOT
EXECUTED" is accurate for its own package (its claim
C101-1's adjudication stands in Spec 107's cycle-1
record and the ledger); Spec 102's "NOT EXECUTED" is
accurate (armed, book-gated); Spec 111's status
already reads REGISTERED AND EXECUTED. Corrected:
109, 110, 112, 113 (above).

## Test cases

`test-cases.md` is present in every spec of the
current package convention (098–113); the files
define the cases and carry no embedded result claims
to go stale — results stand in each spec's records.
Specs 001–097 predate the convention in graded
degrees (test and verification material in spec.md,
records/, protocols, and `aee/` directories); see
the substantive findings.

## Docs surfaces

README.md, LEDGER.md, and `docs/` carry dated,
historical-form content; no live spec or claim totals
exist on those surfaces to go stale (checked by
search for current figures). `docs/replication-index.md`
is explicitly scoped to Specs 036–074 and dated
2026-10-25. No doc correction was required.

## Substantive findings (reported, NOT fixed by this audit)

1. **45 bundle claims were never intaken into the
   ledger**, across 14 F-era specs: 035 (1), 036 (3),
   038 (1), 043 (1), 053 (1), 062 (6), 063 (1),
   064 (7), 065 (3), 067 (11), 068 (1), 071 (1),
   074 (5), 078 (3). The bundles carry the claims;
   the ledger holds only a subset for each of those
   specs (e.g. Spec 067: 4 of 15). Intaking them now
   would append ledger entries and move the canonical
   pins — a record change, outside a currency audit's
   remit. Filed here for a future owner-ruled intake
   decision.
2. **Uniform stage-field artifact of the F-era
   intake form**: in 37 specs (026–034, 037, 039–042,
   044–048, 050–052, 054–061, 066, 069, 070, 073,
   075–077), bundle claims record `stage: null` while
   the ledger records stage `created` at intake;
   statuses agree everywhere (draft). The bundles of
   frozen specs are hash-pinned, so backfilling the
   field would break the freeze gate; the ledger is
   canonical. The same form appears ledger-side in 44
   claim entries carrying `stage: null` (Spec 072's
   F-claims, C084-12, C090-17..24, C097-8 among them),
   statuses present throughout.
3. **Pre-convention layouts**: specs 001–097 predate
   the `test-cases.md` package member in graded
   degrees. Retro-fitting the member onto closed
   specs would fabricate records; the material stands
   in the forms filed at the time.
4. **Numbering irregularities of record**: no
   Spec 085 directory exists (084 is followed by
   086), and three numbers are duplicated across
   distinct directories (021, 025, 026). Historical;
   no act taken.

## Landing

This record and the four spec.md appends land in one
PR under the program's discipline (genuine per-job CI
green, branch deleted in the merge motion, git-blob
read-back verified). PROGRAM-STATE carries the audit
summary.

---

## Round S dated note — the scope of "zero mismatches" (2026-11-29)

Appended 2026-11-29 under the Round S adjudication
(`specs/091-anchor-comparison-integrity/records/coscientist-sweep-adjudication-2026-11-29-round-s.md`,
finding S-RT-R15). The original audit stands unedited.

The audit's assurance at §"zero stage/status mismatches
between any bundle and the ledger, for every claim present
in both" is scoped exactly as its last clause states:
**present in both**. The population the audit itself got
wrong — the 45 F-era bundle claims it reported as never
intaken — is by construction outside that assurance: a
claim absent from one side cannot mismatch. The assurance
therefore does not cover, and must never be quoted as
covering, the presence/absence question; it covers
stage/status agreement over the intersection only. The
audit's census method is impeached on exactly that point:
its entry-ID census misread presence, and the correction
of record is the F-era intake's proposition-level census
(all 45 already canonical as evidence instances), not this
audit. PROGRAM-STATE's stale "never intaken" bullet beside
the F-era discharge is corrected in the Round S landing.

**AI disclosure:** appended by an AI agent (Muse, via
Muse) at the direction of Tristen Pierson, 2026-11-29.
