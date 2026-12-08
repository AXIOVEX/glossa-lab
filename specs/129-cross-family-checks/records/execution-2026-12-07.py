#!/usr/bin/env python3
"""Spec 129 execution — Cross-Family Checks, exactly as registered
(spec.md sections 5-9). Deterministic; consumes only the pinned
objects of section 2. Outputs the results JSON to the path given as
argv[1] (default: alongside this script,
execution-results-2026-12-07.json) and prints a summary.

Custody objects are located through GLOSSA_LEXICON_PATH,
GLOSSA_CORPUS_PATH, GLOSSA_POOLS_DIR, GLOSSA_PIPELINE_PATH and
GLOSSA_PARAMS_PATH. The Spec 119 grid is read from the repository
tree. Exit codes: 0 = executed (per-method outcomes in the JSON);
3 = pin mismatch (KC-2 stop, nothing computed).
"""
import hashlib, importlib.util, json, os, random, re, sys
import collections, csv, unicodedata

HERE = os.path.dirname(os.path.abspath(__file__))
REPO = os.path.abspath(os.path.join(HERE, "..", "..", ".."))
OUT = sys.argv[1] if len(sys.argv) > 1 else os.path.join(
    HERE, "execution-results-2026-12-07.json")

LEX_PIN = "1215f194be37d3c03c22638a0710e55f4e5d80bc306b6fbd61b42ea7cc0c4055"
CORPUS_PIN = "1e91e3a0c52626482bc4015b597df862e7818602dab48a7e870240ab2e567bc4"
PIPE_PIN = "2320efb2fc79cf2fd976ebf24310555bb38c0661ae9674c8ac51add8823843fb"
GRID_PIN = "b9bfe8788a8abab9e9a8d77e65fc71f4d621ac299702850d971c0e7cd4bdb381"
POOL_PINS = {
    "contact-pool.json": "958c8c5d6cad64e9a76ed8c064eda7cb08149d973dd50e86148940a341cd13a6",
    "comparative-pool.json": "bb88c9ec0f028d9d0933207079784ed3bdd67ce5da39e180a6f900a8ac0be0fe",
    "coverage.json": "06411aa0dfe3700af66a2a1eb25fbb465902b0399e42e7c70fb83b0584084581",
    "SOURCES.md": "64bc753aac1bafdabf5abf23fda801669817652570f50ba58e07b3007f39e72a",
}
GRID_REL = os.path.join(
    "specs", "119-permutation-native-power-audit", "records",
    "execution-2026-12-07", "cell-summary.json")
B = 999


def sha256_file(p):
    h = hashlib.sha256()
    with open(p, "rb") as f:
        for chunk in iter(lambda: f.read(1 << 20), b""):
            h.update(chunk)
    return h.hexdigest()


def p99_nearest_rank(values):
    """The registered estimator: the 990th smallest of B = 999."""
    s = sorted(values)
    return s[989]


def th2_reading(stat, null_values, normalize=1.0):
    """TH-2: stat exceeds the null 99th percentile (nearest-rank) AND
    exceeds the null mean by >= 0.05 on the normalized scale."""
    p99 = p99_nearest_rank(null_values)
    mean = sum(null_values) / len(null_values)
    delta = (stat - mean) / normalize
    return {
        "statistic": stat,
        "null_p99": p99,
        "null_mean": mean,
        "delta_normalized": delta,
        "pass": bool(stat > p99 and delta >= 0.05),
    }


# ---------- pins (KC-2) ----------
LEX = os.environ["GLOSSA_LEXICON_PATH"]
CORPUS = os.environ["GLOSSA_CORPUS_PATH"]
POOLS = os.environ["GLOSSA_POOLS_DIR"]
PIPE = os.environ["GLOSSA_PIPELINE_PATH"]
PARAMS = os.environ["GLOSSA_PARAMS_PATH"]
pin_fail = []
if sha256_file(LEX) != LEX_PIN:
    pin_fail.append("gold lexicon")
if sha256_file(CORPUS) != CORPUS_PIN:
    pin_fail.append("corpus")
if sha256_file(PIPE) != PIPE_PIN:
    pin_fail.append("pipeline")
for name, pin in POOL_PINS.items():
    if sha256_file(os.path.join(POOLS, name)) != pin:
        pin_fail.append(name)
GRID_PATH = os.path.join(REPO, GRID_REL)
if sha256_file(GRID_PATH) != GRID_PIN:
    pin_fail.append("spec 119 grid")
if pin_fail:
    print(f"KC-2 PIN MISMATCH: {pin_fail}; execution does not run")
    sys.exit(3)

# ---------- frozen machinery, imported unchanged ----------
sys.argv = ["pipeline-v2.py", "import"]
_pspec = importlib.util.spec_from_file_location("pipeline_v2", PIPE)
p2 = importlib.util.module_from_spec(_pspec)
_pspec.loader.exec_module(p2)

# ---------- the frozen anchors ----------
gold = json.load(open(LEX, encoding="utf-8"))
if isinstance(gold, dict):
    gold = gold.get("entries", [])


def cites_rilly(e):
    for s in e.get("sources", []):
        a = s.get("author", "")
        y = s.get("year")
        if "Rilly" in a and y == 2016:
            return True
        if "Rilly" in a and "Voogt" in a and y == 2012:
            return True
    return False


FREEZE_CLASSES = [
    ("basic", ["abr", "kdi", "ato", "ked", "l-", "mlo", "st", "qo"]),
    ("gods", ["wos", "sorey", "amni", "amnpte", "apedemk"]),
    ("titles", ["qore", "ktke", "pqr", "ant", "apote", "pelmos", "ssor"]),
    ("places", ["bedewe", "tolkte", "qoreti"]),
    ("kinship", ["kdite", "ste", "wide", "sem", "mte", "yetmde"]),
    ("cultural", ["at", "asr", "nbr", "mk", "mkdi", "tedḫe", "terike",
                  "tewiseti", "lẖ", "mẖe", "kisri"]),
]
ANCHOR_CLASS = {a: c for c, members in FREEZE_CLASSES for a in members}
freeze_forms = sorted(
    e["form"] for e in gold
    if e.get("confidence") == "certain" and cites_rilly(e))
assert freeze_forms == sorted(ANCHOR_CLASS), (
    f"freeze rule returns {len(freeze_forms)} anchors, set differs from "
    "the registered classes")
GOLD_BY_FORM = {e["form"]: e for e in gold}

param_names = {}
with open(PARAMS, encoding="utf-8") as fh:
    for r in csv.DictReader(fh):
        param_names[int(r["ID"])] = r["Name"]


def expected_concept(anchor):
    """The anchor's expected ASJP concept name under the frozen
    CONCEPT_MAP route (spec.md section 6 leg 1), normalized:
    asterisk stripped, upper-cased. None if the map assigns none."""
    gloss = GOLD_BY_FORM[anchor]["gloss"]
    key = re.split(r"[,()]", gloss)[0].strip()
    cid = p2.CONCEPT_MAP.get(key, p2.CONCEPT_MAP.get(gloss.strip()))
    if cid is None:
        return None
    return param_names[cid].replace("*", "").strip().upper()


results = {"spec": "129", "objects_verified": True}

# ---------- PF-0: machinery reproduction (gates all methods) ----------
vocab = p2.build_vocab()
nes_forms = p2.asjp_forms(p2.NES_LANGS)
aa_forms = p2.asjp_forms(p2.AA_LANGS)
S_NES, per_nes, concepts = p2.gloss_score(vocab, nes_forms)
S_AA, per_aa, _ = p2.gloss_score(vocab, aa_forms)
pf0 = {"S_NES": S_NES, "S_AA": S_AA}
if S_NES == 4 and S_AA == 1:
    pf0["p_NES"] = p2.perm_p(vocab, nes_forms, S_NES)
    pf0["p_AA"] = p2.perm_p(vocab, aa_forms, S_AA)
    pf0["pass"] = bool(
        pf0["p_NES"] == 0.032596740325967405
        and pf0["p_AA"] == 0.824017598240176)
else:
    pf0["pass"] = False
results["PF-0"] = pf0

# ---------- shared: concept -> anchor mapping (spec.md section 5) ----------
concept_anchor = {}
for c in concepts:
    anchors = sorted({
        v["form"] for v in vocab
        if v["concept"] == c and v["origin"] == "gold_lexicon_ccby"
        and v["form"] in ANCHOR_CLASS})
    concept_anchor[c] = anchors[0] if anchors else None
ANCHOR_MAPPED = {c for c, a in concept_anchor.items() if a is not None}
mapping_table = [{
    "concept_id": c,
    "concept_name": param_names.get(c),
    "anchor": concept_anchor[c],
    "slot_class": ANCHOR_CLASS.get(concept_anchor[c]),
} for c in concepts]

# ---------- M-1 statistic and its PF-1 control ----------
def concentration(hit_concepts, S):
    return len(set(hit_concepts) & ANCHOR_MAPPED) - S * len(ANCHOR_MAPPED) / 12.0


def m1_null(S, rng):
    vals = []
    for _ in range(B):
        draw = rng.sample(concepts, S) if S else []
        vals.append(concentration(draw, S))
    return vals


pf1_m1 = {}
if pf0["pass"]:
    rng = random.Random(12911)
    planted = concentration(sorted(ANCHOR_MAPPED)[:6], 6)
    pf1_m1["planted"] = th2_reading(planted, m1_null(6, rng), normalize=12.0)
    balanced_hits = sorted(ANCHOR_MAPPED)[:3] + sorted(
        set(concepts) - ANCHOR_MAPPED)[:3]
    pf1_m1["balanced"] = th2_reading(
        concentration(balanced_hits, 6), m1_null(6, rng), normalize=12.0)
    pf1_m1["pass"] = bool(pf1_m1["planted"]["pass"]
                          and not pf1_m1["balanced"]["pass"])
results["PF-1_M1"] = pf1_m1

# ---------- M-1 scored ----------
m1 = {}
if pf0["pass"] and pf1_m1.get("pass"):
    rng = random.Random(12901)
    grid = json.load(open(GRID_PATH, encoding="utf-8"))
    bounds = {}
    for pool, s_obs in (("R1", 4), ("R2", 1)):
        best = None
        for cell in grid[pool].values():
            if cell["k"] >= 3 and cell["P_S_le_Sobs"] >= 0.05:
                v = cell["k"] * cell["r"]
                if best is None or v > best:
                    best = v
        bounds[pool] = best
    assert bounds == {"R1": 3.0, "R2": 1.5}, bounds
    for fam, per, S in (("NES", per_nes, S_NES), ("Afroasiatic", per_aa, S_AA)):
        hits = {c for c, h in per.items() if h}
        x = concentration(hits, S)
        reading = th2_reading(x, m1_null(S, rng), normalize=12.0)
        m1[fam] = {
            "S": S,
            "hit_concepts": [
                {"concept_id": c, "concept_name": param_names.get(c),
                 "anchor": concept_anchor[c],
                 "slot_class": ANCHOR_CLASS.get(concept_anchor[c])}
                for c in sorted(hits)],
            "concentration": reading,
            "prior_bound_expected_detectable": bounds["R1" if fam == "NES" else "R2"],
            "prior_consistency": (
                "consistent: no reading requires detectable signal above "
                "the bound (the concentration reading does not pass TH-2, "
                "so no certified signal exists to set against the bound)"
                if not reading["pass"] else
                "DISAGREEMENT (TH-3): the concentration reading passes "
                "TH-2; filed in the disagreement register"),
        }
    results["concept_mapping_table"] = mapping_table
results["M1"] = m1

# ---------- M-2 ----------
comp = json.load(open(os.path.join(POOLS, "comparative-pool.json"),
                      encoding="utf-8"))["entries"]
unq = [e for e in comp if e.get("quarantine") is not True]
unq_anchors = sorted({e["anchor"] for e in unq})


def propagation_check(entries):
    violations = []
    adjacent = 0
    for i, e in enumerate(entries):
        if e["anchor"] not in ANCHOR_CLASS:
            violations.append({"index": i, "anchor": e["anchor"],
                               "kind": "anchor not a frozen anchor"})
            continue
        exp = expected_concept(e["anchor"])
        got = str(e["concept"]).replace("*", "").strip().upper()
        if exp is not None and got == exp:
            continue
        if e.get("concept_adjacent") is True:
            adjacent += 1
            continue
        violations.append({
            "index": i, "anchor": e["anchor"], "concept_filed": e["concept"],
            "concept_expected": exp, "language_id": e.get("language_id"),
            "form": e.get("form")})
    return violations, adjacent


def entry_hit(anchor, form):
    comp_skel = p2.asjp_skel(form)
    for g in [GOLD_BY_FORM[anchor]["form"]] + (
            GOLD_BY_FORM[anchor].get("variants") or []):
        if p2.match(p2.skeleton(p2.norm_form(g)), comp_skel):
            return True
    return False


def m2_rate(entries):
    hits = sum(1 for e in entries if entry_hit(e["anchor"], e["form"]))
    return hits / len(entries), hits


def m2_null(entries, rng):
    forms = [e["form"] for e in entries]
    counts = collections.Counter(e["anchor"] for e in entries)
    order = sorted(counts)
    vals = []
    for _ in range(B):
        pool = list(forms)
        rng.shuffle(pool)
        idx = 0
        shuffled = []
        for a in order:
            for f in pool[idx:idx + counts[a]]:
                shuffled.append({"anchor": a, "form": f})
            idx += counts[a]
        r, _ = m2_rate(shuffled)
        vals.append(r)
    return vals


pf2 = {}
pf1_m2 = {}
m2 = {}
if pf0["pass"]:
    # PF-2: exactly 3 planted disagreements. Construction note (filed
    # in the outcome record): the pool as filed carries natural
    # propagation violations under the registered rule, so an
    # exact-3 control on the raw copy is undefined; the control runs
    # on the subset of entries that pass leg 1 as filed, with 3
    # disagreements planted at subset indices 10, 40, and last, and
    # must return exactly those 3.
    base_violations, _ = propagation_check(unq)
    bad_idx = {v["index"] for v in base_violations}
    passing_subset = [dict(e) for j, e in enumerate(unq)
                      if j not in bad_idx]
    plant_at = sorted({10, 40, len(passing_subset) - 1})
    planted_entries = [dict(e) for e in passing_subset]
    for i in plant_at:
        planted_entries[i]["concept"] = "PLANTED-MISMATCH"
        planted_entries[i]["concept_adjacent"] = False
    pv, _ = propagation_check(planted_entries)
    pf2 = {"construction": (
               "passing subset of the unquarantined pool (entries "
               "passing leg 1 as filed); 3 disagreements planted"),
           "subset_size": len(passing_subset),
           "natural_violation_count_on_pool_as_filed": len(base_violations),
           "planted_indices": plant_at,
           "violations_returned": sorted(v["index"] for v in pv),
           "pass": sorted(v["index"] for v in pv) == plant_at}
    # PF-1 (M-2 leg): planted matches pass; zzzz control returns 0.
    rng = random.Random(12912)
    planted2 = [dict(e) for e in unq]
    for e in planted2[:20]:
        e["form"] = GOLD_BY_FORM[e["anchor"]]["form"]
    pr, _ = m2_rate(planted2)
    planted_reading = th2_reading(pr, m2_null(planted2, rng), normalize=1.0)
    z_forms = [p2.skeleton(p2.norm_form(g)) for a in unq_anchors
               for g in [GOLD_BY_FORM[a]["form"]]
               + (GOLD_BY_FORM[a].get("variants") or [])]
    z_ok = all(not s.startswith("z") for s in z_forms if s)
    zeroed = [dict(e, form="zzzz") for e in unq]
    zr, zh = m2_rate(zeroed)
    pf1_m2 = {"planted": planted_reading,
              "zero_control": {"rate": zr, "hits": zh,
                               "no_anchor_skeleton_starts_z": z_ok},
              "pass": bool(planted_reading["pass"] and zr == 0.0 and z_ok)}
    results["PF-2"] = pf2
    results["PF-1_M2"] = pf1_m2
results.setdefault("PF-2", {})
results.setdefault("PF-1_M2", {})

if pf0["pass"] and pf2.get("pass") and pf1_m2.get("pass"):
    violations, adjacent_count = propagation_check(unq)
    rate, hit_count = m2_rate(unq)
    rng = random.Random(12902)
    reading = th2_reading(rate, m2_null(unq, rng), normalize=1.0)
    per_anchor = {}
    for a in unq_anchors:
        es = [e for e in unq if e["anchor"] == a]
        hs = sum(1 for e in es if entry_hit(a, e["form"]))
        per_anchor[a] = {"entries": len(es), "hit_entries": hs,
                         "any_hit": hs > 0,
                         "slot_class": ANCHOR_CLASS[a]}
    per_language = {}
    for lang in sorted({e["language_id"] for e in unq}):
        es = [e for e in unq if e["language_id"] == lang]
        per_language[lang] = {
            "entries": len(es),
            "hit_entries": sum(1 for e in es
                               if entry_hit(e["anchor"], e["form"]))}
    m2 = {
        "population": {"entries": len(unq), "anchors": unq_anchors,
                       "languages": len(per_language)},
        "propagation": {"violations": violations,
                        "violation_count": len(violations),
                        "adjacent_supply_entries": adjacent_count},
        "match": {"rate": rate, "hit_entries": hit_count,
                  "reading": reading},
        "per_anchor": per_anchor,
        "per_language": per_language,
        "anchors_with_entries_but_no_hit": sorted(
            a for a, v in per_anchor.items() if not v["any_hit"]),
    }
results["M2"] = m2

# ---------- M-3 ----------
def attribute(texts_tokens, anchor_forms):
    """Longest-prefix attribution (spec.md section 7). anchor_forms:
    {anchor: [folded forms]}. Returns per-anchor {texts: {rem: stratum},
    tokens_by_stratum: Counter}, and the ambiguous token count."""
    form_owner = []
    for a, forms in anchor_forms.items():
        for f in forms:
            if f:
                form_owner.append((f, a))
    per_anchor = {a: {"texts": {}, "tokens_by_stratum": collections.Counter()}
                  for a in anchor_forms}
    ambiguous = 0
    for rem, stratum, tokens in texts_tokens:
        for tok in tokens:
            ft = p2.norm_form(tok)
            if not ft:
                continue
            best_len, owners = 0, set()
            for f, a in form_owner:
                if ft.startswith(f):
                    if len(f) > best_len:
                        best_len, owners = len(f), {a}
                    elif len(f) == best_len:
                        owners.add(a)
            if not owners:
                continue
            if len(owners) > 1:
                ambiguous += 1
                continue
            a = next(iter(owners))
            per_anchor[a]["texts"][rem] = stratum
            per_anchor[a]["tokens_by_stratum"][stratum] += 1
    return per_anchor, ambiguous


anchor_forms = {}
for a in ANCHOR_CLASS:
    e = GOLD_BY_FORM[a]
    anchor_forms[a] = [p2.norm_form(g) for g in
                       [e["form"]] + (e.get("variants") or [])]

pf3 = {}
if pf0["pass"]:
    synth = []
    for a in sorted(ANCHOR_CLASS):
        synth.append((f"SYN-{a}", "funerary",
                      [GOLD_BY_FORM[a]["form"]]))
    got, _ = attribute(synth, anchor_forms)
    leg1_ok = all(len(got[a]["texts"]) == 1
                  and f"SYN-{a}" in got[a]["texts"] for a in ANCHOR_CLASS)
    longest, longest_anchor = None, None
    for e in gold:
        for f in [e["form"]] + (e.get("variants") or []):
            if longest is None or len(f) > len(longest):
                longest, longest_anchor = f, e["form"]
    got2, _ = attribute([("SYN-LONG", "funerary", [longest])], anchor_forms)
    leg2_ok = (longest_anchor in ANCHOR_CLASS
               and len(got2[longest_anchor]["texts"]) == 1)
    got3, _ = attribute([(f"SYN-N{i}", "funerary", ["zzzz", "qqqq"])
                         for i in range(40)], anchor_forms)
    leg3_ok = all(len(v["texts"]) == 0 for v in got3.values())
    pf3 = {"planted_recovery": leg1_ok,
           "longest_form": longest, "longest_form_anchor": longest_anchor,
           "longest_prefix_leg": leg2_ok,
           "negative_control": leg3_ok,
           "pass": bool(leg1_ok and leg2_ok and leg3_ok)}
results["PF-3"] = pf3

m3 = {}
if pf0["pass"] and pf3.get("pass"):
    dev, held = p2.partition()
    texts_tokens = [(d["rem"], d["stratum"], p2.tokens_of(d["text"]))
                    for d in dev]
    per_anchor, ambiguous = attribute(texts_tokens, anchor_forms)
    attested = {a: v for a, v in per_anchor.items() if v["texts"]}
    strata_counts = collections.Counter(d["stratum"] for d in dev)
    # class x stratum token matrix over attested anchors
    classes = [c for c, _ in FREEZE_CLASSES]
    strata = sorted(strata_counts)
    matrix = {c: collections.Counter() for c in classes}
    anchor_class = {}
    for a, v in attested.items():
        anchor_class[a] = ANCHOR_CLASS[a]
        for s, n in v["tokens_by_stratum"].items():
            matrix[ANCHOR_CLASS[a]][s] += n

    def class_shares(label_of):
        m = {c: collections.Counter() for c in classes}
        for a, v in attested.items():
            for s, n in v["tokens_by_stratum"].items():
                m[label_of[a]][s] += n
        out = {}
        for c in classes:
            tot = sum(m[c].values())
            if tot:
                dom_s, dom_n = m[c].most_common(1)[0]
                out[c] = (dom_s, dom_n / tot)
        return out

    def stratum_shares(label_of):
        by_s = {s: collections.Counter() for s in strata}
        for a, v in attested.items():
            for s, n in v["tokens_by_stratum"].items():
                by_s[s][label_of[a]] += n
        out = {}
        for s in strata:
            tot = sum(by_s[s].values())
            if tot:
                dom_c, dom_n = by_s[s].most_common(1)[0]
                out[s] = (dom_c, dom_n / tot)
        return out

    obs_class = class_shares(anchor_class)
    obs_stratum = stratum_shares(anchor_class)
    anchors_sorted = sorted(attested)
    labels = [anchor_class[a] for a in anchors_sorted]
    rng = random.Random(12903)
    null_class = {c: [] for c in classes}
    for _ in range(B):
        perm = list(labels)
        rng.shuffle(perm)
        lab = dict(zip(anchors_sorted, perm))
        for c, (_s, share) in class_shares(lab).items():
            null_class[c].append(share)
    null_stratum = {s: [] for s in strata}
    for _ in range(B):
        perm = list(labels)
        rng.shuffle(perm)
        lab = dict(zip(anchors_sorted, perm))
        for s, (_c, share) in stratum_shares(lab).items():
            null_stratum[s].append(share)
    class_sizes = collections.Counter(
        ANCHOR_CLASS[a] for a in attested)
    lc = {}
    for c in classes:
        if class_sizes.get(c, 0) >= 2 and c in obs_class:
            dom_s, share = obs_class[c]
            lc[c] = {"dominant_stratum": dom_s,
                     "reading": th2_reading(share, null_class[c],
                                            normalize=1.0),
                     "attested_anchors": class_sizes[c],
                     "share_in_funerary_royal_temple": (
                         (matrix[c]["funerary"] + matrix[c]["royal_temple"])
                         / sum(matrix[c].values()))}
        else:
            lc[c] = {"below_floor": True,
                     "attested_anchors": class_sizes.get(c, 0)}
    cl = {}
    for s in strata:
        if strata_counts[s] >= 10 and s in obs_stratum:
            dom_c, share = obs_stratum[s]
            cl[s] = {"dominant_class": dom_c,
                     "reading": th2_reading(share, null_stratum[s],
                                            normalize=1.0),
                     "texts": strata_counts[s]}
        else:
            cl[s] = {"below_floor": True, "texts": strata_counts[s]}
    m3 = {
        "population": {"dev_texts": len(dev), "held_texts": len(held),
                       "strata_counts": dict(strata_counts),
                       "attested_anchors": len(attested),
                       "ambiguous_tokens": ambiguous},
        "per_anchor": {
            a: {"attested_texts": len(v["texts"]),
                "attestations": sum(v["tokens_by_stratum"].values()),
                "tokens_by_stratum": dict(v["tokens_by_stratum"]),
                "slot_class": ANCHOR_CLASS[a]}
            for a, v in sorted(per_anchor.items())},
        "language_to_context": lc,
        "context_to_language": cl,
    }
results["M3"] = m3

# ---------- disagreement register (rule B, encounter order) ----------
register = []
if m1:
    for fam in ("NES", "Afroasiatic"):
        if m1[fam]["concentration"]["pass"]:
            register.append({
                "kind": "TH-3 prior tension (M-1)",
                "family": fam,
                "statement": m1[fam]["prior_consistency"]})
if m2:
    register.append({
        "kind": "supply asymmetry (M-2, registered first finding)",
        "statement": (
            "No unquarantined Afroasiatic anchor-frame supply exists; "
            "the Meroitic-to-family direction runs for NES only. The "
            "contact pool (50 entries) is wholly quarantined and enters "
            "no scored population. This is a supply fact, filed, not "
            "repaired by pooling or reclassification.")})
    for a in m2["anchors_with_entries_but_no_hit"]:
        register.append({
            "kind": "absence against prior mass (M-2)",
            "anchor": a,
            "statement": (
                f"Anchor {a} ({ANCHOR_CLASS[a]}) carries "
                f"{m2['per_anchor'][a]['entries']} unquarantined NES "
                "entries and no entry-level match under the frozen "
                "match(); the NES prior places its mass on the basic "
                "frame. Filed as a disagreement under the asymmetry "
                "rule; no corroboration is claimed in the other "
                "direction.")})
if m3:
    lc, cl = m3["language_to_context"], m3["context_to_language"]
    for c, v in lc.items():
        if "reading" not in v:
            continue
        s = v["dominant_stratum"]
        other = cl.get(s, {})
        other_pass = other.get("reading", {}).get("pass")
        if other_pass is not None and v["reading"]["pass"] != other_pass:
            register.append({
                "kind": "direction disagreement (M-3)",
                "pair": [c, s],
                "statement": (
                    f"Class {c} reads dominant stratum {s}: "
                    f"language-to-context pass={v['reading']['pass']}; "
                    f"stratum {s} context-to-language "
                    f"pass={other_pass}. Filed, not averaged.")})
    for c in ("titles", "gods"):
        v = lc.get(c, {})
        pred_ok = bool(
            v.get("reading", {}).get("pass")
            and v.get("share_in_funerary_royal_temple", 0) > 0.5)
        if not pred_ok:
            register.append({
                "kind": "registered prediction FAILED (M-3, "
                        "language-to-context)",
                "class": c, "prediction_holds": False,
                "statement": (
                    f"Prediction: {c} attestations concentrate in "
                    f"funerary and royal_temple. Filed share in those "
                    f"strata: {v.get('share_in_funerary_royal_temple')}; "
                    f"TH-2 pass: {v.get('reading', {}).get('pass')}. "
                    "The prediction fails; filed as a finding.")})
    fun = cl.get("funerary", {})
    pred2 = fun.get("dominant_class") in ("titles", "gods")
    if not pred2:
        register.append({
            "kind": "registered prediction FAILED (M-3, "
                    "context-to-language)",
            "stratum": "funerary", "prediction_holds": False,
            "statement": (
                f"Prediction: the funerary stratum's dominant class "
                f"is titles or gods. Filed dominant class: "
                f"{fun.get('dominant_class')}. The prediction fails; "
                "filed as a finding.")})
results["disagreement_register"] = register

with open(OUT, "w", encoding="utf-8") as f:
    json.dump(results, f, indent=1, ensure_ascii=False, sort_keys=True)
    f.write("\n")
print(json.dumps({
    "PF-0": pf0.get("pass"), "PF-1_M1": pf1_m1.get("pass"),
    "PF-1_M2": pf1_m2.get("pass"), "PF-2": pf2.get("pass"),
    "PF-3": pf3.get("pass"),
    "M1": {k: v["concentration"]["pass"] for k, v in m1.items()},
    "M2_rate": m2.get("match", {}).get("rate"),
    "M2_violations": m2.get("propagation", {}).get("violation_count"),
    "M3_attested": m3.get("population", {}).get("attested_anchors"),
    "register_entries": len(register)}, indent=1))
print("EXECUTION DONE")
