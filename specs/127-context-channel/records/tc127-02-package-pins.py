#!/usr/bin/env python3
"""TC-127-02 — object pin and population reproduction for Spec 127.
Payload verdict = exit code.

Reads the objects of record from the custody paths named by
GLOSSA_SPEC097_DIR (inscriptions.jsonl and gold_lexicon.json) and
GLOSSA_JOIN_DIR (texts-full.csv) and checks them against the
section 2 pins, re-deriving the freeze-v2 population and the
40-anchor freeze on the pinned bytes.
"""
import collections, hashlib, json, os, sys

fails = []

def sha256_file(p):
    h = hashlib.sha256()
    with open(p, "rb") as f:
        for chunk in iter(lambda: f.read(1 << 20), b""):
            h.update(chunk)
    return h.hexdigest()

S097 = os.environ.get("GLOSSA_SPEC097_DIR", "")

# Corpus of record at its pin; freeze-v2 population reproduction.
CORPUS = os.path.join(S097, "inscriptions.jsonl") if S097 else ""
if not CORPUS or not os.path.exists(CORPUS):
    fails.append(f"corpus absent: {CORPUS}")
else:
    got = sha256_file(CORPUS)
    if got != "1e91e3a0c52626482bc4015b597df862e7818602dab48a7e870240ab2e567bc4":
        fails.append(f"corpus sha256 {got} != pin")
    rows = [json.loads(l) for l in open(CORPUS, encoding="utf-8")]
    first = {}
    for r in rows:
        t = r.get("text") or ""
        if t.strip() and t not in first:
            first[t] = r
    if len(first) != 368:
        fails.append(f"distinct texts {len(first)} != 368")
    def stratum(k):
        k = k.split(" (")[0]
        return {"funerary": "funerary", "royal or temple": "royal/temple",
                "document": "document", "graffito": "graffito"}.get(k, "other")
    dev, held = {}, {}
    for t, r in first.items():
        (held if int(hashlib.sha256(t.encode()).hexdigest(), 16) % 10 == 0
         else dev)[t] = r
    if (len(dev), len(held)) != (335, 33):
        fails.append(f"partition {len(dev)}/{len(held)} != 335/33")
    want_dev = {"funerary": 223, "royal/temple": 41, "document": 42,
                "graffito": 22, "other": 7}
    got_dev = dict(collections.Counter(stratum(r["kind"]) for r in dev.values()))
    if got_dev != want_dev:
        fails.append(f"dev strata {got_dev} != {want_dev}")
    want_held = {"funerary": 16, "royal/temple": 10, "document": 5, "graffito": 2}
    got_held = dict(collections.Counter(stratum(r["kind"]) for r in held.values()))
    if got_held != want_held:
        fails.append(f"held strata {got_held} != {want_held}")

# Gold lexicon of record at its pin; the freeze rule returning 40.
LEX = os.path.join(S097, "gold_lexicon.json") if S097 else ""
if not LEX or not os.path.exists(LEX):
    fails.append(f"gold lexicon absent: {LEX}")
else:
    got = sha256_file(LEX)
    if got != "1215f194be37d3c03c22638a0710e55f4e5d80bc306b6fbd61b42ea7cc0c4055":
        fails.append(f"gold lexicon sha256 {got} != pin")
    entries = json.load(open(LEX, encoding="utf-8"))
    if isinstance(entries, dict):
        entries = entries.get("entries", [])
    def freeze_rule(e):
        if e.get("confidence") != "certain":
            return False
        for s in e.get("sources", []):
            a, y = s.get("author", ""), s.get("year")
            if "Rilly" in a and y == 2016:
                return True
            if "de Voogt" in a and y == 2012:
                return True
        return False
    anchors = [e["form"] for e in entries if freeze_rule(e)]
    if len(anchors) != 40:
        fails.append(f"freeze rule returns {len(anchors)} anchors != 40")
    want40 = {"abr", "kdi", "ato", "ked", "l-", "mlo", "st", "qo", "wos",
              "sorey", "amni", "amnpte", "apedemk", "qore", "ktke", "pqr",
              "ant", "apote", "pelmos", "ssor", "bedewe", "tolkte", "qoreti",
              "kdite", "ste", "wide", "sem", "mte", "yetmde", "at", "asr",
              "nbr", "mk", "mkdi", "tedḫe", "terike", "tewiseti", "lẖ",
              "mẖe", "kisri"}
    if set(anchors) != want40:
        fails.append(f"anchor set mismatch: {sorted(set(anchors) ^ want40)}")

# Joined corpus of record: texts-full.csv at its pin; 651 keys.
JOIN = os.environ.get("GLOSSA_JOIN_DIR", "")
TF = os.path.join(JOIN, "texts-full.csv") if JOIN else ""
if not TF or not os.path.exists(TF):
    fails.append(f"texts-full.csv absent: {TF}")
else:
    got = sha256_file(TF)
    if got != "b731c7dd4c50725a40f349f356c33505c318dd5dbca66d0f335018aa41577389":
        fails.append(f"texts-full.csv sha256 {got} != pin")
    if os.path.getsize(TF) != 75192:
        fails.append(f"texts-full.csv bytes {os.path.getsize(TF)} != 75192")
    n = sum(1 for _ in open(TF, encoding="utf-8")) - 1
    if n != 651:
        fails.append(f"texts-full.csv keys {n} != 651")

if fails:
    print("TC-127-02 FAIL")
    for f in fails:
        print(" -", f)
    sys.exit(1)
print("TC-127-02 PASS")
