# Spec 131 — Indus paper v15 registration

**Status: PREPARED 2026-12-11, NOT COMMITTED OR LANDED. v15 is prepared, clean-reviewed, and awaiting owner deposit approval; it is NOT deposited. v14 remains the deposited version (DOI 10.5281/zenodo.24656611).**

## Commission and provenance
Owner cleared the v15 checkout 2026-12-11. Base main `d71ff600fce46d6ee1e15f55a7a10814778249b2` (Spec 130 landing); specs through 130 in-tree, so 131 is next. This spec registers only the prepared correction paper. It authorizes no deposit, publication, contributor contact, commit, push, PR, or merge in this leg, and makes no foundation-code edit.

V15 withdraws the defective May 2026 DEDR citations delete-only, revokes tiers they earned (Spec 130 act), restates standings, and changes no reading. Candidate model, not a decipherment; the script remains undeciphered. Historical 161/157 analyses were not rerun and are bounded as historical. shivaraj-arch is credited in the paper for exposing the defect; that contribution was not adopted or endorsed.

## Exact identities
- PDF `glossa-corpus/indus/pierson_2026_indus_decipherment_preprint_v15.pdf`: SHA-256 `511ac65699def7d511c056a9eb199ea19b4ed18f7f6878f0033ea1bf745bf855`, 406,656 bytes, 62 pages.
- Living source `glossa-corpus/indus/pierson_2026_indus_decipherment.tex`: SHA-256 `e5b9f619b68ae2a1d4d4cfc3b2e58d259a0dfd444183e24608f062095bff63d9`, 253,346 bytes, byte-identical to the reviewed source. Its invisible TeX header comment still says "Candidate text; not deposited." and was not changed.
- Packaged note `glossa-corpus/indus/v15_version_note.md`: SHA-256 `c104508de4a78ea2d38126db9cad67ff83936f3675a92709b9b621f107989c5e`, 5,142 bytes. It is byte-identical deposit-package text written for a future deposit record; its prospective deposit wording is NOT a current status claim. This spec and `CHANGELOG-v15.md` govern current status.

## Epistemic boundaries
A dictionary attests a word, not a sign reading. Clean review of the PDF is not independent validation of readings, repository, corpus, dictionary, or execution records. Coverage means candidate assignment only. No new decipherment work, reading, tier, class, or corpus statistic is minted here.

## Cascade gate
Ledger intake and the settling/map cascade are NOT run in this uncommitted leg. Repo convention (Specs 123-130 and the Spec 130 runbook) requires a registration commit first: settling `code_version` is HEAD and departure acts must name the registration commit as `superseded_by_commit`. Naming base `d71ff600...`, which does not contain Spec 131, would be false provenance. After an authorized registration commit, run intake/cascade in full over that exact tree (see plan.md), then lanes. Parallel foundation work must be settled in that tree first or the cascade re-executed.
