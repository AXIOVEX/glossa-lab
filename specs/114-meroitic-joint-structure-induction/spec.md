# Spec 114 — Meroitic Joint Structure Induction:
the Q-M-2 Successor to Spec 112

**Status: REGISTERED 2026-11-28 — registration and
execution under one commission. The owner's order of
2026-11-28 in the Glossa-Lab chat (never idle; a full
plan ahead; the other language work in parallel)
commissioned this study by name: the Q-M-2 successor
structure-induction design, executed under this
registration's own sequence (§7). No corpus output
of any kind exists at registration, and no output is
scoreable until the fixture proofs of §4 pass and
the conformance preflight of §5 passes in full.**

**Provenance.** Round Q of the Co-scientist loop
(2026-11-28) filed, and the program accepted as a
design direction, ledger row Q-M-2: a conditional
successor design for Meroitic structure induction —
joint, role-conditioned, order-sensitive, with an
actual path statistic, fixture/null contrasts,
complexity control, and ablation. Spec 112 closed
the same day: two successive designs failed the
frozen preflight floors, and its closure condition
states that a future attempt requires a genuinely
different design on genuinely new information or a
genuinely different basis, with the floors never
lowered. Q-M-2's direction is that genuinely
different design; this spec registers it. The
calibration account filed under Round Q (Q-M-1)
governs what this study's measures mean (§3.7).

## 1. The study

This study induces corpus-internal structure over
the pinned Meroitic corpus — segmentation of long
forms, recurrent partials, and formula-slot
structure over the funerary texts — under a design
in which segmentation and role assignment constrain
one another, at both levels of the material. Its
outputs, if the preflight licenses them, are ranked
candidate structures with full generation
provenance, filed as candidates for the program's
existing adjudication gates. An induced segmentation
is not a reading, an induced partial is not a
morpheme identification, and an induced slot is not
a translation. Nothing in this study assigns a
meaning to any Meroitic form.

## 2. The corpus, pinned

Identical to Spec 112 §2, carried unchanged:

- **Kovetsky build:** commit
  `145af0836c071e7c9796d37d4b36add00d347c8a`,
  inscriptions source SHA-256
  `1e91e3a0c52626482bc4015b597df862e7818602dab48a7e870240ab2e567bc4`;
  368 distinct texts after exact-text
  deduplication, 335 development / 33 held out under
  the registered split.
- **The REM-derived text set in custody:** the
  Otten corpus `mero-corpus.txt` (18,090 lines,
  SHA-256
  `b7f3350c2f2118a8223854462a8e881c424cba6b26c01ebfb676efa92ea253ce`,
  custody pin `c9158f6865325877112b6b9ceef83b3c80a93c56`),
  held under the custody terms of record (owner
  risk acceptance; never redistributed; aggregate
  statistics only); development lines only.
- The gold morphology of record (Kovetsky
  `data/gold_morphology.json`, SHA-256
  `c5dc8f3479e81a270a3ee68a9f602c125dcc1211c5fa8b1f8091e56b4bf8a5b8`),
  from which the ground-truth sets of §5 are
  extracted byte-identically to Spec 112's filed
  sets (TC-114-03).

## 3. The design

One semi-Markov machinery at two levels. A parse
assigns every unit a role; segmentation and role
assignment are chosen jointly by exact dynamic
programming (Viterbi), never in sequence.

### 3.1 Form level: joint segmentation and role assignment

A parse of a form is a sequence of spans with
roles: exactly one STEM span first, then zero or
more AFFIX spans, at most 4 spans. The score of a
parse is the sum over its spans of log P(span |
role) + log P_len(length | role), minus a per-span
penalty β = 2.0 nats for every span after the
first (the value both Spec 112 designs carried as
the boundary penalty). Estimation is positional
seeding only — the design's priors: STEM counts
come from proper-prefix occurrences of spans, AFFIX
counts from proper-suffix occurrences at position
greater than zero, length counts likewise by role,
all with add-0.1 smoothing; whole-span occurrences
are never counted under any role (the first Spec
112 design's whole-form degeneracy stays closed).
Two structural rules, both answers to filed failure
mechanisms: (i) a multi-character span is a
candidate only with distinct-host support at least
2 in its role (recurrence — a span seen in one host
only is not evidence); (ii) a parse of a form at or
above the length floor (5) has at least two spans
whenever a legal split exists — a segmentation is
a decomposition; a one-span parse survives only as
the flagged fallback for a form with no legal
split. The jointness is in the parse: a boundary is
placed only where the role-conditioned scores on
both sides jointly prefer it. (Development note,
filed with the registration record: re-estimation
by expectation-maximization was implemented during
design development and removed — it moved no
fixture median and slightly worsened the ambiguous
fixture's bare-form isolation; estimation is
seeding only, and the removal is part of this
registration.)

### 3.2 Text level: joint slot assignment and the path statistic

Units are tokens, except that a token whose top-1
form parse carries both filiation paradigm markers
as span heads splits into two units in span order.
A token bears a paradigm only when the paradigm's
marker heads a span of the token's top-1 joint
form parse; substring-anywhere is not evidence
(the revision's dominant P-2 mismatch class —
paradigm assignment by a marker occurring anywhere
in the token — is closed by this rule). The
lexical evidence layer is carried from Spec 112's
revision unchanged: the induced invocation frame,
the induced offering anchor and its family, the
induced paradigm markers and their precedence,
under the registered induction floors of that
design. Roles are the six template slots plus
FILLER. Emissions are registered constants: an
evidenced role scores +6.0 when its evidence is
present and −6.0 when it is absent (frame
membership for invocation, paradigm-bearing for
the filiations, family membership for offering);
the content roles (presentation, closing) score
+1.0 on a unit carrying no frame, paradigm, or
family evidence and −6.0 otherwise; FILLER scores
−3.0 per unit. Transitions are order-sensitive,
not order-forbidding: a forward step pays a skip
cost γ = 1.0 per skipped slot index, a backward
step pays an order-violation cost Ω = 8.0, a
repeated or adjacent step pays nothing; the first
role pays γ per its slot index. FILLER units are
transparent to order: transitions are computed
between consecutive non-FILLER roles, so filler
cannot launder an order violation. The parse is
the exact Viterbi optimum under these terms.

**The path statistic.** A text's induced sequence
— the statistic P-2 scores — is the distinct slot
roles of its parse in realized first-occurrence
order, FILLER excluded. Where the revision's
reported sequence returned the global grammar order
restricted to detected slots (realized order
discarded by construction), this design's statistic
is the ordered span path the parse actually took:
an extra realized slot, a missing labeled slot, and
a realized order violation each make the sequence
differ from the label, and each is therefore a
mismatch under §5.

### 3.3 Yield

The slot yield is computed under the carried yield
definitions (Spec 112 revision registration item
6), with the parse-dependent legs read off the
joint parses and the grammar-level legs carried:
invocation by frame-pair coverage at least 1/3;
presentation realized in at least 1/3 of framed
and anchored texts; the filiation pair found with
precedence majority at least 2/3; offering by the
anchor found with offering-after-filiation
majority at least 2/3; closing realized in at
least 1/3 of anchored texts. Slot filler entropies
count each token occurrence once, to the role of
its first unit; a token whose first unit is FILLER
counts to the most recent preceding non-FILLER
role, or to the first following one if none
precedes.

### 3.4 Partial proposals

Proposals are the joint analogue of the revision's
construction: a partial is proposed iff it is the
final AFFIX span (length at least 2) of the top-1
joint parse of a pooled development form whose
residual (the concatenation of the preceding
spans) has length at least 3, with distinct-
residual support at least τ_joint, where τ_joint
is the maximum distinct-residual support of any
length-at-least-2 final AFFIX span when the same
joint machinery is fit on a character-shuffled
null corpus (seed 20261128, carried). The shuffle
legs are the revision freeze's conjunction,
carried: the character-shuffle proposal ratio
(second shuffled corpus, seed 20261129) at most
0.20, and the slot-yield ratio (token-shuffled
texts, seed 20261128, carried construction) at
most 0.20.

### 3.5 Complexity control (fixed)

The role inventories are fixed (2 form roles; 7
text roles); the transition masks and cost
structure are fixed as registered in §§3.1–3.2;
the span cap is 4 per form; the model's only
learned quantities are the two role-conditional
span-count tables and their length tables, seeded
as §3.1 states. Every other constant is fixed
before any run and was chosen on fixtures only.
There is no parameter fitting against the
preflight's ground truth anywhere in the design.

### 3.6 Evaluation separation

Design development used fixtures and non-verdict
corpus statistics only (Spec 112's filed
development statistics reused as filed). The
preflight's ground-truth sets are touched only by
the frozen harness's single preflight run. The
verdict figures are judged by an independent
recomputation from the filed outputs, sharing no
code with the harness beyond the corpus pins
(TC-114-05).

### 3.7 What the measures mean (the Q-M-1 dependence)

This design's dependence on Q-M-1 is stated on its
face. The preflight's reference labels are
rule-constructed (Spec 112's calibration account:
the P-1 boundaries by longest-suffix matching
against the gold inventory plus the filiation and
theonym rules; per-form independent warrant is
absent and marked absent). P-3 "precision" is
membership in the reference suffix inventory, not
demonstrated morphemes. This study's verdicts are
therefore verdicts about the specified design
against the operational reference on the pinned
inputs — as Spec 112's closures were — and no
figure in this study is a claim about Meroitic
morphology itself.

## 4. The fixture proofs (precondition of the preflight)

Run by the frozen harness before the preflight;
the preflight refuses without them. Gated proofs
(a)–(e) are pass/fail preconditions; the contrasts
(f)–(g) and the bare-form leg of (d) are filed
measurements, not gates — the shuffle discipline
they inform is gated where it has always been
gated, at the preflight's own carried shuffle legs
on the real corpus.

- **(a) Degeneracy.** On both form fixtures
  (carried builders, seed 20261130), the share of
  ground-truth forms whose top-1 joint parse is a
  single span is at most 5%.
- **(b) Planted recovery against the fallback.** On
  the easy fixture, the planted segmentation
  outscores the all-single-character parse on at
  least 95% of planted forms.
- **(c) Planted recovery.** Median boundary F1 at
  least 0.80 on both the easy and the hard fixture
  (the hard fixture's planted inventory is the 24
  gold strings).
- **(d) Ambiguous endings.** On the
  ambiguous-endings fixture (stems ending in
  suffix-like strings; suffixed forms carry a true
  suffix from a disjoint inventory): median
  boundary F1 at least 0.80 on the suffixed forms
  (gated). The bare forms' isolation rate — the
  share whose top-1 parse isolates the suffix-like
  ending as its final span — is filed for the joint
  design and for the uncoupled arm (contrast). The
  registration records why no gate is set on it:
  in that fixture population the ending is final
  exactly in the bare forms, so it behaves
  distributionally as a suffix there, and the
  operational reference construction itself
  (longest-suffix matching) would label it one;
  the leg measures disagreement with the reference
  as much as design quality.
- **(e) Path contrasts.** On the mixed text
  fixture (320 synthetic funerary-like texts: 224
  forward, 48 reversed-anchor, 24 repeated-role,
  24 optional-role; the carried grammar induction
  run over the fixture): the joint path's distinct
  sequence equals the planted template sequence on
  at least 90% of each of the forward, repeat, and
  optional kinds, and on the reversed texts the
  path's anchored subsequence (invocation,
  filiation1, filiation2, offering in
  first-occurrence order) is the exact reverse of
  the template order in at least 90%. The
  uncoupled arm's reported sequences on the same
  texts are filed alongside (contrast): a
  grammar-order projection cannot register the
  reversal.
- **(f) Matched control (filed).** The P-3
  analogue on the hard fixture: proposals under
  the §3.4 construction with τ from the
  character-shuffled fixture forms, precision
  against the planted inventory, and the second
  shuffle's proposal ratio, all filed verbatim.
- **(g) Ablation (filed).** The uncoupled design —
  Spec 112's revision machinery, carried frozen —
  measured on the same fixtures: its median F1 on
  both form fixtures, its bare-form isolation rate,
  and its reported-sequence behaviour on the text
  fixture, filed alongside the joint design's.

## 5. The conformance preflight (floors carried unchanged)

The floors are Spec 112's frozen floors, carried
unchanged; the constructions they are evaluated
under are this design's, as registered in §3.

- **P-1, segmentation recovery.** Median boundary
  F1 at least **0.80** over the ground-truth set
  (1,719 forms, byte-identical to Spec 112's filed
  sets, TC-114-03), scored on the top-1 joint
  parse's boundaries under the carried scoring
  rule (exact rational arithmetic).
- **P-2, formula-slot recovery.** The joint path
  statistic's induced sequence matches the label
  (the template order restricted to the labeled
  present slots, with every labeled slot realized)
  on at least **90%** of the 95 labeled texts, and
  the presentation (name) slot is the
  highest-variance slot (strictly greatest filler
  entropy).
- **P-3, partial validity and the shuffle
  controls.** Precision at least **0.80** against
  the gold suffix union (24 strings), AND the
  character-shuffle proposal ratio at most
  **0.20**, AND the slot-yield ratio at most
  **0.20** — the revision freeze's conjunction,
  carried.

**No corpus output is scoreable until P-1, P-2,
and P-3 all pass.** A preflight failure closes
this study as filed (§8); it is a finding about
this design at this corpus, and it moves no
standing anywhere.

## 6. Relation to Spec 102, Spec 109 Stage 5, and Spec 113

This study is corpus-internal structure only. It
neither consumes nor alters any gate of Spec 102,
supplies no vocabulary to it, and leaves Spec 109
Stage 5 gated on Spec 102 exactly as registered.
It writes nothing into Spec 113's tree and changes
no channel, preflight, or gate of the Reading
Program; if its structures are ever proposed as
inputs to any of them, that proposal is a new
registration decided on its own record. It assigns
no gloss to any form.

## 7. Execution sequence (registered)

1. Registration landing: package, claims intaken
   through the ledger path with the full cascade,
   taxonomy placement, pull request, CI green per
   job, merge, read-back.
2. Execution freeze: the harness and the verifier
   committed and hash-frozen in a freeze record
   before any computation under them.
3. Fixture proofs (§4) run and filed; any gated
   proof failing closes the study at the fixture
   gate without a preflight run.
4. Preflight run once, judged by the independent
   recomputation (TC-114-05); verdict filed
   verbatim against the floors.
5. Only on PASS IN FULL: the induction runs as
   registered — ranked segmentations with margins
   and full generation provenance, the partial
   proposals and the full partial set, the slot
   assignments under the path statistic — and its
   outputs are filed by a separate landing.
6. The close record files the outcome either way;
   PROGRAM-STATE is updated with the figures.

## 8. Kill criteria

- **KC-1.** A gated fixture proof fails: the study
  closes at the fixture gate, as filed, without a
  preflight run.
- **KC-2.** Any preflight leg fails its floor: the
  study closes as filed. The response to a failure
  is a revised search design under a new
  registration on a new commission, never a lowered
  floor.
- **KC-3.** A shuffle control yields above its cap:
  the induction is falsified as a measurement,
  whatever the real run produced, and no output is
  filed as a candidate.
- **KC-4.** A candidate structure is presented
  anywhere as a reading, a morpheme identification,
  or a translation: that presentation is out of
  scope of this registration and the study's record
  is corrected to say so.

## 9. What this study does not do

It does not decipher anything. It does not test
affiliation, extend the vocabulary, score a
concept, or compare Meroitic with any other
language. Its strongest possible product is a set
of candidate structures that survive the frozen
floors under a genuinely different design — or a
third filed failure at the same floors, which is
also a result: it would bound what corpus-internal
structure induction of this family can recover from
the pinned corpus, on the record, at an unmoved
bar.
