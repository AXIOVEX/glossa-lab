# Spec 116, Part A — Hypothesis Census Extension for Eteocypriot

Filed 2026-11-30 at registration. This record extends Spec 115
Part 2's Eteocypriot census
(`specs/115-universals-and-hypothesis-space/records/hypothesis-census-2026-11-28.md`,
§2) by re-expressing its live classes as generator families for
a generation-side study. **It replaces nothing in that census.**
Where the two records differ in framing, both stand: the census
grades what could ever tell the classes apart; this extension
specifies what a generator would search, what it predicts, and
what would kill each family as a generator hypothesis. Corpus
profile throughout: 11 sequences / 54 tokens / 32 types, the
frozen derivation of spec.md §2.

**The owner's point, on the record.** The precedent survey of
2026-11-27 found no attested case of a whole corpus written in
cipher, and positive evidence against an obfuscation proposal
for this corpus (the syllabary's open public use; the Amathus
bilingual publishing both languages side by side). The owner
ruled on 2026-11-30 that the survey covers the attested and
recognized record only: a corpus destroyed leaves nothing to
survey, and a corpus mis-deciphered as something else, or
written off as non-language, is invisible to it in exactly the
way this corpus is currently invisible to us — "undeciphered
isolate" is a description of our failure to read it, not a fact
about what it is. The program concedes the point and files it
here as the commission's epistemic basis: **absence of precedent
is a prior, not a closure.** The families below are ordered by
no one's preference; the preflight, not the prior, decides
which of them may speak.

**Relation to Spec 110.** Spec 110's obfuscation battery
returned every family NOT TESTABLE AT THIS POWER for
Eteocypriot (54 tokens against its 1,000-token floors; one
stratum against two). That verdict stands untouched and binds
that battery. No family below is a re-run of a Spec 110 family:
Spec 110 asked whether the corpus's internal statistics carry a
cipher signature; this study asks whether a generator can
recover a planted transformation at this size without also
recovering one from noise. A family can be untestable by the
first question and decidable by the second, in either
direction.

---

## F1 PLAIN-UNKNOWN (Spec 115 Class 2)

**(a) The family.** Eteocypriot is a natural language of an
unknown or extinct family, written plainly in the shared
syllabary — the standing scholarly description and the
program's working assumption.

**(b) What it predicts.** Language-like internal structure at
the morpheme level: a small inventory of recurrent endings
(the filed candidates −se, −na, −i, −ti among them) attaching
to a larger inventory of stems; segmentations of the 11
sequences that compress the corpus against a sign-unigram
baseline; statistics inside the Spec 115 Part 1 envelope.

**(c) What would kill it.** As a positive claim it is the
residue class and dies only by another family's licensed
success: a preflight-passed F2/F3 candidate above its admission
line whose decoded ICS 196 segments satisfy the anchor
diagnostic would displace it for the texts it covers. Its
generator dies on its own preflight: if the segmentation
machinery cannot recover a planted morpheme structure at
54 tokens, or finds one as readily in noise, F1 produces no
scoreable structural analysis and the family's standing reverts
to a description, exactly as the census holds it.

**(d) Parameter space.** All segmentations of the 11 sequences
into morphemes drawn from the sequences' own substrings, with
an ending inventory designated from the morpheme set; bounded
by the description-length statistic of spec.md §5.4 and the
universals envelope. No external data enters.

## F2 PLAIN-KNOWN (Spec 115 Class 1)

**(a) The family.** The corpus is an admissible known language
of Iron Age Cyprus, written in the syllabary with its standard
values, possibly under a defective or unusual scribal
convention. At this registration the executable language is
Ancient Greek (Cypriot dialect); the context assembly's
determination table (Part B) grades the other candidates, and
its grades stand as filed: Phoenician admissible but NOT
EXECUTABLE (present, in its own alphabet, no pinned corpus);
an Anatolian language, Egyptian, and Hurrian NOT ADMISSIBLE
on the retrieved record (no attested presence of the language
on Cyprus in the period) and likewise not executable. No
candidate is silently dropped: each is registered with its
grade and its reason.

**(b) What it predicts.** The surface, as written (or as
restored under one registered convention), scores as the source
language under the §5.1 model at a level no noise corpus
reaches; restored conventions, if any, are systematic (the
same defect everywhere), per the precedent survey's signature
2 (values derivable by statable, regular principles).

**(c) What would kill it.** Preflight failure for the language's
cells (the search cannot recognize genuinely plain or
registered-defective Greek at 54 tokens, so its verdict on the
real corpus would be worthless in either direction); or, the
preflight passed, the real corpus scoring below the admission
line under every registered convention — the family then files
no candidate and the class returns to the census's position
(testable with named new data).

**(d) Parameter space.** Language ∈ executable set; convention
∈ {ID, D1, D2} as registered in spec.md §5.2 (D1 inapplicable
to the real corpus, which carries no word boundaries; the
convention set is closed).

## F3 CIPHER (Spec 115 Class 3)

**(a) The family.** The readable sign values are a
transformation layer over a plain writing of an admissible
known language, maintained to restrict reading — the owner's
commissioned hypothesis. The census's subtypes map as: 3S
(whole-corpus fixed substitution) = F3-SUB; 3T
(transposition) = F3-TRN; 3M (bounded-register cipher) is
**not separately executable**: at 11 sequences the corpus has
effectively one stratum, so no register contrast exists to
search over; the whole-corpus schemes below are the executable
content of the class, and 3M's inexecutability at this size is
filed here as a bound, not an oversight.

**(b) What it predicts.** Under the correct (scheme, key,
language), the decoded corpus scores as the source language at
a level the identical search cannot reach on noise; the key is
simple and statable (survey signature 2); the scheme is one of
the registered classes, which are the mechanism classes the
precedent survey attests or reports for the ancient world
(fixed substitution — atbash, attested as a device; transposition
— the scytale, reported; elaborated/substituted values —
Egyptian practice, attested as a register) plus the two
classical complements (nulls, homophony) the design can bound.

**(c) What would kill it.** Any of: the bilingual argument the
census files — a community that publishes the Greek parallel of
its own text (ICS 196) has surrendered the secrecy for that
text, so a whole-corpus F3 success must decode ICS 196's
segments 6 and 7 compatibly with the Greek names, and the
anchor diagnostic of spec.md §7 is reported on every F3
candidate precisely so a fit that fails it is visible as such;
preflight failure of a scheme cell (the search cannot recover
that scheme planted at 54 tokens, or recovers it as readily
from noise — the expected outcome, stated in advance, for the
wider scheme classes at this size); the guard of spec.md §6.3
(the search attributes planted non-Greek isolate controls to a
Greek cipher at its admission line — a hallucinating search is
unlicensed whatever it finds).

**(d) Parameter space (closed, per spec.md §5.3).** F3-SUB:
all permutations of the pool inventory. F3-TRN: reversal, or
one position permutation per distinct sequence length. F3-NUL:
all 2-sign null sets. F3-HOM: all partitions merging ≤ 3 pairs
of signs into shared values. F3-SUB+TRN: a permutation composed
with reversal — the only registered combination; every other
combination is outside this study's bound and is named here as
unsearched, so a null result is never read as covering it.

## F4 MIS-CATEGORIZATION (Spec 115 Classes 5 and 7)

**(a) The family.** The corpus is not what its filing assumes:
F4-FRM, a formula-only corpus (dedicatory/funerary frames with
slot variation) misread as connected prose; F4-MIX, a
mixed-language corpus (some sequences in an admissible known
language, others not); F4-NOT, a partly non-linguistic notation
(a subset of the sequences is marks, tallies, or counts).

**(b) What it predicts.** F4-FRM: a small template set covers
the 11 sequences with high slot regularity — the corpus's
genre profile (dedicatory, funerary, civic honorific) makes
this the family's live form, and the census's Class 5 notes it
is true of almost any small corpus by sampling, which is why
its bar is a separation bar against prose controls and not a
coverage figure alone. F4-MIX: per-sequence attribution splits
the corpus stably, with the split sequences' margins filed.
F4-NOT: specific sequences show tally structure (one sign
dominating, ≤ 3 distinct signs).

**(c) What would kill it.** F4-FRM dies if prose controls fit
its template model as well as formula controls do (separation
fails) — formulaicity that prose also shows is not a finding.
F4-MIX dies if pure-language controls split as readily
(attribution bar applied symmetrically, spec.md §6.5).
F4-NOT is bounded by the bilingual record for ICS 196 itself
(its sequences carry name material in parallel with Greek, so
a NOT verdict can attach at most to the non-ICS-196 residue —
and the frozen corpus's 11 sequences are ICS 196's segments,
so F4-NOT's live content is the claim that some ICS 196
segments are non-linguistic, which the parallel-text record
already weighs against; the screen runs because the commission
asks for every family to be measured, and its expected yield
is stated here in advance as low).

**(d) Parameter space.** F4-FRM: template sets of ≤ 4 templates
with ≤ 3 slots each, frames drawn from the sequences' own
signs. F4-MIX: the attribution rule of spec.md §5.4, no free
parameters beyond the registered margin. F4-NOT: the screen of
spec.md §5.4, no free parameters.

## F5 SUBSTRATE (Spec 115 Classes 2 and 7)

**(a) The family.** The language descends from, or is
substrate-kin to, the language of Cypro-Minoan — the script's
own ancestor is documented (Spec 111 §2.1), and a language
continuity riding the script continuity is the family's claim.

**(b) What it predicts.** F1's predictions, sharpened: the
conservative core of the morphology (endings first) is built
preferentially from the signs the two scripts share by descent.

**(c) What would kill it.** Nothing in this study: as spec.md
§5.4 registers, no pinned cross-script correspondence table
exists (the comparanda assembly built none, and Cypro-Minoan
values are unattested), so the prior that distinguishes F5
from F1 cannot be constructed mechanically, and F5's cells
close NOT EXECUTED — NO PINNED PRIOR. The family is filed
here in full so the gap is a named, ownable one: a pinned
correspondence table, built as a scholarly act under its own
registration, is the named new datum that makes F5 executable.

**(d) Parameter space.** F1's, restricted by the prior when a
pin exists. Unsearched under this commission.

---

## The extension's headline

Five families; executable cells for F1, F2 (Greek), F3 (five
scheme classes over Greek), F4 (three screens); F5 registered
and not executable for a stated reason; 3M registered and not
executable at one stratum. Every executable family faces the
same three frozen bars at exactly 54 tokens — identification,
recovery, separation — plus the cross-family guard. The census
question "what is Eteocypriot" is not this study's to answer;
the study's question is narrower and prior: **which of these
generators, if any, can be trusted at this corpus size at
all.** Whatever survives that question goes to the gates.
Whatever does not is a measured bound, filed as one.

*Filed at registration, 2026-11-30. This record was executed by
an AI agent (Muse, via Muse) at the direction of Tristen
Pierson, per constitution sec. VI.*
