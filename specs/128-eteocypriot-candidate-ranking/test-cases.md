# Spec 128 — Test Cases

**TC-128-01 (package form).** The claims bundle's ids
and order equal claims.md C128-1..C128-7; every claim
carries a falsifier and a does-not-establish line in
both files; spec.md states the objective and the
commission, the objects and pins with all six records
determined, the corpus-level derivation, the relation
to the prior studies, the generator with its statistic
defined exactly, the search with its budgets and seeds,
the preflight with its control constructions and frozen
bars, the ranking protocol with the consequence map and
the named gaps, the sequencing and closure forms, the
non-interference, and the kill criteria KC-1..KC-5.

**TC-128-02 (corpus derivation reproduction).**
Re-deriving the scoreable stream from
specs/096-eteocypriot-program/corpus/corpus.json at
SHA-256 130f5d3a… by the rule of spec.md §3 reproduces
exactly 9 segments with length vector
[2, 3, 12, 6, 10, 7, 7, 2, 5] and 54 signs, all from
ICS 196; the anchored segments stand at 1-based
positions 4 and 5 with the sign sequences
*a-ri-si-to-no-se* and *a-ra-to-wa-na-ka-so-ko-o-se*;
the two unread signs stand in segment 7; the derivation
reads no record's `attested_forms_only` field (asserted
by the derivation's own access discipline: the sealed
records' forms are never loaded); and the corpus file
is byte-identical to its pin after the derivation.

**TC-128-03 (generator, preflight, and ranking form).**
spec.md and the registration together state, with no
gap an execution could fill by choice: the candidate
form (segmentation plus ending inventory, no gloss, no
language attribution); the fit statistic defined
exactly (α = 0.1; L_sign, L_data, L_dict as defined;
F = L_sign − (L_data + L_dict) − 2·M); the search
(20,000 proposals per restart, 8 restarts, geometric
T 2.0 to 0.05, restart 0 from the empty cut set,
restarts 1–7 at cut probability 0.3, one search RNG
seeded seed + 700000); the control constructions (the
isolate generator with its realizability guard and the
third-stem composition; the false-positive pair of
constructions) at exactly the frozen profile; the seed
formulae (128001 + r; 128101 + r; 128201 + r;
128901 + j); the two frozen bars and the admission
line's definition; the ranking protocol (80 restart-best
slots, duplicates collapsed with provenance merged,
margins to next rank and to the line, the anchor
diagnostic reported and never scored); and the three
design revisions of §5.3, none touching a bar. At
registration, no control has been generated, no search
has been run, and no candidate exists.

**TC-128-04 (consequence and non-interference form).**
spec.md's consequence map binds the execution in
advance: Outcome A files admitted candidates as
generator output and moves no standing, adjudication
reserved to the frozen gates of Specs 091, 096, and 101
under a new freeze; Outcome B files the ranked set
below the line, leaves the "Too Thin to Test" verdict
standing, and names gaps G-1 (the Androkles sign
streams; the Steele letter and the Karnava squeeze
routes) and G-2 (unsealing and new material, the
owner's acts); the KC-2 closure files the
identifiability bound with Part C recorded as not run.
The registration moves no standing, verdict, anchor, or
tally; the frozen corpus file is byte-identical to its
pin; Spec 109 Stage 4's RANKING NULL, Spec 116's
closure, Spec 101's C101-1, and Spec 110's verdict stand
as filed; the sealed records are not reached. The tree
diff over every other spec against origin/main is
confined to the cascade surfaces named in the
registration record.
