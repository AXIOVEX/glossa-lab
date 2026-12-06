# Spec 122 — Claims

Seven claims, C122-1..C122-7, each with its falsifier
and its does-not-establish line, in the program's claim
form. All seven are intaken at registration through the
sanctioned importer (spec.md, tasks T005) from
aee-claims.json. Intake sets no standing. The claims are
the program's design and discipline claims — that the
pass as filed is the pass the registration specifies,
that its objects are pinned exactly, that its fields
are independent and its undetermined discipline binds,
that its counts are mechanical consequences of filed
per-row verdicts, and that the E-9 adjudication and the
Spec 101 §2 correction note are filed by the execution
landing — not claims that any row will classify in any
particular stratum.

**C122-1 — The program as filed is the program the
registration specifies.** The objective of spec.md §1,
the objects and pins of §2, the fields of §3, the rule
table of §4, the consequence map of §5, the E-9 and
correction-note scope of §6, the sequencing and closure
of §7, the non-interference of §8, and the kill
criteria of §9 are the Eteocypriot 224-Record
Stratification of this spec, and no work under it runs
under any other design.

*Falsifier:* work executed under a design other than
its registration; a row classified other than under
§4's rule table; an outcome filed that is not the
mechanical consequence of a registered act over its
filed pins; Spec 101 or Spec 117 T009 executed under
colour of this spec.

*Does not establish:* that any row will classify in any
particular stratum, or that the study will reach any
particular count.

**C122-2 — The package is pinned exactly.** The pass's
object is the 224 Tier A rows of the Eteocypriot
package as staged at `hf-stage-2026-12-04/eteocypriot/`:
`data/witnesses-dev.jsonl`, 78 rows, file SHA-256
`2cfe5caa97ede56d9c67573e4d92f4c4d4a56d58e514f9c27aecc692f206b9bb`,
split pin of record
`9a4988e15f10b530600897a0af1144aedf273555de5c104aec59e36e675f2c31`;
`data/witnesses-generation.jsonl`, 146 rows, file
SHA-256
`028a6fca55b9f8b1c2fdfe58b02dee3164561670250850c11d5571601a3315a9`,
split pin of record
`c31fde53426fdc96945cdc2f4f6ca5c2dfc28a7a20b9868916278c6d850fe560`;
224 distinct record_ids; 137 witness rows and 87
context rows; every row carrying `language:
eteocypriot` and `sign_id_sequence: null`;
transcription not started on any witness row.

*Falsifier:* either file at its pin failing to
reproduce the stated row counts, record classes, or
field states on re-derivation; a row classified that
is not in the pinned files; a pinned row left
unclassified by the execution.

*Does not establish:* that the package's rows describe
their objects correctly — the pass classifies from the
institutions' records as captured, and files what they
state.

**C122-3 — The fields are independent, and the
undetermined discipline binds.** For every row, script
(§3 field i) and language class (§3 field ii) are
recorded as independent fields, each from the holding
institution's own record and the identities of §4
alone; a Cypriot-syllabic script verdict never by
itself produces an Eteocypriot language verdict; and a
record whose institution record states neither script
nor language is filed UNDETERMINED in both, never
guessed in either direction.

*Falsifier:* a filed row whose language verdict is
Eteocypriot resting on script evidence alone; a filed
UNDETERMINED row whose institution record in fact
states a script or a language the table omits; a
verdict resting on the package's blanket `language`
field.

*Does not establish:* that the institutions' records
are complete — a record that states nothing yields
UNDETERMINED however inscribed the object may be in
fact, and the pass reports that as an evidence limit,
not as a fact about the object.

**C122-4 — Coverage is complete, and every verdict is
cited.** The execution classifies all 224 pinned rows,
each exactly once, and each filed row carries its
institution, its record identifier, the evidence text
relied on, the §4 rule that produced the verdict, and
its evidence grade.

*Falsifier:* a pinned row absent from the filed table
or present twice; a filed row without an institution,
a record identifier, or a cited rule; a count in the
execution's summary that does not re-derive from the
filed rows.

*Does not establish:* that the classification of any
individual row is correct beyond its cited evidence —
each verdict stands or falls with the record it cites.

**C122-5 — The strata counts are mechanical, and the
honest count statement replaces the blanket form.** The
counts of strata (a), (b), and (c) are computed from
the filed per-row fields under §4's mechanical stratum
rule, with the unit (records) named; and the execution
files the honest count statement of §5 — stratum (a)'s
count with its image-witness grade and its zero
transcribed signs, strata (b) and (c), and the
UNDETERMINED-language count — in place of any statement
of the form "we hold N Eteocypriot witnesses" about
this package.

*Falsifier:* a stratum count that does not re-derive
from the filed table under the registered rule; an
execution summary that counts a stratum (a) row as a
corpus intake, a transcribed witness, or a sign count;
a program statement after this pass that cites the
package as N Eteocypriot witnesses in the blanket form.

*Does not establish:* that stratum (a)'s rows are
corpus members — corpus membership remains what the
frozen corpus and its registered intakes say it is.

**C122-6 — The E-9 adjudication and the Spec 101 §2
correction note are filed by the execution.** The
execution landing adjudicates the Androkles
name-bearing question on the record from the intake
evidence of §2 (the editors' apparatus, segmentation,
and summary statements), stating which segment, if any,
is name-bearing and at what certainty the edition
carries it, and what the adjudication does and does not
do to floor F-E1b; and it files the one-paragraph
correction note in Spec 101's package pointing Spec
101 §2 at the executed intake record.

*Falsifier:* an execution landing without the
adjudication or without the correction note; an
adjudication resting on evidence other than the intake
record and the edition statements it transcribes; a
correction note that amends Spec 101's claim,
preconditions, or design, or that executes any part of
Spec 101.

*Does not establish:* that floor F-E1b is satisfied for
any future design — the adjudication settles the
name-bearing question on the record; whether the
segment counts as legible for a floor is a future
registration's design decision, and Spec 096's frozen
verdicts do not move.

**C122-7 — Non-interference.** This registration moves
no standing, verdict, anchor, tally, frequency,
denominator, or floor anywhere in the program: the
frozen corpus file is byte-identical to its pin, Spec
101's C101-1 stands as filed and Spec 101 is not
executed, Spec 117's Outcome B filing and the Spec 096
corpus amendment of 2026-12-04 stand as filed, the
sealed validation reserve is not touched, the
published Hugging Face dataset is not modified, and
PROGRAM-STATE.md is not edited by this leg.

*Falsifier:* a diff attributable to this registration
in any other spec's standings, records of outcome, or
frozen objects, beyond the cascade surfaces the
registration record names (the claims ledger, the
canonical pin, the settling run store, the generated
layers, and the census pins) and, at execution, the
Spec 101 §2 correction note the registration itself
specifies.

*Does not establish:* that the program's other
standings are correct — only that this study does not
move them.
