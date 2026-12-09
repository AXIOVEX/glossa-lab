#!/usr/bin/env python3
"""Spec 127 execution — Meroitic Context Channel.

Executes the study exactly as registered in
specs/127-context-channel/spec.md, on tower-compute, against the
pinned custody objects. Deterministic throughout: no randomness
outside the two registered permutation streams
(random.Random(12701) for the preflight null,
random.Random(12702) for the scoring null).

Population: the freeze-v2 population of the pinned corpus of
record — the `text` field deduplicated exactly (368 distinct
texts), held out iff SHA-256(text) mod 10 == 0 (33), development
335. Context record per distinct text: its first-occurrence row.

Order of operations (the circularity guard is structural):
  1. Pin and population checks (KC-1) before anything is built.
  2. Context vectors built for the 335 development texts only.
  3. Internal split SHA-256(text) mod 2 (fit 157 / score 178).
  4. Preflight profiles fitted on the fit subset, frozen (hash
     filed), predictions made over the score subset, TH-1 read.
  5. Only past the preflight: attestation, expected field
     profiles fitted on the fit subset and frozen (hash filed)
     BEFORE any score-subset anchor profile is computed, anchor
     profiles, match matrix, ranked sets with margins, TH-4 read.

Usage: execution-2026-12-07.py [OUTDIR]
Writes execution-results-2026-12-07.json into OUTDIR (default: the
directory of this script).
"""
import collections, hashlib, json, math, os, random, re, sys, unicodedata

GLOSSA = "/home/tpierson/.syncyard/worktrees/glossa"
SPEC097 = f"{GLOSSA}/glossa-custody/spec097/meroitic-kovetsky-src/data"
FULLJOIN = f"{GLOSSA}/corpus-join-2026-12-04/work/fulljoin"
OUTDIR = sys.argv[1] if len(sys.argv) > 1 else os.path.dirname(os.path.abspath(__file__))

PIN_CORPUS = "1e91e3a0c52626482bc4015b597df862e7818602dab48a7e870240ab2e567bc4"
PIN_LEXICON = "1215f194be37d3c03c22638a0710e55f4e5d80bc306b6fbd61b42ea7cc0c4055"
PIN_JOIN = "b731c7dd4c50725a40f349f356c33505c318dd5dbca66d0f335018aa41577389"

def log(m):
    print(m, flush=True)

def sha256_file(p):
    h = hashlib.sha256()
    with open(p, "rb") as f:
        for chunk in iter(lambda: f.read(1 << 20), b""):
            h.update(chunk)
    return h.hexdigest()

def canon(o):
    return json.dumps(o, sort_keys=True, ensure_ascii=False, separators=(",", ":"))

# ---------------------------------------------------------------- pins (KC-1)
for path, pin in [(f"{SPEC097}/inscriptions.jsonl", PIN_CORPUS),
                  (f"{SPEC097}/gold_lexicon.json", PIN_LEXICON),
                  (f"{FULLJOIN}/texts-full.csv", PIN_JOIN)]:
    got = sha256_file(path)
    assert got == pin, f"KC-1 pin mismatch: {path}: {got} != {pin}"
log("[pins] all three objects of record match their section 2 pins")

insc = [json.loads(l) for l in open(f"{SPEC097}/inscriptions.jsonl", encoding="utf-8")]
lexicon = json.load(open(f"{SPEC097}/gold_lexicon.json", encoding="utf-8"))
entries = lexicon["entries"] if isinstance(lexicon, dict) else lexicon
by_form = {e["form"]: e for e in entries}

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

SPEC40 = ["abr", "kdi", "ato", "ked", "l-", "mlo", "st", "qo",
          "wos", "sorey", "amni", "amnpte", "apedemk",
          "qore", "ktke", "pqr", "ant", "apote", "pelmos", "ssor",
          "bedewe", "tolkte", "qoreti",
          "kdite", "ste", "wide", "sem", "mte", "yetmde",
          "at", "asr", "nbr", "mk", "mkdi", "tedḫe", "terike",
          "tewiseti", "lẖ", "mẖe", "kisri"]
ANCHORS = [e["form"] for e in entries if freeze_rule(e)]
assert sorted(ANCHORS) == sorted(SPEC40), "KC-1: freeze rule does not reproduce the 40 anchors"
ANCHORS = SPEC40
FREEZE_CLASSES = {
    "basic": ["abr", "kdi", "ato", "ked", "l-", "mlo", "st", "qo"],
    "gods": ["wos", "sorey", "amni", "amnpte", "apedemk"],
    "titles": ["qore", "ktke", "pqr", "ant", "apote", "pelmos", "ssor"],
    "places": ["bedewe", "tolkte", "qoreti"],
    "kinship": ["kdite", "ste", "wide", "sem", "mte", "yetmde"],
    "cultural/other": ["at", "asr", "nbr", "mk", "mkdi", "tedḫe", "terike",
                       "tewiseti", "lẖ", "mẖe", "kisri"],
}
FIELD = {a: c for c, aa in FREEZE_CLASSES.items() for a in aa}
FIELDS = ["basic", "gods", "titles", "places", "kinship", "cultural/other"]
log("[freeze] freeze rule over the pinned lexicon reproduces exactly the 40 anchors")

# ---------------------------------------------------------------- population
first = {}
for r in insc:
    t = r.get("text") or ""
    if t.strip() and t not in first:
        first[t] = r
assert len(first) == 368, f"KC-1: distinct texts {len(first)} != 368"

def stratum_of(kind):
    k = kind.split(" (")[0]
    return {"funerary": "funerary", "royal or temple": "royal/temple",
            "document": "document", "graffito": "graffito"}.get(k, "other")

dev, held = {}, {}
for t, r in first.items():
    (held if int(hashlib.sha256(t.encode()).hexdigest(), 16) % 10 == 0 else dev)[t] = r
assert (len(dev), len(held)) == (335, 33), f"KC-1: partition {len(dev)}/{len(held)} != 335/33"
want_dev = {"funerary": 223, "royal/temple": 41, "document": 42, "graffito": 22, "other": 7}
got_dev = dict(collections.Counter(stratum_of(r["kind"]) for r in dev.values()))
assert got_dev == want_dev, f"KC-1: dev strata {got_dev} != {want_dev}"
log("[population] freeze-v2 population reproduced: 368 distinct, 335 development / 33 held out, strata as registered")

# ---------------------------------------------------------------- vectors (spec.md section 3)
CARRIER_NORM = {"ostrac": "ostracon", "graffit": "graffito", "papyr": "papyrus",
                "stele": "stela", "table of offerings": "offering table"}
CARRIERS = {"ostracon", "altar", "stela", "graffito", "offering table", "wall",
            "obelisk", "label", "rock", "column", "gateway", "statue", "amphora",
            "pylon", "lintel", "ram", "tomb", "grave", "cartouche", "bowl",
            "bark", "pyramid", "relief", "jar"}

def find_context(site):
    s = (site or "").lower()
    if "temple" in s or "birth-house" in s:
        return "temple precinct"
    if any(k in s for k in ("cemetery", "tomb", "grave", "pyramid", "pyr.")):
        return "burial ground"
    if not s.strip():
        return "unstated"
    return "other named site"

def object_type(kind_by):
    m = re.match(r'the object is described as "([^"]+)"', kind_by or "")
    if not m:
        return "unstated"
    v = CARRIER_NORM.get(m.group(1), m.group(1))
    return v if v in CARRIERS else "unstated"

def material(kind_by):
    return "wood" if (kind_by or "").strip() == 'the object is described as "wooden"' else "not stated"

TEXTS = {}  # text -> record
for t, r in dev.items():
    h = int(hashlib.sha256(t.encode()).hexdigest(), 16)
    TEXTS[t] = {
        "rem_id": r["id"],
        "site": r.get("site") or "",
        "stratum": stratum_of(r["kind"]),
        "fcc": find_context(r.get("site")),
        "obj": object_type(r.get("kind_by")),
        "mat": material(r.get("kind_by")),
        "subset": "fit" if h % 2 == 0 else "score",
    }
fit_texts = [t for t, v in TEXTS.items() if v["subset"] == "fit"]
score_texts = [t for t, v in TEXTS.items() if v["subset"] == "score"]
assert (len(fit_texts), len(score_texts)) == (157, 178), \
    f"split {len(fit_texts)}/{len(score_texts)} != 157/178"
log(f"[vectors] 335 context vectors built; split fit {len(fit_texts)} / score {len(score_texts)}")

FAMS_ALL = ["stratum", "fcc", "obj", "mat"]
FAMS_PRE = ["fcc", "obj", "mat"]
VALUE_SETS = {f: sorted({v[f] for v in TEXTS.values()}) for f in FAMS_ALL}

def counts(rows, fams):
    return {f: {v: sum(1 for r in rows if r[f] == v) for v in VALUE_SETS[f]} for f in fams}

def smoothed(counts_f, f):
    n = sum(counts_f.values())
    k = len(VALUE_SETS[f])
    return {v: (counts_f[v] + 1) / (n + k) for v in VALUE_SETS[f]}

# ---------------------------------------------------------------- preflight (section 4)
CLASSES = ["funerary", "royal/temple", "document", "graffito"]
class_dev_counts = {c: sum(1 for v in TEXTS.values() if v["stratum"] == c) for c in CLASSES}
assert all(class_dev_counts[c] >= 20 for c in CLASSES), class_dev_counts
pre_fit = {c: counts([TEXTS[t] for t in fit_texts if TEXTS[t]["stratum"] == c], FAMS_PRE)
           for c in CLASSES}
pre_fit_hash = hashlib.sha256(canon(pre_fit).encode()).hexdigest()
log(f"[preflight] class profiles fitted on the fit subset and frozen: sha256 {pre_fit_hash}")

def predict(v):
    best, best_ll = None, None
    for c in CLASSES:
        ll = 0.0
        for f in FAMS_PRE:
            dist = smoothed(pre_fit[c][f], f)
            ll += math.log(dist[v[f]])
        if best_ll is None or ll > best_ll:
            best, best_ll = c, ll
    return best

pre_score = [t for t in score_texts if TEXTS[t]["stratum"] in CLASSES]
predictions = {t: predict(TEXTS[t]) for t in pre_score}
labels = [TEXTS[t]["stratum"] for t in pre_score]
pred_list = [predictions[t] for t in pre_score]
acc = sum(1 for p, l in zip(pred_list, labels) if p == l) / len(labels)
majority = max(collections.Counter(labels).values()) / len(labels)
rng = random.Random(12701)
null_acc = []
for _ in range(999):
    perm = labels[:]
    rng.shuffle(perm)
    null_acc.append(sum(1 for p, l in zip(pred_list, perm) if p == l) / len(labels))
null_acc_sorted = sorted(null_acc)
null_mean = sum(null_acc) / len(null_acc)
null_p99 = null_acc_sorted[int(0.99 * 999)]
preflight_pass = (acc > null_p99) and (acc - null_mean >= 0.05)
log(f"[preflight] n={len(labels)} accuracy={acc:.4f} majority={majority:.4f} "
    f"null mean={null_mean:.4f} p99={null_p99:.4f} delta={acc - null_mean:.4f} "
    f"-> {'PASS' if preflight_pass else 'FAIL'} (TH-1)")

RESULT = {
    "spec": "127-context-channel",
    "execution": "execution-2026-12-07.py",
    "pins": {"inscriptions.jsonl": PIN_CORPUS, "gold_lexicon.json": PIN_LEXICON,
             "texts-full.csv": PIN_JOIN},
    "population": {"distinct_texts": 368, "development": 335, "held_out": 33,
                   "dev_strata": got_dev, "fit": len(fit_texts), "score": len(score_texts)},
    "vectors": {TEXTS[t]["rem_id"]: {"site": TEXTS[t]["site"], "stratum": TEXTS[t]["stratum"],
                                     "fcc": TEXTS[t]["fcc"], "obj": TEXTS[t]["obj"],
                                     "mat": TEXTS[t]["mat"], "subset": TEXTS[t]["subset"]}
                for t in sorted(TEXTS, key=lambda t: TEXTS[t]["rem_id"])},
    "preflight": {
        "classes": CLASSES,
        "class_dev_counts": class_dev_counts,
        "excluded_stratum": {"other": got_dev["other"],
                             "cause": "below the TH-2 class floor of 20 development texts"},
        "feature_families": FAMS_PRE,
        "fitted_profiles_sha256": pre_fit_hash,
        "fitted_profiles": pre_fit,
        "score_population": len(pre_score),
        "predictions": {TEXTS[t]["rem_id"]: predictions[t] for t in pre_score},
        "accuracy": acc,
        "majority_baseline": majority,
        "null": {"B": 999, "seed": 12701, "mean": null_mean, "p99": null_p99},
        "delta_over_null_mean": acc - null_mean,
        "verdict": "PASS" if preflight_pass else "FAIL",
        "bar": "TH-1: accuracy > null p99 AND accuracy - null mean >= 0.05",
    },
}

# ---------------------------------------------------------------- scoring (section 5)
if preflight_pass:
    FOLD = {"ḫ": "h", "ḥ": "h", "ṭ": "t", "ṯ": "t", "š": "s", "-": ""}
    def fold(tok):
        tok = unicodedata.normalize("NFD", tok.lower())
        tok = "".join(c for c in tok if not unicodedata.combining(c))
        return "".join(FOLD.get(c, c) for c in tok)

    LEX_PREFIX = {}
    for e in entries:
        for f in [e["form"]] + list(e.get("variants") or []):
            ff = fold(f)
            if ff:
                LEX_PREFIX.setdefault(ff, set()).add(e["form"])
    PREFIX_FORMS = sorted(LEX_PREFIX, key=len, reverse=True)

    def attest(text):
        out = set()
        for tok in re.split(r"[\s.]+", text):
            if not tok:
                continue
            ft = fold(tok)
            if not ft:
                continue
            for pf in PREFIX_FORMS:
                if ft.startswith(pf):
                    out |= LEX_PREFIX[pf]
                    break
        return out

    decidable = {}
    for a in ANCHORS:
        forms = [a] + list(by_form[a].get("variants") or [])
        decidable[a] = min(len(fold(f)) for f in forms) >= 2

    att_fit = collections.defaultdict(list)
    att_score = collections.defaultdict(list)
    for t, v in TEXTS.items():
        for a in attest(t):
            if a in FIELD:
                (att_fit if v["subset"] == "fit" else att_score)[a].append(t)

    # Expected field profiles: fit subset only; frozen before anchor profiles.
    # Per spec.md section 5, a field's rows are the fit-subset TEXTS
    # attesting at least one anchor of the field, each text once.
    field_counts = {}
    for fd in FIELDS:
        ftexts = {t for a in FREEZE_CLASSES[fd] for t in att_fit.get(a, [])}
        field_counts[fd] = counts([TEXTS[t] for t in ftexts], FAMS_ALL)
    field_hash = hashlib.sha256(canon(field_counts).encode()).hexdigest()
    log(f"[scoring] expected field profiles fitted on the fit subset and frozen: sha256 {field_hash}")
    field_profiles = {fd: {f: smoothed(field_counts[fd][f], f) for f in FAMS_ALL}
                      for fd in FIELDS}

    def match(anchor_texts, fd):
        ap = {f: smoothed(counts([TEXTS[t] for t in anchor_texts], FAMS_ALL)[f], f)
              for f in FAMS_ALL}
        return sum(1 - 0.5 * sum(abs(ap[f][k] - field_profiles[fd][f][k])
                                 for k in VALUE_SETS[f]) for f in FAMS_ALL) / len(FAMS_ALL)

    eligible, ineligible = [], {}
    for a in ANCHORS:
        if not decidable[a]:
            ineligible[a] = "not probe-decidable (minimum folded form length < 2)"
        elif len(att_score.get(a, [])) == 0:
            ineligible[a] = "unattested in the score subset"
        elif len(att_score.get(a, [])) < 2:
            ineligible[a] = "attested in fewer than 2 score-subset texts"
        else:
            eligible.append(a)
    log(f"[scoring] eligible anchors: {len(eligible)} of 40; ineligible: {len(ineligible)}")

    match_matrix = {}
    ranked = {}
    recovered = 0
    for a in eligible:
        ms = {fd: match(att_score[a], fd) for fd in FIELDS}
        match_matrix[a] = ms
        order = sorted(FIELDS, key=lambda fd: -ms[fd])
        top = order[0]
        unique_top = ms[top] > max(ms[fd] for fd in FIELDS if fd != top)
        is_rec = unique_top and top == FIELD[a]
        if is_rec:
            recovered += 1
        ranked[a] = {
            "field_of_record": FIELD[a],
            "ranked_fields": [[fd, ms[fd]] for fd in order],
            "margin": ms[FIELD[a]] - max(ms[fd] for fd in FIELDS if fd != FIELD[a]),
            "recovered": is_rec,
            "score_texts": len(att_score[a]),
            "fit_texts": len(att_fit.get(a, [])),
        }

    verdict = {"ran": False, "cause": None}
    if len(eligible) < 10:
        verdict = {"ran": False,
                   "cause": f"eligible set {len(eligible)} below the TH-3 floor of 10; no verdict read"}
        log("[scoring] below TH-3 floor; no verdict read")
    else:
        rng2 = random.Random(12702)
        base_labels = [FIELD[a] for a in eligible]
        null_rec = []
        for _ in range(999):
            perm = base_labels[:]
            rng2.shuffle(perm)
            lab = dict(zip(eligible, perm))
            c = 0
            for a in eligible:
                ms = match_matrix[a]
                top = max(FIELDS, key=lambda fd: ms[fd])
                if ms[top] > max(ms[fd] for fd in FIELDS if fd != top) and top == lab[a]:
                    c += 1
            null_rec.append(c)
        null_rec_sorted = sorted(null_rec)
        nmean = sum(null_rec) / len(null_rec)
        np99 = null_rec_sorted[int(0.99 * 999)]
        rate = recovered / len(eligible)
        nrate = nmean / len(eligible)
        passed = (recovered > np99) and (rate - nrate >= 0.05)
        verdict = {"ran": True, "recovered": recovered, "eligible": len(eligible),
                   "recovery_rate": rate,
                   "null": {"B": 999, "seed": 12702, "mean_count": nmean,
                            "p99_count": np99, "mean_rate": nrate},
                   "delta_rate": rate - nrate,
                   "verdict": "PASS" if passed else "FAIL",
                   "bar": "TH-4: recovery count > null p99 AND recovery rate - null mean rate >= 0.05"}
        log(f"[scoring] recovered {recovered} of {len(eligible)}; null mean={nmean:.3f} "
            f"p99={np99}; rate delta={rate - nrate:.4f} -> {verdict['verdict']} (TH-4)")

    RESULT["scoring"] = {
        "attestation": "corrected segmentation-aware probe (Spec 123 Stage A v2 rule) over the "
                       "freeze-v2 distinct-text development population",
        "decidable": {a: decidable[a] for a in ANCHORS},
        "field_profiles_sha256": field_hash,
        "field_profiles_counts": field_counts,
        "field_fit_support": {fd: sum(field_counts[fd]["stratum"].values()) for fd in FIELDS},
        "eligible": eligible,
        "ineligible": ineligible,
        "match_matrix": match_matrix,
        "ranked": ranked,
        "verdict": verdict,
    }
else:
    RESULT["scoring"] = {"ran": False,
                         "cause": "preflight failed TH-1; the scoring machinery did not run (rule P, KC-4)"}
    log("[scoring] not run: preflight failed (KC-4)")

out = os.path.join(OUTDIR, "execution-results-2026-12-07.json")
with open(out, "w", encoding="utf-8") as f:
    json.dump(RESULT, f, indent=1, sort_keys=True, ensure_ascii=False)
    f.write("\n")
log(f"[done] wrote {out}")
