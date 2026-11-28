# Spec 113 registration cascade — 2026-11-28

The record of the claims-ledger intake cascade that carried the twelve
Spec 113 claims (C113-1..C113-12) onto the canonical ledger, executed
2026-11-28 in the registration worktree (`spec113-reg-20261128`,
branch `spec-113-registration`, base main `96612519`, the merge of
PR #819). The discipline followed is the standing one (run-defs v3 §7;
the Spec 112 registration cascade record is the procedure of record):
intake, canonical verification, the T405 pair re-executed over the
grown build, the pin refreshed as a new re-derivation, the generated
layers regenerated, the superseded generation departed, and every
census pin updated from the regenerated actuals. Every figure below
was measured in the worktree at execution time.

## Serialization disclosure

Main did not advance during this landing: the branch was taken from
`96612519` and origin/main still stood at `96612519` when the pull
request opened, so the cascade executed exactly once, over the merged
build described below. Three execution incidents are disclosed on
their face: (1) the first T405-pair driver died on a stdout parse
after the incumbent run had already executed and landed its record
(`settling-20261128T183524Z-9996b7`); the pair step was re-run with
store-based identification, reused that record, and executed only
the full-register leg — no duplicate run exists. (2) The local test
environment of record did not exist on this host: a venv was built
at `/tmp/glossa-venv-113` from the backend's own declared dependency
set (`pip install -e ".[dev]"` plus `jsonschema`, the CI install
path), and every ledger tool and test in this cascade ran under it.
(3) The first census-suite launch was duplicated by two further
launches when the SSH transport dropped mid-run (the remote
processes survived their sessions); all three were killed and the
suite was re-run as a single detached instance writing to a file,
and every census figure below comes from single-instance runs. The
census pins, the departure acts, the legacy-index act and this
record land in the completion commit; in the Spec 109/111 form the
census pins rode the registration commit — the split here follows
the Spec 112 registration's form and changes nothing the pins pin.

## The baseline and the growth

- Baseline (main at `96612519`): ledger 1,168 lines, canonical
  SHA-256 `2fb09e0800ba5d27e98419e2ca0e40ee3279b21f79c4a5fe09ebdfe96d2c8766`;
  settling generation of record `settling-20261128T115655Z-99df8e`
  (incumbent), `settling-20261128T115655Z-9492cd` (full-register),
  `settling-20261128T115757Z-56125e` (materialization); pin
  re_derivations[37].
- AEE assessment: outcome **iterate**, twelve claims assessed, 50
  failure modes, 24 residual unknowns; all twelve claims draft-capped
  below the 0.70 threshold, all below 'explained' under the stage
  cap. Filed at `records/aee-assessment-2026-11-28.json` (schema
  1.0, methodology 2.1, project `113-meroitic-reading-program`,
  phase after_plan), computed by the repo's own AEE engine
  (`aee` 1.6.0) over `aee-claims.json`, in the same form as Spec
  112's filed assessment.
- TC-113-01 (package form): **PASS** — bundle ids and order equal
  claims.md C113-1..C113-12; every claim carries a falsifier and a
  does-not-establish line in both files; spec.md states the
  objective, the control set, the five relation types, the six
  channels each with its preflight and its scoring or constraint
  character, the generation discipline, the Spec 102/109 relation,
  the sequencing with W1–W4, and the kill criteria. The check is
  filed at `records/tc113-01-package-form.py` and was run with
  payload exit 0.
- TC-113-02 (control-set sources): **PASS**, from the records of
  origin. The gold morphology set of Spec 112's freeze recomputes
  to SHA-256 `a9e30b54a6f477683e9ac9dc352b7c51390803b536fbbb91a3b2620f67a0149a`
  (1,719 forms). The Kovetsky build stands at commit
  `145af0836c071e7c9796d37d4b36add00d347c8a`, and its
  `data/inscriptions.jsonl` recomputes to the registered source
  SHA-256 `1e91e3a0c52626482bc4015b597df862e7818602dab48a7e870240ab2e567bc4`.
  The Otten pin `c9158f6865325877112b6b9ceef83b3c80a93c56` is the
  pinned commit of the authors' public repository (Spec 097 step-0
  identity record, tree `76138c53118dbc273068f1ad1e5d411b3e3362fd`),
  not a file hash, and its `Data/mero-corpus.txt` (SHA-256
  `b7f3350c2f2118a8223854462a8e881c424cba6b26c01ebfb676efa92ea253ce`,
  18,090 lines) is the custody copy.
- TC-113-03 (inventory custody states): **PASS**, from the custody
  objects. The REM tomes in the spec103 custody home recompute to
  SHA-256 `f20d9f955ff2a74d391d894f65958c3d2848d5282a26a5c5ba5ae70dd591afce`
  (tome I, REM 0001–0387), `55b13325bad738b8e2e53b3fc41f8340162625c8c5a2a3e982da811115dff167`
  (tome II, REM 0401–0851), and `cc24ffe691c6522b71cc56cc812554c41786fe0654742abed4238bbcb5ebe6a1`
  (tome III, REM 1001–1278). The Rilly & de Voogt 2012 appendix PDF
  in the spec102 custody home recomputes to `0a0068de8b7afe787acf33bfa67d67f496b8358b58bee8f47f9280f5f7771199`.
  The ASJP CSVs stand in the spec097 custody home (forms.csv,
  languages.csv, parameters.csv present as inventoried), the Otten
  corpus in the same home as above, and the custody extraction in
  the spec102 custody home (`custody-extraction-2026-11-28`).
- Taxonomy: Spec 113 placed in `program-map-taxonomy.json` under
  Program infrastructure / Governance, lifecycle & generated
  layers, alongside Specs 109 and 112 — the taxonomy carries no
  same-family Meroitic-study placement, its studies being flat
  under domain/subdomain; studies count 114.
- Intake: **12 appended, 0 already canonical, 12 propositions.**
  Ledger 1,168 → **1,180 lines**. `validate_ledger` PASS, errors
  none: **1,130 claims** (bundle 1,107, extracted 23); falsifier
  coverage 1,121 of 1,130.
- Canonical verification before the pin moved: `verify-canonicals`
  **6/6 PASS** over the grown build.
- The T405 pair, re-executed with the canonical invocations (scope
  verbatim from the incumbent records' `key.command`, 286 Mahadevan
  signs): incumbent run `settling-20261128T183524Z-9996b7`,
  full-register run `settling-20261128T183535Z-d0420e`. **Both
  result blocks are byte-equal to the superseded generation's, and
  the records are equal in every block except `run` and `pins` —
  the only difference is the ledger pin itself.** The Stage 4
  dual-run comparison was re-filed at
  `specs/086-winning-combination-adoption/records/stage-4-dual-run-comparison.json`;
  its diff against the previous filing is exactly the ledger pin
  (sha256 + lines).
- Materialization re-run: `settling-20261128T183557Z-a66f2c`; the
  assignment sets are unchanged (incumbent 94 assignments,
  full-register 286, H003 out of frame).
- Canonical hash of the grown ledger:
  `0e0f25419788fdd0da4d4a79f27e3ead5cabcec811d561d2dbbc5583e064eb55`
  (1,180 lines).
- Pin refresh: re_derivations entry **[38]** appended to
  `glossa-indus/ledger/settling-canonical.json` in the established
  form (prior pin 2fb09e08…/1,168 → new pin 0e0f2541…/1,180,
  expectations_changed false, verification naming the pair, the
  comparison and the materialization; the act text records this
  registration and its commission, the owner's 2026-11-28
  comprehensive-search directive), and `provenance.ledger`
  moved in the same motion.

## The generated layers and the census

- Matrix: 1,653 cells (matrix.json SHA-256 `0f91829e…`).
- Evidence map: 1,779 elements (1,130 claims); edges 1,653;
  falsifier census 1,121 of 1,130 claims carry a falsifier, the
  same 9 pre-existing gaps (the twelve Spec 113 claims all carry
  falsifiers); settling runs carried: 2 (the new pair).
- Program map: 1,130 claims · 114 studies · 28 unjudged studies ·
  0 judgment calls; claims by governing class: positive 10,
  negative 7, open 1,111, closed_other 2.
- Census pins updated from the regenerated actuals:
  `backend/tests/test_program_map_conformance.py`,
  `backend/tests/test_spec086_map.py`,
  `backend/tests/test_spec086_ledger_gate.py`,
  `backend/tests/test_spec095_stage4_instantiation.py`,
  `backend/tests/test_spec095_t403_dashboard.py` (including the
  T405 run of record, now `settling-20261128T183524Z-9996b7`), and
  the two frontend e2e census texts (1,130). Over the final tree
  the five files pass: **114 passed** (pin-correction rounds over
  the cascade trees: 19 failed / 95 passed, then 3 failed / 111
  passed, then 0 — every failure a census pin read from the
  regenerated actuals, or the expected V11 run-binding state the
  completion acts clear).
- Ledger gate over the final tree: **32 PASS / 0 FAIL / 1 NOT-RUN —
  RESULT: PASS.**

## Finalization

- Registration commit: `f7f51f0f4ba9a16fd175d2bd6a7ef1336c74bcd4`
  (the Spec 113 package, the AEE assessment and its ledger files,
  the taxonomy placement, the grown ledger, the refreshed
  canonical, the re-filed comparison, the new run records, the
  assignment sets, the matrix, the evidence map and the program
  map).
- Departures (this completion commit): the superseded generation's
  three run records (99df8e, 9492cd, 56125e) depart the store under
  run-defs v3 §7.1; their departure acts in `run-index.jsonl` name
  the records, their blob hashes, and the registration commit as
  `superseded_by_commit`. The legacy-index completion pass appended
  the legacy entry act for re-derivation [38] (folded census 160
  entries). Both gated publications were re-run over the final
  tree and passed the full gate, so the published bytes are the
  gated bytes.
- No standing, verdict or tally moved anywhere in the program: the
  twelve claims entered at stage `created`, status `draft`, and the
  cascade's only ledger effect is their intake. No channel was
  executed under Spec 113, and no candidate of any kind exists.

*This record was executed by an AI agent (Muse, via Muse) at the
direction of Tristen Pierson, per constitution sec. VI.*
