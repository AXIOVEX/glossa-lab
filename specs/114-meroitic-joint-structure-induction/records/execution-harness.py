#!/usr/bin/env python3
"""Spec 114 - Meroitic joint structure induction: execution harness.

Implements the successor design registered in
specs/114-meroitic-joint-structure-induction/ (the Q-M-2 successor
to Spec 112): segmentation and role assignment are chosen JOINTLY
at two levels by one semi-Markov machinery - at the form level a
parse assigns every span a role (one STEM, then AFFIX spans); at
the text level a parse assigns every role-bearing unit a slot of
the funerary template, and the statistic a text files is the
REALIZED role path of its parse, not a grammar-order projection.

The floors, the ground-truth sets, the label construction, the
grammar induction, the yield definitions and the shuffle
constructions are Spec 112's, carried unchanged (the carried code
below is copied from the frozen Spec 112 revision harness,
SHA-256 3fc79e2c2f09141a8350310e1ab89ba7be9ceda088b7b42edd73
ff3cb85575c8, and is marked CARRIED). The joint machinery is new
and marked JOINT. Deterministic; Python standard library only.
Every figure the preflight files is recomputed independently by
records/execution-verify.py (TC-114-05).

Subcommands:
  pins          verify the corpus pins (TC-114-02); print the census
  extract       extract the ground-truth sets (TC-114-03) for the
                byte-identity check against Spec 112's filed sets
  fixtureproofs the fixture proofs; precondition of the preflight
                (the preflight refuses without them)
  preflight     the conformance preflight P-1/P-2/P-3
  induce        the corpus induction; refuses to run unless the
                filed preflight verdict is PASS IN FULL (TC-114-06)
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
KOVETSKY_DIR = "/home/tpierson/.syncyard/worktrees/glossa/kovetsky-src"
OTTEN_FILE = ("/home/tpierson/.syncyard/worktrees/glossa/glossa-custody/"
              "spec097/otten-corpus/Data/mero-corpus.txt")
KOVETSKY_COMMIT = "145af0836c071e7c9796d37d4b36add00d347c8a"
INSCRIPTIONS_SHA256 = ("1e91e3a0c52626482bc4015b597df862e7818602dab48a7e8702"
                       "40ab2e567bc4")
GOLD_MORPH_SHA256 = ("c5dc8f3479e81a270a3ee68a9f602c125dcc1211c5fa8b1f8091"
                     "e56b4bf8a5b8")
OTTEN_COMMIT = "c9158f6865325877112b6b9ceef83b3c80a93c56"
MERO_SHA256 = ("b7f3350c2f2118a8223854462a8e881c424cba6b26c01ebfb676efa92ea2"
               "53ce")

# ------------------------------------------------------- parameters
# Carried from Spec 112 (both executions) unless marked JOINT.
SEED = 20261128                # carried: token shuffle; P-3 null shuffle
SEED_SHUFFLE2 = 20261129       # carried: P-3 independent shuffle leg
FIXTURE_SEED = 20261130        # carried: fixture proofs
SEG_MIN_LEN = 5                # carried: segmentation length floor
SEG_LAMBDA = 2.0               # carried: rev segmenter boundary penalty
SEG_ALPHA = 0.1                # carried: unigram smoothing
K_BEST = 5                     # carried: ranked segmentations per form
PART_MIN_LEN = 2               # carried: partials length range
PART_MAX_LEN = 8
PART_MIN_SUPPORT = 10          # carried: full partial set floor
GT_STEM_FLOOR = 3              # carried: ground-truth stem floor
SLOT_MIN_TEXT_TOKENS = 4       # carried: funerary stream minimum
# JOINT form-level constants (spec section 3.1)
J_BETA = 2.0                   # per-span penalty, nats (the carried
                               # boundary penalty's value)
J_ALPHA = 0.1                  # smoothing (carried value)
J_MAX_SPANS = 4                # complexity control: spans per form
J_MIN_SUPPORT = 2              # recurrence floor: distinct hosts
                               # per role for a multi-char span
# JOINT text-level constants (spec section 3.2)
T_W_EVID = 6.0                 # evidence log-weight (+/-)
T_W_CONTENT = 1.0              # bare-unit content-role weight
T_OMEGA = 8.0                  # order-violation cost per backward step
T_C_FILL = 3.0                 # per-unit FILLER cost
T_GAMMA = 1.0                  # skip cost per skipped slot index
# carried slot-grammar parameters (Spec 112 revision registration 2.2)
ANCHOR_MIN_LEN = 3
ANCHOR_MAX_LEN = 4
ANCHOR_MIN_OCC = 50
ANCHOR_MAX_PER_TEXT = 1.25
ANCHOR_LATE_FRAC = 0.75
ANCHOR_LATE_POS = 0.4
PAR_MIN_LEN = 4
PAR_MAX_LEN = 6
PAR_MIN_HOSTS = 10
PAR_MIN_OCC = 50
PAR_ZONE_FRAC = 0.70
PAR_INIT_SHARE = 0.50
YIELD_FRAME_COV = Fraction(1, 3)
YIELD_ZONE_SHARE = Fraction(1, 3)
YIELD_PRECEDENCE = Fraction(2, 3)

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


# --------------------------- rev segmenter (CARRIED, ablation arm)
class Segmenter:
    """Spec 112 revision's positional-class unigram DP segmenter,
    carried unchanged as the ablation arm and the fixture contrast."""

    def __init__(self, forms):
        self.forms = sorted(forms)
        self.counts = {c: {} for c in "IFM"}
        self.support = {}
        for form in self.forms:
            n = len(form)
            seen = set()
            for i in range(n):
                for j in range(i + 1, n + 1):
                    if i == 0 and j == n:
                        continue
                    sub = form[i:j]
                    cls = "I" if i == 0 else ("F" if j == n else "M")
                    c = self.counts[cls]
                    c[sub] = c.get(sub, 0) + 1
                    if sub not in seen:
                        seen.add(sub)
                        self.support[sub] = self.support.get(sub, 0) + 1
        self.totals = {c: sum(d.values()) for c, d in self.counts.items()}
        self.vocab = {c: len(d) for c, d in self.counts.items()}
        self.inventory = {s for s, v in self.support.items()
                          if v >= 2 or len(s) == 1}

    def logp(self, sub, cls):
        c = self.counts[cls].get(sub, 0)
        return math.log((c + SEG_ALPHA) /
                        (self.totals[cls] + SEG_ALPHA * self.vocab[cls]))

    def score(self, pieces):
        tot = 0.0
        for j, p in enumerate(pieces):
            cls = "I" if j == 0 else ("F" if j == len(pieces) - 1 else "M")
            tot += self.logp(p, cls)
        return tot - SEG_LAMBDA * (len(pieces) - 1)

    def segment(self, form, k=K_BEST):
        n = len(form)
        best = [[] for _ in range(n + 1)]
        best[0] = [(0.0, ())]
        for i in range(1, n + 1):
            cand = {}
            for j in range(0, i):
                if j == 0 and i == n:
                    continue
                sub = form[j:i]
                if sub not in self.inventory and len(sub) > 1:
                    continue
                cls = "I" if j == 0 else ("F" if i == n else "M")
                lp = self.logp(sub, cls)
                for score, seg in best[j]:
                    ns = score + lp - (SEG_LAMBDA if seg else 0.0)
                    nseg = seg + (sub,)
                    if nseg not in cand or ns > cand[nseg]:
                        cand[nseg] = ns
            ranked = sorted(cand.items(), key=lambda kv: (-kv[1], kv[0]))
            best[i] = [(score, seg) for seg, score in ranked[:k]]
        return best[n]

    @staticmethod
    def boundaries(segmentation):
        out, acc = [], 0
        for seg in segmentation[:-1]:
            acc += len(seg)
            out.append(acc)
        return out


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


# --------------------------------- grammar induction (CARRIED)
def _argmax_type(counter):
    return sorted(counter.items(), key=lambda kv: (-kv[1], kv[0]))[0][0]


def induce_grammar(texts):
    """Spec 112 revision's sequence-anchored slot grammar induction,
    carried unchanged: the lexical evidence layer (invocation frame,
    offering anchor and family, filiation paradigm markers and
    their precedence) the joint text parser consumes."""
    g = {}
    first = Counter(t[0] for t in texts)
    t0 = _argmax_type(first)
    second = Counter(t[1] for t in texts if t[0] == t0 and len(t) > 1)
    t1 = _argmax_type(second) if second else None
    g["frame"] = {"t0": t0, "t1": t1}
    g["frame_pair_coverage"] = (
        sum(1 for t in texts if len(t) > 1 and t[0] == t0 and t[1] == t1)
        / len(texts)) if texts else 0.0

    def frame_found(toks):
        return len(toks) > 1 and toks[0] == t0 and toks[1] == t1

    g["frame_found_texts"] = sum(1 for t in texts if frame_found(t))
    occ = Counter()
    containing = Counter()
    late = Counter()
    for toks in texts:
        n = len(toks)
        seen = set()
        for idx, x in enumerate(toks):
            occ[x] += 1
            if idx >= ANCHOR_LATE_POS * n:
                late[x] += 1
            if x not in seen:
                seen.add(x)
                containing[x] += 1
    anchor = None
    anchor_stats = {}
    cands = []
    for x in occ:
        if not (ANCHOR_MIN_LEN <= len(x) <= ANCHOR_MAX_LEN):
            continue
        if occ[x] < ANCHOR_MIN_OCC:
            continue
        per_text = occ[x] / containing[x]
        late_frac = late[x] / occ[x]
        anchor_stats[x] = {"occ": occ[x], "texts": containing[x],
                           "per_text": per_text, "late_frac": late_frac}
        if per_text <= ANCHOR_MAX_PER_TEXT and late_frac >= ANCHOR_LATE_FRAC:
            cands.append(x)
    if cands:
        anchor = sorted(cands, key=lambda x: (-containing[x], x))[0]
    g["anchor_candidates"] = anchor_stats
    g["anchor"] = anchor
    family = set()
    if anchor is not None:
        family = {anchor} | {x for x in occ
                             if x != anchor and x.startswith(anchor)
                             and len(x) <= 7}
    g["anchor_family"] = sorted(family)

    def first_offering(toks):
        for i, x in enumerate(toks):
            if x in family:
                return i
        return None

    types = sorted(occ.keys())
    cand_stats = {}
    for ln in range(PAR_MIN_LEN, PAR_MAX_LEN + 1):
        subs = set()
        for x in types:
            for i in range(0, len(x) - ln + 1):
                subs.add(x[i:i + ln])
        for cand in subs:
            hosts = {x for x in types if cand in x}
            if len(hosts) < PAR_MIN_HOSTS:
                continue
            o = 0
            ini = 0
            zone_num = 0
            zone_den = 0
            for toks in texts:
                off = first_offering(toks)
                ff = frame_found(toks)
                for idx, x in enumerate(toks):
                    if cand in x:
                        o += 1
                        if x.startswith(cand):
                            ini += 1
                        if ff:
                            zone_den += 1
                            if idx > 1 and (off is None or idx < off):
                                zone_num += 1
            if o < PAR_MIN_OCC:
                continue
            zone = zone_num / zone_den if zone_den else 0.0
            ishare = ini / o if o else 0.0
            if zone >= PAR_ZONE_FRAC and ishare >= PAR_INIT_SHARE:
                cand_stats[cand] = {"hosts": len(hosts), "occ": o,
                                    "zone_frac": zone,
                                    "initial_share": ishare,
                                    "host_set": hosts}
    ranked = sorted(cand_stats.items(), key=lambda kv: (-kv[1]["occ"], kv[0]))
    marker_a = ranked[0][0] if ranked else None
    marker_b = None
    if marker_a is not None:
        ha = cand_stats[marker_a]["host_set"]
        for cand, st in ranked[1:]:
            if cand in marker_a or marker_a in cand:
                continue
            hb = st["host_set"]
            if len(ha & hb) < 0.5 * min(len(ha), len(hb)):
                marker_b = cand
                break
    g["paradigm_candidates"] = {
        c: {k: v for k, v in st.items() if k != "host_set"}
        for c, st in cand_stats.items()}
    g["marker_a"] = marker_a
    g["marker_b"] = marker_b

    def paradigm_of(x):
        pa = x.find(marker_a) if marker_a is not None else -1
        pb = x.find(marker_b) if marker_b is not None else -1
        if pa < 0 and pb < 0:
            return None
        if pb < 0:
            return "A"
        if pa < 0:
            return "B"
        return "A" if pa <= pb else "B"

    g["paradigm_of"] = paradigm_of
    both = a_first = 0
    for toks in texts:
        ia = next((i for i, x in enumerate(toks)
                   if paradigm_of(x) == "A"), None)
        ib = next((i for i, x in enumerate(toks)
                   if paradigm_of(x) == "B"), None)
        if ia is not None and ib is not None:
            both += 1
            a_first += ia < ib
    g["paradigm_precedence"] = {
        "texts_with_both": both, "a_first": a_first,
        "majority_share": (max(a_first, both - a_first) / both
                           if both else 0.0)}
    filiation1_par = "A" if a_first >= both - a_first else "B"
    g["filiation1_paradigm"] = filiation1_par if both else None

    def offering_precedence(par):
        num = den = 0
        for toks in texts:
            ipar = next((i for i, x in enumerate(toks)
                         if paradigm_of(x) == par), None)
            ioff = first_offering(toks)
            if ipar is not None and ioff is not None:
                den += 1
                num += ioff > ipar
        return num, den

    off_prec = {}
    for par in ("A", "B"):
        num, den = offering_precedence(par)
        off_prec[par] = {"after": num, "texts": den,
                         "share": num / den if den else 0.0}
    g["offering_precedence"] = off_prec
    slot_of_par = {}
    if both:
        slot_of_par[filiation1_par] = "filiation1"
        slot_of_par["B" if filiation1_par == "A" else "A"] = "filiation2"
    g["slot_of_paradigm"] = slot_of_par
    anchor_slots = ["filiation1", "filiation2", "offering"]
    wins = {s: 0 for s in anchor_slots}
    if both:
        wins["filiation1"] += 1
    for par, slot in slot_of_par.items():
        if off_prec[par]["texts"] and off_prec[par]["share"] > 0.5:
            wins[slot] += 1
        elif off_prec[par]["texts"]:
            wins["offering"] += 1
    ordered = sorted(anchor_slots,
                     key=lambda s: (-wins[s], TEMPLATE_ORDER.index(s)))
    g["slot_order"] = ["invocation", "presentation"] + ordered + ["closing"]
    return g


def rev_parse_text(toks, g):
    """Spec 112 revision's per-text slot assignment (CARRIED), the
    ablation arm's reported sequence: the grammar's order restricted
    to the slots the assignment fills - realized order discarded."""
    frame_types = {g["frame"]["t0"], g["frame"]["t1"]}
    family = set(g["anchor_family"])
    paradigm_of = g["paradigm_of"]
    slot_of_par = g.get("slot_of_paradigm") or {}

    def anchor_slot(x):
        p = paradigm_of(x)
        if p is not None and p in slot_of_par:
            return slot_of_par[p]
        if x in family:
            return "offering"
        return None

    anchors = [i for i, x in enumerate(toks) if anchor_slot(x)]
    first_anchor = min(anchors) if anchors else None
    last_anchor = max(anchors) if anchors else None
    first_frame = next((i for i, x in enumerate(toks) if x in frame_types),
                       None)
    fillers = {}
    last_slot = None
    for idx, x in enumerate(toks):
        if x in frame_types or (first_frame is not None
                                and idx < first_frame):
            s = "invocation"
        else:
            a = anchor_slot(x)
            if a is not None:
                s = a
            elif last_anchor is not None and idx > last_anchor:
                s = "closing"
            elif first_anchor is not None and idx < first_anchor:
                s = "presentation"
            elif last_slot is not None:
                s = last_slot
            else:
                s = "presentation"
        fillers.setdefault(s, []).append(x)
        if anchor_slot(x) is not None:
            last_slot = anchor_slot(x)
    seq = [s for s in g["slot_order"] if s in fillers]
    return fillers, seq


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


# ================================================= JOINT machinery
class JointSegmenter:
    """JOINT form level (spec section 3.1). A parse of a form is a
    sequence of spans with roles: exactly one STEM span first, then
    zero or more AFFIX spans, at most J_MAX_SPANS spans. Score: the
    sum over spans of log P(span | role) + log P_len(len | role),
    minus J_BETA per span after the first. Estimation is positional
    seeding only: STEM counts from proper-prefix occurrences, AFFIX
    counts from proper-suffix occurrences at position > 0; whole-span
    occurrences are never counted. Two structural rules: a
    multi-character span is a candidate only with distinct-host
    support >= J_MIN_SUPPORT in its role; a parse of a form of
    length >= SEG_MIN_LEN has at least two spans whenever a legal
    split exists (a one-span parse is the flagged fallback for a
    form with no legal split). Deterministic (ties by span tuple)."""

    def __init__(self, forms):
        self.forms = sorted(set(forms))
        self.counts = {"STEM": {}, "AFFIX": {}}
        self.lencounts = {"STEM": {}, "AFFIX": {}}
        self.support = {"STEM": {}, "AFFIX": {}}
        for fi, form in enumerate(self.forms):
            n = len(form)
            for i in range(n):
                for j in range(i + 1, n + 1):
                    if i == 0 and j == n:
                        continue
                    sub = form[i:j]
                    if i == 0:
                        self._add("STEM", sub, fi)
                    if j == n and i > 0:
                        self._add("AFFIX", sub, fi)
        self.totals = {r: sum(d.values())
                       for r, d in self.counts.items()}
        self.vocab = {r: len(d) for r, d in self.counts.items()}
        self.lentotals = {r: sum(d.values())
                          for r, d in self.lencounts.items()}
        self.maxlen = max([len(f) for f in self.forms] + [1])
        self.legal = {r: {s for s, hosts in d.items()
                          if len(hosts) >= J_MIN_SUPPORT}
                      for r, d in self.support.items()}

    def _add(self, role, sub, fi):
        c = self.counts[role]
        c[sub] = c.get(sub, 0) + 1
        lc = self.lencounts[role]
        lc[len(sub)] = lc.get(len(sub), 0) + 1
        self.support[role].setdefault(sub, set()).add(fi)

    def logp(self, sub, role):
        c = self.counts[role].get(sub, 0)
        return math.log((c + J_ALPHA) /
                        (self.totals[role] + J_ALPHA * self.vocab[role]))

    def logp_len(self, ln, role):
        c = self.lencounts[role].get(ln, 0)
        return math.log((c + J_ALPHA) /
                        (self.lentotals[role] + J_ALPHA * self.maxlen))

    def span_score(self, sub, role):
        return self.logp(sub, role) + self.logp_len(len(sub), role)

    def _span_legal(self, sub, role):
        return len(sub) == 1 or sub in self.legal[role]

    def parse(self, form, k=K_BEST):
        from collections import defaultdict
        n = len(form)
        best = [defaultdict(list) for _ in range(n + 1)]
        best[0][0] = [(0.0, ())]
        for i in range(1, n + 1):
            for j in range(0, i):
                sub = form[j:i]
                for nsp, lst in list(best[j].items()):
                    if nsp >= J_MAX_SPANS:
                        continue
                    role = "STEM" if nsp == 0 else "AFFIX"
                    if not self._span_legal(sub, role):
                        continue
                    ss = self.span_score(sub, role)
                    for score, spans in lst:
                        ns = score + ss - (J_BETA if spans else 0.0)
                        best[i][nsp + 1].append(
                            (ns, spans + ((sub, role),)))
            for nsp in list(best[i].keys()):
                cand = {}
                for score, spans in best[i][nsp]:
                    if spans not in cand or score > cand[spans]:
                        cand[spans] = score
                ranked = sorted(cand.items(),
                                key=lambda kv: (-kv[1], kv[0]))
                best[i][nsp] = [(s, sp) for sp, s in ranked[:k]]
        out = []
        for nsp, lst in best[n].items():
            out.extend(lst)
        out.sort(key=lambda kv: (-kv[0], kv[1]))
        if len(form) >= SEG_MIN_LEN:
            multi = [o for o in out if len(o[1]) >= 2]
            if multi:
                out = multi
        return out[:k]

    def score(self, spans):
        tot = 0.0
        for idx, (sub, role) in enumerate(spans):
            tot += self.span_score(sub, role)
            if idx:
                tot -= J_BETA
        return tot

    @staticmethod
    def boundaries(spans):
        out, acc = [], 0
        for sub, _ in spans[:-1]:
            acc += len(sub)
            out.append(acc)
        return out


class JointTextParser:
    """JOINT text level (spec section 3.2). Units are tokens, except
    a token whose top-1 form parse carries both paradigm markers as
    span heads, which splits into two units in span order. A token
    bears a paradigm only when the marker HEADS A SPAN of its top-1
    joint form parse (substring-anywhere is not evidence). Roles:
    the six template slots plus FILLER. Emissions are the registered
    constants; transitions are order-sensitive: a forward step over
    skipped slots pays T_GAMMA per skipped index, a backward step
    pays T_OMEGA, a repeated or adjacent step pays nothing. FILLER
    units pay T_C_FILL and are transparent to order: transitions
    are computed between consecutive non-FILLER roles. The parse is
    the exact Viterbi optimum; the filed statistic is the realized
    path."""

    IDX = {s: i for i, s in enumerate(TEMPLATE_ORDER)}
    ROLES = TEMPLATE_ORDER + ["FILLER"]

    def __init__(self, grammar, form_segmenter):
        self.g = grammar
        self.seg = form_segmenter
        self.frame_types = {grammar["frame"]["t0"],
                            grammar["frame"]["t1"]}
        self.family = set(grammar["anchor_family"])
        self.markers = {}
        if grammar.get("marker_a") is not None:
            self.markers["A"] = grammar["marker_a"]
        if grammar.get("marker_b") is not None:
            self.markers["B"] = grammar["marker_b"]
        self._unit_cache = {}

    def token_units(self, tok):
        if tok in self._unit_cache:
            return self._unit_cache[tok]
        ranked = self.seg.parse(tok) if len(tok) >= 2 else []
        pars = []
        if ranked:
            for sub, role in ranked[0][1]:
                for par, marker in self.markers.items():
                    if sub.startswith(marker) and par not in pars:
                        pars.append(par)
        if len(pars) >= 2:
            units = [{"token": tok, "paradigm": p} for p in pars]
        elif len(pars) == 1:
            units = [{"token": tok, "paradigm": pars[0]}]
        else:
            units = [{"token": tok, "paradigm": None}]
        self._unit_cache[tok] = units
        return units

    def _emission(self, unit):
        tok = unit["token"]
        par_slot = None
        if unit["paradigm"] is not None:
            par_slot = self.g["slot_of_paradigm"].get(unit["paradigm"])
        e = {}
        e["invocation"] = T_W_EVID if tok in self.frame_types \
            else -T_W_EVID
        for slot in ("filiation1", "filiation2"):
            e[slot] = T_W_EVID if par_slot == slot else -T_W_EVID
        e["offering"] = T_W_EVID if tok in self.family else -T_W_EVID
        bare = (tok not in self.frame_types
                and par_slot is None
                and tok not in self.family)
        e["presentation"] = T_W_CONTENT if bare else -T_W_EVID
        e["closing"] = T_W_CONTENT if bare else -T_W_EVID
        e["FILLER"] = -T_C_FILL
        return e

    def _trans(self, state, cur):
        if state is None:
            return -T_GAMMA * self.IDX[cur]
        if self.IDX[cur] < self.IDX[state]:
            return -T_OMEGA
        if self.IDX[cur] > self.IDX[state]:
            return -T_GAMMA * (self.IDX[cur] - self.IDX[state] - 1)
        return 0.0

    def parse(self, toks):
        units = []
        unit_token_idx = []
        for ti, tok in enumerate(toks):
            us = self.token_units(tok)
            units.extend(us)
            unit_token_idx.extend([ti] * len(us))
        ems = [self._emission(u) for u in units]
        NEG = -math.inf
        dp = []
        back = []
        for i, e in enumerate(ems):
            row = {}
            brow = {}
            keys = [(r, r) for r in TEMPLATE_ORDER] + \
                   [("FILLER", s) for s in [None] + TEMPLATE_ORDER]
            for role, state in keys:
                best, arg = NEG, None
                if i == 0:
                    if role == "FILLER" and state is None:
                        best = 0.0
                    elif role != "FILLER" and state == role:
                        best = self._trans(None, role)
                else:
                    for (pr, ps), pv in dp[i - 1].items():
                        if pv == NEG:
                            continue
                        if role == "FILLER":
                            if state != ps:
                                continue
                            v = pv
                        else:
                            v = pv + self._trans(ps, role)
                        if v > best:
                            best, arg = v, (pr, ps)
                row[(role, state)] = best + e[role] \
                    if best != NEG else NEG
                brow[(role, state)] = arg
            dp.append(row)
            back.append(brow)
        if not units:
            return {"units": units, "path": [],
                    "unit_token_idx": unit_token_idx}
        last = max(dp[-1], key=lambda k: dp[-1][k])
        path = []
        key = last
        for i in range(len(units) - 1, -1, -1):
            path.append(key[0])
            key = back[i][key]
        path.reverse()
        return {"units": units, "path": path,
                "unit_token_idx": unit_token_idx}

    @staticmethod
    def distinct_sequence(path):
        out = []
        for r in path:
            if r != "FILLER" and r not in out:
                out.append(r)
        return out

    @staticmethod
    def slot_counters(texts, parses):
        """Per-slot token counters over joint parses (the carried
        per-occurrence convention): each token occurrence counts
        once, to the role of its first unit; a token whose first
        unit is FILLER counts to the most recent preceding
        non-FILLER role, or to the first following one if none
        precedes."""
        per_slot = {s: Counter() for s in TEMPLATE_ORDER}
        for toks, parsed in zip(texts, parses):
            first_role = {}
            for ui, (unit, role) in enumerate(
                    zip(parsed["units"], parsed["path"])):
                ti = parsed["unit_token_idx"][ui]
                if ti not in first_role:
                    first_role[ti] = role
            last_slot = None
            pending = []
            for ti, tok in enumerate(toks):
                role = first_role[ti]
                if role == "FILLER":
                    if last_slot is not None:
                        per_slot[last_slot][tok] += 1
                    else:
                        pending.append(tok)
                    continue
                last_slot = role
                for t in pending:
                    per_slot[role][t] += 1
                pending = []
                per_slot[role][tok] += 1
        return per_slot

    @staticmethod
    def slot_entropy(per_slot):
        ent = {}
        for s, c in per_slot.items():
            tot = sum(c.values())
            if tot:
                ent[s] = -sum((v / tot) * math.log2(v / tot)
                              for v in c.values())
        return ent


def joint_yield(texts, g, parsed_texts):
    """The slot yield under the joint parses (spec section 3.3): the
    carried yield definitions of Spec 112 revision registration
    item 6, with the parse-dependent legs (presentation, closing)
    read off the joint parses and the grammar-level legs
    (invocation coverage, the filiation pair and its precedence,
    the offering anchor and its precedence) carried."""
    y = {}
    y["invocation"] = g["frame_pair_coverage"] >= YIELD_FRAME_COV
    family = set(g["anchor_family"])

    def is_anchored(parsed):
        return any(r in ("filiation1", "filiation2", "offering")
                   for r in parsed["path"])

    framed_anchored = 0
    pres_nonempty = 0
    anchored = 0
    closing_nonempty = 0
    for toks, parsed in zip(texts, parsed_texts):
        anch = is_anchored(parsed)
        ff = (len(toks) > 1 and toks[0] == g["frame"]["t0"]
              and toks[1] == g["frame"]["t1"])
        seq = JointTextParser.distinct_sequence(parsed["path"])
        if anch:
            anchored += 1
            if "closing" in seq:
                closing_nonempty += 1
        if ff and anch:
            framed_anchored += 1
            if "presentation" in seq:
                pres_nonempty += 1
    y["presentation"] = bool(framed_anchored) and \
        Fraction(pres_nonempty, framed_anchored) >= YIELD_ZONE_SHARE
    pp = g["paradigm_precedence"]
    both = pp["texts_with_both"]
    maj = Fraction(max(pp["a_first"], both - pp["a_first"]), both) \
        if both else Fraction(0)
    pair_ok = g["marker_a"] is not None and g["marker_b"] is not None \
        and maj >= YIELD_PRECEDENCE
    y["filiation1"] = bool(pair_ok)
    y["filiation2"] = bool(pair_ok)
    num = den = 0
    for toks in texts:
        ifil = next((i for i, x in enumerate(toks)
                     if g["paradigm_of"](x) is not None), None)
        ioff = next((i for i, x in enumerate(toks) if x in family), None)
        if ifil is not None and ioff is not None:
            den += 1
            num += ioff > ifil
    y["offering"] = g["anchor"] is not None and bool(den) and \
        Fraction(num, den) >= YIELD_PRECEDENCE
    y["closing"] = bool(anchored) and \
        Fraction(closing_nonempty, anchored) >= YIELD_ZONE_SHARE
    return {"yield_by_slot": y,
            "yield": sum(1 for v in y.values() if v),
            "offering_precedence_combined": {"after": num, "texts": den}}


def final_affix_supports(jseg, forms):
    """JOINT P-3 supports: distinct-residual support of every
    length >= PART_MIN_LEN final AFFIX span of the joint segmenter's
    top-1 parse, over forms of length >= SEG_MIN_LEN whose residual
    (the concatenation of the preceding spans) has length >=
    GT_STEM_FLOOR. The joint analogue of the carried construction."""
    supports = {}
    for form in sorted(forms):
        if len(form) < SEG_MIN_LEN:
            continue
        ranked = jseg.parse(form)
        if not ranked:
            continue
        spans = ranked[0][1]
        if len(spans) < 2:
            continue
        final, role = spans[-1]
        residual = form[:len(form) - len(final)]
        if role == "AFFIX" and len(final) >= PART_MIN_LEN \
                and len(residual) >= GT_STEM_FLOOR:
            supports.setdefault(final, set()).add(residual)
    return {s: sorted(v) for s, v in supports.items()}


# ------------------------------------------------------------ fixtures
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


TEXT_FRAME = ("wosi", "soreyi")
TEXT_FIL_A_HEADS = ["tedxa", "tedxe", "tedxi"]
TEXT_FIL_B_HEADS = ["teria", "terie", "terii"]
TEXT_OFFER_HEADS = ["ato", "atox", "atome"]
TEXT_NAME_PIECES = ["qa", "mir", "tek", "sal", "nur", "bel", "kir",
                    "zam", "hul", "pet", "arq", "sel"]
TEXT_CLOSE_PIECES = ["yetm", "psox", "qabr", "teml"]


def _text_name(rng):
    return "".join(rng.choice(TEXT_NAME_PIECES)
                   for _ in range(rng.randint(1, 2)))


def build_text_fixture(seed=FIXTURE_SEED + 11, n_texts=640):
    """JOINT fixture (Q-M-2 contrasts): synthetic funerary-like
    texts over a planted slot grammar; kinds cycle forward /
    reversed / repeat / optional in the proportions of the builder
    (the mixed selection below takes the registered quotas)."""
    rng = random.Random(seed)
    texts, kinds = [], []
    for i in range(n_texts):
        kind = ("forward" if i % 10 < 6 else
                "reversed" if i % 10 < 8 else
                "repeat" if i % 10 == 8 else "optional")
        name = _text_name(rng)
        name2 = _text_name(rng)
        fil_a = rng.choice(TEXT_FIL_A_HEADS) + name
        fil_b = rng.choice(TEXT_FIL_B_HEADS) + name2
        off = rng.choice(TEXT_OFFER_HEADS)
        close = rng.choice(TEXT_CLOSE_PIECES) + _text_name(rng)
        slots = [list(TEXT_FRAME), [name], [fil_a], [fil_b], [off],
                 [close]]
        if kind == "reversed":
            slots = [slots[5], slots[4], slots[3], slots[2],
                     slots[1], slots[0]]
        elif kind == "repeat":
            slots = [slots[0], slots[1], slots[2],
                     [rng.choice(TEXT_FIL_A_HEADS) + _text_name(rng)],
                     slots[3], slots[4], slots[5]]
        elif kind == "optional":
            slots = [slots[0], slots[1], slots[2], slots[3], slots[5]]
        texts.append([t for grp in slots for t in grp])
        kinds.append(kind)
    return texts, kinds


def build_text_fixture_mixed():
    """The registered mixed text fixture: from the 640-text build,
    in order, the first 224 forward, 48 reversed, 24 repeat and 24
    optional texts (320 texts)."""
    texts, kinds = build_text_fixture()
    want = {"forward": 224, "reversed": 48, "repeat": 24,
            "optional": 24}
    got = {k: 0 for k in want}
    out_t, out_k = [], []
    for t, k in zip(texts, kinds):
        if got[k] < want[k]:
            out_t.append(t)
            out_k.append(k)
            got[k] += 1
        if all(got[k] == want[k] for k in want):
            break
    return out_t, out_k


TEXT_PLANTED = {
    "forward": TEMPLATE_ORDER,
    "repeat": TEMPLATE_ORDER,
    "optional": [s for s in TEMPLATE_ORDER if s != "offering"],
}
ANCHORED_SLOTS = ["invocation", "filiation1", "filiation2", "offering"]


def _grammar_summary(g):
    return {"frame": g["frame"],
            "frame_pair_coverage": g["frame_pair_coverage"],
            "anchor": g["anchor"],
            "anchor_family": g["anchor_family"],
            "marker_a": g["marker_a"],
            "marker_b": g["marker_b"],
            "paradigm_candidates": g["paradigm_candidates"],
            "paradigm_precedence": g["paradigm_precedence"],
            "filiation1_paradigm": g["filiation1_paradigm"],
            "offering_precedence": g["offering_precedence"],
            "slot_order": g["slot_order"]}


def _fixture_median_f1_joint(jseg, forms):
    f1s = []
    one_span = 0
    for form, gt in sorted(forms.items()):
        if gt is None:
            continue
        ranked = jseg.parse(form)
        pred = JointSegmenter.boundaries(ranked[0][1]) if ranked else []
        if ranked and len(ranked[0][1]) < 2:
            one_span += 1
        f1s.append(boundary_f1(pred, [gt]))
    return median_fraction(f1s), len(f1s), one_span


def cmd_fixtureproofs(out_path):
    res = {"fixture_seed": FIXTURE_SEED}
    det = {}
    # (a) one-span rate and (c) median F1 on easy + hard (JOINT)
    for name, builder in (("easy", build_easy_fixture),
                          ("hard", build_hard_fixture)):
        forms = builder()
        jseg = JointSegmenter(sorted(forms.keys()))
        med, n_gt, one_span = _fixture_median_f1_joint(jseg, forms)
        det[name] = {"n_forms": len(forms), "n_gt_forms": n_gt,
                     "median_f1": str(med),
                     "median_f1_float": float(med),
                     "one_span_top1": one_span,
                     "pass_a": Fraction(one_span, n_gt) <= Fraction(1, 20),
                     "pass_c": med >= Fraction(4, 5)}
        if name == "easy":
            wins = of = 0
            for form, gt in sorted(forms.items()):
                if gt is None:
                    continue
                of += 1
                planted = ((form[:gt], "STEM"), (form[gt:], "AFFIX"))
                single = tuple((c, "STEM" if i == 0 else "AFFIX")
                               for i, c in enumerate(form))
                if jseg.score(planted) > jseg.score(single):
                    wins += 1
            det[name]["planted_beats_fallback"] = {"wins": wins,
                                                   "of": of}
            det[name]["pass_b"] = Fraction(wins, of) >= Fraction(19, 20)
        if name == "hard":
            # (f) matched control: the P-3 analogue on the fixture
            null_forms = char_shuffled_forms(sorted(forms.keys()), SEED)
            null_seg = JointSegmenter(null_forms)
            null_sup = final_affix_supports(null_seg, null_forms)
            tau = max((len(v) for v in null_sup.values()), default=0)
            real_sup = final_affix_supports(jseg, sorted(forms.keys()))
            props = {s: v for s, v in real_sup.items()
                     if len(v) >= tau and tau > 0}
            gold_fx = {s for s in HARD_SUFFIXES
                       if len(s) >= PART_MIN_LEN}
            hits = set(props) & gold_fx
            prec = Fraction(len(hits), len(props)) if props \
                else Fraction(0)
            shuf_forms = char_shuffled_forms(sorted(forms.keys()),
                                             SEED_SHUFFLE2)
            shuf_seg = JointSegmenter(shuf_forms)
            shuf_sup = final_affix_supports(shuf_seg, shuf_forms)
            shuf_props = {s for s, v in shuf_sup.items()
                          if len(v) >= tau and tau > 0}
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
    # (d) ambiguous-endings fixture
    amb_forms, amb_bare = build_ambiguous_fixture()
    jseg_amb = JointSegmenter(sorted(amb_forms.keys()))
    suf = {f: gt for f, gt in amb_forms.items() if gt is not None}
    med_amb, n_suf, _ = _fixture_median_f1_joint(jseg_amb, suf)
    bare_pop = [f for f in sorted(amb_forms) if f in amb_bare]
    iso_j = 0
    for f in bare_pop:
        ranked = jseg_amb.parse(f)
        if ranked and ranked[0][1][-1][0] in AMB_ENDINGS:
            iso_j += 1
    rev_amb = Segmenter(sorted(amb_forms.keys()))
    iso_r = 0
    for f in bare_pop:
        ranked = rev_amb.segment(f)
        if ranked and ranked[0][1][-1] in AMB_ENDINGS:
            iso_r += 1
    res["ambiguous_fixture"] = {
        "n_forms": len(amb_forms), "n_suffixed_gt": n_suf,
        "suffixed_median_f1": str(med_amb),
        "suffixed_median_f1_float": float(med_amb),
        "pass_d": med_amb >= Fraction(4, 5),
        "bare_population": len(bare_pop),
        "bare_isolation_joint": iso_j,
        "bare_isolation_uncoupled": iso_r}
    # (e) + (g) text fixture: joint path contrasts + ablation arm
    texts, kinds = build_text_fixture_mixed()
    types = sorted({t for toks in texts for t in toks})
    jseg_txt = JointSegmenter(types)
    g = induce_grammar(texts)
    parser = JointTextParser(g, jseg_txt)
    stats = {}
    rev_stats = {}
    for toks, kind in zip(texts, kinds):
        parsed = parser.parse(toks)
        seq = JointTextParser.distinct_sequence(parsed["path"])
        a = stats.setdefault(kind, {"n": 0, "match": 0,
                                    "anchored_reversed": 0})
        a["n"] += 1
        if kind in TEXT_PLANTED and seq == TEXT_PLANTED[kind]:
            a["match"] += 1
        anch = [r for r in seq if r in ANCHORED_SLOTS]
        if anch == list(reversed(ANCHORED_SLOTS)):
            a["anchored_reversed"] += 1
        _, rseq = rev_parse_text(toks, g)
        b = rev_stats.setdefault(kind, {"n": 0, "match": 0,
                                        "anchored_reversed": 0})
        b["n"] += 1
        if kind in TEXT_PLANTED and rseq == TEXT_PLANTED[kind]:
            b["match"] += 1
        ranch = [r for r in rseq if r in ANCHORED_SLOTS]
        if ranch == list(reversed(ANCHORED_SLOTS)):
            b["anchored_reversed"] += 1
    res["text_fixture"] = {
        "grammar": _grammar_summary(g),
        "joint": stats, "uncoupled": rev_stats}
    e_kinds = all(
        Fraction(stats[k]["match"], stats[k]["n"]) >= Fraction(9, 10)
        for k in ("forward", "repeat", "optional"))
    e_rev = Fraction(stats["reversed"]["anchored_reversed"],
                     stats["reversed"]["n"]) >= Fraction(9, 10)
    res["proof_a_one_span"] = det["easy"]["pass_a"] \
        and det["hard"]["pass_a"]
    res["proof_b_planted_beats_fallback"] = det["easy"]["pass_b"]
    res["proof_c_median_f1"] = det["easy"]["pass_c"] \
        and det["hard"]["pass_c"]
    res["proof_d_ambiguous_suffixed"] = \
        res["ambiguous_fixture"]["pass_d"]
    res["proof_e_path_contrasts"] = e_kinds and e_rev
    res["pass"] = res["proof_a_one_span"] \
        and res["proof_b_planted_beats_fallback"] \
        and res["proof_c_median_f1"] \
        and res["proof_d_ambiguous_suffixed"] \
        and res["proof_e_path_contrasts"]
    with open(out_path, "w") as fh:
        json.dump(res, fh, indent=1, sort_keys=True)
        fh.write("\n")
    print(json.dumps(res, indent=1, sort_keys=True))
    print("FIXTURE PROOFS PASS:", res["pass"])


# ------------------------------------------------------------ commands
def cmd_pins():
    kov_texts, kov_dev = load_kovetsky()
    ott_lines, ott_dev = load_otten()
    gm_path = KOVETSKY_DIR + "/data/gold_morphology.json"
    print("kovetsky commit (worktree HEAD recorded at freeze):",
          KOVETSKY_COMMIT)
    print("inscriptions.jsonl sha256 OK:", INSCRIPTIONS_SHA256)
    print("gold_morphology.json sha256:", sha256_file(gm_path))
    print("otten commit pin:", OTTEN_COMMIT)
    print("mero-corpus.txt sha256 OK:", MERO_SHA256)
    print("kovetsky distinct texts:", len(kov_texts),
          "development:", len(kov_dev))
    fun = funerary_texts()
    print("funerary development texts (>= %d tokens): %d"
          % (SLOT_MIN_TEXT_TOKENS, len(fun)))
    print("otten lines:", len(ott_lines), "development distinct lines:",
          len(ott_dev))
    kov_forms, ott_forms = corpus_forms()
    print("distinct development forms: kovetsky %d, otten %d, pooled %d"
          % (len(kov_forms), len(ott_forms), len(kov_forms | ott_forms)))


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
    print("ground-truth file sha256:", sha256_bytes((blob + "\n").encode()))


def _preflight_p2(texts, g, jseg):
    parser = JointTextParser(g, jseg)
    parses = [parser.parse(t) for t in texts]
    counters = JointTextParser.slot_counters(texts, parses)
    ent = JointTextParser.slot_entropy(counters)
    y = joint_yield(texts, g, parses)
    return parser, parses, counters, ent, y


def cmd_preflight(gt_path, proofs_path, out_path):
    proofs = json.load(open(proofs_path))
    if not proofs.get("pass"):
        print("REFUSED: the fixture proofs did not pass in full; "
              "the preflight does not run and the study closes "
              "as filed")
        sys.exit(2)
    gt = json.load(open(gt_path))["ground_truth"]
    kov_forms, ott_forms = corpus_forms()
    pooled = kov_forms | ott_forms
    jseg = JointSegmenter(pooled)
    # P-1: joint segmentation against the pinned boundaries
    f1s = {}
    preds = {}
    spans_out = {}
    for key, rec in sorted(gt.items()):
        form = rec["form"]
        ranked = jseg.parse(form)
        top = ranked[0][1] if ranked else ()
        pred = JointSegmenter.boundaries(top) if top else []
        preds[key] = pred
        spans_out[key] = [[s, r] for s, r in top]
        f1s[key] = boundary_f1(pred, rec["boundaries"])
    median = median_fraction(list(f1s.values()))
    p1 = {"n_forms": len(f1s), "median_f1": str(median),
          "median_f1_float": float(median),
          "per_form_f1": {k: str(v) for k, v in sorted(f1s.items())},
          "per_form_pred_boundaries": preds,
          "per_form_top1_spans": spans_out,
          "pass": median >= Fraction(4, 5)}
    # P-2: joint slot-sequence induction under the path statistic
    texts = funerary_texts()
    labeled = [(t, label_text(t)) for t in texts]
    labeled = [(t, p) for t, p in labeled if p is not None]
    g = induce_grammar(texts)
    parser, parses, counters, ent, y = _preflight_p2(texts, g, jseg)
    matches = 0
    per_text = []
    parse_by_text = {" ".join(t): p for t, p in zip(texts, parses)}
    for toks, present in labeled:
        parsed = parse_by_text[" ".join(toks)]
        seq = JointTextParser.distinct_sequence(parsed["path"])
        want = [s for s in TEMPLATE_ORDER if s in present]
        if seq == want:
            matches += 1
        per_text.append({
            "text_sha256": sha256_bytes(" ".join(toks).encode()),
            "label_present": sorted(present),
            "induced_sequence": seq,
            "path": parsed["path"]})
    rate = Fraction(matches, len(labeled)) if labeled else Fraction(0)
    name_max = bool(ent) and \
        max(ent, key=lambda s: ent[s]) == "presentation"
    shuf_texts = shuffle_texts(texts)
    g_shuf = induce_grammar(shuf_texts)
    _, _, _, _, y_shuf = _preflight_p2(shuf_texts, g_shuf, jseg)
    slot_ratio = (Fraction(y_shuf["yield"], y["yield"])
                  if y["yield"] else None)
    p2 = {"labeled_texts": len(labeled),
          "grammar": _grammar_summary(g),
          "sequence_matches": matches,
          "match_rate": str(rate), "match_rate_float": float(rate),
          "slot_entropy": ent,
          "slot_type_counts": {s: dict(c) for s, c in counters.items()},
          "per_text": per_text,
          "all_text_paths": [p["path"] for p in parses],
          "name_slot_is_max_entropy": name_max,
          "yield": y["yield"],
          "yield_by_slot": y["yield_by_slot"],
          "shuffle_yield": y_shuf["yield"],
          "shuffle_yield_by_slot": y_shuf["yield_by_slot"],
          "shuffle_grammar": _grammar_summary(g_shuf),
          "pass": rate >= Fraction(9, 10) and name_max}
    # P-3: joint partial proposals under the frozen conjunction
    partials = induce_partials(pooled)
    gold = gold_suffix_strings_union()
    real_supports = final_affix_supports(jseg, pooled)
    null_forms = char_shuffled_forms(pooled, SEED)
    null_seg = JointSegmenter(null_forms)
    null_supports = final_affix_supports(null_seg, null_forms)
    tau = max((len(v) for v in null_supports.values()), default=0)
    proposals = {s: v for s, v in real_supports.items()
                 if len(v) >= tau and tau > 0}
    hits = set(proposals) & gold
    precision = (Fraction(len(hits), len(proposals))
                 if proposals else Fraction(0))
    gold_len2 = {s for s in gold if len(s) >= PART_MIN_LEN}
    recall = (Fraction(len(set(proposals) & gold_len2), len(gold_len2))
              if gold_len2 else Fraction(0))
    shuf_forms = char_shuffled_forms(pooled, SEED_SHUFFLE2)
    shuf_seg = JointSegmenter(shuf_forms)
    shuf_supports = final_affix_supports(shuf_seg, shuf_forms)
    shuf_proposals = {s for s, v in shuf_supports.items()
                      if len(v) >= tau and tau > 0}
    prop_ratio = (Fraction(len(shuf_proposals), len(proposals))
                  if proposals else None)
    p3 = {"induced_partials": len(partials),
          "tau_joint": tau,
          "null_final_affix_supports": {s: len(v) for s, v in
                                        sorted(null_supports.items())},
          "real_final_affix_supports": {s: len(v) for s, v in
                                        sorted(real_supports.items())},
          "proposals": {s: len(v) for s, v in sorted(proposals.items())},
          "proposal_set": sorted(proposals),
          "gold_suffix_strings": len(gold),
          "gold_suffix_string_set": sorted(gold),
          "proposal_hits": len(hits),
          "precision": str(precision),
          "precision_float": float(precision),
          "recall_filed_for_transparency": str(recall),
          "shuffle_proposal_count": len(shuf_proposals),
          "shuffle_proposal_set": sorted(shuf_proposals),
          "shuffle_proposal_ratio": str(prop_ratio)
          if prop_ratio is not None else None,
          "slot_yield_real": y["yield"],
          "slot_yield_shuffle": y_shuf["yield"],
          "slot_yield_ratio": str(slot_ratio)
          if slot_ratio is not None else None,
          "pass": precision >= Fraction(4, 5)
          and prop_ratio is not None and prop_ratio <= Fraction(1, 5)
          and slot_ratio is not None and slot_ratio <= Fraction(1, 5)}
    out = {"seed": SEED, "seed_shuffle2": SEED_SHUFFLE2,
           "design_constants": {
               "form": {"beta": J_BETA, "alpha": J_ALPHA,
                        "max_spans": J_MAX_SPANS,
                        "min_support": J_MIN_SUPPORT},
               "text": {"w_evid": T_W_EVID, "w_content": T_W_CONTENT,
                        "omega": T_OMEGA, "c_fill": T_C_FILL,
                        "gamma": T_GAMMA}},
           "P-1": p1, "P-2": p2, "P-3": p3,
           "pass_in_full": bool(p1["pass"] and p2["pass"] and p3["pass"])}
    with open(out_path, "w") as fh:
        json.dump(out, fh, indent=1, sort_keys=True)
        fh.write("\n")
    print("P-1 median F1:", p1["median_f1"], "pass:", p1["pass"])
    print("P-2 match rate:", p2["match_rate"], "name-max:", name_max,
          "pass:", p2["pass"])
    print("P-3 precision:", p3["precision"], "tau:", tau,
          "proposals:", len(proposals), "pass:", p3["pass"])
    print("PASS IN FULL:", out["pass_in_full"])


def cmd_induce(verdict_path, preflight_out, out_dir, freeze_commit):
    verdict = open(verdict_path).read()
    if "PASS IN FULL" not in verdict:
        print("REFUSED: no filed full-pass preflight verdict (TC-114-06)")
        sys.exit(2)
    import os
    pf = json.load(open(preflight_out))
    kov_forms, ott_forms = corpus_forms()
    pooled = kov_forms | ott_forms
    jseg = JointSegmenter(pooled)
    prov = {"harness_sha256": sha256_file(__file__),
            "seed": SEED, "seed_shuffle2": SEED_SHUFFLE2,
            "freeze_commit": freeze_commit,
            "design_constants": pf["design_constants"],
            "pins": {"kovetsky_commit": KOVETSKY_COMMIT,
                     "inscriptions_sha256": INSCRIPTIONS_SHA256,
                     "gold_morphology_sha256": GOLD_MORPH_SHA256,
                     "otten_commit": OTTEN_COMMIT,
                     "mero_sha256": MERO_SHA256}}
    seg_out = {}
    for form in sorted(pooled):
        if len(form) < SEG_MIN_LEN:
            continue
        ranked = jseg.parse(form)
        cands = [{"spans": [[s, r] for s, r in spans],
                  "score": round(sc, 6),
                  "boundaries": JointSegmenter.boundaries(spans)}
                 for sc, spans in ranked]
        margin = (round(ranked[0][0] - ranked[1][0], 6)
                  if len(ranked) > 1 else None)
        seg_out[form] = {"candidates": cands,
                         "margin_top1_top2": margin,
                         "one_span_fallback": bool(
                             ranked and len(ranked[0][1]) < 2)}
    with open(os.path.join(out_dir, "induction-segmentations.json"),
              "w") as fh:
        json.dump({"provenance": prov, "forms": seg_out}, fh,
                  indent=1, sort_keys=True)
        fh.write("\n")
    partials = induce_partials(pooled)
    with open(os.path.join(out_dir, "induction-partials.json"), "w") as fh:
        json.dump({"provenance": prov, "tau_joint": pf["P-3"]["tau_joint"],
                   "proposals": pf["P-3"]["proposals"],
                   "proposal_set": pf["P-3"]["proposal_set"],
                   "full_partial_set": partials}, fh,
                  indent=1, sort_keys=True)
        fh.write("\n")
    texts = funerary_texts()
    g = induce_grammar(texts)
    parser, parses, counters, ent, y = _preflight_p2(texts, g, jseg)
    assignments = []
    for toks, parsed in zip(texts, parses):
        assignments.append({
            "text_sha256": sha256_bytes(" ".join(toks).encode()),
            "tokens": toks,
            "units": [{"token": u["token"],
                       "paradigm": u["paradigm"]}
                      for u in parsed["units"]],
            "path": parsed["path"],
            "sequence": JointTextParser.distinct_sequence(
                parsed["path"])})
    with open(os.path.join(out_dir, "induction-slot-assignments.json"),
              "w") as fh:
        json.dump({"provenance": prov, "grammar": _grammar_summary(g),
                   "yield": y["yield"],
                   "yield_by_slot": y["yield_by_slot"],
                   "slot_entropy": ent,
                   "text_assignments": assignments}, fh,
                  indent=1, sort_keys=True)
        fh.write("\n")
    print("segmented forms:", len(seg_out))
    print("partials (full set):", len(partials),
          "proposals:", len(pf["P-3"]["proposal_set"]))
    print("funerary texts assigned:", len(assignments),
          "yield:", y["yield"])


if __name__ == "__main__":
    cmd = sys.argv[1]
    if cmd == "pins":
        cmd_pins()
    elif cmd == "extract":
        cmd_extract(sys.argv[2])
    elif cmd == "fixtureproofs":
        cmd_fixtureproofs(sys.argv[2])
    elif cmd == "preflight":
        cmd_preflight(sys.argv[2], sys.argv[3], sys.argv[4])
    elif cmd == "induce":
        cmd_induce(sys.argv[2], sys.argv[3], sys.argv[4], sys.argv[5])
    else:
        print("unknown subcommand", cmd)
        sys.exit(2)
