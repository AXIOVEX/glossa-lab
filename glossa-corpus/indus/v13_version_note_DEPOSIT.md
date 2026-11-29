# Preprint v13 — Version Note (DEPOSIT text, 2026-11-29)

**Status.** This is the version note for the deposited v13 text.
V13 implements one editorial correction returned by the
Co-scientist loop round of 2026-11-29 and adjudicated the same
day (ledger item L-I-3): the removal of two details of a
correspondent's personal (medical) circumstances from Appendix
D.11. Two further items from that round (L-I-1, L-I-2) are held
for the owner and are NOT in this version. The version DOI
assigned to v13 is **10.5281/zenodo.24650129**; the title page of
the paper carries the concept DOI (10.5281/zenodo.20379070),
which resolves to the latest version.

**Where the text lives.** The v13 revision is carried in the
public repository (https://github.com/AXIOVEX/glossa-lab) on
branch `indus-loop-v13-20261129`, in `glossa-corpus/indus/`:

- `pierson_2026_indus_decipherment_v13_deposit.tex` — the v13
  source (identity below); deposited on Zenodo under the name
  `pierson_2026_indus_decipherment_v13.tex`.
- `pierson_2026_indus_decipherment_preprint_v13.pdf` — the
  deposited build.
- `CHANGELOG-v13.md` — the change against v12.
- This note.

**Identity of the deposited text.**

- Source SHA-256:
  `e54d0d5ee046972adfd292094a1408503fd74c26e9455f4dcda0120e7c875442`.
  It differs from the frozen text (the edited source before the
  DOI pin; SHA-256
  `d0fb892b3b1741aa42de915ec740ddf62c868202ad6a3c55ea052524f59f810a`)
  in exactly two places: the version DOI (the placeholder token
  in the frozen text, filled with 10.5281/zenodo.24650129) and
  the printed word-count figure.
- PDF SHA-256:
  `1f8021b12d9f885f818b60d278e3227c324ef42755fc4c74c12f6866e5c79ee2`.
- Build: **50 pages**; LuaLaTeX (TeX Live 2026, tower-compute),
  two passes, zero errors, zero undefined references or
  citations.
- Word count: **29,101** (method: `pdftotext | wc -w`); the
  printed figure in the paper's end matter equals the measured
  figure on the deposited build (rebuilt to the fixed point).
  Toolchain note: this environment's pdftotext measures the
  unedited v12 source at 29,089 against v12's printed 28,763;
  the delta is tokenization, not text (see CHANGELOG-v13.md).
- **Placeholder rendering, disclosed.** The frozen source
  carries the version-DOI placeholder `%%VERSION_DOI%%` in §6.
  The freeze build was compiled from a build copy in which that
  one string is rendered as "assigned at deposit" (three tokens
  for the DOI's one, so the freeze build's count measures 2
  higher than the deposited build's); the deposited source
  carries the assigned DOI itself.
