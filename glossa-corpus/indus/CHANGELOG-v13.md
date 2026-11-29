# CHANGELOG — Indus preprint v13 (against v12)

**Base.** v13 is built from the deposited v12 text: Zenodo record
24441587, version DOI 10.5281/zenodo.24441587. Base source SHA-256
`e8941022307ae3c546570fcca8d0f20e7b6af2f0e71cc4c23c4424d5eb886f11`;
base PDF SHA-256
`f9f5d8038ef9272dfbb68f563cdb8365f51fdbb4b915286109574b088a797934`.

**The one substantive change.** Appendix D.11's account of a
correspondent's replies printed two details of his personal
(medical) circumstances: that he was short on time because of a
cancer examination, and that he was being hospitalized. Both
details are removed. The chronology and the engagement status are
unchanged: he asked for a more detailed description of the
blinding arrangement before deciding (20 November 2026), the
description and packet followed (21 November 2026), he invited
the packet while leaving participation undecided, and no coding
product had been received at the version's cutoff. No claim,
reading, verdict, standing, or other text is changed. The change
implements item L-I-3 of the Co-scientist loop round of
2026-11-29 (ledger:
`specs/091-anchor-comparison-integrity/records/coscientist-recommendations-ledger.md`;
adjudication:
`specs/091-anchor-comparison-integrity/records/coscientist-loop-adjudication-2026-11-29-round-1-indus.md`).

**Version mechanics.** Version line and end matter read
"Preprint v13" / "End of Preprint v13"; the front note and §6
identify v13 and its base; §6 carries the v13 version DOI
(10.5281/zenodo.24650129), substituted for the placeholder at
the deposit pin, per the v12 procedure.

**Build.** LuaLaTeX (TeX Live 2026, tower-compute toolchain),
two passes, zero errors, zero undefined references or citations.
50 pages. Printed word count 29,101, the measured fixed point on
the deposited build (method: `pdftotext | wc -w`, rebuilt to the
fixed point). Toolchain note: this environment's pdftotext
tokenizes differently from the VM toolchain used for v12; the
unedited v12 source measures 29,089 in this environment against
v12's printed 28,763, a +324 tokenization delta that is
environmental, not textual. The v13 figure is the honest
measurement of the v13 build in the environment that built it.

**Identity of the v13 deposit.**
- Source: `pierson_2026_indus_decipherment_v13_deposit.tex`,
  SHA-256 `e54d0d5ee046972adfd292094a1408503fd74c26e9455f4dcda0120e7c875442`.
- PDF: `pierson_2026_indus_decipherment_preprint_v13.pdf`,
  SHA-256 `1f8021b12d9f885f818b60d278e3227c324ef42755fc4c74c12f6866e5c79ee2`.
- The full text diff against the v12 source is confined to: the
  header comment, the version line, one added front-note sentence,
  the §6 version sentence, the two Appendix D.11 removals, the
  end line, and the printed word-count figure.
