# M77 canonical pin — resolution of record (2026-12-29)

Closes the divergence this spec's keying-surface accounting
left registered in the source record. The accounting's
section C-7 (2026-10-25) designated
`data/mahadevan_m77_raw.txt`, SHA-256
`11441e38286784a1f4215f73d91cbba8acd153b7e5b30daed9252f9f7b77304a`
(673,943 B), as canonical after byte comparison, and the
Spec 077 signary-triangulation freeze subsequently pinned
that path at that hash. The Mahadevan source register
(`glossa-corpus/indus/sources/mahadevan-1977/provenance.yaml`)
nevertheless still carried its 2026-10-25 divergence flag
stating that no canonical pin existed — the gap the Phase B
source-completeness audit (2026-12-28, section 8 item 1)
reported as an undecided question.

Act of 2026-12-29 (owner's remaining-items commission,
item 6e): the byte comparison was re-verified (the two
distinct files differ by exactly one trailing empty line at
EOF: 673,943 vs 673,944 bytes; a single added empty line
after line 170,278 in the `data/import/` copy, SHA-256
`1e8a91e248cd…`), the derivations of record were censused
(Spec 077 freeze, builder, and tests; `reports/phase443_results.json`;
the byte-identical twin at `data/raw/mahadevan_1977/`), and
the resolution was appended to the provenance flag in the
source register itself, in the same pull request as this
record. Canonical pin of record:
`11441e38286784a1f4215f73d91cbba8acd153b7e5b30daed9252f9f7b77304a`
at `data/mahadevan_m77_raw.txt`. Neither M77 file was
modified.
