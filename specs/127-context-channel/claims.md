# Spec 127 — Claims

Seven claims, C127-1..C127-7, each with its falsifier
and its does-not-establish line, in the program's claim
form. All seven are intaken at registration through the
sanctioned importer (spec.md, tasks T005) from
aee-claims.json. Intake sets no standing. The claims are
the program's design and discipline claims — that the
channel as filed is the channel the registration
specifies, that its objects are pinned exactly, that
its vectors are context only, that its circularity
guard binds, that its preflight gates all scoreable
output, that its verdicts are mechanical consequences
of the frozen thresholds, and that it interferes with
nothing — not claims that the preflight will pass or
that any anchor will be recovered.

**C127-1 — The program as filed is the program the
registration specifies.** The objective of spec.md §1,
the objects and pins of §2, the context vectors of §3,
the conformance preflight of §4, the scoring run of
§5, the circularity guard and governing rules of §6,
the thresholds of §7, the sequencing, gap, and closure
of §8, the non-interference of §9, and the kill
criteria of §10 are the Meroitic Context Channel of
this spec, and no work under it runs under any other
design.

*Falsifier:* work executed under a design other than
its registration; a vector built from a source or rule
other than §3; a preflight or scoring run executed
other than under §4/§5; a verdict filed that is not
the mechanical consequence of a registered act over
its frozen pins and thresholds.

*Does not establish:* that the preflight will pass,
that any anchor will be recovered, or that the channel
discriminates any field.

**C127-2 — The objects are pinned exactly.** The
channel's objects are the corpus of record at SHA-256
`1e91e3a0…bc4`, whose freeze-v2 population re-derives
exactly: 368 distinct texts, 335 development / 33 held
out under SHA-256(text) mod 10 == 0, development strata
funerary 223, royal/temple 41, document 42, graffito
22, other 7; the 40-item gold inventory of record over
the gold lexicon at SHA-256 `1215f194…4055`, the freeze
rule re-run on that pin reproducing exactly 40 anchors
in the six classes of spec.md §2; and the RT-M1 joined
corpus of record with texts-full.csv at SHA-256
`b731c7dd…7389` (75,192 bytes, 651 keys).

*Falsifier:* an object at its pin failing to reproduce
the stated counts on re-derivation; a stage consuming
an object not pinned in §2 or at a pin other than the
one §2 states; the freeze rule on the pinned lexicon
returning other than exactly 40 anchors; the partition
rule returning other than 335 development texts with
the stated strata counts.

*Does not establish:* that the record's genre coding
is correct — the preflight tests recovery against the
REM record's own coding, and each text's stratum stands
or falls with its first-occurrence row.

**C127-3 — The context vectors are context only.**
Every vector is built deterministically from the
text's first-occurrence row under §3's frozen rules
(find-context class by the registered keyword rule over
the site string; object type by the registered
normalisation map and carrier set over `kind_by`;
material as registered; the site string carried as
recorded), and no wording of any text, no translation,
and no gloss enters any vector, profile, or score. The
41 candidate-grade Object rows are not consumed, and
Egyptian material is not an input to the channel's
machinery.

*Falsifier:* a vector value not reproducible from the
pinned row under §3's rules; a feature derived from a
text's wording, a translation, or a gloss; a
candidate-grade Object row present in any fit or score
population; Egyptian material present in any profile
or score.

*Does not establish:* that the carried context is
sufficient for any recovery — sufficiency is what the
preflight and the scoring run test.

**C127-4 — The circularity guard binds.** The
development population splits by SHA-256(text) mod 2
(even fit, odd score; 157 fit / 178 score as the rule
computes); every fitted profile is fitted on the fit
subset only and frozen, its hash filed in the execution
record, before any score-subset profile is computed;
no weight is fitted on, or refitted after seeing, the
material it scores; and no held-out, reserve, or
sealed text enters either subset.

*Falsifier:* a profile whose fit population includes a
score-subset text; a frozen profile hash in the
execution record differing from the profile the scoring
consumed; a score-subset text found in a fit
population, or a held-out, reserve, or sealed text
found in either subset.

*Does not establish:* that the fit subset is large
enough for stable profiles — stability is part of what
the preflight's null reading measures.

**C127-5 — The preflight gates all scoreable output.**
Before any scoreable output, the channel recovers the
genre stratum of development texts from context
features alone (find-context class, object type,
material; the stratum never a feature in its own
preflight) over the classes meeting TH-2's floor, and
the scoring machinery of §5 runs only if accuracy
exceeds the label-permutation null's 99th percentile
at B = 999 with Δ ≥ 0.05 over the null mean (TH-1). On
failure the execution closes at the preflight as a
design finding and no candidate set is produced.

*Falsifier:* a scoring run executed after a failed
preflight, or with no preflight filed; a preflight
whose features include the stratum or any
text-content-derived value; a preflight verdict that
does not re-derive from the filed accuracy, null
summary, and TH-1.

*Does not establish:* that passing the preflight
guarantees any scoring recovery — the preflight is a
conformance gate over known ground truth, and its bar
is an admissibility rule, not a prediction.

**C127-6 — The scoring verdicts are mechanical
consequences of the frozen thresholds.** The scoring
run ranks the six fields per eligible anchor by the
§5 match over profiles fitted under the guard;
eligibility is TH-3 (probe-decidable, at least 2
score-subset attestations, at least 10 eligible
anchors, l- filed as not probe-decidable); the verdict
is TH-4 (recovery count above the anchor-label
permutation null's 99th percentile at B = 999, with
the recovery rate Δ ≥ 0.05 over the null mean rate);
the ranked sets with margins are generator output, and
standings move only through the program's existing
frozen gates.

*Falsifier:* a verdict that does not re-derive from
the filed match matrix, recovery count, null summary,
and §7 thresholds; a scoring run over an ineligible
anchor or an eligible set below TH-3's floor; a
threshold value in an execution record differing from
§7; a ranked set presented as a reading.

*Does not establish:* that a channel passing its bar
establishes a decipherment, a gloss, or an affiliation
for any anchor — a pass supports only the channel
claim of spec.md §5, stated as a discrimination result
over the eligible set.

**C127-7 — Non-interference.** This registration moves
no standing, verdict, anchor, tally, frequency,
denominator, or floor anywhere in the program: Spec
123's channels, exhibits, and outcomes stand as filed
and are not re-read by this study; Spec 118's and Spec
121's outcomes stand; Spec 097's standings are
untouched; the gold inventory freeze is consumed as
filed; the corpus and the join are consumed at their
pins and not modified; the sealed validation reserve,
the 33 held-out texts, and the 434 newly acquired
sealed texts are not touched; no paper is changed,
nothing is deposited, and PROGRAM-STATE.md is not
edited by this leg.

*Falsifier:* a diff attributable to this registration
in any other spec's standings, records of outcome, or
frozen objects, beyond the cascade surfaces the
registration record names (the claims ledger, the
canonical pin, the settling run store, the generated
layers, and the census pins).

*Does not establish:* that the program's other
standings are correct — only that this study does not
move them.
