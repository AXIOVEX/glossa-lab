# CHANGELOG — Indus preprint v14 (against v13)

**Base.** v14 is built from the deposited v13 text: Zenodo
record 24650129, version DOI 10.5281/zenodo.24650129. Base
source SHA-256
`e54d0d5ee046972adfd292094a1408503fd74c26e9455f4dcda0120e7c875442`;
base PDF SHA-256
`1f8021b12d9f885f818b60d278e3227c324ef42755fc4c74c12f6866e5c79ee2`.

**The changes.** Ten wording corrections from the program's
Co-scientist review loop, each sustained at adjudication,
held for the owner, and ruled "apply" by the owner on
2026-11-29. Each is applied in the session's proposed wording
verbatim. No claim, reading, verdict, standing, or reported
result changes.

1. **L-I-1** (abstract; §5 conclusion opening; §6). The
   blanket "counts cannot be re-run until the Holdat corpus
   is released" statements are replaced with the bounded
   distinction: the original corpus CSV is not publicly
   available, and the derived sequence file in the repository
   reproduces the token and sign-type totals, the bigram
   counts, and the positional counts checked.
2. **L-I-2** (§3.31). The threshold-overlap caveat, which
   describes a case the stated thresholds cannot produce
   (positional fractions sum to one; every pair of cut-offs
   sums to more than one), is replaced with that statement.
3. **L-I-4** (§2.3). The held-out training sites are
   described without ranking: "three sites" and "the
   training sites" (Chanhu-daro, 78 seals, ranks sixth by
   §2.1's counts).
4. **L-I-5** (§5). The audit-chronology sentence names the
   v11 deposit instead of "this version's predecessor" (in
   v13 the predecessor is v12, deposited after the audit).
5. **L-I-6** (§6). The identification sentence now describes
   the version note's hash-based identification, which is
   what the deposited v13 note records (branch and SHA-256
   hashes, no freeze commit).
6. **L-I-7** (`CHANGELOG-v13.md`). The word-count difference
   is corrected in place: 29,089 against 28,763 is a +326
   tokenization delta, not +324.
7. **L-I-8** (§3.15). Shu-ilishu "provides the external name
   used in this inventory check", scoping the statement to
   its own check (§§3.26/3.28 report tests of six and then
   25 names).
8. **L-I-9** (§3.14). Rakhigarhi is "the most divergent
   observed comparison for seven of the other eight sites"
   (Banawali diverges more from Mohenjo-daro, 0.2548, than
   from Rakhigarhi, 0.2496).
9. **L-I-10** (§2.2). Basis statements are assigned to the
   anchor table and evidence-type labels to the status audit
   (`ANCHOR_STATUS_AUDIT.csv`, `EvidenceType` column), which
   is where each is recorded.
10. **L-I-11** (§1.3 item 7; §6). The Basis column's
    completeness is bounded: it is blank for 25 MEDIUM
    readings (21 of which also lack a DEDR entry), all 25
    retaining Source pointers; §6 now states the column is
    nonblank on 372 of the 397 rows.

The applications are recorded in the recommendations ledger
(`specs/091-anchor-comparison-integrity/records/coscientist-recommendations-ledger.md`,
rows L-I-1, L-I-2, L-I-4 to L-I-11, all done) and landed by
PR #866 (merge `5820dc8e`, CI run 46280152386, 10/10
genuine).

**Version mechanics.** Version line and end matter read
"Preprint v14" / "End of Preprint v14"; the front note gains
one sentence identifying v14's difference from v13; §6
identifies the v14 text and its base. No version DOI is
carried: v14 is not deposited (see Status).

**Build.** LuaLaTeX (TeX Live 2026, tower-compute toolchain),
two passes, zero errors, zero undefined references or
citations. 50 pages. Printed word count 29,275, the measured
fixed point on this build (method: `pdftotext | wc -w`,
rebuilt to the fixed point).

**Identity of the v14 build.**
- Source: `pierson_2026_indus_decipherment_v14_deposit.tex`,
  SHA-256 `eda0ccbd9c195d3ad55a6b178cd96a4716dad04c4b3029f6b8b038885247b04a`.
- PDF: `pierson_2026_indus_decipherment_preprint_v14.pdf`,
  SHA-256 `2fd28e03591c158f48371e52c8e71ee2f4c4135c5203b72a12b9987fd919eb55`.
- The full text diff against the deposited v13 source is
  confined to the ten corrections above; the further diff
  from the corrected source to the v14 source is confined to
  the version mechanics (header comment, version line, one
  added front-note sentence, the §6 version sentence, the
  end line, and the printed word-count figure). Both diffs
  are preserved with the loop's build evidence.

**Status.** BUILT AND HELD — not deposited. The owner's
general deposit hold of 2026-11-29 stands (no deposits until
the Co-scientist loops close and work in progress finishes);
a v14 deposit would additionally require the loop's next
round on this exact v14 text before it could finalize.

**Deposit addendum (2026-11-29).** DEPOSITED the same day on
the owner's direct order, which lifted the general deposit
hold for this item only. Zenodo record 24656611, version DOI
10.5281/zenodo.24656611, published 2026-11-29T16:07:52Z; the
record's description carries the cumulative text plus a
Version 14 paragraph in the record's established form.
Deposited files: `pierson_2026_indus_decipherment_preprint_v14.pdf`
(SHA-256 `2fd28e03591c158f48371e52c8e71ee2f4c4135c5203b72a12b9987fd919eb55`;
served MD5 `314e678529b46c405e3b3111db865e04` verified
identical to the local file),
`pierson_2026_indus_decipherment_v14.tex` (SHA-256
`eda0ccbd9c195d3ad55a6b178cd96a4716dad04c4b3029f6b8b038885247b04a`),
and `v14_version_note_DEPOSIT.md`. The deposited bytes are
exactly the built package bytes: no rebuild was made, the
title page carries the concept DOI (10.5281/zenodo.20379070)
by the series' convention, and Section 6 identifies the
version by its version note and hashes, the form the L-I-6
correction states. Academia work 181381094: the attachment
was replaced (served file downloaded through the profile and
hash-verified byte-identical), the Abstract field was set to
the v14 abstract verbatim (verified in page by length and
hash before saving and on a fresh load after saving; the
public page renders it and shows the DOI), and the DOI field
was set to 10.5281/zenodo.24656611. The edit form's More Info
box cannot carry the abstract (the form marks abstract-length
content "More Info is not valid" and blocks saving); it
stands empty, as found. ResearchGate: no edit, no budget
spent.
