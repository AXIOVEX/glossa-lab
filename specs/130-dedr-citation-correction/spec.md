# Spec 130 — DEDR citation correction

**Status: PREPARED 2026-12-10, NOT LANDED. No push, PR, merge, external comment, deposit change, standing/tier/count change, ledger intake, or pin move is authorized by this preparation.**

## Commission and provenance
Owner order 2026-12-10: census DEDR repo-wide and prepare the correction. Base main `94fb49d0636121e4c2f3c72c0f0694195fab42d4`; next spec number re-verified as 130 (specs through 129 on that base). The defect was exposed by external contributor shivaraj-arch in PR #919 (2026-12-10), whose six flagged upstream numbers were all genuinely wrong; the PR itself was not merged, for reasons recorded in the audit. This credit does not endorse or adopt PR #919, its table, readings, or Kittel citations.

## Epistemic boundaries (H13)
A dictionary attests a word, not a sign reading. Deleting a citation mints no claim about a reading. Census family extraction has stated nearest-field noise; 112 claim-not-extracted families and 2 nonexistent-5765 families remain unverified as entries. Historical scripts/outputs/freezes/deposit text are evidence and stay byte-unchanged. A correction script is not a research phase (H15/H23); no graph nodes are minted and no anchor data is hardcoded (H16).

## Findings of record
27,226 occurrences in 617 files; 1,018 numbered families: 74 correct, 783 wrong-entry, 30 adjacent-or-related, 17 sense-mismatch, 112 claim-not-extracted, 2 nonexistent 5765; 533 ticks. Mechanism: May 2026 AI-hardcoded dictionary literals from model memory, never looked up; Phase-132 V08 validated against the same wrong table. No filed statistical verdict, ledger claim verdict, or identifiability outcome was computed from the wrong numbers. Confidence labels and WP5 premise for 19 class-I rows are substantively damaged; v14 does not auto-change.

## Prepared correction
Public anchor tables have unverified DEDR numbers, ticks, placeholders and support wording withdrawn (readings/confidence unchanged); foundation NEW-S and solid-claims DEDR certification retired/corrected; signs API/UI no longer serve/display a DEDR reference; CITATIONS, DATA_LICENSES and ATTRIBUTION record DSAL reference use; a mechanical guard test covers named live surfaces with a census-generated verified allowlist and an explicit historical exemption list.

## Owner rulings still required (not assumed)
1. Class/tier disposition of the 19 rows and manufactured HIGH tiers generally, including strict-core membership in the same act.
2. Canonical `backend/reports/INDUS_FINAL_ANCHORS.json`: correct live fields and pay the pin cascade, or preserve historical basis strings with a versioned overlay wired into every served path. Recommendation in the governance analysis was correction with acts, but it expressly said the owner rules. This prepared branch therefore preserves that file byte-for-byte, suppresses its DEDR reference in the signs API/UI, and does not intake claims or move ledger pins until the ruling, because intake/cascade over an undecided canonical would have to be redone and could bend gates.
3. Delete-versus-re-derive beyond the deletions prepared here; verified replacements only where the census read the entry, and no replacement is inserted into public anchor rows in this preparation.
4. Paper v15 / Zenodo, Academia, ResearchGate correction (separate owner act).
5. Landing, push, PR, and any contributor reply exact text.
6. Indus maintenance scope: this is correction of the program's own record, not new decipherment work.

## Non-interference
No reading, class, tier, count, ledger verdict, Spec 098 outcome, corpus statistic, paper of record, or deposit .tex changes in this preparation. Actions are billing-locked; any landing PR must state the local-CI substitution, with Actions re-run owed as verification debt only.

## Phase 1 execution (2026-12-10)

Owner rulings executed locally: canonical/live delete-only correction
(all live DEDR including census-correct numbers; 74 correct relations
only in the allowlist), 19 rows to R, defective-gate tiers revoked,
strict membership recomputed in one act, audit v2/C091-13, pointers.
Former 94 3E/66I/4R/3P/18U -> 3E/47I/23R/3P/18U; tiers 166H/5M/3L/113C
-> 45H/69M/60L/113C (121 changes); strict 94 -> 73 (43H/30M),
4,881/7,002; Q4 S59/N31/M3/A1. Records: `records/canonical-act.md`,
`canonical-act.json`, `anchor-support-audit-v2.json`,
`phase2-cascade-owed.md`. Claims intake, pin cascade, Lane 3, push/PR/
merge, paper v14: NOT done. T401-T403/T501 remain uncommissioned.
Credit: shivaraj-arch exposed six genuinely wrong upstream numbers in
PR #919; PR not merged and not endorsed.
