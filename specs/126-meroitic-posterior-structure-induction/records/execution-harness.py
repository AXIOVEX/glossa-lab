#!/usr/bin/env python3
"""Spec 126 - Meroitic posterior structure induction: execution harness.

Implements the design registered in
specs/126-meroitic-posterior-structure-induction/: at the form
level, Bayesian nonparametric posterior segmentation (a
Chinese-restaurant inventory prior, Gibbs sampling by forward
filtering / backward sampling, the filed segmentation the
median-probability segmentation at posterior 0.5); at the text
level, positional-class slot induction (Spec 109 G2's licensed
family) with positional-rank alignment; the numerical subsystem
read off the same classes. The gate chain is fixtures, then the
P-0 deciphered control (Latin, Gutenberg #218, the program's
control bytes of record), then the conformance preflight
P-1/P-2/P-3 at Spec 112's floors carried unchanged, then - only
on PASS IN FULL - the induction.

Blocks marked CARRIED are copied from the frozen Spec 114
harness (itself carrying Spec 112's), with only the pin and path
updates the Spec 126 registration registers (the custody tree of
record and the post-audit gold morphology pin). The posterior
machinery, the positional-class machinery, and the Latin control
are new. Deterministic given the registered seeds; Python
standard library only. Every figure the control and the
preflight file is recomputed independently by
records/execution-verify.py (TC-126-05).

Subcommands:
  pins          verify the corpus and control pins (TC-126-02)
  extract       extract the ground-truth sets (TC-126-02) for the
                byte-identity check against Spec 112's filed sets
  fixtureproofs the fixture proofs of spec section 4; the control
                and the preflight refuse without them
  control       the P-0 deciphered-control preflight (spec 5);
                refuses without passing fixture proofs
  preflight     the conformance preflight P-1/P-2/P-3; refuses
                without a passing P-0 record
  induce        the corpus induction; refuses to run unless the
                filed preflight verdict is PASS IN FULL
                (TC-126-06)
"""

import hashlib
import json
import math
import random
import re
import sys
from collections import Counter
from fractions import Fraction

# ---------------------------------------------------------------- pins
KOVETSKY_DIR = ("/home/tpierson/.syncyard/worktrees/glossa/glossa-custody/"
                "spec097/meroitic-kovetsky-src")
OTTEN_FILE = ("/home/tpierson/.syncyard/worktrees/glossa/glossa-custody/"
              "spec097/otten-corpus/Data/mero-corpus.txt")
CONTROL_FILE = ("/home/tpierson/.syncyard/worktrees/glossa/"
                "spec126-structure-induction-2026-12-07/custody/"
                "gutenberg-218.txt")
KOVETSKY_COMMIT = "145af0836c071e7c9796d37d4b36add00d347c8a"
INSCRIPTIONS_SHA256 = ("1e91e3a0c52626482bc4015b597df862e7818602dab48a7e8702"
                       "40ab2e567bc4")
GOLD_MORPH_SHA256 = ("644a148d55adb1a72d2179cffebc9357fd14f3e750b34b5c54ce9"
                     "cb5f943362d")
OTTEN_COMMIT = "c9158f6865325877112b6b9ceef83b3c80a93c56"
MERO_SHA256 = ("b7f3350c2f2118a8223854462a8e881c424cba6b26c01ebfb676efa92ea2"
               "53ce")
CONTROL_SHA256 = ("84ac8411841a4d8f5f4a49b6a2cd1f466917c6a5af72916d5e0b2b1"
                  "ecb2f659c")

# ------------------------------------------------------- parameters
# Carried from Spec 112/114 unless marked POSTERIOR / CLASS / CONTROL.
SEED = 20261128                # carried: ground-truth extract payload
FIXTURE_SEED = 20261130        # carried: fixture proofs
SEG_MIN_LEN = 5                # carried: segmentation length floor
PART_MIN_LEN = 2               # carried: partials length floor
PART_MIN_SUPPORT = 10          # carried: full partial set floor
PART_MAX_LEN = 8               # carried: partials length ceiling
GT_STEM_FLOOR = 3              # carried: ground-truth stem floor
SLOT_MIN_TEXT_TOKENS = 4       # carried: funerary stream minimum
# POSTERIOR form-level constants (spec section 3.1)
P_ALPHA = 1.0                  # Chinese-restaurant concentration
P_Q = 0.6                      # base-distribution length parameter
P_CHAR_ALPHA = 0.1             # character smoothing
P_SWEEPS = 60                  # total Gibbs sweeps
P_BURNIN = 30                  # discarded sweeps
P_THRESHOLD = 0.5              # median-probability filing threshold
SEED_SAMPLER = 20261207        # Meroitic sampler; also the P-3
                               # character-shuffle corpus seed
SEED_NULL_SAMPLER = 20261208   # sampler seed for the tau null run
SEED_SHUFFLE2 = 20261209       # second character-shuffle corpus
SEED_NULL2_SAMPLER = 20261210  # sampler seed for the ratio null run
SEED_TOKEN_SHUFFLE = 20261211  # token-shuffled texts (slot yield)
# CONTROL constants (spec section 5, P-0)
SEED_CONTROL_SAMPLER = 20261212
SEED_CONTROL_NULL = 20261213   # control character-shuffle corpus;
                               # its sampler takes the next seed
SEED_CONTROL_TAU_SAMPLER = 20261214  # control tau-run sampler seed
SEED_CONTROL_RATIO = 20261215  # control second shuffle corpus
SEED_CONTROL_RATIO_SAMPLER = 20261216  # control ratio-run sampler
LATIN_ENDINGS = ["ibus", "orum", "arum", "erum", "ebus", "em", "im",
                 "um", "us", "am", "as", "os", "es", "is", "ae", "ei",
                 "ui", "nt", "a", "e", "o", "i", "m", "s", "t"]
LATIN_NUMERALS = ["unus", "duo", "tres", "quattuor", "quinque",
                  "sex", "septem", "octo", "novem", "decem",
                  "undecim", "duodecim", "viginti", "triginta",
                  "quadraginta", "quinquaginta", "centum", "mille",
                  "milia"]
# CLASS text-level constants (spec section 3.3)
C_BINS = 10                    # normalized position bins
C_COSINE = 0.90                # leader-clustering threshold
C_FILLER_SHARE = 0.02          # FILLER occurrence-share floor
C_YIELD_FRAC = Fraction(1, 3)  # slot yield leg threshold

TEMPLATE_ORDER = ["invocation", "presentation", "filiation1",
                  "filiation2", "offering", "closing"]
FILIATION_STRINGS = ["tedxe", "tdxe", "terike", "yerike"]
THEONYM_STEMS = {"otten": ["wES", "SErey", "aSErey"],
                 "kovetsky": ["woS", "Sorey", "aSorey"]}



def sha256_bytes(b):
    return hashlib.sha256(b).hexdigest()


def sha256_file(path):
    with open(path, "rb") as fh:
        return sha256_bytes(fh.read())


def held_out(key):
    return int(sha256_bytes(key.encode()), 16) % 10 == 0


def tokenize(text):
    return [t for t in re.split(r"[\s.]+", text) if t and t.isalpha()]


# ------------------------------------------------- corpus (CARRIED)
def load_kovetsky():
    insc_path = KOVETSKY_DIR + "/data/inscriptions.jsonl"
    assert sha256_file(insc_path) == INSCRIPTIONS_SHA256, "inscriptions pin"
    rows = [json.loads(l) for l in open(insc_path)]
    texts = {}
    for r in rows:
        t = r.get("text")
        if t and t not in texts:
            texts[t] = r["kind"]
    dev = {t: k for t, k in texts.items() if not held_out(t)}
    return texts, dev


def load_otten():
    assert sha256_file(OTTEN_FILE) == MERO_SHA256, "mero-corpus pin"
    lines = open(OTTEN_FILE).read().splitlines()
    dev_lines = sorted(set(l for l in lines if not held_out(l)))
    return lines, dev_lines


def corpus_forms():
    _, kov_dev = load_kovetsky()
    _, ott_dev_lines = load_otten()
    kov_forms = set()
    for t in kov_dev:
        kov_forms.update(tokenize(t))
    ott_forms = set()
    for l in ott_dev_lines:
        ott_forms.update(tokenize(l))
    return kov_forms, ott_forms


def funerary_texts():
    _, kov_dev = load_kovetsky()
    out = []
    for t, kind in sorted(kov_dev.items()):
        if kind == "funerary":
            toks = tokenize(t)
            if len(toks) >= SLOT_MIN_TEXT_TOKENS:
                out.append(toks)
    return out


# ------------------------------------------- gold material (CARRIED)
def gold_entries():
    path = KOVETSKY_DIR + "/data/gold_morphology.json"
    assert sha256_file(path) == GOLD_MORPH_SHA256, "gold morphology pin"
    return json.load(open(path))


def gold_suffix_strings(stream):
    out = set()
    for e in gold_entries():
        if e["form"].startswith("-") and e.get("corpus_form"):
            strs = [e["corpus_form"]] + list(e.get("corpus_variants") or [])
            for s in strs:
                out.add(s if stream == "otten" else s.replace("E", "o"))
    return out


def gold_suffix_strings_union():
    return gold_suffix_strings("otten") | gold_suffix_strings("kovetsky")


# ------------------------------------------- ground truth (CARRIED)
def extract_ground_truth():
    kov_forms, ott_forms = corpus_forms()
    gt = {}
    for stream, forms in (("kovetsky", kov_forms), ("otten", ott_forms)):
        suffixes = sorted(gold_suffix_strings(stream),
                          key=lambda s: (-len(s), s))
        for form in sorted(forms):
            if len(form) < SEG_MIN_LEN:
                continue
            bounds = set()
            rules = set()
            for s in suffixes:
                if len(s) <= len(form) - GT_STEM_FLOOR and \
                        form.endswith(s):
                    bounds.add(len(form) - len(s))
                    rules.add("gold-suffix:" + s)
                    break
            for f in FILIATION_STRINGS:
                p = form.find(f)
                if p >= 2:
                    bounds.add(p)
                    rules.add("filiation:" + f)
            for stem in THEONYM_STEMS[stream]:
                if form == stem + "i":
                    bounds.add(len(form) - 1)
                    rules.add("theonym:" + stem)
            if bounds:
                gt[stream + ":" + form] = {
                    "stream": stream, "form": form,
                    "boundaries": sorted(bounds), "rules": sorted(rules)}
    return gt


def boundary_f1(pred, gold):
    p, g = set(pred), set(gold)
    tp = len(p & g)
    if not p and not g:
        return Fraction(1)
    if not p or not g:
        return Fraction(0)
    return Fraction(2 * tp, 2 * tp + (len(p - g)) + (len(g - p)))


def median_fraction(vals):
    vals = sorted(vals)
    m = len(vals)
    return vals[m // 2] if m % 2 else (vals[m // 2 - 1] + vals[m // 2]) / 2



# ------------------------------------------------- P-2 labels (CARRIED)
def label_text(toks):
    def find(pred, lo=0):
        for i in range(lo, len(toks)):
            if pred(toks[i]):
                return i
        return None

    wos = find(lambda t: t == "woSi")
    sor = find(lambda t: t in ("Soreyi", "aSoreyi"))
    if wos is None or sor is None or wos > 3 or sor > 4 or wos > sor:
        return None
    fil1 = find(lambda t: "tedxe" in t or "tdxe" in t, sor + 1)
    fil2 = find(lambda t: "terike" in t or "yerike" in t, sor + 1)
    if fil1 is None and fil2 is None:
        return None
    off = find(lambda t: t == "ato" or (t.startswith("ato")
                                        and len(t) <= 7), sor + 1)
    present = {"invocation"}
    anchors = [i for i in (fil1, fil2, off) if i is not None]
    first_anchor = min(anchors)
    if first_anchor > sor + 1:
        present.add("presentation")
    if fil1 is not None:
        present.add("filiation1")
    if fil2 is not None:
        present.add("filiation2")
    if off is not None:
        present.add("offering")
    if max(anchors) < len(toks) - 1:
        present.add("closing")
    return present



def shuffle_texts(texts, seed=SEED):
    rng = random.Random(seed)
    out = []
    for toks in texts:
        t = list(toks)
        rng.shuffle(t)
        out.append(t)
    return out


def induce_partials(forms):
    """The full induced partial set (CARRIED construction)."""
    support = {}
    profile = {}
    for form in forms:
        n = len(form)
        seen = set()
        for i in range(n):
            for ln in range(PART_MIN_LEN, PART_MAX_LEN + 1):
                j = i + ln
                if j > n:
                    break
                sub = form[i:j]
                if sub not in seen:
                    seen.add(sub)
                    support.setdefault(sub, set()).add(form)
                if j - i == n:
                    continue
                d = profile.setdefault(sub, [0, 0, 0])
                if i == 0:
                    d[0] += 1
                elif j == n:
                    d[2] += 1
                else:
                    d[1] += 1
    out = {}
    for sub, hosts in support.items():
        if len(hosts) < PART_MIN_SUPPORT:
            continue
        ini, med, fin = profile.get(sub, [0, 0, 0])
        tot = ini + med + fin
        out[sub] = {
            "support": len(hosts),
            "hosts": sorted(hosts),
            "initial_mass": ini / tot if tot else 0.0,
            "medial_mass": med / tot if tot else 0.0,
            "final_mass": fin / tot if tot else 0.0}
    return out


def char_shuffled_forms(forms, seed):
    rng = random.Random(seed)
    out = set()
    for form in sorted(forms):
        chars = list(form)
        rng.shuffle(chars)
        out.add("".join(chars))
    return sorted(out)



EASY_SUFFIXES = ["wi", "lowi", "te", "kes", "kete", "li", "se", "leb",
                 "yi", "bx", "lo", "l"]
HARD_SUFFIXES = ["E", "b", "bx", "i", "k", "kes", "kete", "kwi", "l",
                 "lE", "lEwi", "leb", "lewi", "li", "lo", "lowi", "o",
                 "s", "se", "te", "wi", "x", "yi", "yte"]


def build_easy_fixture(seed=FIXTURE_SEED, n_stems=700, n_forms=2400):
    """CARRIED from the Spec 112 revision harness."""
    rng = random.Random(seed)
    cons = "bdklmnprstxq"
    vow = "aeiouE"

    def syll():
        return rng.choice(cons) + rng.choice(vow)

    stems = set()
    while len(stems) < n_stems:
        stems.add("".join(syll() for _ in range(rng.randint(2, 4))))
    stems = sorted(stems)
    weights = [1.0 / (i + 1) ** 0.7 for i in range(len(stems))]
    forms = {}
    while len(forms) < n_forms:
        stem = rng.choices(stems, weights=weights)[0]
        r = rng.random()
        if r < 0.72:
            form = stem + rng.choice(EASY_SUFFIXES)
        elif r < 0.90:
            form = stem + rng.choice(EASY_SUFFIXES) \
                + rng.choice(EASY_SUFFIXES)
        else:
            forms.setdefault(stem, None)
            continue
        gt = None
        for s in sorted(EASY_SUFFIXES, key=lambda s: -len(s)):
            if form.endswith(s) and len(form) - len(s) >= 3:
                gt = len(form) - len(s)
                break
        if gt is not None:
            forms[form] = gt
    return forms


def build_hard_fixture(seed=FIXTURE_SEED, n_roots=130, n_stems=900,
                       n_forms=2600):
    """CARRIED from the Spec 112 revision harness."""
    rng = random.Random(seed)
    cons = "bdklmnprstxqSNE"
    vow = "aeiouE"
    roots = set()
    while len(roots) < n_roots:
        roots.add(rng.choice(cons) + rng.choice(vow)
                  + (rng.choice(cons) if rng.random() < 0.5 else ""))
    roots = sorted(roots)
    stems = set()
    while len(stems) < n_stems:
        k = rng.choices([1, 2, 3], weights=[0.35, 0.45, 0.20])[0]
        stems.add("".join(rng.choice(roots) for _ in range(k)))
    stems = sorted(stems)
    weights = [1.0 / (i + 1) ** 0.8 for i in range(len(stems))]
    forms = {}
    attempts = 0
    while len(forms) < n_forms and attempts < n_forms * 30:
        attempts += 1
        stem = rng.choices(stems, weights=weights)[0]
        r = rng.random()
        if r < 0.62:
            form = stem + rng.choice(HARD_SUFFIXES)
        elif r < 0.88:
            form = stem + rng.choice(HARD_SUFFIXES) \
                + rng.choice(HARD_SUFFIXES)
        else:
            form = stem
        if rng.random() < 0.06 and len(form) > 5:
            idx = [i for i, c in enumerate(form) if c in vow]
            if idx:
                i = rng.choice(idx)
                form = form[:i] + form[i + 1:]
        if len(form) < 5:
            continue
        gt = None
        for s in sorted(HARD_SUFFIXES, key=lambda s: -len(s)):
            if form.endswith(s) and len(form) - len(s) >= 3:
                gt = len(form) - len(s)
                break
        forms[form] = gt
    return forms


AMB_ENDINGS = ["lowi", "wi", "li", "te", "leb", "kes"]
AMB_TRUE_SUFFIXES = ["se", "kete", "yi", "bx", "lo"]


def build_ambiguous_fixture(seed=FIXTURE_SEED + 7, n_stems=500,
                            n_forms=1600):
    """JOINT fixture (Q-M-2 contrast): stems ending in suffix-like
    strings. A suffixed form carries a true suffix from a disjoint
    inventory and its ground truth is the true stem end; a bare
    form carries no suffix. Returns ({form: boundary or None},
    bare set)."""
    rng = random.Random(seed)
    cons = "bdklmnprstxq"
    vow = "aeiouE"

    def syll():
        return rng.choice(cons) + rng.choice(vow)

    stems = set()
    while len(stems) < n_stems:
        base = "".join(syll() for _ in range(rng.randint(1, 3)))
        stems.add(base + rng.choice(AMB_ENDINGS))
    stems = sorted(stems)
    weights = [1.0 / (i + 1) ** 0.7 for i in range(len(stems))]
    forms = {}
    bare = set()
    while len(forms) < n_forms:
        stem = rng.choices(stems, weights=weights)[0]
        if rng.random() < 0.5:
            forms.setdefault(stem, None)
            bare.add(stem)
        else:
            form = stem + rng.choice(AMB_TRUE_SUFFIXES)
            forms[form] = len(stem)
    return forms, bare


# ================================================= POSTERIOR machinery
class PosteriorSegmenter:
    """POSTERIOR form level (spec section 3.1). Parts are drawn
    from an inventory under a Chinese-restaurant prior: the weight
    of an existing part is its token count in the current state;
    the weight of a novel part w is P_ALPHA * P0(w), with
    P0(w) = (1 - P_Q) * P_Q^(L-1) * prod P_char(c) under the
    pooled character distribution with add-P_CHAR_ALPHA smoothing.
    Inference is Gibbs sampling: sweeps over the pooled forms in
    sorted order; each form's parts are removed, then a new
    segmentation is sampled by forward filtering and backward
    sampling over the character lattice. The filed segmentation
    places a boundary where the post-burn-in posterior boundary
    probability is at least P_THRESHOLD."""

    def __init__(self, forms):
        self.forms = sorted(set(forms))
        chars = Counter()
        for f in self.forms:
            chars.update(f)
        self.alphabet = sorted(chars)
        tot = sum(chars.values())
        self.log_char = {c: math.log((chars[c] + P_CHAR_ALPHA) /
                                     (tot + P_CHAR_ALPHA *
                                      len(self.alphabet)))
                         for c in self.alphabet}
        self._p0_cache = {}

    def p0(self, w):
        v = self._p0_cache.get(w)
        if v is None:
            lp = math.log(1.0 - P_Q) + (len(w) - 1) * math.log(P_Q)
            for c in w:
                lp += self.log_char[c]
            v = math.exp(lp)
            self._p0_cache[w] = v
        return v

    def _sample_segmentation(self, form, counts, total, rng):
        n = len(form)
        # Forward filtering over (position, parts used): the
        # Chinese-restaurant denominator for the (k+1)-th part
        # drawn in this form is (total + P_ALPHA + k), where
        # total is the part count of the state with this form
        # removed; the factor depends on the number of parts, so
        # it does not cancel across segmentations of different
        # lengths and is carried explicitly.
        W = {}
        for i in range(n):
            for j in range(i + 1, n + 1):
                w = form[i:j]
                W[(i, j)] = counts.get(w, 0) + P_ALPHA * self.p0(w)
        F = [dict() for _ in range(n + 1)]
        F[0][0] = 1.0
        for j in range(1, n + 1):
            for i in range(j):
                for k, v in F[i].items():
                    F[j][k + 1] = F[j].get(k + 1, 0.0) + \
                        v * W[(i, j)] / (total + P_ALPHA + k)
        total_f = sum(F[n].values())
        # backward sampling
        parts = []
        j = n
        r = rng.random() * total_f
        acc = 0.0
        k = None
        for kk in sorted(F[n]):
            acc += F[n][kk]
            if acc >= r:
                k = kk
                break
        if k is None:
            k = max(F[n])
        while j > 0:
            r = rng.random() * F[j][k]
            acc = 0.0
            chosen = 0
            for i in range(j):
                if (k - 1) in F[i]:
                    acc += F[i][k - 1] * W[(i, j)] / \
                        (total + P_ALPHA + k - 1)
                    if acc >= r:
                        chosen = i
                        break
            parts.append(form[chosen:j])
            j = chosen
            k -= 1
        parts.reverse()
        return parts

    def fit(self, seed):
        rng = random.Random(seed)
        counts = Counter()
        total = 0
        state = {}
        for f in self.forms:
            state[f] = [f]
            counts[f] += 1
            total += 1
        boundary_hits = {f: [0] * (len(f) + 1) for f in self.forms}
        samples = {f: Counter() for f in self.forms}
        kept = P_SWEEPS - P_BURNIN
        for sweep in range(P_SWEEPS):
            for f in self.forms:
                for p in state[f]:
                    counts[p] -= 1
                    if counts[p] == 0:
                        del counts[p]
                    total -= 1
                seg = self._sample_segmentation(f, counts, total, rng)
                state[f] = seg
                for p in seg:
                    counts[p] += 1
                    total += 1
                if sweep >= P_BURNIN:
                    b = 0
                    for p in seg[:-1]:
                        b += len(p)
                        boundary_hits[f][b] += 1
                    samples[f][tuple(seg)] += 1
        self.state_ = state
        self.counts_ = counts
        self.boundary_prob = {}
        self.filed = {}
        for f in self.forms:
            probs = [h / kept for h in boundary_hits[f]]
            self.boundary_prob[f] = probs
            bounds = [i for i in range(1, len(f)) if probs[i] >=
                      P_THRESHOLD]
            pieces = []
            prev = 0
            for b in bounds:
                pieces.append(f[prev:b])
                prev = b
            pieces.append(f[prev:])
            self.filed[f] = pieces
        self.samples_ = samples
        return self

    @staticmethod
    def boundaries(pieces):
        out, acc = [], 0
        for p in pieces[:-1]:
            acc += len(p)
            out.append(acc)
        return out


def final_part_supports(seg, forms):
    """Distinct-residual support of final parts under the filed
    segmentations (the carried P-3 construction with the posterior
    filed segmentation in place of the predecessors' top-1 parse)."""
    out = {}
    for form in sorted(forms):
        pieces = seg.filed[form]
        if len(pieces) < 2:
            continue
        last = pieces[-1]
        if len(last) < PART_MIN_LEN:
            continue
        residual = "".join(pieces[:-1])
        if len(residual) < 3:
            continue
        out.setdefault(last, set()).add(residual)
    return out


def posterior_proposals(forms, sampler_seed, tau_corpus_seed,
                        tau_sampler_seed, ratio_corpus_seed,
                        ratio_sampler_seed):
    """The section 3.2 construction: returns (tau, proposals,
    shuffle_proposals) for a form pool, all seeds explicit."""
    seg = PosteriorSegmenter(forms).fit(sampler_seed)
    real_sup = final_part_supports(seg, forms)
    null_forms = char_shuffled_forms(forms, tau_corpus_seed)
    null_seg = PosteriorSegmenter(null_forms).fit(tau_sampler_seed)
    null_sup = final_part_supports(null_seg, null_forms)
    tau = max((len(v) for v in null_sup.values()), default=0)
    proposals = {s: v for s, v in real_sup.items()
                 if len(v) >= tau and tau > 0}
    shuf_forms = char_shuffled_forms(forms, ratio_corpus_seed)
    shuf_seg = PosteriorSegmenter(shuf_forms).fit(ratio_sampler_seed)
    shuf_sup = final_part_supports(shuf_seg, shuf_forms)
    shuf_proposals = {s for s, v in shuf_sup.items()
                      if len(v) >= tau and tau > 0}
    return seg, tau, proposals, shuf_proposals


# ================================================= CLASS machinery
def positional_profiles(texts):
    """Occurrence-weighted normalized-position histograms per type
    (spec section 3.3)."""
    prof = {}
    occ = Counter()
    for toks in texts:
        n = len(toks)
        for i, t in enumerate(toks):
            b = min(C_BINS - 1, int(C_BINS * i / n))
            h = prof.setdefault(t, [0] * C_BINS)
            h[b] += 1
            occ[t] += 1
    return prof, occ


def _cosine(a, b):
    dot = sum(x * y for x, y in zip(a, b))
    na = math.sqrt(sum(x * x for x in a))
    nb = math.sqrt(sum(y * y for y in b))
    return dot / (na * nb) if na and nb else 0.0


def induce_positional_classes(texts):
    """Deterministic leader clustering over positional profiles
    (spec section 3.3), the FILLER rule, and the merge rule.
    Returns (classes, type_to_class) with classes a list of dicts
    in mean-position order, FILLER types mapped to None."""
    prof, occ = positional_profiles(texts)
    total_occ = sum(occ.values())
    order = sorted(prof, key=lambda t: (-occ[t], t))
    classes = []  # each: {"types": [...], "centroid": [...], "occ": n}
    for t in order:
        placed = None
        for ci, c in enumerate(classes):
            if _cosine(prof[t], c["centroid"]) >= C_COSINE:
                placed = ci
                break
        if placed is None:
            classes.append({"types": [t],
                            "centroid": [float(x) for x in prof[t]],
                            "occ": occ[t]})
        else:
            c = classes[placed]
            w_old = c["occ"]
            w_new = w_old + occ[t]
            c["centroid"] = [(a * w_old + b * occ[t]) / w_new
                             for a, b in zip(c["centroid"], prof[t])]
            c["types"].append(t)
            c["occ"] = w_new

    def mean_pos(c):
        return sum((i + 0.5) / C_BINS * v
                   for i, v in enumerate(c["centroid"])) / \
            max(1, sum(c["centroid"]))

    live = []
    filler_types = set()
    for c in classes:
        if c["occ"] / total_occ < C_FILLER_SHARE:
            filler_types.update(c["types"])
        else:
            live.append(c)
    live.sort(key=lambda c: (mean_pos(c), c["types"][0]))
    while len(live) > len(TEMPLATE_ORDER):
        gaps = [(mean_pos(live[i + 1]) - mean_pos(live[i]), i)
                for i in range(len(live) - 1)]
        gaps.sort()
        i = gaps[0][1]
        a, b = live[i], live[i + 1]
        w = a["occ"] + b["occ"]
        merged = {"types": a["types"] + b["types"],
                  "centroid": [(x * a["occ"] + y * b["occ"]) / w
                               for x, y in zip(a["centroid"],
                                               b["centroid"])],
                  "occ": w}
        live[i:i + 2] = [merged]
    type_to_slot = {}
    for c in live:
        c["mean_position"] = mean_pos(c)
    for idx, c in enumerate(live):
        slot = TEMPLATE_ORDER[idx] if idx < len(TEMPLATE_ORDER) \
            else None
        c["slot"] = slot
        for t in c["types"]:
            type_to_slot[t] = slot
    for t in filler_types:
        type_to_slot[t] = None
    return live, type_to_slot, occ


def class_sequences(texts, type_to_slot):
    """Distinct aligned slots per text in first-occurrence order,
    plus per-slot filler counters (occurrence-counted)."""
    seqs = []
    counters = {s: Counter() for s in TEMPLATE_ORDER}
    for toks in texts:
        seq = []
        for t in toks:
            s = type_to_slot.get(t)
            if s is None:
                continue
            counters[s][t] += 1
            if s not in seq:
                seq.append(s)
        seqs.append(seq)
    return seqs, counters


def slot_entropy(counters):
    ent = {}
    for s, c in counters.items():
        tot = sum(c.values())
        if not tot:
            ent[s] = 0.0
            continue
        ent[s] = -sum((v / tot) * math.log2(v / tot)
                      for v in c.values())
    return ent


def class_yield(texts, type_to_slot):
    """Yield legs (spec section 3.3): a slot is realized iff its
    aligned class occurs in at least C_YIELD_FRAC of the texts."""
    realized = {}
    n = len(texts)
    present = Counter()
    for toks in texts:
        seen = {type_to_slot.get(t) for t in toks}
        for s in TEMPLATE_ORDER:
            if s in seen:
                present[s] += 1
    for s in TEMPLATE_ORDER:
        realized[s] = bool(n) and \
            Fraction(present[s], n) >= C_YIELD_FRAC
    return sum(1 for v in realized.values() if v), realized


# ================================================= CONTROL (P-0)
def load_control():
    """The profiled Latin control (spec section 5, P-0): the
    pinned Gutenberg text stripped at its markers, lowercased,
    tokenized to [a-z], accumulated into 335 pseudo-texts whose
    token lengths are the sorted token lengths of the 335
    development texts."""
    assert sha256_file(CONTROL_FILE) == CONTROL_SHA256, "control pin"
    raw = open(CONTROL_FILE, encoding="utf-8").read()
    start = raw.index("*** START OF THE PROJECT GUTENBERG")
    start = raw.index("\n", start) + 1
    end = raw.index("*** END OF THE PROJECT GUTENBERG")
    body = raw[start:end].lower()
    sentences = []
    for chunk in re.split(r"[.!?]+", body):
        toks = re.findall(r"[a-z]+", chunk)
        if toks:
            sentences.append(toks)
    _, kov_dev = load_kovetsky()
    targets = sorted(len(tokenize(t)) for t in kov_dev)
    pseudo = []
    si = 0
    flat = []
    while len(flat) < sum(targets):
        flat.extend(sentences[si % len(sentences)])
        si += 1
    pos = 0
    for tgt in targets:
        pseudo.append(flat[pos:pos + tgt])
        pos += tgt
    return pseudo


def latin_ground_truth(pseudo):
    """Rule-constructed control labels (spec section 5): types of
    length >= 5 occurring >= 2 times; the boundary is before the
    longest matching registered ending leaving a stem >= 3."""
    occ = Counter()
    for toks in pseudo:
        occ.update(toks)
    endings = sorted(LATIN_ENDINGS, key=lambda s: (-len(s), s))
    gt = {}
    for t, c in sorted(occ.items()):
        if len(t) < 5 or c < 2:
            continue
        for e in endings:
            if t.endswith(e) and len(t) - len(e) >= GT_STEM_FLOOR:
                gt[t] = [len(t) - len(e)]
                break
    return gt


def latin_partial_gold():
    return {e for e in LATIN_ENDINGS if len(e) >= PART_MIN_LEN}


# ------------------------------------------------------------ fixtures
def _fixture_median_f1_posterior(seg, forms):
    f1s = []
    one_part = 0
    for form, gt in sorted(forms.items()):
        if gt is None:
            continue
        pred = PosteriorSegmenter.boundaries(seg.filed[form])
        if len(seg.filed[form]) < 2:
            one_part += 1
        f1s.append(boundary_f1(pred, [gt]))
    return median_fraction(f1s), len(f1s), one_part


def cmd_fixtureproofs(out_path):
    res = {"fixture_seed": FIXTURE_SEED}
    det = {}
    for name, builder in (("easy", build_easy_fixture),
                          ("hard", build_hard_fixture)):
        forms = builder()
        seg = PosteriorSegmenter(sorted(forms.keys())).fit(
            FIXTURE_SEED)
        med, n_gt, one_part = _fixture_median_f1_posterior(seg, forms)
        det[name] = {"n_forms": len(forms), "n_gt_forms": n_gt,
                     "median_f1": str(med),
                     "median_f1_float": float(med),
                     "one_part_filed": one_part,
                     "pass_a": Fraction(one_part, n_gt)
                     <= Fraction(1, 20),
                     "pass_b": med >= Fraction(4, 5)}
        if name == "hard":
            _, tau, props, shuf_props = posterior_proposals(
                sorted(forms.keys()), FIXTURE_SEED, FIXTURE_SEED + 21,
                FIXTURE_SEED + 22, FIXTURE_SEED + 23,
                FIXTURE_SEED + 24)
            gold_fx = {s for s in HARD_SUFFIXES
                       if len(s) >= PART_MIN_LEN}
            hits = set(props) & gold_fx
            prec = Fraction(len(hits), len(props)) if props \
                else Fraction(0)
            det[name]["p3_analogue"] = {
                "tau": tau, "n_proposals": len(props),
                "proposal_set": sorted(props),
                "precision": str(prec),
                "precision_float": float(prec),
                "shuffle_proposals": len(shuf_props),
                "shuffle_ratio": str(Fraction(len(shuf_props),
                                              len(props)))
                if props else None}
    res["form_fixtures"] = det
    amb_forms, amb_bare = build_ambiguous_fixture()
    seg_amb = PosteriorSegmenter(sorted(amb_forms.keys())).fit(
        FIXTURE_SEED)
    suf = {f: gt for f, gt in amb_forms.items() if gt is not None}
    med_amb, n_suf, _ = _fixture_median_f1_posterior(seg_amb, suf)
    bare_pop = [f for f in sorted(amb_forms) if f in amb_bare]
    iso = sum(1 for f in bare_pop
              if seg_amb.filed[f][-1] in AMB_ENDINGS)
    res["ambiguous_fixture"] = {
        "n_forms": len(amb_forms), "n_suffixed_gt": n_suf,
        "suffixed_median_f1": str(med_amb),
        "suffixed_median_f1_float": float(med_amb),
        "pass_c": med_amb >= Fraction(4, 5),
        "bare_population": len(bare_pop),
        "bare_isolation_posterior": iso}
    res["proof_a_one_part"] = det["easy"]["pass_a"] \
        and det["hard"]["pass_a"]
    res["proof_b_median_f1"] = det["easy"]["pass_b"] \
        and det["hard"]["pass_b"]
    res["proof_c_ambiguous_suffixed"] = \
        res["ambiguous_fixture"]["pass_c"]
    res["pass"] = res["proof_a_one_part"] \
        and res["proof_b_median_f1"] \
        and res["proof_c_ambiguous_suffixed"]
    with open(out_path, "w") as fh:
        json.dump(res, fh, indent=1, sort_keys=True)
        fh.write("\n")
    print("fixture (a) one-part:", res["proof_a_one_part"],
          " (b) median F1:", res["proof_b_median_f1"],
          " (c) ambiguous:", res["proof_c_ambiguous_suffixed"])
    print("FIXTURE PROOFS PASS:", res["pass"])


# ------------------------------------------------------------ control
def cmd_control(proofs_path, out_path):
    proofs = json.load(open(proofs_path))
    if not proofs.get("pass"):
        print("REFUSED: the fixture proofs did not pass in full; "
              "the control does not run and the study closes "
              "as filed (KC-1)")
        sys.exit(2)
    pseudo = load_control()
    pool = sorted({t for toks in pseudo for t in toks})
    gt = latin_ground_truth(pseudo)
    seg = PosteriorSegmenter(pool).fit(SEED_CONTROL_SAMPLER)
    f1s = {}
    preds = {}
    for form, bounds in sorted(gt.items()):
        pred = PosteriorSegmenter.boundaries(seg.filed[form])
        preds[form] = pred
        f1s[form] = boundary_f1(pred, bounds)
    median = median_fraction(list(f1s.values()))
    leg_i = median >= Fraction(4, 5)
    # leg (ii): partial validity on the control pool
    _, tau, props, shuf_props = posterior_proposals(
        pool, SEED_CONTROL_SAMPLER, SEED_CONTROL_NULL,
        SEED_CONTROL_TAU_SAMPLER, SEED_CONTROL_RATIO,
        SEED_CONTROL_RATIO_SAMPLER)
    gold = latin_partial_gold()
    hits = set(props) & gold
    precision = Fraction(len(hits), len(props)) if props \
        else Fraction(0)
    ratio = Fraction(len(shuf_props), len(props)) if props else None
    leg_ii = precision >= Fraction(4, 5) and ratio is not None \
        and ratio <= Fraction(1, 5)
    # leg (iii): numeral-class measurement (filed, not gated)
    classes, type_to_slot, _ = induce_positional_classes(pseudo)
    present = [w for w in LATIN_NUMERALS if w in type_to_slot]
    by_slot = Counter(type_to_slot[w] for w in present)
    modal_slot, modal_n = (by_slot.most_common(1)[0]
                           if by_slot else (None, 0))
    modal_class = next((c for c in classes
                        if c["slot"] == modal_slot), None)
    numeral = {
        "numeral_types_present": sorted(present),
        "modal_slot": modal_slot,
        "numeral_types_in_modal_class": modal_n,
        "share_in_modal_class": str(Fraction(modal_n, len(present)))
        if present else None,
        "modal_class_size": len(modal_class["types"])
        if modal_class else 0,
        "modal_class_numeral_precision":
        str(Fraction(modal_n, len(modal_class["types"])))
        if modal_class and modal_class["types"] else None,
        "classes": [{"slot": c["slot"], "n_types": len(c["types"]),
                     "mean_position": c["mean_position"]}
                    for c in classes]}
    out = {"control": {"texts": len(pseudo), "pool_types": len(pool),
                       "labeled_forms": len(gt)},
           "leg_i_segmentation": {
               "median_f1": str(median),
               "median_f1_float": float(median),
               "per_form_f1": {k: str(v) for k, v in
                               sorted(f1s.items())},
               "per_form_pred_boundaries": preds,
               "per_form_gold_boundaries": gt,
               "pass": bool(leg_i)},
           "leg_ii_partials": {
               "tau": tau, "proposals": {s: len(v) for s, v in
                                         sorted(props.items())},
               "proposal_set": sorted(props),
               "gold_endings": sorted(gold),
               "hits": sorted(hits),
               "precision": str(precision),
               "precision_float": float(precision),
               "shuffle_proposal_count": len(shuf_props),
               "shuffle_ratio": str(ratio) if ratio is not None
               else None,
               "pass": bool(leg_ii)},
           "leg_iii_numeral_measurement": numeral,
           "pass": bool(leg_i and leg_ii)}
    with open(out_path, "w") as fh:
        json.dump(out, fh, indent=1, sort_keys=True)
        fh.write("\n")
    print("P-0 leg (i) median F1:", out["leg_i_segmentation"]
          ["median_f1"], "pass:", leg_i)
    print("P-0 leg (ii) precision:", str(precision), "ratio:",
          out["leg_ii_partials"]["shuffle_ratio"], "pass:", leg_ii)
    print("P-0 numeral measurement:", numeral["share_in_modal_class"],
          "in modal class;", numeral["modal_class_numeral_precision"],
          "precision")
    print("P-0 PASS:", out["pass"])


# ------------------------------------------------------------ commands
def cmd_pins():
    kov_texts, kov_dev = load_kovetsky()
    ott_lines, ott_dev = load_otten()
    gm_path = KOVETSKY_DIR + "/data/gold_morphology.json"
    print("kovetsky commit (recorded at freeze):", KOVETSKY_COMMIT)
    print("inscriptions.jsonl sha256 OK:", INSCRIPTIONS_SHA256)
    print("gold_morphology.json sha256:", sha256_file(gm_path))
    print("otten commit pin:", OTTEN_COMMIT)
    print("mero-corpus.txt sha256 OK:", MERO_SHA256)
    print("gutenberg-218.txt sha256:", sha256_file(CONTROL_FILE))
    print("kovetsky distinct texts:", len(kov_texts),
          "development:", len(kov_dev))
    fun = funerary_texts()
    print("funerary development texts (>= %d tokens): %d"
          % (SLOT_MIN_TEXT_TOKENS, len(fun)))
    labeled = [t for t in fun if label_text(t) is not None]
    print("labeled funerary texts:", len(labeled))
    print("otten lines:", len(ott_lines),
          "development distinct lines:", len(ott_dev))
    kov_forms, ott_forms = corpus_forms()
    print("distinct development forms: kovetsky %d, otten %d, "
          "pooled %d" % (len(kov_forms), len(ott_forms),
                         len(kov_forms | ott_forms)))


def cmd_extract(path):
    gt = extract_ground_truth()
    payload = {"seed": SEED,
               "pins": {"kovetsky_commit": KOVETSKY_COMMIT,
                        "inscriptions_sha256": INSCRIPTIONS_SHA256,
                        "gold_morphology_sha256": GOLD_MORPH_SHA256,
                        "otten_commit": OTTEN_COMMIT,
                        "mero_sha256": MERO_SHA256},
               "ground_truth": gt}
    blob = json.dumps(payload, indent=1, sort_keys=True)
    with open(path, "w") as fh:
        fh.write(blob + "\n")
    print("ground-truth forms:", len(gt))
    print("ground-truth file sha256:",
          sha256_bytes((blob + "\n").encode()))
    canon = json.dumps(gt, sort_keys=True)
    print("ground-truth mapping canonical sha256:",
          sha256_bytes(canon.encode()))


# ------------------------------------------------------------ preflight
def cmd_preflight(gt_path, control_path, out_path):
    control = json.load(open(control_path))
    if not control.get("pass"):
        print("REFUSED: P-0 did not pass in full; the preflight "
              "does not run and the study closes as filed (KC-2)")
        sys.exit(2)
    gt = json.load(open(gt_path))["ground_truth"]
    kov_forms, ott_forms = corpus_forms()
    pooled = sorted(kov_forms | ott_forms)
    seg = PosteriorSegmenter(pooled).fit(SEED_SAMPLER)
    # P-1: posterior segmentation against the pinned boundaries
    f1s = {}
    preds = {}
    for key, rec in sorted(gt.items()):
        form = rec["form"]
        pred = PosteriorSegmenter.boundaries(seg.filed[form])
        preds[key] = pred
        f1s[key] = boundary_f1(pred, rec["boundaries"])
    median = median_fraction(list(f1s.values()))
    p1 = {"n_forms": len(f1s), "median_f1": str(median),
          "median_f1_float": float(median),
          "per_form_f1": {k: str(v) for k, v in sorted(f1s.items())},
          "per_form_pred_boundaries": preds,
          "pass": median >= Fraction(4, 5)}
    # P-2: positional-class slot induction
    texts = funerary_texts()
    labeled = [(t, label_text(t)) for t in texts]
    labeled = [(t, p) for t, p in labeled if p is not None]
    classes, type_to_slot, _ = induce_positional_classes(texts)
    seqs, counters = class_sequences(texts, type_to_slot)
    ent = slot_entropy(counters)
    seq_by_text = {" ".join(t): s for t, s in zip(texts, seqs)}
    matches = 0
    per_text = []
    for toks, present in labeled:
        seq = seq_by_text[" ".join(toks)]
        want = [s for s in TEMPLATE_ORDER if s in present]
        if seq == want:
            matches += 1
        per_text.append({
            "text_sha256": sha256_bytes(" ".join(toks).encode()),
            "label_present": sorted(present),
            "induced_sequence": seq})
    rate = Fraction(matches, len(labeled)) if labeled else Fraction(0)
    name_max = bool(ent) and \
        max(ent, key=lambda s: ent[s]) == "presentation"
    y_real, y_real_by = class_yield(texts, type_to_slot)
    shuf_texts = shuffle_texts(texts, SEED_TOKEN_SHUFFLE)
    _, shuf_t2s, _ = induce_positional_classes(shuf_texts)
    y_shuf, y_shuf_by = class_yield(shuf_texts, shuf_t2s)
    slot_ratio = Fraction(y_shuf, y_real) if y_real else None
    p2 = {"labeled_texts": len(labeled),
          "classes": [{"slot": c["slot"],
                       "n_types": len(c["types"]),
                       "mean_position": c["mean_position"],
                       "types": sorted(c["types"])}
                      for c in classes],
          "sequence_matches": matches,
          "match_rate": str(rate), "match_rate_float": float(rate),
          "slot_entropy": ent,
          "per_text": per_text,
          "name_slot_is_max_entropy": name_max,
          "yield": y_real, "yield_by_slot": y_real_by,
          "shuffle_yield": y_shuf, "shuffle_yield_by_slot": y_shuf_by,
          "pass": rate >= Fraction(9, 10) and name_max}
    # P-3: posterior partial proposals under the carried conjunction
    partials = induce_partials(set(pooled))
    gold = gold_suffix_strings_union()
    _, tau, props, shuf_props = posterior_proposals(
        pooled, SEED_SAMPLER, SEED_SAMPLER, SEED_NULL_SAMPLER,
        SEED_SHUFFLE2, SEED_NULL2_SAMPLER)
    hits = set(props) & gold
    precision = Fraction(len(hits), len(props)) if props \
        else Fraction(0)
    prop_ratio = Fraction(len(shuf_props), len(props)) if props \
        else None
    p3 = {"induced_partials": len(partials),
          "tau_post": tau,
          "proposals": {s: len(v) for s, v in sorted(props.items())},
          "proposal_set": sorted(props),
          "gold_suffix_strings": len(gold),
          "gold_suffix_string_set": sorted(gold),
          "proposal_hits": len(hits),
          "precision": str(precision),
          "precision_float": float(precision),
          "shuffle_proposal_count": len(shuf_props),
          "shuffle_proposal_set": sorted(shuf_props),
          "shuffle_proposal_ratio": str(prop_ratio)
          if prop_ratio is not None else None,
          "slot_yield_real": y_real,
          "slot_yield_shuffle": y_shuf,
          "slot_yield_ratio": str(slot_ratio)
          if slot_ratio is not None else None,
          "pass": precision >= Fraction(4, 5)
          and prop_ratio is not None
          and prop_ratio <= Fraction(1, 5)
          and slot_ratio is not None
          and slot_ratio <= Fraction(1, 5)}
    out = {"seeds": {"sampler": SEED_SAMPLER,
                     "null_sampler": SEED_NULL_SAMPLER,
                     "shuffle2": SEED_SHUFFLE2,
                     "token_shuffle": SEED_TOKEN_SHUFFLE},
           "design_constants": {
               "posterior": {"alpha": P_ALPHA, "q": P_Q,
                             "char_alpha": P_CHAR_ALPHA,
                             "sweeps": P_SWEEPS, "burnin": P_BURNIN,
                             "threshold": P_THRESHOLD},
               "classes": {"bins": C_BINS, "cosine": C_COSINE,
                           "filler_share": C_FILLER_SHARE}},
           "P-1": p1, "P-2": p2, "P-3": p3,
           "pass_in_full": bool(p1["pass"] and p2["pass"]
                                and p3["pass"])}
    with open(out_path, "w") as fh:
        json.dump(out, fh, indent=1, sort_keys=True)
        fh.write("\n")
    print("P-1 median F1:", p1["median_f1"], "pass:", p1["pass"])
    print("P-2 match rate:", p2["match_rate"], "name-max:", name_max,
          "pass:", p2["pass"])
    print("P-3 precision:", p3["precision"], "tau:", tau,
          "proposals:", len(props), "pass:", p3["pass"])
    print("PASS IN FULL:", out["pass_in_full"])


# ------------------------------------------------------------ induce
def cmd_induce(verdict_path, preflight_out, control_out, out_dir,
               freeze_commit):
    verdict = open(verdict_path).read()
    if "PASS IN FULL" not in verdict:
        print("REFUSED: no filed full-pass preflight verdict "
              "(TC-126-06)")
        sys.exit(2)
    import os
    pf = json.load(open(preflight_out))
    kov_forms, ott_forms = corpus_forms()
    pooled = sorted(kov_forms | ott_forms)
    seg = PosteriorSegmenter(pooled).fit(SEED_SAMPLER)
    prov = {"harness_sha256": sha256_file(__file__),
            "seeds": pf["seeds"],
            "freeze_commit": freeze_commit,
            "design_constants": pf["design_constants"],
            "pins": {"kovetsky_commit": KOVETSKY_COMMIT,
                     "inscriptions_sha256": INSCRIPTIONS_SHA256,
                     "gold_morphology_sha256": GOLD_MORPH_SHA256,
                     "otten_commit": OTTEN_COMMIT,
                     "mero_sha256": MERO_SHA256,
                     "control_sha256": CONTROL_SHA256}}
    kept = P_SWEEPS - P_BURNIN
    seg_out = {}
    for form in pooled:
        if len(form) < SEG_MIN_LEN:
            continue
        ranked = sorted(seg.samples_[form].items(),
                        key=lambda kv: (-kv[1], kv[0]))
        cands = [{"pieces": list(pieces),
                  "posterior_share": round(n / kept, 6),
                  "boundaries": PosteriorSegmenter.boundaries(pieces)}
                 for pieces, n in ranked[:5]]
        margin = (round((ranked[0][1] - ranked[1][1]) / kept, 6)
                  if len(ranked) > 1 else None)
        seg_out[form] = {
            "filed_segmentation": seg.filed[form],
            "filed_boundaries": PosteriorSegmenter.boundaries(
                seg.filed[form]),
            "boundary_posterior": [round(p, 6)
                                   for p in seg.boundary_prob[form]],
            "candidates": cands,
            "margin_top1_top2_share": margin}
    with open(os.path.join(out_dir, "induction-segmentations.json"),
              "w") as fh:
        json.dump({"provenance": prov, "forms": seg_out}, fh,
                  indent=1, sort_keys=True)
        fh.write("\n")
    partials = induce_partials(set(pooled))
    with open(os.path.join(out_dir, "induction-partials.json"),
              "w") as fh:
        json.dump({"provenance": prov, "tau_post": pf["P-3"]
                   ["tau_post"],
                   "proposals": pf["P-3"]["proposals"],
                   "proposal_set": pf["P-3"]["proposal_set"],
                   "full_partial_set": partials}, fh,
                  indent=1, sort_keys=True)
        fh.write("\n")
    texts = funerary_texts()
    classes, type_to_slot, _ = induce_positional_classes(texts)
    seqs, counters = class_sequences(texts, type_to_slot)
    ent = slot_entropy(counters)
    y, y_by = class_yield(texts, type_to_slot)
    assignments = []
    for toks, seq in zip(texts, seqs):
        assignments.append({
            "text_sha256": sha256_bytes(" ".join(toks).encode()),
            "tokens": toks,
            "token_slots": [type_to_slot.get(t) for t in toks],
            "sequence": seq})
    with open(os.path.join(out_dir,
                           "induction-slot-assignments.json"),
              "w") as fh:
        json.dump({"provenance": prov,
                   "classes": [{"slot": c["slot"],
                                "n_types": len(c["types"]),
                                "mean_position": c["mean_position"],
                                "types": sorted(c["types"])}
                               for c in classes],
                   "yield": y, "yield_by_slot": y_by,
                   "slot_entropy": ent,
                   "text_assignments": assignments}, fh,
                  indent=1, sort_keys=True)
        fh.write("\n")
    # the numerical subsystem (spec section 3.4): the candidate
    # numeral class - post-presentation concentration, lowest
    # positional spread; a distributional candidate, no values
    prof, occ = positional_profiles(texts)
    best = None
    for c in classes:
        if c["slot"] in (None, "invocation", "presentation"):
            continue
        mp = c["mean_position"]
        if not (Fraction(1, 3) <= Fraction(mp).limit_denominator(1000)
                <= Fraction(2, 3)):
            continue
        spread = sum(abs((i + 0.5) / C_BINS - mp) * v
                     for i, v in enumerate(c["centroid"])) / \
            max(1, sum(c["centroid"]))
        if best is None or spread < best[0]:
            best = (spread, c)
    numeral = {"rule": "post-presentation classes only; mean "
                       "normalized position in the middle third; "
                       "lowest occurrence-weighted positional spread",
               "candidate_class": None}
    if best is not None:
        _, c = best
        numeral["candidate_class"] = {
            "slot_alignment": c["slot"],
            "mean_position": c["mean_position"],
            "types": sorted(c["types"]),
            "note": "distributional candidate only; no value is "
                    "assigned to any member (spec section 3.4)"}
    with open(os.path.join(out_dir, "induction-numeral-class.json"),
              "w") as fh:
        json.dump({"provenance": prov, "numeral": numeral}, fh,
                  indent=1, sort_keys=True)
        fh.write("\n")
    print("segmented forms:", len(seg_out))
    print("partials (full set):", len(partials),
          "proposals:", len(pf["P-3"]["proposal_set"]))
    print("funerary texts assigned:", len(assignments),
          "yield:", y)
    print("numeral candidate class:",
          (numeral["candidate_class"] or {}).get("slot_alignment"))


if __name__ == "__main__":
    cmd = sys.argv[1]
    if cmd == "pins":
        cmd_pins()
    elif cmd == "extract":
        cmd_extract(sys.argv[2])
    elif cmd == "fixtureproofs":
        cmd_fixtureproofs(sys.argv[2])
    elif cmd == "control":
        cmd_control(sys.argv[2], sys.argv[3])
    elif cmd == "preflight":
        cmd_preflight(sys.argv[2], sys.argv[3], sys.argv[4])
    elif cmd == "induce":
        cmd_induce(sys.argv[2], sys.argv[3], sys.argv[4],
                   sys.argv[5], sys.argv[6])
    else:
        print("unknown subcommand", cmd)
        sys.exit(2)

