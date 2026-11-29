# Spec 113 — Channel 3 (culture and religion): preflight design and execution (2026-11-28)

**Second wave of Spec 113 (spec.md §7), Channel 3
(culture and religion): the channel's conformance
preflight, designed and filed here BEFORE the run,
then executed under this record's design pin. Channel
3 is a scoring channel bounded to religious and royal
vocabulary (spec.md §4, claim C113-6). Its preflight,
as registered in spec.md §4: on the control set's
religious vocabulary (the theonym forms of the anchor
inventory), the channel's scoring must recover the
identifications of record (the Egyptian-derived
theonyms' sources as filed) above its registered null
before any new candidate in its bounded vocabulary is
scoreable. No candidate is generated or scored by
this record; a pass licenses the channel to supply
religious/royal candidates to the W3 gloss-induction
design when that design fires (it does not fire now:
its input I-1, Spec 102's freeze, does not exist).**

## 1. The control set

The theonym identifications of record, taken from the
certain vocabulary as pinned (Spec 097 freeze v3,
`freeze-v3-vocabulary-2026-11-22.json`, gold lexicon):
every entry with category "deity" and confidence
"certain", grouped by its filed gloss. The probable
deity entries (the sun-god forms, confidence
"probable") are NOT control material: the control set
of spec.md §2 is the certain vocabulary. The groups,
as extracted by the harness from the freeze at run
time and filed with the outcome in §5:

- **Isis** — wos, wosi (Egyptian-derived; anchor
  inventory freeze v1, slot B1; freeze v2 B1, Rilly &
  de Voogt 2012 p. 10).
- **Osiris** — sorey, asori, sori, asorey
  (Egyptian-derived; B1 as above).
- **Amun** — amni, mni, amn (Egyptian-derived;
  anchor A3: Egyptian *Ỉmn* "Amun" in Meroitic
  rendering).
- **Amun of Napata** — amnpte, amnp, mnp
  (Egyptian-derived, the localised Amun).
- **Apedemak (lion god)** — apedemk, apdmk, pdmk
  (the indigenous Kushite lion god; NOT
  Egyptian-derived — the control set's discrimination
  case: machinery that assigns every theonym an
  Egyptian source has measured nothing).

Fifteen forms, five identifications. Royal vocabulary
has no comparable pinned identification set in the
anchor inventory (the royal-name set A5 is used as a
class, not a word list), so the preflight runs on the
theonym set alone, exactly as spec.md §4 states it.

## 2. The machinery under test

The channel's candidate-supply machinery, as it will
supply W3: for a target form in the bounded
vocabulary, rank the candidate identifications by the
sum of two evidence components, each in [0, 1],
weighted equally (0.5 / 0.5, fixed here, before the
run):

- **Name-form component.** Consonant-skeleton
  similarity between the target form and each
  candidate identification's prototype forms: the
  skeleton is the form's norm with vowels
  (a, e, i, o, u) removed; similarity to a group is
  the maximum over the group's other forms of
  1 − Levenshtein(skeletons) / max length. This is
  the varietas evidence of record: the field's own
  identifications rest in part on spelling-variant
  families (wos/wosi; sorey/asori/sori/asorey), and a
  Class D borrowing claim must in any case name its
  source form and path (anchor inventory, D3).
- **Cult-context component.** Cosine similarity
  between the target form's context profile and each
  candidate group's mean context profile (over the
  group's other forms), where a form's context
  profile is computed from the pinned Kovetsky build
  (commit `145af083…`, inscriptions source SHA-256
  `1e91e3a0…`, recomputed at the run) over the 368
  distinct texts of the W2 join, under exact-token
  matching (the build's transliteration: norm
  s → S, as in the W2 harness's woSi / Soreyi /
  aSoreyi): the vector of (co-occurrence counts with
  each of the other four control groups' tokens,
  funerary-kind share of its texts, temple/royal-kind
  share of its texts, text-initial token rate). A
  form with no exact-token occurrence has the zero
  profile; its context component is 0 against every
  group (neutral, disclosed per form in §5).

**Leave-one-out discipline.** Every control form is
scored with itself removed from its own group's
prototypes and mean profile. No form's identification
is used as evidence for itself.

## 3. Floors and null (registered before the run)

The preflight passes iff BOTH legs hold:

- **(P1) Recovery.** The machinery's top-1
  identification is the filed identification for at
  least 80% of the fifteen control forms.
- **(P2) Above the null.** The observed recovery rate
  exceeds the 99th percentile of the label-permutation
  null: the identification labels are permuted across
  the fifteen forms (group sizes preserved), the full
  leave-one-out machinery is re-run against the
  permuted labels, B = 999 permutations, seed 113302.

Failure on either leg closes the channel as filed
under KC-1 (C113-11): no floor adjusted, no control
re-cut, no re-run under a revised measurement in this
registration. A pass licenses only what §0 states:
candidate supply to W3 for religious/royal forms when
W3 fires. It establishes no gloss and moves no
standing (C113-6's does-not-establish stands: a
depicted referent is not a word's meaning).

## 4. Harness and pin

Harness of record: `records/channel3-preflight-harness.py`.
It refuses to run the preflight without `--design-pin`
carrying this record's SHA-256 as filed before the
run (the W1/W2 pattern). Output in custody at
`glossa-custody/spec113/channel3-preflight-output.json`.
The Otten corpus is not read. Spec 102's scored
vocabulary is not consumed (it does not exist).

## 5. Preflight outcome

**Design pin:** SHA-256 of this record as filed before
the run: `16445a78b4bf61fedbc9166fe267a50ec8ab1842790c23ffe1e1038cc8f5e336`.
Harness SHA-256 `545eb7a1fe7cb6aa1e052f99d6543c393c625f4a8cc5347a3e2dde7cddc23494`.
Harness output in custody at
`glossa-custody/spec113/channel3-preflight-output.json`.
Sources recomputed at the run: Kovetsky inscriptions
source SHA-256 `1e91e3a0c52626482bc4015b597df862e7818602dab48a7e870240ab2e567bc4`
(matching the pin of record); freeze v3 SHA-256
`ee7056a461907f213a92a7aeb268c0e11ffb0c88d736c9799df647101e68bdd1`;
368 distinct texts.

| Leg | Floor | Measured | Result |
|---|---|---:|---|
| P1 recovery | ≥ 0.80 of 15 forms | **1.000 (15 of 15)** | PASS |
| P2 above the null | recovery > null p99 (B = 999, seed 113302) | null p99 **0.4667**, mean 0.1539, max 0.6667; observed 1.000 | PASS |

**Verdict: the Channel 3 preflight PASSES both legs.**
Every control form's top-1 identification is its
filed identification: wos, wosi → Isis; sorey, asori,
sori, asorey → Osiris; amni, mni, amn → Amun; amnpte,
amnp, mnp → Amun of Napata; apedemk, apdmk, pdmk →
Apedemak (lion god) — including the discrimination
case: Apedemak, the indigenous theonym, is recovered
as itself and not assigned an Egyptian source.

**Exact-token occurrences (distinct texts), filed for
the context component's weight:** wosi 158, wos 15,
sori 3, asori 1, amni 10, mni 2, amn 1, mnp 2,
amnpte 1, apedemk 1, pdmk 1; sorey 0, asorey 0,
amnp 0, apdmk 0 (those four forms were scored with a
neutral context component, as §2 provides).

**Disclosed implementation discrepancy.** §2 states
the build-token mapping as "norm s → S, as in the W2
harness's woSi / Soreyi / aSoreyi". The harness's
mechanical s → S mapping yields the tokens `Sorey`
and `aSorey` for the norm forms sorey and asorey,
where the build's tokens are `Soreyi` and `aSoreyi`
(the final -i is part of the build's token, as the W2
control-set construction used). Those two forms
therefore received zero exact-token occurrences and
were recovered on the name-form component alone. The
run is filed as executed; the discrepancy is in the
context component's coverage for two forms, both of
which recovered correctly, and no re-run under a
corrected mapping is substituted for the filed run.

**State after this record.** Channel 3's preflight
stands passed. The channel is licensed to supply
religious/royal candidates to the W3 gloss-induction
design when that design fires — which it does not
now: W3's input I-1 (Spec 102's freeze) does not
exist, and I-3 is satisfied by this pass when the
time comes. No candidate was generated, no gloss was
scored, and no standing moved.

**AI disclosure:** executed by an AI agent (Muse,
via Muse) at the direction of Tristen Pierson,
2026-11-28.

## 6. Conformance qualification — Round R item R-M-14 (owner-approved 2026-11-28; filed 2026-11-29)

**Filed on the owner's approval, given in the
Glossa-Lab chat on 2026-11-28: "File the R-M-14
qualification."** This section qualifies the
conformance of the preflight recorded in §5; it does
not rerun, rescind, or re-score anything, and the
record above stands unedited.

**What stands.** The numerical pass stands exactly as
executed and filed in §5: P1 recovery 1.000 (15 of
15), P2 observed 1.000 above the label-permutation
null's p99 of 0.4667 (B = 999, seed 113302). No
corrected control is declared to fail, and the
channel's licence to supply religious/royal candidates
to the W3 gloss-induction design (its input I-3)
stands as recorded in §5, now carrying this
qualification.

**The three findings** (raised by the Co-scientist
Round R review of the Meroitic paper; adjudication
record `specs/097-meroitic-reproduction-benchmark/records/paper-review-adjudication-2026-11-29-round-r.md`,
item R-M-14):

1. **The feature constructor uses the target's group
   assignment.** §2 states the leave-one-out discipline
   as "No form's identification is used as evidence
   for itself." The harness's `context_profiles()`
   obtains the target form's true group and forces
   that group's co-occurrence coordinate to zero, so
   the target's group assignment enters the
   construction of its context profile before the
   leave-one-out ranking runs; moving only a target's
   group assignment changes its profile. The §2
   sentence is therefore not accurate as a description
   of the feature construction.
2. **The temple/royal-kind share is broader than its
   description.** The implemented share counts every
   text kind except funerary and "not known", so a
   synthetic graffito receives share 1, not zero. This
   is an implementation/description discrepancy; its
   incidence in the historical inputs was not measured.
3. **The perfect recovery does not establish the
   cult-context component's added value.** A bounded
   diagnostic with all context vectors set to zero
   still recovers 15/15 with the filed ranker, on the
   name-form component and the frozen vocabulary alone.

**Construed standing.** The §5 pass is construed as a
**name-form recovery result**: the machinery recovered
the filed identifications of the fifteen control forms
under the registered floors, and that is what the pass
establishes. The cult-context component's added value
is **not established**. Any future scoring use of
Channel 3 requires a corrected feature construction
registered in advance, one in which no target's group
assignment enters its own feature construction and the
kind shares are implemented as described.

**AI disclosure:** appended by an AI agent (Muse, via
Muse) at the direction of Tristen Pierson, 2026-11-29.

---

## 7. Round S supplement — the label-permutation null construction and the narrowed construed standing (2026-11-29)

Appended 2026-11-29 under the Round S adjudication
(`specs/091-anchor-comparison-integrity/records/coscientist-sweep-adjudication-2026-11-29-round-s.md`,
findings S-RT-M13 and S-RT-M14, unit S-M-1). The original
record, including §6, stands unedited.

1. **The label-permutation null does not re-run the full
   machinery (S-RT-M13, S-M-1).** §3 registers that "the
   full leave-one-out machinery is re-run against the
   permuted labels". In `channel3-preflight-harness.py`,
   `main()` calls `context_profiles(groups, texts)` once,
   before the permutation loop; the loop permutes labels
   and calls `recovery(groups, plabels, profiles)` with
   those unchanged profiles. Because profile construction
   depends on the group assignments, the filed P2 null
   (p99 0.4667) is a label-permutation null over profiles
   built from the TRUE labels, not the registered
   full-machinery construction. The §6 qualification does
   not disclose this mismatch; this supplement does. The
   executed measurements stand as executed; no corrected
   hybrid null has been run, and no corrected-hybrid pass
   is presumed. Before any future scoring use of Channel
   3, the corrected feature/null construction must be
   registered in advance and satisfy the governing
   conformance requirement on that actual pipeline —
   "scoring use" includes any candidate-supply ranking
   using those features, not merely a later final
   decision rule.
2. **The construed standing is narrowed to
   variant-family recovery (S-RT-M14).** The control
   groups are spelling-variant families of filed
   identifications. The name-form component is clean of
   the group leakage, but the task it passes is variant
   clustering: 15/15 establishes recovery of spelling
   variants within five filed identification groups, not
   identification of unfamiliar theonym families and not
   demonstrated royal-vocabulary recovery. Recovering a
   form from its other variants also does not test
   Egyptian-versus-indigenous source inference; the
   source identity is attached to the supplied group, not
   independently discovered by the ranker. The §6
   construed standing ("name-form recovery result") is
   therefore read as **spelling-variant-family recovery**,
   and the channel's conditional candidate-supply licence
   stands only at that scope.
3. **I-3 is not re-opened (S-RT-M15 ruling stands).** The
   qualification, as supplemented here, is sufficient for
   I-3's candidate-supply function as construed above;
   the W3 design record's cross-reference at its §7
   carries this supplement by reference.

**AI disclosure:** appended by an AI agent (Muse, via
Muse) at the direction of Tristen Pierson, 2026-11-29.
