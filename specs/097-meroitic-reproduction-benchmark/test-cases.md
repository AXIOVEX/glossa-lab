# Spec 097 — Test cases

This file was created on 2026-12-20, with the
development-only export landing
(`records/development-export-2026-12-20.md`), to carry that
landing's test cases in the bundle's core set. The
benchmark and campaign stages of this spec registered
their cases in their freeze and outcome records as filed;
those records stand unaltered and are not restated here.

TC-097-DE-01 the export at
`records/meroitic-dev-frame-occurrences-v1.csv` carries
exactly 271 data rows over 78 distinct `group_id` values,
93 distinct patterns, and 54 distinct REM inscriptions,
split by genre royal_temple 98, document 96, graffito 62,
unknown 15. Falsifier: any other count on the committed
file.

TC-097-DE-02 on every exported row, `text_sha256` equals
the SHA-256 of the row's `open_text`, the integer value of
that hash mod 10 is not 0, the `partition` field reads
"development", and no row's genre is funerary. Falsifier:
one row failing any of the four conditions.

TC-097-DE-03 the filed counts JSON
(`records/meroitic-dev-frame-occurrences-v1-counts.json`)
closes the census: 3,443 source rows = 271 exported + 40
nonfunerary held out + 106 nonfunerary outside basis +
3,026 funerary (2,788 development / 188 held out / 50
outside basis), and the export CSV's SHA-256 is
0366ec67070dc58d383dc4a4b7108b03919808759c51dcd45c2cc6978258860a,
the hash filed in the export record and in
`records/EXPORT-README-dev-export.md`. Falsifier: a counts
file that does not close, or a CSV hash differing from the
filed hash.

TC-097-DE-04 the provenance filed beside the artifact
names both input pins (the corpus file SHA-256
1e91e3a0c52626482bc4015b597df862e7818602dab48a7e870240ab2e567bc4
at git pin 145af0836c071e7c9796d37d4b36add00d347c8a, and
the source workbook SHA-256
feb717870161b48423e65f290a32474334c57613c14cd5eaeb609a247e41a403),
and the builder (`tools/build_meroitic_dev_export.py`)
carries the same two pins. Falsifier: a missing or
differing pin in any of the three places.

TC-097-DE-05 (custody inputs required; NOT-RUN when they
are absent) a rebuild with the filed builder from the
pinned corpus and workbook reproduces the committed export
CSV byte-for-byte, and the builder's own freeze-census and
strata reproduction gates pass on the way. Falsifier: a
rebuild differing by one byte, or a builder run that
proceeds past a mismatched pin or census.

TC-097-DE-06 the register is consistent: the claim ids
C097-DE-1 through C097-DE-5 appear with falsifiers in both
`claims.md` and `records/development-export-2026-12-20.md`,
and the test-case ids in this file are exactly
TC-097-DE-01 through TC-097-DE-06. Falsifier: a missing,
extra, or duplicated id, or a claim without a falsifier.

Executable: `records/tc097-dev-export-checks.py`
(TC-097-DE-01..04 and TC-097-DE-06 from the tree alone;
TC-097-DE-05 when GLOSSA_CORPUS_PATH and
GLOSSA_OCCURRENCES_PATH name the pinned inputs), and
`backend/tests/test_spec097_meroitic_dev_export.py` for
the in-suite subset.

TC-097-R1-01 (custody inputs required; NOT-RUN when they
are absent) re-running `records/r1_rem1003_analysis.py`
against the Spec 097 custody files at their pinned
SHA-256 (`griffith_jea4.jsonl`
da998b5333bf9381b264e20b799336b8cc94322b4f938fb2182067bd1e7e4bef;
`sayce_rem1003.json`
35fab4c5efcd742c7969c7282ef4a422ce21c6be127dc66efad04539b2baaa93)
reproduces the filed outcome of
`records/r1-rem1003-benchmark-results-2026-12-30.md`
exactly: coverage 42 of 42 lines; 378 loci with class
counts 177 label match / 75 label difference / 51
boundary + label difference / 17 gap extent or
representation / 24 Griffith-only / 34 Sayce-only;
disagreement rate 201/378; uniformity rejections on the
doubt, kind, and gap-adjacency dimensions and not on line
third; label-stable windows 90/44/18 at depths 2/3/4; and
the alignment CSV's SHA-256 is
1b42a2f5c7563c1718429fe6a96882924ec8e95204fc4674b01ae35fa72da50a.
Falsifier: any differing count, verdict input, or CSV
hash on the re-run.

TC-097-R2-01 (custody inputs required; NOT-RUN when they
are absent) re-running `records/r2_attribution_analysis.py`
against the Round D frozen workbook in Spec 097 custody at
its pinned SHA-256
(`meroitic-frame-out-of-unit-prediction.xlsx`
d2ed9e80eb522423155117f09e1e8a8571c9e1ac13f72c393df8f7305bce1bb2;
protocol
251961bce200bf3b115b6f2f4e962fac763fcde3ddf9e6981f48a3f8b7c1013c)
reproduces the filed outcome of
`records/r2-error-attribution-results-2026-12-30.md`
exactly: per-target contributions reproduce the frozen
macro deltas (+0.337421 C1, +0.339524 C2/C3 log loss;
+0.059122 / +0.083577 Brier improvement, LOTO_PURGED);
C2 and C3 identical per target; the prefix `li` subset
share 88.4% / 77.0% and the three-text subset share 60.7% /
60.3% of the regression; Brier and log-loss driving
subsets disjoint (Jaccard 0.000); and the six filed CSVs'
SHA-256 are
a26ef11c55fbcdd4531c7b1fbf5dc1e227b96bd42dcad7d2bd62dcd1eecbebdd
(per-target C3),
ac87d91e558e457a46454b17ac5b69035ad7cea388ae3686b9437dc012580e45
(per-text C3),
6b2885e3abcf50682729b41782c1ac4d93119c0f05dc55f22a960d19beba821f
(per-prefix C3),
c5f29fdbc0cd30890dbfb2ad40abdb44e82c6c8e6179e004ffc84dfa4c243b6a
(per-target C1),
920181d1bb04c6a4c95bc21557dad424f535097b15da0942384bd79d44c45489
(per-text C1),
fd406ac4aa27592750efce9af61ee71f14b9dc07e3458f122cadcbe7a6445cf0
(per-prefix C1).
Falsifier: any differing figure, subset, or CSV hash on
the re-run.
