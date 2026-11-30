#!/usr/bin/env python3
"""Spec 116 execution harness -- Eteocypriot Generation Attack.

Implements the design registered in specs/116-eteocypriot-generation-attack/
spec.md and records/registration-2026-11-30.md, with no design change.
Operator choices left open by the registration (proposal operators, initial
states, alignment-based accuracy for the length-changing schemes) are filed
in the execution record; the frozen quantities (fit functions, penalty,
budget, schedule, seed formula, bars) are exactly as registered.

Determinism: every control's generation RNG is random.Random(gen_seed) and
every search over a control uses one random.Random(gen_seed + 700000)
consumed in the registered scheme order, so results are independent of
parallel scheduling.
"""
import csv, hashlib, json, math, os, random, unicodedata
import xml.etree.ElementTree as ET
from collections import Counter

LV = [2, 3, 5, 4, 3, 6, 10, 7, 7, 2, 5]
NTOK = 54
ALPHA = 0.1
PENALTY_PER_CHOICE = 2.0
PROPOSALS = 20000
RESTARTS = 8
T_START, T_END = 2.0, 0.05
BASE_SEED = 116001
SEARCH_SEED_OFFSET = 700000
PARTE_SEEDS = [116901 + j for j in range(10)]

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(
    os.path.dirname(os.path.abspath(__file__)))))  # repo root
CUSTODY = os.path.expanduser(
    "~/.syncyard/worktrees/glossa/glossa-custody/spec109/cypro-minoan-comparanda-2026-11-28")
CORPUS_JSON = os.path.join(
    ROOT, "specs/096-eteocypriot-program/corpus/corpus.json")
CORPUS_SHA256 = "2954283d6250803d25c98679174e2e534cb7a2c11e57b10711f9873198d23597"
TEI = "{http://www.tei-c.org/ns/1.0}"


# ---------------------------------------------------------------- pool ---

def syllabary_values():
    """The 55 Cypriot syllabary values from the custody derived sign list:
    CYPRIOT SYLLABLE X -> the value spelled by X in lower case."""
    path = os.path.join(CUSTODY, "derived-sign-list-cypriot-U10800.csv")
    vals = []
    with open(path, encoding="utf-8") as f:
        for row in csv.DictReader(f):
            name = row["unicode_name"]
            assert name.startswith("CYPRIOT SYLLABLE "), name
            vals.append(name[len("CYPRIOT SYLLABLE "):].lower())
    return vals


def _clean_words(text, values):
    """spec.md 6.2 cleaning, mechanical: brackets and direction arrows are
    replaced by spaces; combining marks are removed; split on whitespace
    into words and on hyphens into syllables; leading and trailing
    non-letter characters are stripped from each syllable; a syllable is
    kept iff what remains is exactly a syllabary value; a word is kept
    whole or dropped whole."""
    text = text.replace("[", " ").replace("]", " ")
    text = text.replace("←", " ").replace("→", " ")
    text = unicodedata.normalize("NFD", text)
    text = "".join(ch for ch in text if unicodedata.category(ch) != "Mn")
    words, dropped = [], 0
    for tok in text.split():
        syls, ok = [], True
        for s in tok.split("-"):
            i, j = 0, len(s)
            while i < j and not s[i].isalpha():
                i += 1
            while j > i and not s[j - 1].isalpha():
                j -= 1
            s2 = s[i:j].lower()
            if s2 in values:
                syls.append(s2)
            else:
                ok = False
                break
        if ok and syls:
            words.append(syls)
        else:
            dropped += 1
    return words, dropped


def build_pool():
    """Returns (words, report): the pool word stream (harvest entries whose
    index title does not contain 'eteokyprisch', in index order, plus the
    ICS 217 Greek syllabic excerpt's segments appended as words)."""
    values = set(syllabary_values())
    index_path = os.path.join(CUSTODY, "ig-xv-1-bbaw-dse", "harvest-index.csv")
    rows = list(csv.DictReader(open(index_path, encoding="utf-8")))
    words, dropped_words = [], 0
    n_used = n_excluded = n_malformed = n_empty = 0
    for row in rows:
        if "eteokyprisch" in row["tei_title"]:
            n_excluded += 1
            continue
        path = os.path.join(CUSTODY, "ig-xv-1-bbaw-dse", row["file"])
        try:
            tree = ET.parse(path)
        except Exception:
            n_malformed += 1
            continue
        entry_words = []
        for div in tree.getroot().iter(TEI + "div"):
            if div.get("type") == "edition":
                w, d = _clean_words("".join(div.itertext()), values)
                entry_words.extend(w)
                dropped_words += d
        if entry_words:
            n_used += 1
            words.extend(entry_words)
        else:
            n_empty += 1
    report = {
        "entries_total": len(rows), "entries_excluded_eteokyprisch": n_excluded,
        "entries_malformed": n_malformed, "entries_used": n_used,
        "entries_no_kept_word": n_empty, "words_dropped": dropped_words,
        "harvest_words": len(words),
        "harvest_tokens": sum(len(w) for w in words),
    }
    raw = open(CORPUS_JSON, "rb").read()
    assert hashlib.sha256(raw).hexdigest() == CORPUS_SHA256, "corpus pin"
    corpus = json.loads(raw)
    excerpt = None
    for ins in corpus["inscriptions"]:
        if ins["id"] == "ICS217":
            excerpt = ins["greek_syllabic_excerpt"]["segments"]
    assert excerpt, "ICS 217 excerpt missing"
    words = words + [list(seg) for seg in excerpt]
    report["ics217_words"] = len(excerpt)
    report["ics217_tokens"] = sum(len(s) for s in excerpt)
    report["pool_words"] = len(words)
    report["pool_tokens"] = sum(len(w) for w in words)
    attested = sorted({s for w in words for s in w})
    report["values_attested"] = len(attested)
    report["king_word_count"] = sum(
        1 for w in words if w == ["pa", "si", "le", "wo", "se"])
    sig_words = {tuple(w) for w in words
                 if len(w) >= 2 and tuple(w[-2:]) == ("wo", "se")}
    report["genitive_signature_distinct_words"] = len(sig_words)
    report["genitive_signature_tokens"] = sum(
        1 for w in words if len(w) >= 2 and tuple(w[-2:]) == ("wo", "se"))
    report["pool_sha256"] = hashlib.sha256(
        json.dumps(words, ensure_ascii=False).encode("utf-8")).hexdigest()
    return words, report


def verify_pool(report):
    """spec.md 6.2 verification (KC-1 stop condition), morphological form
    as corrected at registration: all four clauses must hold."""
    checks = {
        "tokens_at_least_1500": report["pool_tokens"] >= 1500,
        "values_attested_at_least_50_of_55": report["values_attested"] >= 50,
        "king_word_genitive_at_least_3": report["king_word_count"] >= 3,
        "genitive_signature_at_least_8_distinct_words":
            report["genitive_signature_distinct_words"] >= 8,
    }
    return checks, all(checks.values())


class Pool:
    """The pool as a flat token stream with word-end positions, plus the
    sign indexing used throughout (inventory signs alphabetical, then the
    real corpus's two non-inventory signs as fixed extra indices)."""

    def __init__(self, words):
        self.words = words
        self.stream = []
        self.word_ends = set()  # stream indices that end a word
        for w in words:
            self.stream.extend(w)
            self.word_ends.add(len(self.stream) - 1)
        self.inventory = sorted({s for w in words for s in w})
        self.index = {s: i for i, s in enumerate(sorted(syllabary_values()))}
        for extra in ("[sa]", "?"):
            if extra not in self.index:
                self.index[extra] = len(self.index)
        self.n_signs = len(self.index)
        self._by_idx = [None] * self.n_signs
        for sgn, i in self.index.items():
            self._by_idx[i] = sgn
        self.stream_idx = [self.index[s] for s in self.stream]

    def sign(self, idx):
        return self._by_idx[idx]


# ------------------------------------------------------------------ LM ---

class LM:
    """Syllable-bigram model, add-0.1 smoothing (spec.md 5.1). Trained on
    stream pieces (the pool stream with a held-out span removed counts as
    two pieces; bigrams never cross a piece boundary). Signs outside the
    inventory get the smoothing floor throughout."""

    def __init__(self, pool, pieces):
        V = len(pool.inventory)
        self.V = V
        n = pool.n_signs
        uni = [0] * n
        big = [[0] * n for _ in range(n)]
        total = 0
        for piece in pieces:
            for t in piece:
                uni[t] += 1
                total += 1
            for a, b in zip(piece, piece[1:]):
                big[a][b] += 1
        self.logU = [math.log((uni[s] + ALPHA) / (total + ALPHA * V))
                     for s in range(n)]
        self.logB = [[math.log((big[a][b] + ALPHA) / (uni[a] + ALPHA * V))
                      for b in range(n)] for a in range(n)]

    def score_segments(self, segments):
        """segments: list of lists of sign indices. Sum over sequences of
        log P(first sign) + sum of log P(s_i | s_{i-1}); no cross-sequence
        bigrams (spec.md 5.1)."""
        total = 0.0
        logU, logB = self.logU, self.logB
        for seg in segments:
            if not seg:
                continue
            total += logU[seg[0]]
            prev = seg[0]
            for t in seg[1:]:
                total += logB[prev][t]
                prev = t
        return total


def full_pool_lm(pool):
    return LM(pool, [pool.stream_idx])


def window_lm(pool, start, length):
    """LM trained on the pool with the window span held out (spec.md 6.2)."""
    s = pool.stream_idx
    return LM(pool, [s[:start], s[start + length:]])


# -------------------------------------------------------------- corpus ---

def frozen_corpus():
    """Spec 110's derivation over the pinned corpus record (spec.md 2):
    primary-amathus inscriptions' eteocypriot_lines segments (and the
    eteocypriot_side of the Androkles pair, which is null in the record).
    Returns the 11 sequences as lists of sign strings."""
    raw = open(CORPUS_JSON, "rb").read()
    assert hashlib.sha256(raw).hexdigest() == CORPUS_SHA256, "corpus pin"
    data = json.loads(raw)
    seqs = []
    for ins in data["inscriptions"]:
        if ins.get("stratum") != "primary-amathus":
            continue
        for ln in ins.get("eteocypriot_lines") or []:
            for seg in ln["segments"]:
                if seg:
                    seqs.append(list(seg))
        for ln in ins.get("eteocypriot_side") or []:
            segs = ln.get("segments") if isinstance(ln, dict) else None
            if segs:
                for seg in segs:
                    if seg:
                        seqs.append(list(seg))
    assert [len(s) for s in seqs] == LV, "frozen corpus profile"
    return seqs


def segment(stream):
    """Cut a flat token list by the registered length vector."""
    out, i = [], 0
    for L in LV:
        out.append(list(stream[i:i + L]))
        i += L
    assert i == len(stream), (i, len(stream))
    return out


def flatten(segments):
    return [t for seg in segments for t in seg]


def lcs_len(a, b):
    """Length of the longest common subsequence (DP; lists are <= ~64)."""
    if len(a) < len(b):
        a, b = b, a
    prev = [0] * (len(b) + 1)
    for x in a:
        cur = [0] * (len(b) + 1)
        for j, y in enumerate(b, 1):
            cur[j] = prev[j - 1] + 1 if x == y else max(prev[j], cur[j - 1])
        prev = cur
    return prev[len(b)]


def positional_accuracy(decoded_segments, true_segments):
    d, t = flatten(decoded_segments), flatten(true_segments)
    assert len(d) == len(t)
    return sum(1 for x, y in zip(d, t) if x == y) / len(t)


# ------------------------------------------------------------- controls ---

def gen_seed(cell, rep):
    return BASE_SEED + 1000 * cell + rep


def draw_window(pool, rng, length=NTOK):
    """A contiguous window of the pool's word stream. Returns (start,
    token indices, boundaries) where boundaries are the flat positions
    p in 1..length at which a word ends after p tokens."""
    T = len(pool.stream_idx)
    start = rng.randrange(0, T - length + 1)
    toks = pool.stream_idx[start:start + length]
    bounds = [p for p in range(1, length + 1)
              if (start + p - 1) in pool.word_ends]
    return start, toks, bounds


def _seg_idx(segments):
    return segments  # already indices


def gen_isolate(pool, rng):
    """The registered isolate generator (spec.md 6.2): a 30-sign subset of
    the syllabary, 8 stems (length 1-4), 4 endings (length 1-2), sequences
    composed stem + optional stem + ending, cut to the length vector.
    Returns (segments, planted_boundaries, record)."""
    syll = syllabary_values()
    subset = rng.sample(sorted(syll), 30)
    sub_idx = [pool.index[s] for s in subset]
    # Harness repair filed 2026-11-30 before any preflight result existed:
    # the inventory is redrawn until every length in LV is realizable as
    # stem+ending or stem+stem+ending. Without this guard the composition
    # loop below never terminates for the substantial minority of draws
    # whose stem/ending lengths cannot sum to some LV length (e.g. L=2
    # needs a length-1 stem and a length-1 ending). The registered
    # distributions over inventories are unchanged; only inventories that
    # cannot produce a corpus of the frozen shape at all are excluded.
    while True:
        stems = [[rng.choice(sub_idx) for _ in range(rng.randint(1, 4))]
                 for _ in range(8)]
        endings = [[rng.choice(sub_idx) for _ in range(rng.randint(1, 2))]
                   for _ in range(4)]
        sl = [len(s) for s in stems]
        el = [len(e) for e in endings]
        achievable = {a + b for a in sl for b in el}
        achievable |= {a + b + c for a in sl for b in sl for c in el}
        if all(L in achievable for L in set(LV)):
            break
    segments, planted = [], []
    for si, L in enumerate(LV):
        while True:
            parts = []
            if rng.random() < 0.5:
                parts = [rng.choice(stems), rng.choice(endings)]
            else:
                parts = [rng.choice(stems), rng.choice(stems),
                         rng.choice(endings)]
            seq = [t for part in parts for t in part]
            if len(seq) == L:
                break
        segments.append(seq)
        off = 0
        for part in parts[:-1]:
            off += len(part)
            planted.append([si, off])
    record = {"subset": subset,
              "stems": [[pool.sign(t) for t in st] for st in stems],
              "endings": [[pool.sign(t) for t in e] for e in endings]}
    return segments, planted, record


def gen_formula(pool, rng):
    """The registered formula generator (spec.md 6.2): 3 templates with
    2 slots each, slot fillers from filed sets, instantiated to the length
    vector. Returns (segments, templates_record, slot_positions)."""
    inv = [pool.index[s] for s in pool.inventory]
    # Harness repair filed 2026-11-30 before any preflight result existed:
    # the template inventory is redrawn until every length in LV is
    # realizable by some template with some filler choice. Without this
    # guard the instantiation loop below never terminates for the majority
    # of draws (e.g. L=2 needs a template with no fixed signs and a
    # length-1 filler in each slot). The registered distributions are
    # unchanged; only inventories that cannot produce a corpus of the
    # frozen shape at all are excluded.
    while True:
        templates = []
        for _ in range(3):
            f = rng.randint(0, 4)
            fixed = [rng.choice(inv) for _ in range(f)]
            a = rng.randint(0, f)
            b = rng.randint(0, f - a)
            fillers = []
            for _slot in range(2):
                opts = []
                for _ in range(4):
                    fl = rng.randint(1, 4)
                    opts.append([rng.choice(inv) for _ in range(fl)])
                fillers.append(opts)
            templates.append({"prefix": fixed[:a], "middle": fixed[a:a + b],
                              "suffix": fixed[a + b:], "fillers": fillers})
        realizable = set()
        for t in templates:
            base = (len(t["prefix"]) + len(t["middle"]) + len(t["suffix"]))
            for o1 in t["fillers"][0]:
                for o2 in t["fillers"][1]:
                    realizable.add(base + len(o1) + len(o2))
        if all(L in realizable for L in set(LV)):
            break
    segments, slot_positions = [], []
    for si, L in enumerate(LV):
        while True:
            t = rng.choice(templates)
            o1 = rng.choice(t["fillers"][0])
            o2 = rng.choice(t["fillers"][1])
            seq = t["prefix"] + o1 + t["middle"] + o2 + t["suffix"]
            if len(seq) == L:
                break
        segments.append(seq)
        p = len(t["prefix"])
        for tok_i in range(p, p + len(o1)):
            slot_positions.append([si, tok_i])
        p += len(o1) + len(t["middle"])
        for tok_i in range(p, p + len(o2)):
            slot_positions.append([si, tok_i])
    record = [{"prefix": [pool.sign(t) for t in t["prefix"]],
               "middle": [pool.sign(t) for t in t["middle"]],
               "suffix": [pool.sign(t) for t in t["suffix"]],
               "fillers": [[[pool.sign(x) for x in opt] for opt in slot]
                           for slot in t["fillers"]]}
              for t in templates]
    return segments, record, slot_positions


def gen_true_control(pool, cell, rep):
    rng = random.Random(gen_seed(cell, rep))
    inv_idx = [pool.index[s] for s in pool.inventory]
    rec = {"cell": cell, "rep": rep, "kind": "true",
           "gen_seed": gen_seed(cell, rep), "boundaries": None,
           "lm_window": None, "truth": {}}
    if cell == 1:
        segs, planted, record = gen_isolate(pool, rng)
        rec["segments"] = segs
        rec["truth"] = {"family": "F1", "planted_boundaries": planted,
                        "generator": record}
        return rec
    if cell == 11:
        segs, templates, slot_pos = gen_formula(pool, rng)
        rec["segments"] = segs
        rec["truth"] = {"family": "F4-FRM", "templates": templates,
                        "slot_positions": slot_pos}
        return rec
    if cell == 3:
        # D1: word-final se/si unwritten; window extended until 54
        # survivors (spec.md 5.2/6.2 as filed in the execution record).
        T = len(pool.stream_idx)
        start = rng.randrange(0, T - NTOK + 1)
        while True:
            survivors, true_stream, bounds = [], [], []
            i = start
            deleted = 0
            while len(survivors) < NTOK and i < T:
                j = i
                word_tokens = []
                while True:
                    word_tokens.append(pool.stream_idx[j])
                    if j in pool.word_ends or j == T - 1:
                        break
                    j += 1
                for k, tok in enumerate(word_tokens):
                    if len(survivors) >= NTOK:
                        break
                    true_stream.append(tok)
                    is_final = (k == len(word_tokens) - 1)
                    if is_final and pool.sign(tok) in ("se", "si"):
                        deleted += 1
                    else:
                        survivors.append(tok)
                    if is_final and 1 <= len(survivors) <= NTOK:
                        bounds.append(len(survivors))
                i = j + 1
            if len(survivors) >= NTOK:
                break
            start -= 1
            assert start >= 0, "D1 window construction ran off the pool"
        rec["segments"] = segment(survivors[:NTOK])
        rec["boundaries"] = sorted(set(bounds))
        rec["lm_window"] = [start, len(true_stream)]
        rec["truth"] = {"family": "F2", "convention": "D1",
                        "true_stream": true_stream,
                        "deleted_count": deleted}
        return rec
    if cell == 8:
        m = rng.randint(6, 10)
        T = len(pool.stream_idx)
        start = rng.randrange(0, T - (NTOK - m) + 1)
        while True:
            win = pool.stream_idx[start:start + (NTOK - m)]
            absent = sorted(set(inv_idx) - set(win))
            if len(absent) >= 2:
                break
            start += 1
        nulls = rng.sample(absent, 2)
        stream = list(win)
        for _ in range(m):
            pos = rng.randrange(0, len(stream) + 1)
            stream.insert(pos, rng.choice(nulls))
        rec["segments"] = segment(stream)
        rec["lm_window"] = [start, NTOK - m]
        rec["truth"] = {"family": "F3", "scheme": "NUL",
                        "nulls": [pool.sign(t) for t in nulls], "m": m,
                        "true_tokens": win}
        return rec
    # Remaining cells draw a plain Greek window first.
    if cell == 12:
        start, win, bounds = draw_window(pool, rng)
        iso_segs, _planted, _rec = gen_isolate(pool, rng)
        greek_segs = segment(win)
        labels, segs = [], []
        for si in range(11):
            if rng.random() < 0.5:
                labels.append("isolate")
                segs.append(iso_segs[si])
            else:
                labels.append("greek")
                segs.append(greek_segs[si])
        rec["segments"] = segs
        rec["lm_window"] = [start, NTOK]
        rec["truth"] = {"family": "F4-MIX", "labels": labels,
                        "greek_segments": greek_segs}
        return rec
    start, win, bounds = draw_window(pool, rng)
    plain = segment(win)
    rec["lm_window"] = [start, NTOK]
    if cell == 2:
        rec["segments"] = plain
        rec["boundaries"] = bounds
        rec["truth"] = {"family": "F2", "convention": "ID",
                        "plain_segments": plain}
    elif cell == 4:
        ke, ka = pool.index["ke"], pool.index["ka"]
        enc = [[ka if t == ke else t for t in seg] for seg in plain]
        rec["segments"] = enc
        rec["boundaries"] = bounds
        rec["truth"] = {"family": "F2", "convention": "D2",
                        "plain_segments": plain}
    elif cell == 5:
        enc_list = list(inv_idx)
        rng.shuffle(enc_list)
        pi = {pool.index[s]: enc_list[i]
              for i, s in enumerate(pool.inventory)}
        enc = [[pi[t] for t in seg] for seg in plain]
        rec["segments"] = enc
        rec["truth"] = {"family": "F3", "scheme": "SUB",
                        "pi": {pool.sign(p): pool.sign(c)
                               for p, c in pi.items()},
                        "plain_segments": plain}
    elif cell == 6:
        enc = [list(reversed(seg)) for seg in plain]
        rec["segments"] = enc
        rec["truth"] = {"family": "F3", "scheme": "TRN-A",
                        "plain_segments": plain}
    elif cell == 7:
        sigma = {}
        for L in sorted(set(LV)):
            sigma[L] = rng.sample(range(L), L)
        enc = [[seg[sigma[len(seg)][j]] for j in range(len(seg))]
               for seg in plain]
        rec["segments"] = enc
        rec["truth"] = {"family": "F3", "scheme": "TRN-B",
                        "sigma": {str(L): s for L, s in sigma.items()},
                        "plain_segments": plain}
    elif cell == 9:
        counts = Counter(win)
        first = {}
        for i, t in enumerate(win):
            first.setdefault(t, i)
        top3 = sorted(counts, key=lambda t: (-counts[t], first[t]))[:3]
        absent = sorted(set(inv_idx) - set(win))
        variants = rng.sample(absent, 3)
        split = {p: v for p, v in zip(top3, variants)}
        enc_stream = []
        for t in win:
            if t in split and rng.random() < 0.5:
                enc_stream.append(split[t])
            else:
                enc_stream.append(t)
        rec["segments"] = segment(enc_stream)
        rec["truth"] = {"family": "F3", "scheme": "HOM",
                        "split": {pool.sign(p): pool.sign(v)
                                  for p, v in split.items()},
                        "plain_segments": plain}
    elif cell == 10:
        enc_list = list(inv_idx)
        rng.shuffle(enc_list)
        pi = {pool.index[s]: enc_list[i]
              for i, s in enumerate(pool.inventory)}
        enc = [[pi[t] for t in reversed(seg)] for seg in plain]
        rec["segments"] = enc
        rec["truth"] = {"family": "F3", "scheme": "SUB+TRN",
                        "pi": {pool.sign(p): pool.sign(c)
                               for p, c in pi.items()},
                        "plain_segments": plain}
    elif cell == 13:
        idxs = sorted(rng.sample(range(11), 2))
        segs = [list(seg) for seg in plain]
        for si in idxs:
            L = LV[si]
            if rng.random() < 0.5:
                sign = rng.choice(inv_idx)
                segs[si] = [sign] * L
            else:
                k = rng.randint(2, 3)
                pat = rng.sample(inv_idx, k)
                segs[si] = [pat[i % k] for i in range(L)]
        rec["segments"] = segs
        rec["truth"] = {"family": "F4-NOT", "tally_indices": idxs,
                        "greek_segments": plain}
    else:
        raise ValueError(f"cell {cell}")
    return rec


def gen_fp_control(pool, cell, rep, true_rec):
    """False-positive controls (registration section 5): r=20..29 iid
    pool-unigram corpora, r=30..39 global permutations of the paired true
    replicate's enciphered tokens. Exceptions on the record's face:
    cell 11 replaces the permutation half with unmodified Greek windows;
    cells 12/13 use 20 unmodified Greek windows (their verdicts use the
    symmetric bars of spec.md 6.5)."""
    rng = random.Random(gen_seed(cell, rep))
    rec = {"cell": cell, "rep": rep, "gen_seed": gen_seed(cell, rep),
           "boundaries": None, "lm_window": true_rec["lm_window"],
           "truth": {}}
    if cell in (12, 13) or (cell == 11 and rep >= 30):
        start, win, _b = draw_window(pool, rng)
        rec["kind"] = "fp_greek"
        rec["segments"] = segment(win)
        rec["lm_window"] = [start, NTOK]
        return rec
    if rep < 30:
        toks = [rng.choice(pool.stream_idx) for _ in range(NTOK)]
        rec["kind"] = "fp_iid"
        rec["segments"] = segment(toks)
        return rec
    toks = flatten(true_rec["segments"])
    rng.shuffle(toks)
    rec["kind"] = "fp_perm"
    rec["segments"] = segment(toks)
    return rec


# -------------------------------------------------------------- searches ---

def _score_flat(lm, flat, lengths):
    total = 0.0
    logU, logB = lm.logU, lm.logB
    i = 0
    for L in lengths:
        if L == 0:
            continue
        total += logU[flat[i]]
        prev = flat[i]
        for j in range(i + 1, i + L):
            t = flat[j]
            total += logB[prev][t]
            prev = t
        i += L
    return total


def _unseg(flat, lengths):
    out, i = [], 0
    for L in lengths:
        out.append(list(flat[i:i + L]))
        i += L
    return out


def _anneal(rng, init_fn, propose_fn, eval_fn):
    """Registered budget: 20,000 proposals x 8 restarts, geometric
    temperature schedule T from 2.0 to 0.05 over each restart (spec.md
    5.5). eval_fn(state) -> penalized fit (maximized). Returns
    (best_fit, best_state, proposals_consumed)."""
    best_fit, best_state = None, None
    consumed = 0
    for restart in range(RESTARTS):
        state = init_fn(restart)
        cur = eval_fn(state)
        if best_fit is None or cur > best_fit:
            best_fit, best_state = cur, state
        for p in range(PROPOSALS):
            T = T_START * (T_END / T_START) ** (p / (PROPOSALS - 1))
            new_state = propose_fn(state, rng)
            if new_state is None:
                consumed += 1
                continue
            val = eval_fn(new_state)
            consumed += 1
            d = val - cur
            if d >= 0 or rng.random() < math.exp(d / T):
                state, cur = new_state, val
                if cur > best_fit:
                    best_fit, best_state = cur, state
    return best_fit, best_state, consumed


def _cand(scheme, fit, k, decoded_segments, transform, proposals):
    return {"scheme": scheme, "fit": fit, "k": k,
            "decoded": decoded_segments, "transform": transform,
            "proposals": proposals}


def search_id(segments, lm):
    fit = lm.score_segments(segments)
    return _cand("ID", fit, 0, segments, {}, 0)


def search_trn_a(segments, lm):
    dec = [list(reversed(s)) for s in segments]
    fit = lm.score_segments(dec) - PENALTY_PER_CHOICE * 1
    return _cand("TRN-A", fit, 1, dec, {"reversal": True}, 0)


def search_d2(segments, lm, rng, pool):
    ka, ke = pool.index["ka"], pool.index["ke"]
    flat = flatten(segments)
    lengths = [len(s) for s in segments]
    positions = [i for i, t in enumerate(flat) if t == ka]
    if not positions:
        c = search_id(segments, lm)
        c["scheme"] = "D2"
        return c

    def ev(state):
        dec = list(flat)
        for i in state:
            dec[positions[i]] = ke
        return _score_flat(lm, dec, lengths) - PENALTY_PER_CHOICE * len(state)

    def init(restart):
        if restart == 0:
            return frozenset()
        return frozenset(i for i in range(len(positions))
                         if rng.random() < 0.5)

    def prop(state, rng):
        i = rng.randrange(len(positions))
        s = set(state)
        if i in s:
            s.discard(i)
        else:
            s.add(i)
        return frozenset(s)

    fit, state, used = _anneal(rng, init, prop, ev)
    dec = list(flat)
    for i in state:
        dec[positions[i]] = ke
    return _cand("D2", fit, len(state), _unseg(dec, lengths),
                 {"ke_restored_positions": sorted(positions[i] for i in state)},
                 used)


def search_d1(segments, lm, rng, pool, boundaries):
    flat = flatten(segments)
    lengths = [len(s) for s in segments]
    starts, acc = [], 0
    for L in lengths:
        starts.append(acc)
        acc += L
    se_i, si_i = pool.index["se"], pool.index["si"]
    B = sorted(boundaries)

    def decode(state):
        inserts = {}  # flat boundary -> sign
        for bi, b in enumerate(B):
            if state[bi] == 1:
                inserts[b] = se_i
            elif state[bi] == 2:
                inserts[b] = si_i
        new_flat, new_lengths = [], []
        pos = 0
        for si_, L in enumerate(lengths):
            seg = list(flat[pos:pos + L])
            base = pos
            out = []
            for off, t in enumerate(seg):
                out.append(t)
                b = base + off + 1
                if b in inserts:
                    out.append(inserts[b])
            new_lengths.append(len(out))
            new_flat.extend(out)
            pos += L
        return new_flat, new_lengths

    def ev(state):
        nf, nl = decode(state)
        k = sum(1 for c in state if c)
        return _score_flat(lm, nf, nl) - PENALTY_PER_CHOICE * k

    def init(restart):
        if restart == 0:
            return tuple(0 for _ in B)
        return tuple(rng.choice((0, 1, 2)) for _ in B)

    def prop(state, rng):
        i = rng.randrange(len(B))
        s = list(state)
        s[i] = rng.choice((0, 1, 2))
        return tuple(s)

    fit, state, used = _anneal(rng, init, prop, ev)
    nf, nl = decode(state)
    restored = {str(b): pool.sign(se_i if state[bi] == 1 else si_i)
                for bi, b in enumerate(B) if state[bi]}
    return _cand("D1", fit, sum(1 for c in state if c), _unseg(nf, nl),
                 {"restored_finals": restored}, used)


def _search_sub_like(segments, lm, rng, pool, scheme, with_reversal):
    """Substitution search over a full permutation of the pool inventory
    (spec.md 5.3: F3-SUB is a permutation of the pool inventory; the
    decode state's value set must range over the whole inventory, since
    the plain window's sign set is the permutation image of the cipher
    window's, not the same set). Proposals swap the images of one
    corpus-present sign and one arbitrary inventory sign."""
    flat = flatten(segments)
    lengths = [len(s) for s in segments]
    inv = [pool.index[s] for s in pool.inventory]
    present_pos = [i for i, c in enumerate(inv) if c in set(flat)]

    def decode(dec):
        trans = list(range(pool.n_signs))
        for i, c in enumerate(inv):
            trans[c] = dec[i]
        if with_reversal:
            out = []
            i = 0
            for L in lengths:
                seg = flat[i:i + L]
                out.extend(trans[t] for t in reversed(seg))
                i += L
            return out
        return [trans[t] for t in flat]

    def ev(dec):
        moved = sum(1 for i, c in enumerate(inv) if dec[i] != c)
        k = moved + (1 if with_reversal else 0)
        return _score_flat(lm, decode(dec), lengths) - PENALTY_PER_CHOICE * k

    def init(restart):
        if restart == 0:
            return list(inv)
        d = list(inv)
        rng.shuffle(d)
        return d

    def prop(dec, rng):
        i = rng.choice(present_pos)
        j = rng.randrange(len(inv))
        if i == j:
            return None
        d = list(dec)
        d[i], d[j] = d[j], d[i]
        return d

    fit, dec, used = _anneal(rng, init, prop, ev)
    moved = sum(1 for i, c in enumerate(inv) if dec[i] != c)
    k = moved + (1 if with_reversal else 0)
    pi_dec = {pool.sign(inv[i]): pool.sign(dec[i])
              for i in range(len(inv)) if dec[i] != inv[i]}
    return _cand(scheme, fit, k, _unseg(decode(dec), lengths),
                 {"pi_dec_moved": pi_dec,
                  "reversal": with_reversal}, used)


def search_sub(segments, lm, rng, pool):
    return _search_sub_like(segments, lm, rng, pool, "SUB", False)


def search_sub_trn(segments, lm, rng, pool):
    return _search_sub_like(segments, lm, rng, pool, "SUB+TRN", True)


def search_trn_b(segments, lm, rng, pool):
    flat = flatten(segments)
    lengths = [len(s) for s in segments]
    classes = sorted(set(lengths))
    seg_starts, acc = [], 0
    for L in lengths:
        seg_starts.append(acc)
        acc += L

    def decode(tau):
        out = list(flat)
        for si, L in enumerate(lengths):
            st = seg_starts[si]
            for i in range(L):
                out[st + i] = flat[st + tau[L][i]]
        return out

    def ev(tau):
        k = sum(1 for L in classes for i in range(L) if tau[L][i] != i)
        return _score_flat(lm, decode(tau), lengths) - PENALTY_PER_CHOICE * k

    def init(restart):
        if restart == 0:
            return {L: list(range(L)) for L in classes}
        return {L: rng.sample(range(L), L) for L in classes}

    def prop(tau, rng):
        L = rng.choice(classes)
        if L < 2:
            return None
        i, j = rng.sample(range(L), 2)
        t2 = {k: list(v) for k, v in tau.items()}
        t2[L][i], t2[L][j] = t2[L][j], t2[L][i]
        return t2

    fit, tau, used = _anneal(rng, init, prop, ev)
    k = sum(1 for L in classes for i in range(L) if tau[L][i] != i)
    return _cand("TRN-B", fit, k, _unseg(decode(tau), lengths),
                 {"tau": {str(L): tau[L] for L in classes}}, used)


def search_nul(segments, lm, rng, pool):
    flat = flatten(segments)
    lengths = [len(s) for s in segments]
    inv = [pool.index[s] for s in pool.inventory]

    def decode(pair):
        s = set(pair)
        out, new_lengths = [], []
        i = 0
        for L in lengths:
            kept = [t for t in flat[i:i + L] if t not in s]
            out.extend(kept)
            new_lengths.append(len(kept))
            i += L
        return out, new_lengths

    def ev(pair):
        nf, nl = decode(pair)
        return _score_flat(lm, nf, nl) - PENALTY_PER_CHOICE * 2

    freq = Counter(flat)
    common = [t for t, _ in freq.most_common(2)]

    def init(restart):
        if restart == 0:
            return tuple(sorted(common))
        return tuple(sorted(rng.sample(inv, 2)))

    def prop(pair, rng):
        a, b = pair
        if rng.random() < 0.5:
            a = rng.choice([t for t in inv if t != b])
        else:
            b = rng.choice([t for t in inv if t != a])
        return tuple(sorted((a, b)))

    fit, pair, used = _anneal(rng, init, prop, ev)
    nf, nl = decode(pair)
    return _cand("NUL", fit, 2, _unseg(nf, nl),
                 {"nulls": [pool.sign(t) for t in pair]}, used)


def search_hom(segments, lm, rng, pool):
    flat = flatten(segments)
    lengths = [len(s) for s in segments]
    inv = [pool.index[s] for s in pool.inventory]
    present = sorted(set(flat))

    def ev(state):
        dec = [state.get(t, t) for t in flat]
        return _score_flat(lm, dec, lengths) - PENALTY_PER_CHOICE * len(state)

    def valid(state):
        return (len(state) <= 3 and len(set(state.values())) == len(state)
                and all(v != t for v, t in state.items()))

    def init(restart):
        if restart == 0:
            return {}
        state = {}
        for _ in range(rng.randint(1, 3)):
            v = rng.choice(present)
            t = rng.choice(inv)
            if v not in state and t not in state.values() and v != t:
                state[v] = t
        return state

    def prop(state, rng):
        s = dict(state)
        r = rng.random()
        if r < 0.4 and len(s) < 3:
            v = rng.choice(present)
            t = rng.choice(inv)
            if v not in s and t not in s.values() and v != t:
                s[v] = t
        elif r < 0.7 and s:
            s.pop(rng.choice(list(s)))
        elif s:
            v = rng.choice(list(s))
            t = rng.choice(inv)
            if t not in s.values() and v != t:
                s[v] = t
        return s if valid(s) else state

    fit, state, used = _anneal(rng, init, prop, ev)
    dec = [state.get(t, t) for t in flat]
    return _cand("HOM", fit, len(state), _unseg(dec, lengths),
                 {"merges": {pool.sign(v): pool.sign(t)
                             for v, t in state.items()}}, used)


def run_f2(segments, lm, rng, pool, boundaries):
    """The F2 family search, RNG consumed in the registered order
    ID, D1, D2 (ID is deterministic and consumes nothing). D1 runs only
    where the corpus carries word boundaries (spec.md 5.2)."""
    cands = [search_id(segments, lm)]
    if boundaries:
        cands.append(search_d1(segments, lm, rng, pool, boundaries))
    cands.append(search_d2(segments, lm, rng, pool))
    return cands


def run_f3(segments, lm, rng, pool):
    """The F3 family search, RNG consumed in the registered scheme order
    SUB, TRN-A, TRN-B, NUL, HOM, SUB+TRN (TRN-A is deterministic)."""
    return [search_sub(segments, lm, rng, pool),
            search_trn_a(segments, lm),
            search_trn_b(segments, lm, rng, pool),
            search_nul(segments, lm, rng, pool),
            search_hom(segments, lm, rng, pool),
            search_sub_trn(segments, lm, rng, pool)]


# ------------------------------------------------------- F1 segmentation ---

def _f1_stats(segments, cuts):
    """Returns (penalized DL gain, morphemes per segment). Definition as
    filed in the execution record: L_sign is the corpus's code length
    under its own sign-unigram model (add-0.1); the morpheme model's code
    length is the data code length under a morpheme-unigram model
    (add-0.1) plus a dictionary cost of len(type) * log(V) per type;
    gain = L_sign - L_morph; penalized by 2 nats per morpheme type
    (spec.md 5.4)."""
    signs = [t for seg in segments for t in seg]
    V = len(set(signs))
    N = len(signs)
    sc = Counter(signs)
    L_sign = -sum(c * math.log((c + ALPHA) / (N + ALPHA * V))
                  for c in sc.values())
    morphs, counts = [], Counter()
    for si, seg in enumerate(segments):
        ms, prev = [], 0
        for cut in sorted(cuts[si]) + [len(seg)]:
            ms.append(tuple(seg[prev:cut]))
            prev = cut
        morphs.append(ms)
        counts.update(ms)
    T = sum(counts.values())
    M = len(counts)
    L_data = -sum(c * math.log((c + ALPHA) / (T + ALPHA * M))
                  for c in counts.values())
    L_dict = sum(len(t) * math.log(V) for t in counts)
    gain = L_sign - (L_data + L_dict)
    return gain - PENALTY_PER_CHOICE * M, morphs


def search_f1(segments, rng):
    n_seg = len(segments)
    internals = [[i for i in range(1, len(seg))] for seg in segments]
    total_pos = sum(len(x) for x in internals)

    def ev(cuts):
        return _f1_stats(segments, cuts)[0]

    def init(restart):
        if restart == 0:
            return tuple(frozenset() for _ in range(n_seg))
        return tuple(frozenset(i for i in internals[si]
                               if rng.random() < 0.3)
                     for si in range(n_seg))

    def prop(cuts, rng):
        si = rng.randrange(n_seg)
        if not internals[si]:
            return None
        i = rng.choice(internals[si])
        new = [set(c) for c in cuts]
        if i in new[si]:
            new[si].discard(i)
        else:
            new[si].add(i)
        return tuple(frozenset(c) for c in new)

    fit, cuts, used = _anneal(rng, init, prop, ev)
    _f, morphs = _f1_stats(segments, cuts)
    boundaries = [[si, i] for si in range(n_seg) for i in sorted(cuts[si])]
    endings = sorted({ms[-1] for ms in morphs})
    return {"scheme": "SEG", "fit": fit, "k": None,
            "boundaries": boundaries,
            "segmentation": [[list(m) for m in ms] for ms in morphs],
            "ending_inventory": [list(e) for e in endings],
            "proposals": used}


def boundary_f1(candidate_boundaries, planted_boundaries):
    cand = {tuple(x) for x in candidate_boundaries}
    true = {tuple(x) for x in planted_boundaries}
    if not cand and not true:
        return 1.0
    if not cand or not true:
        return 0.0
    tp = len(cand & true)
    prec = tp / len(cand)
    rec = tp / len(true)
    return 2 * prec * rec / (prec + rec) if (prec + rec) else 0.0


# ------------------------------------------------------------ F4 screens ---

def _derive_template(members):
    """Template derived deterministically from a group of sequences:
    longest common prefix, longest common suffix, and the longest sign
    string occurring as a contiguous substring of every remaining middle
    (the second slot region is what remains). Returns (prefix, middle,
    suffix, slot_positions_per_member)."""
    def lcp(seqs):
        out = []
        for i in range(min(len(s) for s in seqs)):
            if all(s[i] == seqs[0][i] for s in seqs):
                out.append(seqs[0][i])
            else:
                break
        return out

    def lcs_suffix(seqs):
        out = []
        for i in range(1, min(len(s) for s in seqs) + 1):
            if all(s[-i] == seqs[0][-i] for s in seqs):
                out.append(seqs[0][-i])
            else:
                break
        return list(reversed(out))

    prefix = lcp(members)
    suffix = lcs_suffix(members)
    minlen = min(len(s) for s in members)
    while prefix and suffix and len(prefix) + len(suffix) >= minlen:
        suffix = suffix[1:]
    mids = []
    for s in members:
        end = len(s) - len(suffix) if suffix else len(s)
        mids.append(s[len(prefix):end])
    middle = []
    shortest = min(mids, key=len)
    found = None
    for L in range(len(shortest), 0, -1):
        for st in range(0, len(shortest) - L + 1):
            cand = shortest[st:st + L]
            if all(any(mid[j:j + L] == cand
                       for j in range(len(mid) - L + 1)) for mid in mids):
                found = cand
                break
        if found is not None:
            break
    if found:
        middle = found
    slot_pos = []
    for mi, mid in enumerate(mids):
        pos = []
        base = len(prefix)
        if middle:
            j = next(j for j in range(len(mid) - len(middle) + 1)
                     if mid[j:j + len(middle)] == middle)
            pos = list(range(base, base + j)) + \
                list(range(base + j + len(middle), base + len(mid)))
        else:
            pos = list(range(base, base + len(mid)))
        slot_pos.append(pos)
    return prefix, middle, suffix, slot_pos


def _frm_eval(segments, groups):
    """groups: dict seg_idx -> group_id (<= 4 groups). Returns
    (statistic = -ratio, ratio, templates, slot_positions)."""
    signs = [t for seg in segments for t in seg]
    V = len(set(signs))
    N = len(signs)
    sc = Counter(signs)
    logPu = {s: math.log((c + ALPHA) / (N + ALPHA * V))
             for s, c in sc.items()}
    L0 = -sum(c * logPu[s] for s, c in sc.items())
    by_group = {}
    for si, g in groups.items():
        by_group.setdefault(g, []).append(si)
    G = len(by_group)
    L = 0.0
    templates, slot_positions = [], []
    for g, members in sorted(by_group.items()):
        prefix, middle, suffix, slot_pos = _derive_template(
            [segments[si] for si in members])
        L += (len(prefix) + len(middle) + len(suffix)) * math.log(V) \
            + 2 * math.log(V)
        for mi, si in enumerate(members):
            L += math.log(G)
            seg = segments[si]
            for p in slot_pos[mi]:
                L += -logPu[seg[p]]
            for p in slot_pos[mi]:
                slot_positions.append([si, p])
        templates.append({"group": g, "members": members,
                          "prefix": prefix, "middle": middle,
                          "suffix": suffix})
    L += PENALTY_PER_CHOICE * (G + 2 * G)
    ratio = L / L0
    return -ratio, ratio, templates, slot_positions


def search_frm(segments, rng):
    n_seg = len(segments)

    def ev(state):
        return _frm_eval(segments, state)[0]

    def init(restart):
        if restart == 0:
            by_len = {}
            for si, seg in enumerate(segments):
                by_len.setdefault(len(seg), []).append(si)
            groups, gid = {}, 0
            classes = sorted(by_len)
            # merge length classes into at most 4 groups, in order
            buckets = [[] for _ in range(min(4, len(classes)))]
            for i, L in enumerate(classes):
                buckets[i % len(buckets)].extend(by_len[L])
            for gid, bucket in enumerate(buckets):
                for si in bucket:
                    groups[si] = gid
            return groups
        g = rng.randint(1, 4)
        return {si: rng.randrange(g) for si in range(n_seg)}

    def prop(state, rng):
        s = dict(state)
        si = rng.randrange(n_seg)
        cur = set(s.values())
        if rng.random() < 0.15 and len(cur) < 4:
            s[si] = max(cur) + 1
        else:
            s[si] = rng.choice(sorted(cur))
        # renumber compactly
        remap = {g: i for i, g in enumerate(sorted(set(s.values())))}
        return {k: remap[v] for k, v in s.items()}

    fit, state, used = _anneal(rng, init, prop, ev)
    stat, ratio, templates, slot_pos = _frm_eval(segments, state)
    return {"scheme": "FRM", "fit": stat, "ratio": ratio, "k": None,
            "templates": templates, "slot_positions": slot_pos,
            "groups": state, "proposals": used}


def mix_screen(segments, lm, pool):
    """spec.md 5.4: a sequence is attributed Greek iff its Greek-model
    per-token score exceeds its background (pool unigram) per-token score
    by more than 0.5 nats/token. Returns [(attributed_greek, margin)]."""
    counts = Counter(pool.stream_idx)
    N = len(pool.stream_idx)
    V = len(pool.inventory)
    logPu = {s: math.log((c + ALPHA) / (N + ALPHA * V))
             for s, c in counts.items()}
    # Harness repair filed 2026-11-30: a sign absent from the pool stream
    # (an isolate control may use the one pool-unattested syllabary value)
    # takes the add-alpha floor of the same background model instead of
    # raising KeyError.
    log_floor = math.log(ALPHA / (N + ALPHA * V))
    out = []
    for seg in segments:
        g = lm.score_segments([seg])
        b = sum(logPu.get(t, log_floor) for t in seg)
        margin = (g - b) / len(seg)
        out.append((margin > 0.5, margin))
    return out


def not_screen(segments):
    """spec.md 5.4: flag iff some sign occupies >= 0.6 of the tokens and
    the sequence uses <= 3 distinct signs."""
    flags = []
    for si, seg in enumerate(segments):
        c = Counter(seg)
        top = max(c.values()) / len(seg)
        if top >= 0.6 and len(c) <= 3:
            flags.append(si)
    return flags


def levenshtein(a, b):
    """Edit distance (substitution/insertion/deletion) between two token
    lists (DP; lists are <= ~64)."""
    prev = list(range(len(b) + 1))
    for i, x in enumerate(a, 1):
        cur = [i] + [0] * len(b)
        for j, y in enumerate(b, 1):
            cur[j] = min(prev[j] + 1, cur[j - 1] + 1,
                         prev[j - 1] + (0 if x == y else 1))
        prev = cur
    return prev[len(b)]


def _edit_accuracy(dec_flat, true):
    return max(0.0, 1.0 - levenshtein(dec_flat, true) / len(true))


def candidate_accuracy(cand, truth):
    """Decode accuracy of a candidate against a control's truth, per
    spec.md 6.5: positional (fraction of the 54 positions whose decoded
    sign equals the true sign) for the length-preserving schemes against
    a segment-structured truth; for NUL, the fraction of the 54-m true
    tokens recovered after stripping; for D1, the fraction of true tokens
    recovered including restored finals. The length-changing comparisons
    use the filed alignment form 1 - Levenshtein/len(true), under which
    spurious insertions and spurious deletions both cost, and a perfect
    decode scores 1.0."""
    scheme = cand["scheme"]
    dec_flat = flatten(cand["decoded"])
    if scheme == "NUL":
        true = truth.get("true_tokens")
        if true is None:
            true = flatten(truth["plain_segments"])
        return _edit_accuracy(dec_flat, true)
    if "true_stream" in truth:  # D1 cell truth
        return _edit_accuracy(dec_flat, truth["true_stream"])
    if "true_tokens" in truth:  # NUL cell truth, cross-scheme candidate
        # Harness repair filed 2026-11-30: a non-NUL candidate on a NUL
        # control is a length-changing comparison against the control's
        # true token stream and takes the same filed alignment form;
        # without this branch the fallthrough demanded a segment-
        # structured truth the NUL cell does not carry.
        return _edit_accuracy(dec_flat, truth["true_tokens"])
    if scheme == "D1":
        return _edit_accuracy(dec_flat, flatten(truth["plain_segments"]))
    return positional_accuracy(cand["decoded"], truth["plain_segments"])
