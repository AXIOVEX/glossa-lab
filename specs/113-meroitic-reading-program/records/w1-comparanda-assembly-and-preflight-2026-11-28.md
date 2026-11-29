# Spec 113 — W1: Channel 1 comparanda assembly and conformance preflight (2026-11-28)

**Workstream W1 of Spec 113 (spec.md §7): the comparanda
assembly (Channel 1), with the channel preflight designed
and registered here, and executed under this record. The
preflight runs on comparator control pairs and on the
frozen vocabulary's filed Stage 4.2 behaviour. No Meroitic
candidate is scored, no affiliation verdict is returned
(C113-4), and nothing consumes Spec 102's scored
vocabulary (C113-10): the Meroitic-side material handled
here is Spec 102's S-4 comparability subset, used only to
reproduce its own filed behaviour.**

## 1. The assembly

Custody home: `glossa-custody/spec113/channel1-comparanda-2026-11-28/`
on tower-compute. Harness of record:
`records/w1-preflight-harness.py` (SHA-256
`2e4991634fbb3cfa628e81e02fc3e74685b49906f4f37f6322a6446d17cb053a`
at preflight time). Sources, all verified by hash at
assembly:

- ASJP lists of record (custody spec097, CC BY 4.0):
  forms.csv SHA-256 `4ee30b771a2cba59e7e904587f7f60dc3d823824a7b9aae9dd6f73a960139321`;
  languages.csv `647174df2eb812eff370355b02b6843d76bfb2b082147bc263e5ccd4cc628be5`;
  parameters.csv `2ed306c24552ea61e48ad6dc067859d8b70029abfc1d36668246214a5a1183ec`.
- The frozen vocabulary of record (Spec 097 freeze v3,
  repo record `freeze-v3-vocabulary-2026-11-22.json`).
- The Rilly & de Voogt 2012 Appendix extraction (custody
  spec102/prep-2026-11-27): 200 entries, 82 ASJP concepts
  covered comparator-side, **0 Meroitic forms printed** —
  a comparator-side holding, not a vocabulary, exactly as
  Spec 102's preparation record states.
- Machinery of record: Spec 097 `pipeline-v2.py`
  (meroitic-scratch pin), imported unchanged for its
  skeleton, ASJP-skeleton, form-normalisation, match, and
  gloss-score functions. Disclosure: the pipeline
  dispatches on argv at import; the harness imports it
  under an unregistered mode string so no pipeline mode
  executes (its design-mode data paths are pre-Syncyard
  and defunct), and supplies comparator pools rebuilt from
  the hash-pinned custody CSV in the pipeline's own shape.

Comparator sets assembled (per-language ASJP coverage as
extracted; concept = ASJP parameter with at least one form):

| Set | Language | Concepts | Forms |
|---|---|---:|---:|
| NES Nubian | OLD_NUBIAN | 32 | 55 |
| NES Nubian | NOBIIN | 33 | 36 |
| NES Nubian | DONGOLESE_NUBIAN | 100 | 108 |
| NES Nubian | KUNUZ_NUBIAN | 35 | 35 |
| NES Nubian | MEIDOB_NUBIAN | 38 | 38 |
| NES Nara | NARA | 99 | 102 |
| NES Taman | TAMA | 100 | 131 |
| NES Taman | MIISIIRII_TAMA | 36 | 59 |
| NES Taman | ASSANGORI | 35 | 37 |
| NES Taman | MARARIT | 24 | 25 |
| NES Nyima | AFITTI | 93 | 101 |
| NES Nyima | AMA_AFRICA | 100 | 131 |
| Reconstructions | PROTO_NILE_NUBIAN | 16 | 16 |
| Reconstructions | PROTO_NUBIAN | 18 | 18 |
| Afroasiatic (R2) | COPTIC | 37 | 64 |
| Afroasiatic (R2) | LATE_EGYPTIAN | 36 | 45 |
| Afroasiatic (R2) | MIDDLE_EGYPTIAN | 39 | 67 |
| Afroasiatic (R2) | AKKADIAN | 39 | 44 |
| Afroasiatic (R2) | BIBLICAL_HEBREW | 33 | 38 |
| Afroasiatic (R2) | AMHARIC | 100 | 119 |
| Afroasiatic (R2) | HAUSA | 99 | 119 |

The Egyptian contact layer of spec.md §4 is the subset
{MIDDLE_EGYPTIAN, LATE_EGYPTIAN, COPTIC}, assembled within
the R2 set and named as its own set in the assembly.
Taman and Nyima membership is by the ASJP lists'
Glottolog classification as filed in languages.csv
(Tamaic: TAMA, MIISIIRII_TAMA, ASSANGORI, MARARIT;
Nyimang: AFITTI, AMA_AFRICA).

**Correction of record.** Spec 102 §2 states the ASJP
lists "cover all 100 concepts for both the R1 set and
the R2 set". As extracted, that holds for the sets
collectively and for five lists individually; most lists
carry the ASJP short list (24–39 concepts). The
per-language figures above are the assembly's measured
state and govern Channel 1's floors below. Spec 102's
gates are unaffected: G-1 counts concepts on the
Meroitic side of Spec 102's own freeze, not comparator
coverage.

Assembly outputs (custody, SHA-256): comparanda.json
`bf548486d323257e84689162eff4e1d84db213be3ce2f1bff117430fb9c6b57f`;
frozen-vocabulary-s4.json (the 26 concept-bearing entries
of the frozen vocabulary, over exactly the 12 concepts of
record)
`7442a3a0c104c0e82dfd3483b2d4c03607ffef66e2b7c9006ade13721bc66504`;
appendix-comparator-summary.json
`6c959aab1840f52537493d2b2c70727f0847a1faf21cb76d20e2cfefb8d22f6b`;
manifest.json
`ee6ec4a7397fb622a16d4690d944b0c56e949773149e72e803a40a736b126533`
(the manifest pins every source hash and every output
hash; it was written by the assembly run before the
harness's preflight-only patch, which changed no
assembly code path — the comparanda outputs above are
the assembly run's own bytes).

## 2. The preflight design (registered before the run)

**Machinery.** For two ASJP lists A and B, the graded
statistic T(A→B) of Spec 102 spec.md §3.2: per shared
concept, the best pair score over A-forms × B-forms —
2 if the pair matches under the frozen correspondence
rule (pipeline-v2 `match`: first skeleton consonants
equal, and second consonants equal or either skeleton
of length 1), 1 if the first consonants alone are
equal, 0 otherwise — summed over shared concepts.
Skeletons are pipeline-v2's, unchanged. **Null:** the
joint permutation null of freeze v2 §4 — B's forms
shuffled across B's concepts, per-concept counts
preserved — at 10,000 permutations, seed 113101;
p = (1 + #{T_perm ≥ T_obs}) / (1 + 10,000).

**Leg A — known-relation ranking.** Control pairs whose
relations are known independently of this machinery:

- Descent pairs (6): MIDDLE_EGYPTIAN→LATE_EGYPTIAN,
  LATE_EGYPTIAN→COPTIC (the Egyptian chain);
  OLD_NUBIAN→NOBIIN, NOBIIN→DONGOLESE_NUBIAN,
  DONGOLESE_NUBIAN→KUNUZ_NUBIAN (Nile Nubian);
  AFITTI→AMA_AFRICA (Nyima).
- Unrelated pairs (5): NOBIIN→HAUSA, NARA→AKKADIAN,
  DONGOLESE_NUBIAN→AMHARIC, MEIDOB_NUBIAN→BIBLICAL_HEBREW,
  TAMA→COPTIC.

**Measurability floor:** a pair is measured only if the
two lists share ≥ 30 concepts (the assembled lists'
coverage, §1, makes 30 the floor at which every control
pair is measurable in principle; a pair below it is NOT
MEASURED and disclosed). **Leg A passes iff** at least
4 descent and at least 4 unrelated pairs are measured,
every measured descent pair has p ≤ 0.01, and no
measured unrelated pair has p ≤ 0.01.

**Leg B — the certain vocabulary's filed behaviour.**
pipeline-v2's Stage 4.2 computation (gloss_score and
perm_p, 100,000 permutations, seed 20261120 as filed)
run on the frozen vocabulary against the R1 pool
(NES_LANGS of record) and the R2 pool (AA_LANGS of
record). **Leg B passes iff** S_R1 = 4 and S_R2 = 1
exactly as filed in Spec 097's stage-4-2-results.json,
both permutation p-values are ≥ 0.01 (the filed
behaviour: neither test passes the bar; the verdict of
record is UNDECIDABLE AT THIS POWER), and the
vocabulary's measured concept coverage is the filed 12.

**Forward scoreability floor (registered, not run):**
no future Channel 1 scoring comparison is scoreable
below 40 shared concepts, the G-1 scale. The frozen
vocabulary's 12 concepts fall below it, which is its
filed comparanda behaviour: the machinery must refuse
it as a scoring input, and Leg B measures the refusal's
basis, not a score.

**Failure consequence.** If either leg fails, Channel 1
closes as filed under kill criterion KC-1: the failing
leg and the counted shortfall go on the record, and the
response is a revised design under a new registration,
never a lowered floor. A pass licenses Channel 1's
machinery to supply candidates under Spec 113 §5; it
returns no affiliation verdict and scores no Meroitic
form (C113-4, C113-10).

## 3. Preflight outcome

*(Appended after the run, under the design pin of §2:
this record's SHA-256 at the moment the harness was
invoked is filed with the outcome figures, so the
floors above are provably prior to the computation.)*

**Design pin:** SHA-256 of this record as filed before
the run: `595d0d44cb98ee1f9e7d73fc7b8c1058b11471dc18cf4fca6898fa18b717fe1d`.
Harness output in custody at
`glossa-custody/spec113/w1-preflight-output.json`.

**Leg A — PASS.** Measured pairs: 5 of 6 descent, 5 of 5
unrelated (floor: at least 4 and 4).

| Pair | Shared concepts | T | p (10,000 perms, seed 113101) |
|---|---:|---:|---:|
| MIDDLE_EGYPTIAN→LATE_EGYPTIAN | 35 | 39 | 0.0001 |
| LATE_EGYPTIAN→COPTIC | 33 | 40 | 0.0001 |
| NOBIIN→DONGOLESE_NUBIAN | 33 | 29 | 0.0001 |
| DONGOLESE_NUBIAN→KUNUZ_NUBIAN | 35 | 56 | 0.0001 |
| AFITTI→AMA_AFRICA | 93 | 74 | 0.0001 |
| OLD_NUBIAN→NOBIIN | 27 | — | NOT MEASURED (below the 30-concept floor) |
| NOBIIN→HAUSA | 33 | 3 | 0.8423 |
| NARA→AKKADIAN | 39 | 8 | 0.1957 |
| DONGOLESE_NUBIAN→AMHARIC | 100 | 13 | 0.4786 |
| MEIDOB_NUBIAN→BIBLICAL_HEBREW | 31 | 0 | 1.0000 |
| TAMA→COPTIC | 37 | 8 | 0.4316 |

Every measured descent pair clears p ≤ 0.01 (each at the
resolution limit of the null); no measured unrelated pair
does. The one unmeasured pair is disclosed, not repaired:
OLD_NUBIAN and NOBIIN share only 27 concepts in the lists
of record.

**Leg B — PASS.** The machinery reproduces the frozen
vocabulary's filed Stage 4.2 behaviour: S_R1 = 4 of 12
(p = 0.0323; filed 0.0326), S_R2 = 1 of 12 (p = 0.8261;
filed 0.8240), with the per-concept match patterns
identical to `stage-4-2-results.json` on both tests
(R1 hits at concepts 21, 46, 72, 75; the R2 hit at 46).
The small p differences are the permutation stream's
Monte Carlo variation at 100,000 draws under the filed
seed; the S counts, the patterns, and the pass/fail
behaviour at the 0.01 bar are exact. Coverage measured:
the filed 12 concepts, below the forward floor of 40 —
the vocabulary is refused as a scoring input, as filed.

**Verdict: Channel 1's conformance preflight PASSES.**
The channel's machinery is licensed to supply candidates
under Spec 113 §5. No Meroitic form was scored, no
affiliation verdict is returned, and Spec 102's test
remains the instrument for the affiliation question
(C113-4). The channel's first scoring use awaits its
registered inputs — for the affiliation-adjacent
comparisons, Spec 102's freeze, exactly as Spec 113 §6
provides.

**AI disclosure:** executed by an AI agent (Muse,
via Muse) at the direction of Tristen Pierson,
2026-11-28.

---

## Round S dated note — Leg A licence scope and the Leg B p-values (2026-11-29)

Appended 2026-11-29 under the Round S adjudication
(`specs/091-anchor-comparison-integrity/records/coscientist-sweep-adjudication-2026-11-29-round-s.md`,
findings S-RT-M7 and S-RT-M8, unit S-M-2). The original
record stands unedited; the preflight pass stands.

1. **Leg A licence scope (S-RT-M7).** The filed controls
   test within-family descent pairs and far unrelated
   pairs. They do not include a near-neighbour control —
   a closely related but distinct family of the kind a
   Meroitic scoring run would need to discriminate
   against. Leg A therefore licenses the machinery's
   behaviour on the filed easy-relation / distant-unrelated
   panel; discrimination among close alternatives (one
   close family against another, descent against contact)
   is unestablished, and the five significant p-values sit
   at the resolution floor rather than measuring degrees
   of genealogical discrimination. No stronger claim is
   carried by this pass.
2. **Leg B "reproduction" (S-RT-M8, S-M-2).** The S counts
   are exact (S_R1 = 4, S_R2 = 1), the per-concept match
   patterns are identical, and the pass/fail behaviour at
   the 0.01 bar is unchanged. The p-values are NOT
   reproduced exactly: Leg B reports p = 0.0323 and
   p = 0.8261 against the filed 0.0326 and 0.8240. The
   locus is the draw count, not a nondeterministic rerun:
   the original campaign freeze (v2 §4) ran 10,000
   permutations at seed 20261120 (326/10001 = 0.032596…;
   8241/10001 = 0.824017…), while the W1 harness code
   calls `perm_p(..., nperm=100000, seed=20261120)`.
   Holding a seed fixed while increasing the draw count
   tenfold changes a Monte Carlo estimate. The W1 record's
   own text already states the differing p-values and
   defines its pass by counts, coverage and decisions;
   the word "exactly" is wrong wherever a summary of this
   record says the filed behaviour is reproduced exactly,
   and PROGRAM-STATE's line is corrected accordingly in
   the Round S landing. No RNG defect is inferred and no
   affiliation standing is reopened by this discrepancy.

**AI disclosure:** appended by an AI agent (Muse, via
Muse) at the direction of Tristen Pierson, 2026-11-29.
