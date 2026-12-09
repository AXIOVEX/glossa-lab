# Spec 125 — Claims

Seven claims, C125-1..C125-7, each with its falsifier
and its does-not-establish line, in the program's claim
form. All seven are intaken at registration through the
sanctioned importer (spec.md, tasks T005) from
aee-claims.json. Intake sets no standing. The claims
are the program's design and discipline claims — that
the study as filed is the study the registration
specifies, that its objects are pinned exactly, that
its construction rules carry the protections, that the
two-output contract binds any future recogniser output,
and that the bars live where the registration puts
them — not claims that the benchmark will reach any
yield, that any recogniser will reach any performance,
or that any text reads any way.

**C125-1 — The program as filed is the program the
registration specifies.** The objective of spec.md §1,
the objects and pins of §2, the benchmark construction
of §3, the recogniser design of §4, the relation to
prior work of §5, the sequencing and closure of §6, the
non-interference of §7, and the kill criteria of §8
are the Meroitic Sign Recogniser of this spec, and no
work under it runs under any other design.

*Falsifier:* work executed under a design other than
its registration; a benchmark item tiered, a split
formed, or a recogniser output produced other than
under §§3 and 4; an outcome filed that is not the
mechanical consequence of a registered act over its
filed pins.

*Does not establish:* that the construction will reach
any tier yield, that any evaluation will be registered,
or that the study will reach any particular outcome.

**C125-2 — The objects are pinned exactly.** The
joined corpus stands in tower custody at
`corpus-join-2026-12-04/work/fulljoin/`: texts-full.csv
at SHA-256 `b731c7dd…` (651 rows, one per distinct REM
key), objects-full.csv at `3a34bfb9…` (the 41
candidate-grade Object rows), join-summary.json at
`e66da727…`, and page-accounting-full.csv at
`4009b876…` (18,612 page units); the join summary of
record states 651 distinct REM keys (344 multi-witness;
CORPUS_DEVELOPMENT 137, HELDOUT 13, RESERVE 67,
CANDIDATE_NEW_SEALED 434) and 1,102 attestation records
over 517 distinct non-protected texts. The corpus of
record stands at `glossa-custody/spec097/meroitic-kovetsky-src/data/inscriptions.jsonl`,
SHA-256 `1e91e3a0…`: 368 distinct texts, 335
development / 33 held-out. These are the objects the
construction derives from, and none is edited by this
study under any outcome.

*Falsifier:* any pinned file failing to reproduce its
stated hash, row count, partition figures, or text
counts on re-derivation; any edit of a pinned object
under colour of this study.

*Does not establish:* that the join is correct — its
correctness is the corpus join commission's record,
and the benchmark inherits the join as its object, not
as its finding.

**C125-3 — The construction rules carry the
protections.** Under spec.md §3, the construction
universe is exactly the join's CORPUS_DEVELOPMENT
attestation records; every item carries exactly one
tier assigned by the verification it carries on file,
with basis-less items demoted to T4; the protected
partitions (the 33 held-out texts, the validation
reserve, the 434 CANDIDATE_NEW_SEALED keys) enter no
tier and no split; the splits are grouped by object
and by witness family under the closure rule, with the
test membership and manifest hash pinned before any
training exists; and the 41 Object rows serve as
grouping keys only, unpromoted, supplying no label.

*Falsifier:* a manifest item from a protected
partition; an item with two tiers, or a tier above T4
without its verification basis on file; a split group
straddling splits; test material used for training,
validation, rule decisions, or augmentation sourcing;
an Object row promoted, or an item label derived from
an Object row, under colour of this study.

*Does not establish:* that the measured yields will
support either track's evaluation — §3.5's scale
honesty governs that question, and the construction
record answers it with figures, not with this claim.

**C125-4 — The two-output contract binds, and machine
output is pre-annotation only.** Under spec.md §§4.3
and 4.7, every evaluated item files ŷ_visual from the
image alone and, where a prior is applied, ŷ_assisted
as a rescoring restricted to the visually admissible
set L(I): the prior never introduces a sign or a
sequence outside L(I) into any output, an abstention
is never filled by the prior, and the diplomatic
output of any pre-annotation is ŷ_visual. Machine
output enters the transcription protocol as
pre-annotation and candidate list for human
adjudication; it is never the transcription of record.

*Falsifier:* an output in which a prior-introduced sign
or sequence outside L(I) appears; an abstention filled
by a prior; machine output filed, cited, or served as
a transcription of record under colour of this study.

*Does not establish:* that any recogniser will be
built, or that its outputs will be accurate — the
contract governs the form of any output, not its
quality.

**C125-5 — Track separation and the metrics of record;
the bars live in the evaluation registration.** Under
spec.md §§4.5 and 4.6, the cursive (line-level CTC)
and hieroglyphic (detection + explicit reading-order)
tracks are evaluated separately before any unified
recogniser is registered; SER as defined in §4.5 and
the §4.5 calibration measures are the metrics of
record; no recogniser output on material outside the
benchmark is scoreable without a passed conformance
preflight under an evaluation registration; and
performance bars are set by the first evaluation
registration from the construction's measured yields —
none is set by this registration, and the ChatGPT
review's proposed gates (50 held-out inscriptions; SER
≤15% / ≤25%; accepted-sign precision ≥98%) stand as
proposed, not adopted.

*Falsifier:* a unified recogniser evaluated before the
two tracks are separately evaluated; an output scored
without a passed preflight on file; a performance bar
applied that this registration or an evaluation
registration did not set; SER or calibration computed
in any form other than §4.5's.

*Does not establish:* that either track will pass a
preflight or reach any performance — those are the
evaluation registrations' measurements, not this
registration's claims.

**C125-6 — The novelty bound, and the rules do not
move.** The claim of this line is exactly
Meroitic-first and benchmark-first: the first
image–text benchmark for Meroitic and the first
Meroitic recogniser design registered against a frozen
benchmark, with Dixit et al. 2025 standing as the Indus
precedent and engineering reference and no wider first
claimed. The tier rules, split rules, two-output
contract, metric definitions, and track separation of
spec.md §§3–4 are frozen at registration; the
construction measures yields under those rules and
does not redesign them, lower a tier rule to
manufacture yield, or relax a grouping rule to make a
freeze pass.

*Falsifier:* a record of this study claiming a wider
first for ancient-script recognition in general; a
tier rule, split rule, contract term, metric
definition, or track boundary applied in any form
other than its registered form; a yield figure
produced by relaxing a registered rule.

*Does not establish:* that no Meroitic recogniser will
ever be built elsewhere — the bound is on this
program's claim, stated against the census's finding
that none exists anywhere at registration.

**C125-7 — Non-interference.** This registration moves
no standing, verdict, anchor, tally, frequency,
denominator, or floor anywhere in the program: the
corpus of record and the gold files stand unedited,
the protected partitions stand untouched, the 41
Object rows stand unpromoted at candidate grade, Spec
123's benchmark and Spec 124's inventory stand as
filed, and no transcription of record changes, which
only human adjudication under the census protocol can
effect.

*Falsifier:* a diff attributable to this registration
in any other spec's standings, records of outcome, or
frozen objects, beyond the cascade surfaces the
registration record names (the claims ledger, the
canonical pin, the settling run store, the generated
layers, and the census pins); a transcription of
record changed under colour of machine output.

*Does not establish:* that the program's other
standings are correct — only that this registration
does not move them.
