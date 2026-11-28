# Spec 113 — Test Cases

**TC-113-01 (package form).** The claims bundle's
ids and order equal claims.md C113-1..C113-12; every
claim carries a falsifier and a does-not-establish
line in both files; spec.md states the objective,
the control set, the five relation types, the six
channels each with its preflight and its scoring or
constraint character, the generation and
adjudication discipline, the Spec 102 / Spec 109
Stage 5 relation, the sequencing with its four
workstreams, and the kill criteria.

**TC-113-02 (control-set sources).** The control
set's sources of record stand at their filed pins:
the anchor inventory and Class B templates of
Spec 097; the gold morphology set as filed by
Spec 112's freeze (1,719 forms, set SHA-256
`a9e30b54…`); the Kovetsky build at commit
`145af083…` with inscriptions source SHA-256
`1e91e3a0…`; the Otten corpus at pin `c9158f68…`.
Each recomputes or verifies from its record of
origin before any other test case runs.

**TC-113-03 (inventory custody states).** Every
inventory line marked **custody** verifies from the
custody objects themselves: the REM tomes at their
SHA-256s of record in the spec103 custody home; the
Rilly & de Voogt 2012 Appendix PDF at its SHA-256
of record in the spec102 custody home; the ASJP
CSVs and the Otten corpus in the spec097 custody
home; the custody extraction in the spec102 custody
home. A custody line that does not recompute fails
this case and the registration does not proceed on
it.

**TC-113-04 (channel-registration completeness).**
Each of the six channels of spec.md §4 carries, in
the spec's own text: its question, its data basis
by reference to the inventory, its conformance
preflight on the control set, its kill criterion
under §8, and its character (scoring for Channels
1–3, constraint for Channel 4 and Channel 5,
context for Channel 6), with the asymmetry stated
in §4's preamble.

**TC-113-05 (non-interference).** The registration
and any execution under it write nothing into Spec
102's or Spec 109's trees, change no gate, source
rule, or pin of either, consume no part of Spec
102's scored vocabulary, and assign no standing to
any claim of either study; verified by tree diff
over both specs at the close of the registration.

**TC-113-06 (no output before preflight).** The
program's record tree contains no channel output,
candidate set, or constraint filing before a filed
preflight pass for the channel that produced it;
the check runs over the tree at registration and is
re-run at the opening of any workstream.
