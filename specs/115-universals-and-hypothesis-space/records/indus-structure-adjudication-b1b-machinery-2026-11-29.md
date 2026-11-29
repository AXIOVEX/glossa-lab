# Spec 115 Part 3 — B1-b machinery registration: SEG-SYNTH

Filed 2026-11-29 (overnight 2026-11-28/29 ET), BEFORE any
B1-b run, as the adjudication design requires
(`indus-structure-adjudication-design-2026-11-28.md` §3 B1:
the inventory-matched leg's machinery is "registered as new
machinery before any run, its constants filed with its
code"). The code is
`indus-structure-adjudication-seg-synth.py` in this
directory, committed to the repository before the validation
run and before any battery run; the commit order is the
registration's timestamp.

## 1. What the machinery is

SEG-SYNTH is a variant of the frozen Spec 110 rev2
`ProfileLang` (`specs/110-obfuscation-hypothesis/records/
obfuscation-harness-rev2.py`, SHA-256
`c5e319137111ca5fc166e8078352dac97251dcbf6b9c268b69a47ef4c85f911f`)
with stem-tuple reuse disabled. It generates one synthetic
corpus per seed at a profile (V0, length multiset) whose
sequences are built from positional classes and affix-like
units, with no reusable stem lexicon.

## 2. Constants (carried from ProfileLang, restated in the code)

- Class fractions of V0: openers 0.13, closers 0.13,
  context 0.20, affix pool 0.15; stemvals are the remainder
  (ProfileLang `__init__` slice order and rounding).
- Periphery share of the stemval pool: 0.25; periphery
  substitution rate: 0.10 (ProfileLang's `periphery_share`
  and `periphery_sub` defaults).
- Affix units: two prefix units of length 2, suffix units
  of lengths 2 and 3, drawn once per language instance
  from the affix pool, as ProfileLang draws them.
- Corpus build: up to 200 attempts to place a sequence not
  already in the corpus, as `build_profile_corpus`.

Constants that do NOT exist in SEG-SYNTH, because they are
properties of the removed lexicon: the stem-weight Zipf
exponent (0.7), the collocation preference lists and their
weight (15 / 6.0), the opener-to-stem preference
probability (0.7), and the per-site stem-weight
perturbation (0.12; SEG-SYNTH builds carry no site labels).

## 3. Construction, point by point against ProfileLang

1. **Class partition: identical.** Same shuffled range,
   same slice order, same rounding; the instance holds
   openers, closers, ctx, the affix pool, and stemvals.
2. **Affix units: identical.** `p1`, `p2`, `s1`, `s2` are
   drawn once per instance from the affix pool and reused
   as units. They are the design's "affix-like units";
   they are not stems, and their reuse is the affix
   mechanism the design retains.
3. **Stem components: ProfileLang's stem-construction
   distribution.** The stemval pool is split core /
   periphery exactly as ProfileLang splits it. A stem
   tuple's components are drawn from the core, then with
   probability 0.10 one uniformly chosen position is
   replaced by a periphery value — the procedure
   ProfileLang uses to construct its lexicon entries.
4. **Stem reuse: disabled, enforced by a used-set.** There
   is no lexicon. Each middle unit of length 2 or 3 is
   drawn at the moment of use under (3); if the tuple is
   already in the instance's used-set it is redrawn whole
   until fresh, then entered in the used-set. No sign
   tuple is ever drawn twice as a stem unit in a corpus.
   The instance exposes `stem_draws` and `|used_stems|`;
   their equality is the checkable form of the guarantee.
5. **Sequence assembly: ProfileLang's control flow.** The
   (opener-count, closer-count) option set {(o, c) : o in
   0..2, c in 0..3, L − o − c ≥ 2} chosen uniformly; the
   middle-fill rule (want = rem if rem ≤ 3, else 2 if
   rem = 4, else a choice of 2 or 3); the length
   assertion. Substitutions, all consequences of (4):
   the first middle unit after an opener is a fresh draw
   (no collocation preference exists); the closer choice
   at c = 1 is uniform over the closer pool (no stem
   index exists to prefer by); a middle remainder of 1,
   and a length-1 sequence, take a lone sign drawn under
   the component distribution of (3) — a single sign is
   not a tuple unit and is not entered in the used-set.
6. **Context roles: the frozen no-site base state.** As in
   `build_profile_corpus` without site labels, every ctx
   sign is open-role: the opener pool is openers + ctx,
   and the closer pool is closers alone.
7. **Corpus build: `build_profile_corpus` mirrored** with
   no site labels, including its distinct-sequence
   discipline (200 attempts, fallback counted).

## 4. Validation protocol (registered; runs before any battery use)

Seeds `s115-adj-b1b-val-{1..3}` (the design's `s115-adj-*`
namespace; disjoint from the battery seeds
`s115-adj-b1b-{1..20}`). All builds at the Indus profile
(V0 = 372, the derivation set's exact length multiset).
The validator is the machinery file run as a script; its
output is filed as
`indus-structure-adjudication-b1b-validation-output.json`.

- **V1 profile exactness:** every validation build has
  1,336 sequences, the Indus length multiset exactly, and
  5,611 tokens.
- **V2 no stem reuse:** `stem_draws == |used_stems|` and
  `stem_draws > 0` in every build.
- **V3 inventory:** the realized inventory of every build
  is a subset of range(372) of size ≤ 372.
- **V4 class discipline:** from the builds' parse logs,
  every opener-position sign is in openers ∪ ctx, every
  prefix unit is `p1` or `p2`, every stem and lone sign is
  in the stemval pool, every closer-position sign is in
  closers, and every suffix unit is `s1` or `s2`.
- **V5 determinism:** the val-1 build, rebuilt from its
  seed, is byte-identical (SHA-256 of the JSON form).

Validation PASS = V1–V5 all pass. On any failure, B1-b is
unavailable and the design's B1 rule prices its absence
(B1 INDETERMINATE if at most one of B1-a / B1-c reaches;
DOES NOT EXPLAIN with the absence filed as a scope limit
if neither reaches).

## 5. What this machinery is not

SEG-SYNTH is not a model of any attested writing system
and no output of it is evidence about one. It exists to
price one registered alternative: whether a system at the
Indus profile whose sequences are assembled from
positional classes and affix-like units, with no reusable
stem lexicon, produces A3 at the Indus corpus's level. Its
stems have no popularity gradient and no collocation
structure, by construction: those are lexicon properties,
and the lexicon is the mechanism under test.
