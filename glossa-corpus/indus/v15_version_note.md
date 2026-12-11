# Preprint v15: Version Note (correction version, December 2026)

**Status.** Version 15 is a correction version. It withdraws the defective dictionary citations on which part of this paper rested, revokes the confidence tiers those citations had earned, and restates the current standings. No reading was changed. The Indus script remains undeciphered, and no reading in the paper is established.

The paper's title page carries the concept DOI, 10.5281/zenodo.20379070, which resolves to the latest version. The version DOI for version 15 is the DOI Zenodo assigns to the record this note is deposited with. Version 14, the version this correction was prepared from, is Zenodo record 24656611, version DOI 10.5281/zenodo.24656611. Section 6 of the paper identifies the version 15 text by this version note and the SHA-256 hashes recorded here.

**What was wrong.** In May 2026 an AI agent wrote entry numbers for Burrow & Emeneau's A Dravidian Etymological Dictionary (2nd ed.; DEDR) into the program's scripts as fixed tables, from model memory. No script that assigned an anchor a DEDR number opened the dictionary or a dictionary dataset for that assignment. Later checks treated the presence of those numbers, or of a DEDR tick generated from them, as evidence, and one later validation check compared the anchors against a reference table carrying the same wrong numbers.

The defect was exposed from outside. The GitHub contributor shivaraj-arch flagged six wrong upstream numbers in a proposed contribution to the public repository; all six were genuinely wrong, and auditing that flag led to the census reported in the paper. The credit is for exposing the defect. The proposed contribution itself was not adopted, and nothing in this correction endorses its table, readings, or citations.

A census of the whole repository found 27,226 DEDR occurrences in 617 files. Of 1,018 numbered claim families, 74 are correct, 783 cite the wrong entry, 30 are adjacent or related, 17 mismatch in sense, 112 could not be verified because no claimed word could be extracted at the location, and 2 cite a number that is not a DEDR entry at all. There were also 533 unsupported DEDR ticks.

**The correction.** The correction is delete-only. Every DEDR entry number, tick, placeholder, and statement of DEDR support has been removed from the program's current records and from the paper, and no replacement citation has been inserted. All 287 readings in the current register are identical to their pre-correction values. What changed is what may be claimed for them.

In the current 287-reading register the tiers move from 166 HIGH / 5 MEDIUM / 3 LOW / 113 CANDIDATE to 45 HIGH / 69 MEDIUM / 60 LOW / 113 CANDIDATE. The strict core moves from 94 to 73 readings (43 HIGH, 30 MEDIUM), covering 4,881 of 7,002 corpus tokens (69.71%). Coverage means only that the model assigns a candidate reading to a sign; it does not mean the reading is verified. Nineteen readings move to class R (requires revalidation) pending a real re-derivation. The former 94 now stand at 3 E + 47 I + 23 R + 3 P + 18 U; the current strict 73 stand at 3 E + 47 I + 6 R + 3 P + 14 U.

Analyses run on the historical 161-sign and 157-sign sets were not rerun on the corrected tiers. They are reported in the paper as the record of those runs, and their labels and coverage figures are not current. Appendix E of the paper gives the census method, its limits, and the full accounting.

**Where the text lives.** The corrected register and correction records are in the public repository, https://github.com/AXIOVEX/glossa-lab, at the repository revision the paper identifies in Section 6. Deposited on Zenodo with this record:

- `pierson_2026_indus_decipherment_v15.tex`, the version 15 source (identity below).
- `pierson_2026_indus_decipherment_preprint_v15.pdf`, the deposited build.
- This note.

**Identity of the deposited text.**

- Source SHA-256: `e5b9f619b68ae2a1d4d4cfc3b2e58d259a0dfd444183e24608f062095bff63d9` (253,346 bytes). It was prepared from the deposited version 14 source (SHA-256 `eda0ccbd9c195d3ad55a6b178cd96a4716dad04c4b3029f6b8b038885247b04a`), whose identity was proved from the deposit record and its version note before any edit was made.
- PDF SHA-256: `511ac65699def7d511c056a9eb199ea19b4ed18f7f6878f0033ea1bf745bf855` (62 pages, 406,656 bytes).
- Build: LuaLaTeX (TeX Live 2026), zero errors, zero undefined references or citations.
- Word count: 37,778 (default pdftotext extraction, whitespace split); the printed figure in the paper's end matter equals the measured figure on the deposited build.

**Review.** Before deposit, the exact PDF identified above went through the program's Co-scientist review loop. Earlier rounds returned corrections that were adjudicated and applied, and the final round was a fresh review of all 62 pages of this exact hash, which returned no corrections or recommendations. That review was a review of the PDF itself. It did not independently inspect the source file, the repository, the original corpus, or the underlying execution records, and it is not independent validation of the proposed readings.
