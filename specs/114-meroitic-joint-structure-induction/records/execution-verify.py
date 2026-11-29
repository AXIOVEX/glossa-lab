#!/usr/bin/env python3
"""Spec 114 - independent verifier for the preflight (TC-114-05).

Recomputes every verdict figure of records/preflight-output.json
from the pinned corpus with independent implementations of the
scoring rules, sharing no code with records/execution-harness.py
beyond the corpus pins. Agreement is reported figure by figure;
any disagreement fails the check.

Usage: execution-verify.py <preflight-output.json>
Exit 0 iff every recomputed figure agrees.
"""

import hashlib
import json
import math
import re
import sys
from fractions import Fraction

KOVETSKY_DIR = "/home/tpierson/.syncyard/worktrees/glossa/kovetsky-src"
OTTEN_FILE = ("/home/tpierson/.syncyard/worktrees/glossa/glossa-custody/"
              "spec097/otten-corpus/Data/mero-corpus.txt")
INSCRIPTIONS_SHA256 = ("1e91e3a0c52626482bc4015b597df862e7818602dab48a7e8702"
                       "40ab2e567bc4")
GOLD_MORPH_SHA256 = ("c5dc8f3479e81a270a3ee68a9f602c125dcc1211c5fa8b1f8091"
                     "e56b4bf8a5b8")
MERO_SHA256 = ("b7f3350c2f2118a8223854462a8e881c424cba6b26c01ebfb676efa92ea2"
               "53ce")
TEMPLATE_ORDER = ["invocation", "presentation", "filiation1",
                  "filiation2", "offering", "closing"]


def sha(b):
    return hashlib.sha256(b).hexdigest()


def sha_file(p):
    with open(p, "rb") as fh:
        return sha(fh.read())


def held_out(key):
    return int(sha(key.encode()), 16) % 10 == 0


def toks(text):
    return [t for t in re.split(r"[\s.]+", text) if t and t.isalpha()]


def load():
    assert sha_file(KOVETSKY_DIR + "/data/inscriptions.jsonl") == \
        INSCRIPTIONS_SHA256
    assert sha_file(OTTEN_FILE) == MERO_SHA256
    assert sha_file(KOVETSKY_DIR + "/data/gold_morphology.json") == \
        GOLD_MORPH_SHA256
    rows = [json.loads(l)
            for l in open(KOVETSKY_DIR + "/data/inscriptions.jsonl")]
    texts = {}
    for r in rows:
        if r.get("text") and r["text"] not in texts:
            texts[r["text"]] = r["kind"]
    dev = {t: k for t, k in texts.items() if not held_out(t)}
    kov_forms = set()
    for t in dev:
        kov_forms.update(toks(t))
    ott_lines = sorted(set(
        l for l in open(OTTEN_FILE).read().splitlines()
        if not held_out(l)))
    ott_forms = set()
    for l in ott_lines:
        ott_forms.update(toks(l))
    fun = []
    for t, kind in sorted(dev.items()):
        if kind == "funerary":
            tt = toks(t)
            if len(tt) >= 4:
                fun.append(tt)
    return kov_forms, ott_forms, fun


def gold_strings(stream):
    entries = json.load(open(KOVETSKY_DIR + "/data/gold_morphology.json"))
    out = set()
    for e in entries:
        if e["form"].startswith("-") and e.get("corpus_form"):
            for s in [e["corpus_form"]] + list(e.get("corpus_variants")
                                               or []):
                out.add(s if stream == "otten" else s.replace("E", "o"))
    return out


def independent_boundaries(stream, form, suffixes_sorted):
    """The ground-truth boundary rule, restated: the longest gold
    suffix leaving a stem of length >= 3 contributes its onset;
    each filiation string found at position >= 2 contributes its
    position; a theonym stem + 'i' contributes len-1."""
    bounds = set()
    for s in suffixes_sorted:
        if form.endswith(s) and len(form) - len(s) >= 3:
            bounds.add(len(form) - len(s))
            break
    for f in ("tedxe", "tdxe", "terike", "yerike"):
        p = form.find(f)
        if p >= 2:
            bounds.add(p)
    stems = {"otten": ("wES", "SErey", "aSErey"),
             "kovetsky": ("woS", "Sorey", "aSorey")}[stream]
    if any(form == st + "i" for st in stems):
        bounds.add(len(form) - 1)
    return sorted(bounds)


def f1(pred, gold):
    p, g = set(pred), set(gold)
    if not p and not g:
        return Fraction(1)
    if not p or not g:
        return Fraction(0)
    tp = len(p & g)
    return Fraction(2 * tp, len(p) + len(g))


def median(vals):
    vals = sorted(vals)
    m = len(vals)
    return vals[m // 2] if m % 2 else (vals[m // 2 - 1] + vals[m // 2]) / 2


def independent_label(toks_):
    """The Class B label rule, restated."""
    def find(pred, lo=0):
        for i in range(lo, len(toks_)):
            if pred(toks_[i]):
                return i
        return None

    wos = find(lambda t: t == "woSi")
    sor = find(lambda t: t in ("Soreyi", "aSoreyi"))
    if wos is None or sor is None or wos > 3 or sor > 4 or wos > sor:
        return None
    f1i = find(lambda t: "tedxe" in t or "tdxe" in t, sor + 1)
    f2i = find(lambda t: "terike" in t or "yerike" in t, sor + 1)
    if f1i is None and f2i is None:
        return None
    off = find(lambda t: t == "ato" or (t.startswith("ato")
                                        and len(t) <= 7), sor + 1)
    present = {"invocation"}
    anchors = [i for i in (f1i, f2i, off) if i is not None]
    if min(anchors) > sor + 1:
        present.add("presentation")
    if f1i is not None:
        present.add("filiation1")
    if f2i is not None:
        present.add("filiation2")
    if off is not None:
        present.add("offering")
    if max(anchors) < len(toks_) - 1:
        present.add("closing")
    return present


def distinct(path):
    out = []
    for r in path:
        if r != "FILLER" and r not in out:
            out.append(r)
    return out


def main():
    pf = json.load(open(sys.argv[1]))
    kov_forms, ott_forms, fun = load()
    checks = []

    def check(name, mine, filed):
        ok = mine == filed
        checks.append((name, ok, mine, filed))
        return ok

    # ---- P-1: boundaries from the filed top-1 spans, scored
    # against independently extracted ground truth
    sfx = {st: sorted(gold_strings(st), key=lambda s: (-len(s), s))
           for st in ("kovetsky", "otten")}
    f1s = []
    agree_forms = 0
    filed_spans = pf["P-1"]["per_form_top1_spans"]
    for key, spans in filed_spans.items():
        stream, form = key.split(":", 1)
        gold = independent_boundaries(stream, form, sfx[stream])
        pred = []
        acc = 0
        for sub, role in spans[:-1]:
            acc += len(sub)
            pred.append(acc)
        mine = f1(pred, gold)
        f1s.append(mine)
        if str(mine) == pf["P-1"]["per_form_f1"][key]:
            agree_forms += 1
    check("P-1 forms scored", len(f1s), pf["P-1"]["n_forms"])
    check("P-1 per-form F1 agreements", agree_forms, len(f1s))
    check("P-1 median F1", str(median(f1s)), pf["P-1"]["median_f1"])
    check("P-1 pass", median(f1s) >= Fraction(4, 5), pf["P-1"]["pass"])

    # ---- P-2: labels and sequences from the filed paths
    labels = {}
    for toks_ in fun:
        lab = independent_label(toks_)
        if lab is not None:
            labels[sha(" ".join(toks_).encode())] = lab
    check("P-2 labeled texts", len(labels), pf["P-2"]["labeled_texts"])
    matches = 0
    for rec in pf["P-2"]["per_text"]:
        lab = labels[rec["text_sha256"]]
        want = [s for s in TEMPLATE_ORDER if s in lab]
        if distinct(rec["path"]) == want:
            matches += 1
    rate = Fraction(matches, len(labels)) if labels else Fraction(0)
    check("P-2 sequence matches", matches, pf["P-2"]["sequence_matches"])
    check("P-2 match rate", str(rate), pf["P-2"]["match_rate"])
    ent = {}
    for s, c in pf["P-2"]["slot_type_counts"].items():
        tot = sum(c.values())
        if tot:
            ent[s] = -sum((v / tot) * math.log2(v / tot)
                          for v in c.values())
    check("P-2 slot entropies agree",
          all(abs(ent[s] - pf["P-2"]["slot_entropy"][s]) < 1e-12
              for s in ent), True)
    name_max = bool(ent) and max(ent, key=lambda s: ent[s]) == \
        "presentation"
    check("P-2 name-slot max", name_max,
          pf["P-2"]["name_slot_is_max_entropy"])
    check("P-2 pass", bool(rate >= Fraction(9, 10) and name_max),
          pf["P-2"]["pass"])
    slot_ratio = (Fraction(pf["P-2"]["shuffle_yield"],
                           pf["P-2"]["yield"])
                  if pf["P-2"]["yield"] else None)
    check("P-3 slot-yield ratio", str(slot_ratio),
          pf["P-3"]["slot_yield_ratio"])

    # ---- P-3: precision against the independently built gold union
    gold = gold_strings("otten") | gold_strings("kovetsky")
    check("P-3 gold set size", len(gold), pf["P-3"]["gold_suffix_strings"])
    props = set(pf["P-3"]["proposal_set"])
    hits = props & gold
    prec = Fraction(len(hits), len(props)) if props else Fraction(0)
    check("P-3 proposal hits", len(hits), pf["P-3"]["proposal_hits"])
    check("P-3 precision", str(prec), pf["P-3"]["precision"])
    prop_ratio = Fraction(pf["P-3"]["shuffle_proposal_count"],
                          len(props)) if props else None
    check("P-3 shuffle proposal ratio", str(prop_ratio),
          pf["P-3"]["shuffle_proposal_ratio"])
    check("P-3 pass",
          bool(prec >= Fraction(4, 5)
               and prop_ratio is not None
               and prop_ratio <= Fraction(1, 5)
               and slot_ratio is not None
               and slot_ratio <= Fraction(1, 5)),
          pf["P-3"]["pass"])
    check("pass in full",
          bool(pf["P-1"]["pass"] and pf["P-2"]["pass"]
               and pf["P-3"]["pass"]),
          pf["pass_in_full"])

    bad = 0
    for name, ok, mine, filed in checks:
        print("%-34s %s  mine=%s filed=%s"
              % (name, "AGREE" if ok else "DISAGREE", mine, filed))
        bad += not ok
    print("CHECKS: %d/%d agree" % (len(checks) - bad, len(checks)))
    sys.exit(1 if bad else 0)


if __name__ == "__main__":
    main()
