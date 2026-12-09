# Spec 125 — Test Cases

**TC-125-01 (package form).** The claims bundle's ids
and order equal claims.md C125-1..C125-7; every claim
carries a falsifier and a does-not-establish line in
both files; spec.md states the objective and the
commission, the objects and pins with the protected
partitions and the candidate-grade Object rows
determined on their face, the construction universe
and the five tiers with the assignment rule, the
grouped splits with the closure rule and the test
freeze, the construction-integrity gates G-C1..G-C5,
the scale-honesty rule, the recogniser design (the
cursive CTC track, the hieroglyphic detection +
reading-order track, the two-output contract,
abstention, SER and calibration, the preflight and
track-separation rules, the pre-annotation rule), the
relation to prior work with the novelty bound, the
sequencing and closure forms, the non-interference,
and the kill criteria KC-1..KC-5.

**TC-125-02 (object pin reproduction).** Re-hashing
the four join artifacts at their custody paths
reproduces the §2 pins exactly (texts-full.csv
`b731c7dd…`, objects-full.csv `3a34bfb9…`,
join-summary.json `e66da727…`, page-accounting-full.csv
`4009b876…`); the pinned files reproduce the filed
figures: texts-full.csv carries 651 rows with
partition classes CORPUS_DEVELOPMENT 137, HELDOUT 13,
RESERVE 67, CANDIDATE_NEW_SEALED 434; join-summary.json
states 651 distinct REM keys, 344 multi-witness,
1,102 attestation records, 368 corpus distinct texts
(335 development / 33 held-out recomputed), 41 object
rows, and 18,612 page units with dispositions RESOLVED
369, PROTECTED_METADATA_ONLY 91, NOTICE_NO_REM 1,176,
NO_HIT 16,976; objects-full.csv carries 41 rows; and
the corpus of record at its pin (`1e91e3a0…`) is
byte-identical after the check.

**TC-125-03 (construction and design form).** spec.md
and the registration together state, with no gap an
execution could fill by choice: the construction
universe (the join's CORPUS_DEVELOPMENT attestation
records, every other partition excluded at the
universe step); the five tiers with their verification
bases and the assignment rule (strongest tier carried
on file; basis-less items at T4; T5 training-side
only, inheriting its source's split, never a test
source); the grouping keys and the closure rule; the
test freeze (membership and manifest hash pinned
before any training exists; test material barred from
training, validation, rule decisions, and augmentation
sourcing); gates G-C1..G-C5 as construction-integrity
gates with no performance figure among them; the
scale-honesty rule against the census's guidance; the
two tracks and their separation; the two-output
contract (ŷ_visual; ŷ_assisted rescoring restricted to
the visually admissible set L(I); the prior never
introduces a sign or sequence outside L(I); the
diplomatic output is ŷ_visual); abstention as a
first-class output never filled by the prior; SER and
calibration as defined in §4.5; the conformance
preflight before any scoreable output on new material;
performance bars reserved to the first evaluation
registration, with the ChatGPT review's proposed gates
recorded as proposed and not adopted; and the
pre-annotation rule. At registration, no benchmark has
been constructed, no model has been trained, and no
recogniser output exists.

**TC-125-04 (consequence and non-interference form).**
spec.md's sequencing binds the follow-ups in advance:
the construction landing files the manifest, the gate
results, the frozen test pin, and the measured yields
under §3.5; evaluation registrations follow per track
under §4.6; closure is the filed construction record
with the manifest pinned. The registration moves no
standing, verdict, anchor, tally, or transcription;
the pinned objects are byte-identical to their pins;
the protected partitions are not reached; the 41
Object rows stand unpromoted; Spec 123's benchmark,
Spec 124's inventory, and the gold inventory freeze
stand as filed. The tree diff over every other spec
against origin/main is confined to the cascade
surfaces named in the registration record.
