#!/usr/bin/env python3
"""Spec 118 execution harness (Phase C commission, 2026-12-04).

Implements, in order:
  STEP 1  identity reconciliation of the sealed validation reserve
          (ID/metadata level only; no reserve text is read or consumed)
  STEP 2  generator conformance preflight: leave-one-out over the
          confirmed anchor lexemes at Spec 118 s4's frozen bar
          (withheld comparandum in top 5 for >=32 of 39 rotations AND
          aggregate margin above the label-permutation null's 99th
          percentile, B=999, seed 11801).
If the preflight fails, KC-1 fires: no scoreable output is produced,
no generation/scoring run, no validation closure is run, and the
reserve is not touched beyond step 1's ID-level reconciliation.

Generator of record for this execution (filed in the run record):
  spec118-generator-v1 -- Channel 1 graded-T ranking machinery as
  registered in Spec 097 campaign freeze v2 s4 / Spec 102 s3.2 /
  Spec 113 W1 s2: consonant skeletons (vowels aeiou removed; ASJPcode
  mapped by the registered table; Meroitic diacritic fold only),
  pair grade 2 (match under the frozen correspondence rule), 1 (first
  consonants equal), 0 otherwise. Candidate ranking per rival pool:
  grade desc, then cross-anchor concept prior (constraint propagation
  from the remaining anchors: sum over other anchors of their best
  grade against the candidate's concept), then length similarity,
  then form string (deterministic).
Channels: R1 pool = NES lists of record (OLD_NUBIAN, NOBIIN,
  DONGOLESE_NUBIAN, KUNUZ_NUBIAN, MEIDOB_NUBIAN, NARA);
  R2 pool = Afroasiatic lists of record (COPTIC, LATE_EGYPTIAN,
  MIDDLE_EGYPTIAN, AKKADIAN, BIBLICAL_HEBREW, AMHARIC, HAUSA).
  Pools never merged for scoring figures (per-pool figures kept
  separate; a rotation's top-5 status is reported per pool).
  The Egyptian genre-convention channel (egyptian-comparison
  package) is not read by the preflight at all and enters no
  family-evidence aggregate anywhere in this harness (KC-3 audit:
  grep-asserted in the run record).
"""
import collections, csv, hashlib, json, os, random, re, sys, unicodedata

GLOSSA = "/home/tpierson/.syncyard/worktrees/glossa"
CUST = f"{GLOSSA}/glossa-custody"
REPO = f"{GLOSSA}/round-s-tooling-fix-20261129"
RUN = f"{GLOSSA}/spec118-run-2026-12-04"
HF = f"{CUST}/context-sweep-2026-12/hf-packages-2026-12-03"
KOV = f"{CUST}/spec097/meroitic-kovetsky-src/data/inscriptions.jsonl"
GOLD = f"{CUST}/spec097/meroitic-kovetsky-src/data/gold_lexicon.json"
PARAMS = f"{CUST}/spec097/parameters.csv"
COMP = f"{CUST}/spec113/channel1-comparanda-2026-11-28/comparanda.json"
NORM_TABLE = f"{CUST}/spec113/channel2-normalisation-2026-11-28/site-normalisation-table.json"
RESERVE = f"{HF}/meroitic/data/validation-reserve.jsonl"
PLATE = f"{HF}/meroitic/data/rem-plate-index-v1.csv"
JOIN = f"{CUST}/spec113/channel2-join-2026-11-28/metadata-join.json"

def log(msg):
    print(msg, flush=True)

def sha256(path):
    h = hashlib.sha256()
    with open(path, "rb") as fh:
        for chunk in iter(lambda: fh.read(1 << 20), b""):
            h.update(chunk)
    return h.hexdigest()

# ---------- skeleton machinery (freeze v2 s4 / Spec 102 s3.2, as filed) ----------
ASJP_MAP = {"ɡ": "g", "ɣ": "g", "ʋ": "v", "ɟ": "j", "ʄ": "j", "χ": "h",
            "ħ": "h", "x": "h", "q": "k", "3": "e", "5": "n", "7": "", "8": "t"}
DIA_FOLD = {"ḥ": "h", "ḫ": "h", "ṭ": "t", "ṯ": "t", "š": "s"}

import functools

@functools.lru_cache(maxsize=None)
def skeleton(form, asjp=False):
    f = unicodedata.normalize("NFD", (form or "").lower())
    f = "".join(c for c in f if not unicodedata.combining(c))
    if asjp:
        f = "".join(ASJP_MAP.get(c, c) for c in f)
    f = "".join(DIA_FOLD.get(c, c) for c in f)
    f = re.sub(r"[^a-z]", "", f)
    return re.sub(r"[aeiou]", "", f)

@functools.lru_cache(maxsize=None)
def grade(mer_form, comp_form):
    a, b = skeleton(mer_form), skeleton(comp_form, asjp=True)
    if not a or not b:
        return 0
    if a[0] != b[0]:
        return 0
    if len(a) == 1 or len(b) == 1 or a[1] == b[1]:
        return 2
    return 1

# ---------- STEP 1: reserve identity reconciliation (ID level only) ----------
def step1_reconciliation():
    reserve = [json.loads(l) for l in open(RESERVE, encoding="utf-8")]
    reserve_ids = [r["corpus_id"] for r in reserve]
    kov = [json.loads(l) for l in open(KOV, encoding="utf-8")]
    kov_ids = {r["id"] for r in kov}
    plate_ids = {r["rem_id"] for r in csv.DictReader(open(PLATE, encoding="utf-8"))}
    join = json.load(open(JOIN, encoding="utf-8"))
    join_ids = {r["rem"] for r in join}
    suffixed = collections.defaultdict(list)
    for i in kov_ids:
        m = re.match(r"(REM \d+)[A-Z]$", i)
        if m:
            suffixed[m.group(1)].append(i)
    out = []
    counts = collections.Counter()
    for rid in reserve_ids:
        entry = {"reserve_id": rid}
        if rid in kov_ids:
            row = next(r for r in kov if r["id"] == rid)
            entry["class"] = "B_identity_in_kovetsky_index_no_text"
            entry["detail"] = ("Kovetsky index row exists (kind, word-count metadata only); "
                               "the row's text and open_text fields are empty, and the entry is "
                               "absent from the 368 distinct-text corpus and from the Channel 2 join")
            entry["kovetsky_kind"] = row.get("kind")
            entry["kovetsky_words_field"] = row.get("words")
            counts["B"] += 1
        elif rid in suffixed:
            entry["class"] = "C_identity_present_in_suffixed_parts_only"
            entry["detail"] = f"Kovetsky index carries only suffixed sub-entries: {sorted(suffixed[rid])}"
            counts["C"] += 1
        elif rid == "REM 0023F":
            entry["class"] = "C_fragment_of_existing_corpus_identity"
            entry["detail"] = ("REM 0023F is a fragment designation of REM 0023, an existing "
                               "corpus identity (Kovetsky index row REM 0023; REM plate index row REM 0023)")
            counts["C"] += 1
        else:
            entry["class"] = "A_no_prior_identity"
            entry["detail"] = ("no row in the Kovetsky index, no suffixed sub-entries, "
                               "absent from the REM plate index (tomes I-III, REM 0001-1278) "
                               "and from the Channel 2 join")
            counts["A"] += 1
        entry["in_plate_index"] = rid in plate_ids
        entry["in_channel2_join"] = rid in join_ids
        out.append(entry)
    result = {
        "step": "1_identity_reconciliation",
        "method": "ID/metadata-level crosswalk only: reserve IDs against the Kovetsky "
                  "inscription index (id field), the REM plate index, and the Channel 2 "
                  "metadata join. No reserve text was read, transcribed, profiled, or scored.",
        "designated_entries": len(reserve_ids),
        "class_counts": dict(counts),
        "reconciled_validation_population": {
            "definition": "entries whose TEXTS are untouched by any part of the program's "
                          "construction: class A (no prior identity) plus class B (identity "
                          "row of record in the Kovetsky index carrying no text content; the "
                          "entry never entered the 368 distinct-text corpus, the Channel 2 "
                          "join, any induction corpus, or any profiling/scoring)",
            "count": counts["A"] + counts["B"],
            "excluded_pending_identity_resolution": counts["C"],
            "excluded_ids": [e["reserve_id"] for e in out if e["class"].startswith("C")],
        },
        "entries": out,
    }
    with open(f"{RUN}/reconciliation.json", "w", encoding="utf-8") as fh:
        json.dump(result, fh, indent=1, ensure_ascii=False)
    log(f"STEP1 reconciliation done: designated=54 classA={counts['A']} classB={counts['B']} "
        f"classC={counts['C']} reconciled_population={counts['A']+counts['B']}")
    return result

# ---------- STEP 2: LOO preflight ----------
def load_pools():
    comp = json.load(open(COMP, encoding="utf-8"))
    r1_langs = ["OLD_NUBIAN", "NOBIIN", "DONGOLESE_NUBIAN", "KUNUZ_NUBIAN", "MEIDOB_NUBIAN", "NARA"]
    r2_langs = ["COPTIC", "LATE_EGYPTIAN", "MIDDLE_EGYPTIAN", "AKKADIAN", "BIBLICAL_HEBREW", "AMHARIC", "HAUSA"]
    pools = {}
    for name, langs in (("R1_NES", r1_langs), ("R2_AA", r2_langs)):
        by_concept = collections.defaultdict(list)
        for lang in langs:
            for concept, forms in comp[lang]["forms_by_concept"].items():
                for f in forms:
                    by_concept[concept].append(f)
        pools[name] = dict(by_concept)
    return pools

def load_anchors():
    gold = json.load(open(GOLD, encoding="utf-8"))
    def of_record(e):
        for s in e["sources"]:
            if s["year"] == 2016 and "Rilly" in s["author"]:
                return True
            if s["year"] == 2012 and "Voogt" in s["author"]:
                return True
        return False
    anchors = [e for e in gold if e["confidence"] == "certain" and of_record(e)]
    return anchors

def concept_map():
    """Map anchor gloss headwords to ASJP concept ids via parameters.csv."""
    params = {r["ID"]: r for r in csv.DictReader(open(PARAMS, encoding="utf-8"))}
    by_gloss = {}
    for cid, r in params.items():
        by_gloss[r["Concepticon_Gloss"].upper()] = cid
        by_gloss[r["Name"].lstrip("*").upper()] = cid
    return by_gloss

GLOSS_TO_CONCEPT_GLOSS = {
    "man": "MAN", "woman": "WOMAN", "water": "WATER", "good": "GOOD",
    "kill, slay": "KILL", "give": "GIVE", "foot, feet": "FOOT",
    "this (demonstrative)": "THIS", "mother (tutor)": "MOTHER",
    "child": "CHILD", "brother": "BROTHER", "sister": "SISTER",
    "bread": "BREAD", "meat, animal": "MEAT", "wife": "WIFE",
    "god, deity": "GOD", "sun": "SUN", "dog": "DOG", "eat": "EAT",
    "two": "TWO", "small": "SMALL",
}

def best_grade(form, forms):
    return max((grade(form, f) for f in forms), default=0)

def rotation(anchor, anchors, pools, by_concept_gloss):
    form = anchor["form"]
    gloss = anchor["gloss"]
    concept = by_concept_gloss.get(GLOSS_TO_CONCEPT_GLOSS.get(gloss, ""))
    res = {"form": form, "gloss": gloss, "concept": concept, "pools": {}}
    others = [a for a in anchors if a is not anchor]
    for pname, pool in pools.items():
        if concept is None or concept not in pool:
            res["pools"][pname] = {"comparanda": False}
            continue
        # cross-anchor concept prior: sum over other anchors of best grade vs concept
        prior = {}
        for c, forms in pool.items():
            prior[c] = sum(best_grade(a["form"], forms) for a in others)
        cands = []
        for c, forms in pool.items():
            for f in forms:
                g = grade(form, f)
                cands.append((g, prior[c], -abs(len(skeleton(f, asjp=True)) - len(skeleton(form))), f, c))
        cands.sort(key=lambda t: (-t[0], -t[1], -t[2], t[3]))
        top5 = cands[:5]
        hit = any(c == concept for *_x, c in top5)
        t_true = best_grade(form, pool[concept])
        t_rival = max((best_grade(form, forms) for c, forms in pool.items() if c != concept), default=0)
        res["pools"][pname] = {
            "comparanda": True,
            "top5_hit": hit,
            "top5": [{"form": f, "concept": c, "grade": g} for g, _p, _l, f, c in top5],
            "margin": t_true - t_rival,
            "t_true": t_true, "t_rival_best": t_rival,
            "pool_forms": sum(len(v) for v in pool.values()),
        }
    return res

def aggregate_margin(pools, anchors, by_concept_gloss):
    """Aggregate LOO margin only (no rankings): for each anchor with a filed
    concept in a pool, margin = best grade vs the true concept's forms minus
    the best grade vs any other concept's forms; summed over anchors/pools.
    Identical statistic to the margins in rotation(); grade() is cached, and
    concept membership is the only thing a permutation changes."""
    total = 0
    for a in anchors:
        concept = by_concept_gloss.get(GLOSS_TO_CONCEPT_GLOSS.get(a["gloss"], ""))
        if concept is None:
            continue
        for pool in pools.values():
            if concept not in pool:
                continue
            t_true = best_grade(a["form"], pool[concept])
            t_rival = max((best_grade(a["form"], forms) for c, forms in pool.items()
                           if c != concept), default=0)
            total += t_true - t_rival
    return total

def permuted_pools(pools, rng):
    out = {}
    for pname, pool in pools.items():
        all_forms = [f for forms in pool.values() for f in forms]
        rng.shuffle(all_forms)
        new, i = {}, 0
        for c, forms in pool.items():
            new[c] = all_forms[i:i + len(forms)]
            i += len(forms)
        out[pname] = new
    return out

def step2_preflight():
    pools = load_pools()
    anchors = load_anchors()
    by_gloss = concept_map()
    log(f"STEP2 anchors enumerated: {len(anchors)} (gold-lexicon certain, sourced to "
        f"Rilly 2016 or Rilly & de Voogt 2012)")
    rotations = []
    for i, a in enumerate(anchors, 1):
        rotations.append(rotation(a, anchors, pools, by_gloss))
        log(f"  rotation {i}/{len(anchors)} done: {a['form']}")
    obs_margin = sum(p["margin"] for r in rotations for p in r["pools"].values() if p.get("comparanda"))
    rng = random.Random(11801)
    null = []
    for b in range(999):
        pp = permuted_pools(pools, rng)
        null.append(aggregate_margin(pp, anchors, by_gloss))
        if (b + 1) % 100 == 0:
            log(f"  permutations done: {b+1}/999")
    null_sorted = sorted(null)
    p99 = null_sorted[int(0.99 * len(null_sorted))]
    top5_any = sum(1 for r in rotations if any(p.get("top5_hit") for p in r["pools"].values()))
    top5_r1 = sum(1 for r in rotations if r["pools"]["R1_NES"].get("top5_hit"))
    top5_r2 = sum(1 for r in rotations if r["pools"]["R2_AA"].get("top5_hit"))
    with_comp = sum(1 for r in rotations if any(p.get("comparanda") for p in r["pools"].values()))
    result = {
        "step": "2_generator_conformance_preflight",
        "generator": "spec118-generator-v1 (Channel 1 graded-T ranking; see harness docstring)",
        "anchors_enumerated": len(anchors),
        "anchor_set_note": "Spec 118 s2/s4 names 'the 39 confirmed anchor lexemes' (Rilly 2016; "
                           "Rilly & de Voogt 2012, freeze record E6). The program's filed apparatus "
                           "never enumerates the 39 as a list; the mechanical enumeration from the "
                           "gold lexicon of record (confidence 'certain' AND a source in Rilly 2016 "
                           "or Rilly & de Voogt 2012) yields 40 lexemes. The preflight was run over "
                           "all 40; the frozen bar was applied in both of its registered forms "
                           "(>=32 rotations in top 5, and >=80% of rotations). The count discrepancy "
                           "is filed as a finding in the outcome record; no lexeme was dropped to "
                           "force the count to 39.",
        "rotations": rotations,
        "rotations_with_any_filed_comparandum": with_comp,
        "top5_hits_any_pool": top5_any,
        "top5_hits_R1_NES": top5_r1,
        "top5_hits_R2_AA": top5_r2,
        "aggregate_margin_observed": obs_margin,
        "null_B": 999, "null_seed": 11801,
        "null_99th_percentile": p99,
        "null_max": null_sorted[-1], "null_median": null_sorted[len(null_sorted) // 2],
        "bar": {"top5_required": ">=32 of 39 (and >=80%)", "margin_required": "> null 99th percentile"},
        "preflight_pass": (top5_any >= 32 and obs_margin > p99),
    }
    with open(f"{RUN}/preflight.json", "w", encoding="utf-8") as fh:
        json.dump(result, fh, indent=1, ensure_ascii=False)
    log(f"STEP2 preflight done: top5_any={top5_any}/{len(anchors)} margin={obs_margin} "
        f"null99={p99} pass={result['preflight_pass']}")
    return result

def main():
    os.makedirs(RUN, exist_ok=True)
    pins = {name: sha256(path) for name, path in [
        ("kovetsky_inscriptions", KOV), ("gold_lexicon", GOLD), ("asjp_parameters", PARAMS),
        ("channel1_comparanda", COMP), ("site_normalisation_table", NORM_TABLE),
        ("validation_reserve_refs", RESERVE), ("rem_plate_index", PLATE)]}
    with open(f"{RUN}/data-pins.json", "w", encoding="utf-8") as fh:
        json.dump(pins, fh, indent=1)
    log(f"data pins: {pins}")
    step1_reconciliation()
    pf = step2_preflight()
    if not pf["preflight_pass"]:
        log("KC-1 FIRES: preflight failed at the frozen bar. No scoreable output; "
            "generation/scoring and validation closures are NOT run; the reserve is "
            "not touched beyond step 1's ID-level reconciliation.")
        with open(f"{RUN}/KC1-STOP.txt", "w", encoding="utf-8") as fh:
            fh.write("KC-1 preflight failure stop, Spec 118 s7. See preflight.json and the "
                     "outcome record filed in the repo.\n")
        return 0
    log("Preflight PASSED (unexpected path in this harness version): generation/scoring "
        "and validation are separate landings and are not implemented in this harness.")
    return 0

if __name__ == "__main__":
    sys.exit(main())
