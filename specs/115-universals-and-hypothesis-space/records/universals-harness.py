#!/usr/bin/env python3
"""
Spec 115 Part 1 harness: cognitive-universals constraint layer.
Self-contained, seeded. Computes panel statistics, derives envelopes under the
pre-stated widening rule, checks panel members, and scores constructed violations.

Definitions (all entropies base 2, plug-in/MLE estimators):
  H1   = -sum p(x) log2 p(x)                       (unigram entropy)
  Pairs are adjacent within-sequence pairs only (never across sequences).
  HX   = entropy of first elements of pairs; HY = entropy of second elements.
  HXY  = joint entropy of pairs.
  H(Y|X) = HXY - HX                                (proper conditional entropy)
  I(X;Y) = HY - H(Y|X) = HX + HY - HXY             (proper bigram mutual information)
Bigram statistics use support reduction: top-K types kept (K=50 sign stratum,
K=200 word stratum), every other type mapped to the single symbol OTHER.
"""
import json, math, os, random, re, sys, unicodedata, zipfile
from collections import Counter

BASE = os.path.expanduser("~/.syncyard/worktrees/glossa/s115-drafts/part1")
RAW = os.path.join(BASE, "panel_raw")
CUSTODY = os.path.expanduser("~/.syncyard/worktrees/glossa/glossa-custody")
KOV = os.path.expanduser("~/.syncyard/worktrees/glossa/kovetsky-src/data/inscriptions.jsonl")
SEED = 115001
random.seed(SEED)

SIGN_CAP = 30000
WORD_CAP = 15000
PREFIX_N = 5611  # Indus profile token count (Spec 110 revision record)

# ---------------------------------------------------------------- preparation
def cap_sequences(seqs, cap):
    out, n = [], 0
    for s in seqs:
        if not s:
            continue
        out.append(s)
        n += len(s)
        if n >= cap:
            break
    return out

def strip_gutenberg(text):
    m = re.search(r"\*\*\* START OF.*?\*\*\*\s*", text, re.S)
    if m:
        text = text[m.end():]
    m = re.search(r"\*\*\* END OF.*", text, re.S)
    if m:
        text = text[:m.start()]
    return text

def sentences(text):
    parts = re.split(r"[.!?]+", text)
    return [p for p in (x.strip() for x in parts) if p]

def prep_latin():
    text = open(os.path.join(CUSTODY, "spec107/de-bello-gallico-gutenberg-218.txt"), encoding="utf-8", errors="replace").read()
    text = strip_gutenberg(text)
    word_seqs = []
    for s in sentences(text):
        w = re.findall(r"[A-Za-z]+", s)
        if w:
            word_seqs.append([x.lower() for x in w])
    sign_seqs = [[ch for ch in w] for ws in word_seqs for w in ws]
    return cap_sequences(sign_seqs, SIGN_CAP), cap_sequences(word_seqs, WORD_CAP)

def prep_gutenberg_words(fname):
    text = open(os.path.join(RAW, fname), encoding="utf-8", errors="replace").read()
    text = strip_gutenberg(text)
    seqs = []
    for s in sentences(text):
        w = re.findall(r"[A-Za-zÀ-ÿ]+", s)
        if w:
            seqs.append([x.lower() for x in w])
    return cap_sequences(seqs, WORD_CAP)

def prep_greek():
    import xml.etree.ElementTree as ET
    tree = ET.parse(os.path.join(RAW, "greek_iliad.xml"))
    words = []
    for el in tree.iter():
        if el.tag.endswith("}l") or el.tag == "l":
            if el.text:
                words.extend(el.text.split())
    if len(words) < 1000:  # fallback: all text nodes split
        txt = " ".join(t for t in tree.getroot().itertext())
        words = txt.split()
    sign_seqs = []
    for w in words:
        w = unicodedata.normalize("NFD", w.lower())
        letters = [c for c in w if "α" <= c <= "ω"]
        if letters:
            sign_seqs.append(letters)
    return cap_sequences(sign_seqs, SIGN_CAP)

def prep_hebrew():
    import xml.etree.ElementTree as ET
    final_map = {"ך": "כ", "ם": "מ", "ן": "נ", "ף": "פ", "ץ": "צ"}
    tree = ET.parse(os.path.join(RAW, "hebrew_Gen.xml"))
    sign_seqs = []
    for el in tree.iter():
        if el.tag.endswith("}w"):
            txt = "".join(el.itertext())
            letters = []
            for c in txt:
                if "א" <= c <= "ת" or c in final_map:
                    letters.append(final_map.get(c, c))
            if letters:
                sign_seqs.append(letters)
    return cap_sequences(sign_seqs, SIGN_CAP)

def prep_arabic():
    d = json.load(open(os.path.join(RAW, "arabic_tanzil.json"), encoding="utf-8"))
    verses = []
    for ch in d.values():
        for v in ch:
            verses.append(v["text"])
    sign_seqs = []
    for v in verses:
        for w in v.split():
            w = "".join(c for c in w if not unicodedata.combining(c) and c != "ـ")
            letters = [c for c in w if "ء" <= c <= "ي"]
            if letters:
                sign_seqs.append(letters)
    return cap_sequences(sign_seqs, SIGN_CAP)

def prep_chinese():
    d = json.load(open(os.path.join(RAW, "chinese_lunyu.json"), encoding="utf-8"))
    seqs = []
    for ch in d:
        for p in ch["paragraphs"]:
            for s in re.split(r"[。！？]", p):
                chars = [c for c in s if "一" <= c <= "鿿"]
                if chars:
                    seqs.append(chars)
    if sum(len(s) for s in seqs) < 12000:
        t = json.load(open(os.path.join(RAW, "chinese_tang.json"), encoding="utf-8"))
        for poem in t:
            for line in poem.get("paragraphs", []):
                chars = [c for c in line if "一" <= c <= "鿿"]
                if chars:
                    seqs.append(chars)
    return cap_sequences(seqs, SIGN_CAP)

def prep_japanese_kana():
    z = zipfile.ZipFile(os.path.join(RAW, "japanese1.zip"))
    raw = z.read(z.namelist()[0])
    text = raw.decode("shift_jis", errors="replace")
    text = re.sub(r"《[^》]*》", "", text)
    text = text.replace("｜", "")
    m = re.search(r"-{5,}.*?-{5,}", text, re.S)
    seqs = []
    for s in re.split(r"[。！？]", text):
        kana = [c for c in s if ("ぁ" <= c <= "ん") or ("ァ" <= c <= "ン") or c == "ー"]
        if len(kana) >= 2:
            seqs.append(kana)
    return cap_sequences(seqs, SIGN_CAP)

def prep_meroitic_sign():
    d = json.load(open(os.path.join(CUSTODY, "spec105/meroitic.json"), encoding="utf-8"))
    seqs = []
    for entry in d:
        for line in entry["lines"]:
            for word in line:
                toks = [t for t in word if t != "."]
                if toks:
                    seqs.append(toks)
    return cap_sequences(seqs, SIGN_CAP)

def prep_meroitic_word():
    seqs = []
    for line in open(KOV, encoding="utf-8"):
        row = json.loads(line)
        txt = row.get("open_text") or ""
        words = [w for w in txt.split() if re.fullmatch(r"[A-Za-z]+", w)]
        if words:
            seqs.append(words)
    return cap_sequences(seqs, WORD_CAP)

# ---------------------------------------------------------------- statistics
def ols_slope(xs, ys):
    n = len(xs)
    mx, my = sum(xs) / n, sum(ys) / n
    num = sum((x - mx) * (y - my) for x, y in zip(xs, ys))
    den = sum((x - mx) ** 2 for x in xs)
    return num / den if den else 0.0

def entropy(counter, total):
    return -sum((c / total) * math.log2(c / total) for c in counter.values() if c)

def compute_stats(seqs, topk):
    flat = [t for s in seqs for t in s]
    N = len(flat)
    counts = Counter(flat)
    V = len(counts)
    ranked = counts.most_common()
    freqs = [c for _, c in ranked]
    top1 = freqs[0] / N
    tail50 = sum(c for _, c in ranked[50:]) / N if V > 50 else 0.0
    hapax = sum(1 for c in freqs if c == 1) / V
    # Zipf slope over ranks 1..min(V,100)
    R = min(V, 100)
    alpha = -ols_slope([math.log10(r) for r in range(1, R + 1)],
                       [math.log10(f) for f in freqs[:R]])
    H1 = entropy(counts, N)
    # bigram statistics on top-K support (+OTHER)
    keep = {t for t, _ in ranked[:topk]}
    def red(t):
        return t if t in keep else " OTHER"
    pairs = []
    for s in seqs:
        rs = [red(t) for t in s]
        pairs.extend(zip(rs, rs[1:]))
    npairs = len(pairs)
    cx = Counter(a for a, _ in pairs)
    cy = Counter(b for _, b in pairs)
    cxy = Counter(pairs)
    HX = entropy(cx, npairs)
    HY = entropy(cy, npairs)
    HXY = entropy(cxy, npairs)
    Hcond = HXY - HX
    MI = HY - Hcond
    # Reduced-support unigram entropy: H1 of the same top-K(+OTHER) token stream
    # the bigram statistics use. cond_ratio is defined on this consistent support;
    # dividing by the full-support H1 would mix supports and is not used.
    red_flat = Counter(red(t) for t in flat)
    H1_red = entropy(red_flat, N)
    ratio = Hcond / H1_red if H1_red else 0.0
    # Heaps growth over corpus prefixes (sequence order)
    fr = [1/16, 1/8, 1/4, 1/2, 1.0]
    targets = [max(10, int(N * f)) for f in fr]
    seen, pts, ti, run = set(), [], 0, 0
    for s in seqs:
        for t in s:
            seen.add(t)
            run += 1
            while ti < len(targets) and run >= targets[ti]:
                pts.append((run, len(seen)))
                ti += 1
        if ti >= len(targets):
            break
    beta = ols_slope([math.log10(x) for x, _ in pts], [math.log10(y) for _, y in pts]) if len(pts) >= 3 else 0.0
    # positional confinement: types with count>=3, classes initial/final/medial/single
    pos = {}
    for s in seqs:
        for i, t in enumerate(s):
            if len(s) == 1:
                cls = "single"
            elif i == 0:
                cls = "initial"
            elif i == len(s) - 1:
                cls = "final"
            else:
                cls = "medial"
            pos.setdefault(t, set()).add(cls)
    elig = [t for t, c in counts.items() if c >= 3]
    confined = sum(1 for t in elig if len(pos[t]) == 1)
    pos_conf = confined / len(elig) if elig else 0.0
    dup = 1 - len({tuple(s) for s in seqs}) / len(seqs)
    return {
        "n_seq": len(seqs), "N": N, "V": V, "mean_len": round(N / len(seqs), 3),
        "top1_share": round(top1, 4), "tail50_mass": round(tail50, 4),
        "hapax_share": round(hapax, 4), "ttr": round(V / N, 4),
        "zipf_alpha": round(alpha, 4), "H1_bits": round(H1, 4),
        "H1_reduced_bits": round(H1_red, 4),
        "Hcond_bits": round(Hcond, 4), "cond_ratio": round(ratio, 4),
        "MI_bits": round(MI, 4), "heaps_beta": round(beta, 4),
        "pos_confined_share": round(pos_conf, 4), "dup_rate": round(dup, 4),
    }

def prefix_stats(seqs, topk, target):
    out, n = [], 0
    for s in seqs:
        out.append(s)
        n += len(s)
        if n >= target:
            break
    return compute_stats(out, topk)

# ---------------------------------------------------------------- envelopes
# Widening rule W (fixed before any program corpus was scored; violations are
# synthetic constructions, not program corpora):
#  proportions in [0,1]      : [min-0.05, max+0.05] clipped to [0,1]
#  V (count)                 : [floor(min/1.5), ceil(max*1.5)]
#  H1 (bits)                 : [min-0.75, max+0.75]
#  MI (bits)                 : [min*0.5, max*1.5]
#  exponents (zipf, heaps)   : [min-0.20, max+0.20]
#  cond_ratio (a proportion) : [min-0.05, max+0.05]
PROP = ["top1_share", "tail50_mass", "hapax_share", "ttr", "pos_confined_share", "dup_rate", "cond_ratio"]
def derive_bounds(rows):
    b = {}
    keys = ["V", "top1_share", "tail50_mass", "hapax_share", "ttr", "zipf_alpha",
            "H1_bits", "MI_bits", "cond_ratio", "heaps_beta", "pos_confined_share", "dup_rate"]
    for k in keys:
        vals = [r[k] for r in rows]
        lo, hi = min(vals), max(vals)
        if k == "V":
            b[k] = [int(lo // 1.5), math.ceil(hi * 1.5)]
        elif k in PROP:
            b[k] = [round(max(0.0, lo - 0.05), 4), round(min(1.0, hi + 0.05), 4)]
        elif k == "H1_bits":
            b[k] = [round(lo - 0.75, 4), round(hi + 0.75, 4)]
        elif k == "MI_bits":
            b[k] = [round(lo * 0.5, 4), round(hi * 1.5, 4)]
        else:
            b[k] = [round(lo - 0.20, 4), round(hi + 0.20, 4)]
    return b

def check(row, bounds):
    out = {}
    for k, (lo, hi) in bounds.items():
        out[k] = bool(lo <= row[k] <= hi)
    return out

# ---------------------------------------------------------------- violations
def indus_lengths():
    d = json.load(open(os.path.join(CUSTODY, "spec105/indus-derivation.json"), encoding="utf-8"))
    lens = []
    for entry in d:
        for line in entry["lines"]:
            for seq in line:
                lens.append(len(seq))
    return lens

def viol_uniform(lens):
    signs = [f"S{i:02d}" for i in range(40)]
    return [[random.choice(signs) for _ in range(L)] for L in lens]

def viol_logography(lens):
    text = open(os.path.join(RAW, "english_frankenstein.txt"), encoding="utf-8", errors="replace").read()
    text = strip_gutenberg(text)
    words = re.findall(r"[A-Za-z]+", text.lower())
    mapping, stream = {}, []
    for w in words:
        mapping.setdefault(w, f"W{len(mapping):04d}")
        stream.append(mapping[w])
    out, i = [], 0
    for L in lens:
        out.append(stream[i:i + L])
        i += L
    return out

def viol_shuffled(seqs):
    out = []
    for s in seqs:
        s2 = list(s)
        random.shuffle(s2)
        out.append(s2)
    return out

def viol_overlarge(lens):
    signs = [f"X{i:04d}" for i in range(2000)]
    return [[random.choice(signs) for _ in range(L)] for L in lens]

def viol_twosign(lens):
    return [[random.choice(["A", "B"]) for _ in range(L)] for L in lens]

# ---------------------------------------------------------------- main
def main():
    latin_sign, latin_word = prep_latin()
    panel = [
        ("latin-sign", "sign", latin_sign, 50),
        ("greek-sign", "sign", prep_greek(), 50),
        ("hebrew-sign", "sign", prep_hebrew(), 50),
        ("arabic-sign", "sign", prep_arabic(), 50),
        ("japanese-kana-sign", "sign", prep_japanese_kana(), 50),
        ("chinese-char-sign", "sign", prep_chinese(), 50),
        ("meroitic-sign", "sign", prep_meroitic_sign(), 50),
        ("latin-word", "word", latin_word, 200),
        ("english-word", "word", prep_gutenberg_words("english_frankenstein.txt"), 200),
        ("german-word", "word", prep_gutenberg_words("german.txt"), 200),
        ("meroitic-word", "word", prep_meroitic_word(), 200),
    ]
    result = {"seed": SEED, "panel": {}, "panel_prefix5611": {}, "bounds": {}, "panel_check": {},
              "panel_prefix_check": {}, "violations": {}, "violation_check": {}}
    by_stratum = {"sign": [], "word": []}
    raw = {}
    for name, stratum, seqs, topk in panel:
        st = compute_stats(seqs, topk)
        result["panel"][name] = st
        by_stratum[stratum].append(st)
        raw[name] = seqs
        result["panel_prefix5611"][name] = prefix_stats(seqs, topk, PREFIX_N)
        by_stratum[stratum].append(result["panel_prefix5611"][name])
        print(name, st, flush=True)
    # Bounds derive from the union of full-size and 5,611-token prefix panel values.
    for stratum in ("sign", "word"):
        result["bounds"][stratum] = derive_bounds(by_stratum[stratum])
    for name, stratum, seqs, topk in panel:
        result["panel_check"][name] = check(result["panel"][name], result["bounds"][stratum])
        result["panel_prefix_check"][name] = check(result["panel_prefix5611"][name], result["bounds"][stratum])
    lens = indus_lengths()
    print("indus lengths: n=", len(lens), "tokens=", sum(lens), flush=True)
    viols = [
        ("viol-uniform-random", viol_uniform(lens)),
        ("viol-logography-one-sign-per-word", viol_logography(lens)),
        ("viol-bigram-shuffled-latin", viol_shuffled(raw["latin-sign"])),
        ("viol-overlarge-inventory", viol_overlarge(lens)),
        ("viol-two-sign", viol_twosign(lens)),
    ]
    for name, seqs in viols:
        st = compute_stats(seqs, 50)
        result["violations"][name] = st
        result["violation_check"][name] = check(st, result["bounds"]["sign"])
        print(name, st, flush=True)
    with open(os.path.join(BASE, "validation-output.json"), "w") as f:
        json.dump(result, f, indent=1, ensure_ascii=False)
    print("WROTE validation-output.json")

if __name__ == "__main__":
    main()
