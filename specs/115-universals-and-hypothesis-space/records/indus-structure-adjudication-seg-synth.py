#!/usr/bin/env python3
"""Spec 115 Part 3 — SEG-SYNTH, the B1-b inventory-matched generator.

NEW MACHINERY, registered before any run. Registration record:
records/indus-structure-adjudication-b1b-machinery-2026-11-29.md
(constants, construction, and the validation protocol are filed
there; this file implements exactly that registration).

SEG-SYNTH is a variant of the frozen Spec 110 rev2 ProfileLang
(specs/110-obfuscation-hypothesis/records/
obfuscation-harness-rev2.py, SHA-256
c5e319137111ca5fc166e8078352dac97251dcbf6b9c268b69a47ef4c85f911f)
with stem-tuple reuse disabled:

  - The class partition (openers / closers / context / affix /
    stemvals) is ProfileLang's, with ProfileLang's fractions and
    draw order.
  - The affix-like units (p1, p2, s1, s2) are drawn once per
    language instance from the affix pool, exactly as ProfileLang
    draws them. They are affix units, not stems; their reuse is
    the affix mechanism the design retains.
  - There is NO stem lexicon. Every middle unit of length 2 or 3
    is drawn fresh, at the moment of use, from the stemval pool
    under ProfileLang's stem-construction component distribution
    (core components, with a periphery substitution at rate
    PERIPHERY_SUB), and is checked against the instance's
    used-set: a tuple already drawn as a unit in this corpus is
    redrawn. No sign tuple is ever drawn twice as a stem unit.
  - There are no stem popularity weights and no opener/closer
    collocation preferences over stems: both are properties of
    the removed lexicon. Lone signs (a remainder of 1 in the
    middle, or a length-1 sequence) are single components drawn
    under the same component distribution; a single sign is not
    a tuple unit and is not entered in the used-set.
  - Sequence assembly (the o/c option set, the middle-fill rule)
    and the corpus build's distinct-sequence discipline mirror
    build_profile_corpus with no site labels (the base context
    state: every ctx sign is open-role, so the opener pool is
    openers + ctx and the closer pool is closers alone, exactly
    as in the frozen no-site build).

Run as a script, this file executes the registered VALIDATION
protocol (seeds s115-adj-b1b-val-{1..3}) and writes its output
JSON; it runs no battery. Exit code 0 iff validation PASSes;
the JSON file is the record either way.
"""
import argparse, hashlib, importlib.util, json, os, random, sys, time

# Constants carried from frozen ProfileLang (registration §2).
OPEN_FRAC = 0.13
CLOSE_FRAC = 0.13
CTX_FRAC = 0.20
AFF_FRAC = 0.15
PERIPHERY_SHARE = 0.25   # ProfileLang periphery_share default
PERIPHERY_SUB = 0.10     # ProfileLang periphery_sub default

HERE = os.path.dirname(os.path.abspath(__file__))
REV2 = os.path.join(HERE, "..", "..", "110-obfuscation-hypothesis",
                    "records", "obfuscation-harness-rev2.py")
REV2_PIN = "c5e319137111ca5fc166e8078352dac97251dcbf6b9c268b69a47ef4c85f911f"
VAL_SEEDS = [f"s115-adj-b1b-val-{i}" for i in (1, 2, 3)]


def sha256_file(p):
    with open(p, "rb") as fh:
        return hashlib.sha256(fh.read()).hexdigest()


class NoStemLang:
    """ProfileLang with the stem lexicon removed (see module docstring)."""

    def __init__(self, rng, V0):
        vals = list(range(V0))
        rng.shuffle(vals)
        n_open = max(1, round(OPEN_FRAC * V0))
        n_close = max(1, round(CLOSE_FRAC * V0))
        n_ctx = max(1, round(CTX_FRAC * V0))
        n_aff = max(1, round(AFF_FRAC * V0))
        self.openers = vals[:n_open]
        self.closers = vals[n_open:n_open + n_close]
        self.ctx = vals[n_open + n_close:n_open + n_close + n_ctx]
        aff = vals[n_open + n_close + n_ctx:
                   n_open + n_close + n_ctx + n_aff]
        self.stemvals = vals[n_open + n_close + n_ctx + n_aff:]

        def draw(k):
            return tuple(rng.choice(aff) for _ in range(k))
        self.p1, self.p2 = draw(2), draw(2)
        self.s1, self.s2 = draw(2), draw(3)
        S = len(self.stemvals)
        n_per = max(1, round(PERIPHERY_SHARE * S))
        self.core_vals = self.stemvals[:S - n_per]
        self.per_vals = self.stemvals[S - n_per:]
        self.used_stems = set()
        self.stem_draws = 0

    def _components(self, rng, L):
        """One stem-shaped tuple under ProfileLang's stem-construction
        component distribution (core components; one position
        replaced by a periphery value with probability PERIPHERY_SUB)."""
        st = tuple(rng.choice(self.core_vals) for _ in range(L))
        if self.per_vals and rng.random() < PERIPHERY_SUB:
            j = rng.randrange(L)
            st = st[:j] + (rng.choice(self.per_vals),) + st[j + 1:]
        return st

    def _fresh_stem(self, rng, L):
        """A stem tuple never before drawn as a unit by this instance."""
        while True:
            st = self._components(rng, L)
            if st not in self.used_stems:
                self.used_stems.add(st)
                self.stem_draws += 1
                return st

    def sequence(self, rng, L, parse_log=None):
        if L == 1:
            s = self._components(rng, 1)
            if parse_log is not None:
                parse_log.append((0, 0, [("lone", s)]))
            return list(s)
        opts = [(o, c) for o in (0, 1, 2) for c in (0, 1, 2, 3)
                if L - o - c >= 2]
        o, c = rng.choice(opts)
        seq, segs = [], []
        if o == 2:
            u = rng.choice((self.p1, self.p2))
            seq += list(u)
            segs.append(("prefix_unit", u))
        elif o == 1:
            v = rng.choice(self.openers + self.ctx)
            seq.append(v)
            segs.append(("opener", (v,)))
        rem = L - o - c
        while rem > 0:
            if rem == 1:
                s = self._components(rng, 1)
                seq += list(s)
                segs.append(("lone", s))
                rem = 0
                continue
            want = rem if rem <= 3 else (2 if rem == 4
                                         else rng.choice((2, 3)))
            st = self._fresh_stem(rng, want)
            seq += list(st)
            segs.append(("stem", st))
            rem -= want
        if c == 1:
            v = rng.choice(self.closers)
            seq.append(v)
            segs.append(("closer", (v,)))
        elif c == 2:
            seq += list(self.s1)
            segs.append(("suffix_unit", self.s1))
        elif c == 3:
            seq += list(self.s2)
            segs.append(("suffix_unit", self.s2))
        assert len(seq) == L, (len(seq), L, o, c)
        if parse_log is not None:
            parse_log.append((o, c, segs))
        return seq


def build_seg_synth_corpus(seed, V0, lengths, want_parse=False):
    """One SEG-SYNTH corpus: mirrors build_profile_corpus with no
    site labels, including its distinct-sequence discipline (up to
    200 attempts to place a sequence not already in the corpus;
    the last draw is placed and counted as a fallback otherwise)."""
    rng = random.Random(seed)
    lang = NoStemLang(rng, V0)
    seqs, seen, fallback = [], set(), 0
    parse = []
    for L in lengths:
        placed, plog = None, None
        for _ in range(200):
            trial = [] if want_parse else None
            q = lang.sequence(rng, L, trial)
            if tuple(q) not in seen:
                seen.add(tuple(q))
                placed, plog = q, trial
                break
        if placed is None:
            placed, plog = q, trial
            fallback += 1
        seqs.append(placed)
        if want_parse:
            parse.extend(plog)
    info = {"stem_draws": lang.stem_draws,
            "used_stems": len(lang.used_stems),
            "distinct_fallback": fallback,
            "lang": lang}
    if want_parse:
        info["parse"] = parse
    return seqs, info


# --------------------------------------------------------------------------
# Registered validation protocol (registration §4). Runs BEFORE any
# battery use of this machinery, on validation seeds disjoint from
# the battery seeds s115-adj-b1b-{1..20}.

def validate(out_path):
    t0 = time.time()
    log = []
    def say(msg):
        stamp = time.strftime("%H:%M:%SZ", time.gmtime())
        print(f"[{stamp}] {msg}", flush=True)
        log.append(msg)
    if sha256_file(REV2) != REV2_PIN:
        res = {"machinery": "SEG-SYNTH", "validation": "FAIL",
               "reason": "frozen rev2 harness pin mismatch"}
        json.dump(res, open(out_path, "w"), indent=1)
        print(json.dumps(res))
        return 1
    spec = importlib.util.spec_from_file_location("rev2", REV2)
    m = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(m)
    ind_seqs, _sites = m.load_indus()
    ind_lengths = [len(q) for q in ind_seqs]
    ind_multiset = sorted(ind_lengths)
    checks = {}

    builds = {}
    for seed in VAL_SEEDS:
        seqs, info = build_seg_synth_corpus(seed, 372, ind_lengths,
                                            want_parse=True)
        builds[seed] = (seqs, info)
        say(f"{seed}: built {len(seqs)} seqs, stem_draws="
            f"{info['stem_draws']}, used={info['used_stems']}, "
            f"fallback={info['distinct_fallback']}")

    # V1 profile exactness
    v1 = all(len(seqs) == len(ind_seqs)
             and sorted(len(q) for q in seqs) == ind_multiset
             and sum(len(q) for q in seqs) == sum(ind_lengths)
             for seqs, _i in builds.values())
    checks["V1_profile_exactness"] = {"pass": v1}
    say(f"V1 profile exactness: {'PASS' if v1 else 'FAIL'}")

    # V2 no stem tuple drawn twice as a unit
    v2 = all(info["stem_draws"] == info["used_stems"]
             and info["stem_draws"] > 0
             for _s, info in builds.values())
    checks["V2_no_stem_reuse"] = {
        "pass": v2,
        "stem_draws": {s: i["stem_draws"] for s, (_q, i) in builds.items()}}
    say(f"V2 no stem reuse: {'PASS' if v2 else 'FAIL'}")

    # V3 inventory inside the profile pool
    v3, realized = True, {}
    for seed, (seqs, _i) in builds.items():
        inv = m.counts_of(seqs)
        realized[seed] = len(inv)
        if len(inv) > 372 or any(not (0 <= s < 372) for s in inv):
            v3 = False
    checks["V3_inventory"] = {"pass": v3, "realized_V": realized}
    say(f"V3 inventory: {'PASS' if v3 else 'FAIL'} {realized}")

    # V4 class discipline from the parse logs
    v4 = True
    for seed, (_seqs, info) in builds.items():
        lang = info["lang"]
        stemset = set(lang.stemvals)
        for _o, _c, segs in info["parse"]:
            for kind, tup in segs:
                if kind == "opener":
                    ok = tup[0] in set(lang.openers) | set(lang.ctx)
                elif kind == "prefix_unit":
                    ok = tup in (lang.p1, lang.p2)
                elif kind == "stem":
                    ok = all(s in stemset for s in tup)
                elif kind == "lone":
                    ok = all(s in stemset for s in tup)
                elif kind == "closer":
                    ok = tup[0] in set(lang.closers)
                elif kind == "suffix_unit":
                    ok = tup in (lang.s1, lang.s2)
                else:
                    ok = False
                if not ok:
                    v4 = False
    checks["V4_class_discipline"] = {"pass": v4}
    say(f"V4 class discipline: {'PASS' if v4 else 'FAIL'}")

    # V5 determinism: the val-1 build, rebuilt, is byte-identical
    again, _ai = build_seg_synth_corpus(VAL_SEEDS[0], 372, ind_lengths)
    h = lambda sq: hashlib.sha256(
        json.dumps(sq).encode()).hexdigest()
    v5 = h(again) == h(builds[VAL_SEEDS[0]][0])
    checks["V5_determinism"] = {"pass": v5, "corpus_sha256": h(again)}
    say(f"V5 determinism: {'PASS' if v5 else 'FAIL'}")

    ok = all(c["pass"] for c in checks.values())
    res = {"machinery": "SEG-SYNTH", "spec": "115-part3-B1b",
           "validation_seeds": VAL_SEEDS, "checks": checks,
           "validation": "PASS" if ok else "FAIL",
           "elapsed_s": round(time.time() - t0, 1), "log": log}
    json.dump(res, open(out_path, "w"), indent=1)
    print(json.dumps({"validation": res["validation"],
                      "elapsed_s": res["elapsed_s"]}))
    return 0 if ok else 1


if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("--out", default=os.path.join(
        HERE, "indus-structure-adjudication-b1b-validation-output.json"))
    a = ap.parse_args()
    sys.exit(validate(a.out))
