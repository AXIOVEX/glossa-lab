# Spec 127 — Test Cases

**TC-127-01 (package form).** The claims bundle's ids
and order equal claims.md C127-1..C127-7; every claim
carries a falsifier and a does-not-establish line in
both files; spec.md states the objective and the
registration-only boundary, the objects and pins, the
context vectors, the conformance preflight, the
scoring run, the circularity guard and governing
rules, the thresholds, the sequencing, gap, and
closure forms, the non-interference, and the kill
criteria.

**TC-127-02 (object pin and population
reproduction).** Re-deriving the objects from custody
at their pins reproduces exactly: the corpus of record
at SHA-256 `1e91e3a0…bc4` collapsing to 368 distinct
texts with 335 development / 33 held out under the
freeze-v2 rule, development strata funerary 223,
royal/temple 41, document 42, graffito 22, other 7; the
freeze rule over the pinned gold lexicon (SHA-256
`1215f194…4055`) returning exactly 40 anchors; and
texts-full.csv at its SHA-256 pin (`b731c7dd…7389`,
75,192 bytes, 651 keys).

**TC-127-03 (design form).** spec.md and the
registration together state, with no gap an execution
could fill by choice: the context-vector construction
(the four families, the find-context keyword rule in
its registered order, the object-type normalisation
map and carrier set, the material rule, the
text-content exclusion, the seal/iconography component
filed as not carried with gap G-127-1); the internal
split rule and its counts; the preflight (its classes
and TH-2 floor, its three feature families with the
stratum excluded, the classifier, the tie rule, the
label-permutation null at B = 999 with its seed, the
majority baseline, TH-1's bar); the scoring run (the
attestation probe and its decidability rule with l-
named, the expected-profile and anchor-profile
constructions, the match, the ranking and tie rules,
the margins, TH-3's eligibility, the anchor-label
permutation null at B = 999 with its seed, TH-4's
bar); rules S, C, G, P each with its operative
consequence; thresholds TH-1..TH-5 with their values;
and kill criteria KC-1..KC-6. At registration, no
vector has been built, no preflight has been run, and
nothing has been scored.

**TC-127-04 (consequence and non-interference form).**
The registration states the consequence map (the
preflight gates all scoreable output; a failed
preflight closes the execution at the preflight; a
failed bar is a design finding and the bar never
moves; ranked sets are generator output and standings
move only through the frozen gates) and the
non-interference of §9: Spec 123's channels and
outcomes as filed and not re-read; Spec 118's and Spec
121's outcomes as filed; Spec 097's standings
untouched; the freeze, corpus, and join consumed at
their pins and unmodified; the sealed validation
reserve, the 33 held-out texts, and the 434 sealed
texts not reached; PROGRAM-STATE.md untouched by this
leg. The tree diff over every other spec against
origin/main is confined to the cascade surfaces named
in the registration record.

**TC-127-05 (execution reproduction; execution).**
Re-running the filed execution over the pinned objects
reproduces the filed execution record byte-for-byte:
the population and split counts as filed; the context
vectors as filed; the preflight's fitted profiles,
predictions, accuracy, null summary, and TH-1 verdict
as filed; and, where the preflight passed, the frozen
profile hashes, the attestation counts, the match
matrix, the ranked candidate sets with margins, the
recovery count, the null summary, and the TH-4 verdict
as filed; no held-out, reserve, or sealed text in any
vector, fit, or score population; no profile fitted on
score-subset material.
