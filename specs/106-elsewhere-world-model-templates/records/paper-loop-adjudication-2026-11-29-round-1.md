# Paper loop adjudication — ELSEWHERE methods paper, Loop Round 1 (2026-11-29)

**Kind:** CO-SCIENTIST LOOP ROUND + RED-TEAM ADJUDICATION.
**Actor:** the Glossa-Lab chat's loop worker, under the owner's
order of 2026-11-29: iterate the Co-scientist loop for each
paper until a complete round returns no new suggestions.
Claim-changing items are held for the owner, not applied.
This round returned three items across two sessions; one is
applied in this landing and two are held for the owner (§§3–4).

## 1. Material and route

Paper: "Elsewhere: A Framework for Testing Claims About
Worlds That Cannot Be Observed, Built and Exercised on
Three Ancient Writing Systems", version 2 as deposited
(Zenodo record 24590521, DOI 10.5281/zenodo.24590521,
concept DOI 10.5281/zenodo.24571024; 9 pages; SHA-256
`2331fce2350ab7f65a0dea1b2b2be8d150648bd49027ebbfb45131c597b56dd1`;
Academia work 182066190 serving v2 byte-identical).

The ELSEWHERE paper has no Co-scientist session of its own.
The round 1 brief was run in two of the program's sessions:
the Meroitic session `11cac4f7-f109-4fac-bbb5-c670eb33b291`
and the Eteocypriot session
`1828e4db-cc7b-434a-891a-12aca9ad1b8a`, each reviewing the
deposited v2 as it stands, through the tower-compute
automation Brave. Both sessions independently hash-matched
the deposited PDF before reviewing it. The brief was pinned
at the ledger state of 231 rows (178 done / 31 accepted /
0 open / 22 rejected) and a repository snapshot committed
29 November 2026 at 10:40:33 UTC. Brief and verbatim
responses are held at the goal's
`hidden_files/coscientist-loop-2026-11-29/`
(`brief-elsewhere-r1.txt`,
`resp-elsewhere-meroitic-r1.txt`,
`resp-elsewhere-eteocypriot-r1.txt`; the sessions' own
output files are `elsewhere-methods-loop-round-1-2026-11-29.md`
in the Meroitic session's workspace and
`elsewhere-paper-loop-round-1/review.md` in the Eteocypriot
session's workspace).

**Consolidation state found.** The two responses were
captured on 2026-11-29 and then stood unconsolidated: no
adjudication was written, no ledger rows were entered, and
nothing was applied, while the chat's status reporting
carried the leg as "in flight with the loop coordinator".
No coordinator was active when this consolidation was
taken up and no completion report had landed. This record
is the consolidation; the lateness is recorded here rather
than smoothed over. The three items were red-teamed
against the record at consolidation (§§2–4); every
quotation below was verified verbatim in the deposited
v2 source (`elsewhere-framework-v2.tex`, SHA-256
`e3962db3e944785010afc4564cd83a874f28b7aa0159cdb2011581928d651540`,
in the tower build tree whose built PDF hashes to the
deposited `2331fce2…`).

## 2. L-W-1 (session EW-L1-1, Meroitic session) — APPLY, done

The session asked for a versioned record and access route:
the closing repository sentence (References, pp. 8–9)

> "The framework specification, the sandbox records, the
> gate registrations and outcomes, the baseline templates,
> and the first ensemble's seed and outcome records are
> held in the Glossa-Lab program repository
> (AXIOVEX/glossa-lab) and are cited there in the records
> of the studies concerned."

supplies neither a repository revision nor direct locators,
and does not tell readers that the stripped sandbox
datasets are held in custody rather than committed — a
distinction §2.4's reconstruction standard makes material.

**Red-team verification.** (1) The quoted sentence stands
verbatim in the deposited v2 source (its closing body
paragraph). (2) The custody ground is verified first-hand:
the Spec 105 Stage 1 outcome record states that the
stripped datasets "are held in custody at
~/glossa-custody/spec105/ on tower-compute and are not
committed (decision D-105-8)". (3) The revision pinned in
the replacement, `69d99f3c0a4ba81b3c79d78e0669c6fedc359524`
(main head at adjudication), contains the framework
specification, the Spec 105 sandbox records, and the
Spec 106 records including the first ensemble's seed and
outcome records (repository tree read at adjudication).
(4) The item is not claim-changing on the session's own
classification — no result, verdict, standing, or claim
text is touched — and the session did not flag it held,
so it falls in the apply class.

**Implementation.** The v3 paper source
(`elsewhere-framework-v3.tex`, goal `files/` and the
tower build tree; SHA-256
`8817834ea0173e61617aef2dff43d4c79d73312cb96d10a0df0fecf4fa9500f9`)
is a copy-forward of the deposited v2 source, left
byte-unchanged, carrying a header note and exactly one
change: the closing sentence is replaced by a "Records
and data access" paragraph naming the fixed revision
above, the custody status of the stripped datasets, and
the distinction between inspecting the filed derivations
and verdicts and a corpus-level replay requiring the
pinned input data. The v2-to-v3 diff was verified to be
the header note and this paragraph only. Source only:
NOT built and NOT deposited (the owner's general deposit
hold stands); it ships in the next version.

## 3. L-W-2 (session EW-L1-2, Meroitic session) — HELD FOR OWNER

The session proposed bounding the dismissal of existing
checking practices at §1, second paragraph (p. 1):

> "Peer review checks plausibility, and plausibility is
> the disease. Replication checks arithmetic, and the
> arithmetic was rarely the problem."

(verified verbatim in the deposited v2 source, in the
paragraph beginning "The usual remedies do not reach the
defect"). The session flags the item claim-changing: it
narrows a general methodological claim, which the paper
does not itself support with an evaluation of peer review
or replication, and the paper's own worked examples show
those checks catching more than arithmetic. It changes
no reported result, verdict, or standing.

**Adjudication: HELD FOR OWNER, not implemented**, under
the brief's rule. The session's exact replacement is
preserved here for the ruling: replace the paragraph
beginning "The usual remedies do not reach the defect"
with: "Preregistration fixes a test in advance, but the
registration can still leave a model premise implicit.
Elsewhere requires the premise set and the verdict's
dependence on it to be declared, alongside independent
implementation and review." Discharge: the owner adopts
this or an equivalent bounded account, or explicitly
rejects the framing change.

**Disposition update (2026-11-29).** The owner ruled on
2026-11-29 (19:34 ET): "Apply the replacement
(recommended)". The replacement is applied to the v3
source (`elsewhere-framework-v3.tex`, goal `files/` and
the tower build tree, SHA-256
`de84a3144bcf0c71b12f9dbd815eafb666f7b22f967daa0a17e2e11a0cc320b7`):
the §1 paragraph beginning "The usual remedies do not
reach the defect" is replaced in full by the session's
exact text preserved above. The paragraph was verified
verbatim in the source before application (it stands as
quoted at the head of this section) and the replacement
verified verbatim in the source after application. The
v3 source now carries two changes (L-W-1, §2, and this
one) and its header note is updated accordingly. Source
only: NOT built and NOT deposited (the owner's general
deposit hold stands). L-W-3 (§4) remains held for the
owner's ruling.

## 4. L-W-3 (session ELR1-1, Eteocypriot session) — HELD FOR OWNER

The session proposed correcting the §5 assertion (p. 6,
opening sentence of the Indus gate paragraph):

> "For Indus, where no independent signary exists to check
> against, the gate was predictive."

(verified verbatim in the deposited v2 source). Ground:
an inventory is not a deciphered value system; the
program's own records identify published sign lists
external to the program (Mahadevan 1977; Wells 1998/2006)
and distinguish their inventory evidence from readings or
meanings, so the sentence as written denies the existence
of the former when the operative limitation concerns the
latter; the paper itself states at §8 that the Indus
script is not deciphered. The session's exact replacement:
"For Indus, where no independently established phonetic
sign-value system is available to check against, the gate
was predictive." The remainder of the paragraph, including
the full unnormalized-scoring qualification, is unchanged.
This is not the rewording Round P declined: that concerned
"the gate was predictive", which this item retains exactly.

**Adjudication: HELD FOR OWNER, not implemented.** The
session flags the item author-held because it changes the
paper's factual assertion about available reference
knowledge. No registered result, the G-IND score, its
GOOD, or the normalization qualification is touched
either way. Discharge: the owner's ruling on the
replacement sentence.

**Disposition update (2026-11-29).** The owner ruled on
2026-11-29 (19:35 ET): "Apply the correction
(recommended)". The correction is applied to the v3
source (`elsewhere-framework-v3.tex`, goal `files/` and
the tower build tree, SHA-256
`9acba6f63f4cfa4e400f0a4b086d4d5c760ec841cc51f7c00d72eb2f3c9bdcf2`):
the §5 sentence now reads "For Indus, where no
independently established phonetic sign-value system is
available to check against, the gate was predictive."
The original sentence was verified verbatim in the
source before application (it stands as quoted at the
head of this section) and the replacement verified
verbatim in the source after application. The v3 source
now carries all three round-1 changes (L-W-1, §2;
L-W-2, §3; and this one) and its header note is updated
accordingly. Source only: NOT built and NOT deposited
(the owner's general deposit hold stands). No
registered result, the G-IND score, its GOOD, or the
normalization qualification is touched.

## 5. Loop state

Round 1 returned new suggestions, so the loop's exit
condition (a complete round returning no new suggestions)
is not met and the loop for this paper does NOT close in
this landing. Closure path: the owner's rulings on L-W-2
and L-W-3; application of any approved wording to the v3
source; then a confirmation round briefed against the
resulting text. Nothing was deposited or republished in
this landing, and nothing in it changes a standing,
verdict, bar, floor, gate, tally, or claim.

**Update (2026-11-29).** L-W-2 has been ruled on by the
owner and applied (§3, disposition update). Closure now
waits on the owner's ruling on L-W-3, its application
if approved, and the confirmation round briefed against
the resulting text.

**Update (2026-11-29, L-W-3).** L-W-3 has been ruled on
by the owner and applied (§4, disposition update). All
three round-1 items now stand applied to the v3 source.
What remains for closure is the confirmation round
briefed against the resulting text.

## 6. Confirmation round and loop closure (2026-11-29)

With all three round-1 items applied, the confirmation
round was briefed against the resulting v3 text. The
brief (the goal's `hidden_files/coscientist-loop-2026-11-29/brief-elsewhere-confirm.txt`) carried the full v3 text
as an attachment (`elsewhere-framework-v3.tex`) with
its SHA-256 stated in the brief,
`9acba6f63f4cfa4e400f0a4b086d4d5c760ec841cc51f7c00d72eb2f3c9bdcf2`,
and was sent to both round-1 sessions through the
tower-compute automation Brave (Meroitic session
`11cac4f7-f109-4fac-bbb5-c670eb33b291`, sent 2026-11-30
01:03 UTC; Eteocypriot session
`1828e4db-cc7b-434a-891a-12aca9ad1b8a`, sent 01:05 UTC;
each send verified in the composer by length and
FNV-1a before sending and confirmed visible in the
conversation after). Verbatim responses are held at
`resp-elsewhere-confirm-meroitic.txt` and
`resp-elsewhere-confirm-eteocypriot.txt` in the same
folder.

**Meroitic session — no new suggestions.** "After
reviewing this exact attached v3 text in full, I have
no new suggestions. Its SHA-256 matches the supplied
value, and L-W-1, L-W-2 and L-W-3 are present as
adjudicated. No further text, structure, framing or
record correction is proposed. This clean confirmation
round closes the paper's source-review loop. V3 remains
unbuilt and unpublished; the author's deposit hold is
unchanged." The session's own output file is
`elsewhere-methods-v3-confirmation-2026-11-29.md` in
its workspace.

**Eteocypriot session — no new suggestions.** "After
reviewing the full attached v3 source and verifying
its SHA-256, I have no new suggestions. All three
adopted changes are correctly incorporated. This is a
source-only confirmation: v3 remains unbuilt and
undeposited, and the author's deposit hold is
unchanged."

**Loop closure.** Both sessions returned no new items,
so the loop's exit condition (a complete round
returning no new suggestions) is met and the ELSEWHERE
methods paper's Co-scientist loop is CLOSED. With this
closure, all four papers in this program's scope have
closed loops (Indus at Round 8, Eteocypriot on v6,
Meroitic on v7, ELSEWHERE here). The v3 source is NOT
built and NOT deposited, and no Academia republication
was made: publication of the v3 text waits on the
owner's general deposit hold lifting. Nothing in this
round changes a standing, verdict, bar, floor, gate,
tally, or claim.

**AI disclosure:** this record was compiled by an AI agent
(Muse, via Muse) at the direction of Tristen Pierson,
per constitution sec. VI. It compiles dispositions of
record; it adjudicates nothing beyond the round it
documents and changes no standing, class, verdict, or
tally.
