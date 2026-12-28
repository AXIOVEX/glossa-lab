#!/usr/bin/env python3
"""Spec 124 execution (T011) — the X2 competing-model test exactly as
registered in spec.md sec.4-6, over the amended inventory (T010,
records/control-inventory-amendment-2026-12-28.json; KC-1 cleared).

Fits the four pooled rival templates on the development partition
only, runs the sec.5 self-check, then scores the six candidates on
the held partition only. Basis: spec.md sec.3 (corpus and gold files
consumed from custody at the amended pins, asserted by SHA-256
below). Model form: pooled development profile per rival as three
categorical distributions (stratum / position / left context), add-1
smoothed per feature category. R-SEG: per-candidate remainder model
under the registered decomposition priority (prefixes ps, a, p;
suffixes kete, te, se, wi, l, o, i), the remainder's attestation and
profile counted on the sec.3 union/norm_form basis (audit F-1), the
uniform model where no decomposition qualifies; charged 2 nats.
Null: one sequential random.Random(12401) stream serving all six
candidates in measurement-set order, no reseeding; each replicate
replaces each held occurrence's triple by a triple drawn uniformly
from the pooled held triples of all six candidates and all controls;
B = 999. Bar (frozen): supported under rival R iff held occurrences
>= 3, penalized margin >= 10 nats, and margin > the null 99th
percentile by the nearest-rank estimator (990th smallest of 999).
Validated-template rule (sec.5, F-9): a best-scoring rival whose
template was not applicable to the self-check files the candidate
UNRESOLVED with that cause. Zero-held-occurrence candidates file
best and second rivals as none (F-7)."""
import json, hashlib, re, collections, math, random, sys, unicodedata, os
HERE = os.path.dirname(os.path.abspath(__file__))
KOV = "/home/tpierson/.chronomesh/worktrees/glossa/glossa-custody/spec097/meroitic-kovetsky-src/data"
PINS = {"gold_lexicon.json": "783273c390782e955d61e964e72204f285bb11e1de39600e7c9c2d724142d835",
        "gold_morphology.json": "a9759ef2d1181d29d70a1d2c8957b97e84b291510fb910d99dbd6cdec02d7af7",
        "inscriptions.jsonl": "1e91e3a0c52626482bc4015b597df862e7818602dab48a7e870240ab2e567bc4"}
def sha(p):
    h = hashlib.sha256()
    with open(p, "rb") as f:
        for chunk in iter(lambda: f.read(1 << 20), b""): h.update(chunk)
    return h.hexdigest()
for fn, pin in PINS.items():
    got = sha(f"{KOV}/{fn}")
    assert got == pin, f"pin mismatch {fn}: {got} != {pin}"
print("pins verified:", ", ".join(f"{k} {v[:8]}" for k, v in PINS.items()), flush=True)

def norm_form(f):
    f = unicodedata.normalize("NFD", f.lower()); f = "".join(c for c in f if unicodedata.category(c) != "Mn")
    return f.replace("h", "x").strip("-")
def tokens_of(text): return [t for t in re.split(r"[\s.]+", text.lower()) if t and not t.startswith("#")]
STRATA = {"funerary": "funerary", "royal or temple (stela, wall, cartouche, label)": "royal_temple",
          "document (ostracon, papyrus, wood, vessel)": "document", "graffito": "graffito"}
STRATUM_CATS = ["funerary", "royal_temple", "document", "graffito", "other"]
POS_CATS = ["initial", "medial", "final"]; LEFT_CATS = ["initial", "wosi", "other"]
seen = {}
for line in open(f"{KOV}/inscriptions.jsonl", encoding="utf-8"):
    d = json.loads(line); t = (d.get("text") or "").strip()
    if t and t not in seen: seen[t] = d
dev = []; held = []
for t, d in seen.items():
    s = STRATA.get(d.get("kind", "?"), "other")
    h = int(hashlib.sha256(t.encode("utf-8")).hexdigest(), 16) % 10
    (held if h == 0 else dev).append({"text": t, "stratum": s})
assert len(seen) == 368 and len(dev) == 335 and len(held) == 33, (len(seen), len(dev), len(held))

def occ_features(forms, part):
    fs = set(forms); out = []
    for d in part:
        toks = tokens_of(d["text"])
        for i, tok in enumerate(toks):
            if tok in fs:
                out.append((d["stratum"], "initial" if i == 0 else ("final" if i == len(toks) - 1 else "medial"),
                            "initial" if i == 0 else ("wosi" if toks[i - 1] == "wosi" else "other")))
    return out
def profile_of(feats):
    by = collections.Counter(); pos = collections.Counter(); left = collections.Counter()
    for s, p, l in feats: by[s] += 1; pos[p] += 1; left[l] += 1
    return {"occurrences": len(feats), "by_stratum": dict(by), "position": dict(pos), "left_context": dict(left)}

# ---- sets from the amended inventory (counting forms as filed) ----
inv = json.load(open(os.path.join(HERE, "control-inventory-amendment-2026-12-28.json"), encoding="utf-8"))
SETS = {"R-LEX": inv["lexical_controls"], "R-FORM": inv["formative_controls"],
        "R-NAME": inv["name_template_controls"], "R-FORMULA": inv["formula_template_controls"]}
CAND = ["soreyi", "asoreyi", "xolkete", "pxolkete", "xolkte", "wisi"]

# cross-check: extraction over custody reproduces every filed profile
mismatch = []
def filed_profile(e): return {k: e[k] for k in ("occurrences", "by_stratum", "position", "left_context")}
for rival, entries in SETS.items():
    for e in entries:
        for part_name, part in (("dev", dev), ("held", held)):
            got = profile_of(occ_features(e["counting_forms"], part))
            if got != filed_profile(e[part_name]):
                mismatch.append(f"{rival}/{e['form']}/{part_name}: got {got} filed {filed_profile(e[part_name])}")
cand_filed = {c["form"]: c for c in inv["candidates"]}
for f in CAND:
    for part_name, part in (("dev", dev), ("held", held)):
        got = profile_of(occ_features([f], part))
        if got != filed_profile(cand_filed[f][part_name]):
            mismatch.append(f"CAND/{f}/{part_name}: got {got} filed {filed_profile(cand_filed[f][part_name])}")
assert not mismatch, "extraction diverges from the amended inventory's filed profiles:\n" + "\n".join(mismatch)
print("extraction cross-check: all filed profiles reproduced (controls and candidates, both partitions)", flush=True)

def template(feats):
    dists = []
    for idx, cats in enumerate([STRATUM_CATS, POS_CATS, LEFT_CATS]):
        c = collections.Counter(f[idx] for f in feats); tot = sum(c.values())
        dists.append({cat: (c.get(cat, 0) + 1) / (tot + len(cats)) for cat in cats})
    return dists
def ll(dists, feats): return sum(math.log(dists[i][f[i]]) for f in feats for i in range(3))

templates = {}; fitted = {}
for rival, entries in SETS.items():
    feats = []
    for e in entries: feats += occ_features(e["counting_forms"], dev)
    templates[rival] = template(feats)
    fitted[rival] = {"controls": [e["form"] for e in entries],
                     "counting_forms": {e["form"]: e["counting_forms"] for e in entries},
                     "pooled_dev_occurrences": len(feats),
                     "distributions": {"stratum": templates[rival][0], "position": templates[rival][1],
                                       "left_context": templates[rival][2]}}
    print(rival, "dev pooled occ", len(feats), flush=True)

# ---- R-SEG remainder models (dev), sec.3 union basis ----
gold = json.load(open(f"{KOV}/gold_lexicon.json")); morph = json.load(open(f"{KOV}/gold_morphology.json"))
EXCLUDE = {"wide": {"wi"}, "qo-wi": {"qo"}, "-lowi": {"lo", "l-o-wi"}}
def forms_of(e, key):
    s = {norm_form(e["form"])}
    for v in e.get("variants") or []: s.add(norm_form(v))
    if e.get("corpus_form"): s.add(norm_form(e["corpus_form"]))
    return sorted(x for x in s if x and x not in EXCLUDE.get(key, set()))
headword = {}      # norm_form(headword) -> (entry, key)
membership = {}    # counting form -> [(entry, key)]
for e in gold + morph:
    fs = forms_of(e, e["form"])
    headword.setdefault(norm_form(e["form"]), (e, fs))
    for cf in fs: membership.setdefault(cf, []).append((e, fs))
def remainder_basis(r):
    """Counting-form set of remainder form r on the sec.3 union basis,
    and the rule that produced it."""
    if r in headword: return headword[r][1], "gold headword: union of its filed counting forms"
    if r in CAND: return [r], "candidate form: its own counting form"
    owners = membership.get(r, [])
    if len(owners) == 1: return owners[0][1], "unique gold counting-form membership: union of the owning entry's counting forms"
    return [norm_form(r)], "bare form: its own norm_form only"
PREFIXES = ["ps", "a", "p"]; SUFFIXES = ["kete", "te", "se", "wi", "l", "o", "i"]
def seg_model(form):
    attempts = []
    cands = []
    for p in PREFIXES:
        if form.startswith(p) and len(form) > len(p): cands.append(("prefix " + p, form[len(p):]))
    for s in SUFFIXES:
        if form.endswith(s) and len(form) > len(s): cands.append(("suffix " + s, form[:-len(s)]))
    for how, r in cands:
        basis, rule = remainder_basis(r)
        feats = occ_features(basis, dev)
        attempts.append({"strip": how, "remainder": r, "basis_rule": rule, "basis_forms": basis,
                         "dev_occurrences": len(feats)})
        if len(feats) >= 10:
            return template(feats), r, attempts
    uniform = [{c: 1 / len(cats) for c in cats} for cats in [STRATUM_CATS, POS_CATS, LEFT_CATS]]
    return uniform, None, attempts

# ---- sec.5 self-check (comparison set: the four pooled templates) ----
selfcheck = {}
for rival, entries in SETS.items():
    feats = []
    for e in entries: feats += occ_features(e["counting_forms"], held)
    if len(feats) >= 10:
        scores = {r: ll(templates[r], feats) for r in templates}
        best = max(scores, key=scores.get)
        passed = all(scores[rival] > scores[r] for r in scores if r != rival)
        selfcheck[rival] = {"held_occ": len(feats), "applicable": True, "scores": scores,
                            "best_under": best, "pass": passed}
        print("SELFCHECK", rival, len(feats), "best under", best, "PASS" if passed else "FAIL", flush=True)
    else:
        selfcheck[rival] = {"held_occ": len(feats), "applicable": False, "pass": None,
                            "note": "below 10 pooled held occurrences; self-check not applicable under sec.5; not a validated template (F-9)"}
        print("SELFCHECK", rival, len(feats), "NOT APPLICABLE", flush=True)
validated = {r: bool(v["applicable"] and v["pass"]) for r, v in selfcheck.items()}
out = {"spec": "124", "task": "T011", "execution_date": "2026-12-28",
       "basis": {"corpus_sha256": PINS["inscriptions.jsonl"], "gold_lexicon_sha256": PINS["gold_lexicon.json"],
                 "gold_morphology_sha256": PINS["gold_morphology.json"],
                 "inventory": "control-inventory-amendment-2026-12-28.json (T010 re-filing; KC-1 cleared)",
                 "distinct_texts": 368, "dev_texts": 335, "held_texts": 33,
                 "note": "the 33 held texts are the historical Stage 4.4 partition, already published: this is a re-test on a known partition, held-out relative to its own fitting, not a blind test (spec.md sec.3)"},
       "seed": 12401, "B": 999, "templates_fitted": fitted, "selfcheck": selfcheck}
if any(v.get("pass") is False for v in selfcheck.values()):
    out["outcome"] = "KC-2 STOP: a sec.5 self-check failed; no candidate outcome is filed"
    json.dump(out, open(sys.argv[1], "w"), indent=1, ensure_ascii=False)
    print("KC-2 STOP"); sys.exit(2)

# ---- pooled held triples for the null ----
pool = []
for entries in SETS.values():
    for e in entries: pool += occ_features(e["counting_forms"], held)
cand_held = {f: occ_features([f], held) for f in CAND}
for f in CAND: pool += cand_held[f]
out["null_pool_held_triples"] = len(pool)
print("null pool held triples", len(pool), flush=True)

rng = random.Random(12401)
results = []
for f in CAND:
    feats = cand_held[f]
    seg_dists, remainder, seg_attempts = seg_model(f)
    rec = {"form": f, "held_occurrences": len(feats), "seg_remainder": remainder, "seg_attempts": seg_attempts}
    if len(feats) == 0:
        rec.update({"scores": None, "best_rival": None, "second_rival": None, "penalized_margin": None,
                    "null_p99": None, "bar": {"leg_i_held_ge_3": False, "leg_ii_margin_ge_10": None, "leg_iii_margin_gt_p99": None},
                    "outcome": "UNRESOLVED",
                    "cause": "no held occurrences: insufficient held data (bar leg (i)); best and second rivals filed as none under the F-7 zero-occurrence artefact rule"})
        results.append(rec); print(f, 0, "UNRESOLVED (no held occurrences)", flush=True); continue
    scores = {r: ll(templates[r], feats) for r in templates}
    scores["R-SEG"] = ll(seg_dists, feats) - 2.0
    ranked = sorted(scores.items(), key=lambda kv: -kv[1])
    margin = ranked[0][1] - ranked[1][1]
    null = []
    for b in range(999):
        sample = [pool[rng.randrange(len(pool))] for _ in feats]
        s2 = {r: ll(templates[r], sample) for r in templates}
        s2["R-SEG"] = ll(seg_dists, sample) - 2.0
        r2 = sorted(s2.values(), reverse=True); null.append(r2[0] - r2[1])
    null.sort()
    p99 = null[math.ceil(0.99 * len(null)) - 1]
    leg_i = len(feats) >= 3; leg_ii = margin >= 10.0; leg_iii = margin > p99
    best = ranked[0][0]
    if not leg_i:
        outcome = "UNRESOLVED"; cause = f"insufficient held data: {len(feats)} held occurrence(s) < 3 (bar leg (i))"
    elif best in templates and not validated[best]:
        outcome = "UNRESOLVED"; cause = "best rival not self-checkable at the registered threshold (validated-template rule, sec.5 / F-9)"
    elif leg_ii and leg_iii:
        outcome = best; cause = "supported under " + best + " at the registered bar (all three legs)"
    else:
        outcome = "UNRESOLVED"
        failed = []
        if not leg_ii: failed.append(f"penalized margin {margin:.4f} < 10 nats (bar leg (ii))")
        if not leg_iii: failed.append(f"penalized margin {margin:.4f} <= null 99th percentile {p99:.4f} (bar leg (iii))")
        cause = "; ".join(failed)
    rec.update({"scores": scores, "best_rival": best, "second_rival": ranked[1][0], "penalized_margin": margin,
                "null_p99": p99, "bar": {"leg_i_held_ge_3": leg_i, "leg_ii_margin_ge_10": leg_ii,
                                          "leg_iii_margin_gt_p99": leg_iii},
                "outcome": outcome, "cause": cause})
    results.append(rec)
    print(f, len(feats), best, round(margin, 4), "p99", round(p99, 4), outcome, flush=True)
out["results"] = results
json.dump(out, open(sys.argv[1], "w"), indent=1, ensure_ascii=False)
print("DONE")
