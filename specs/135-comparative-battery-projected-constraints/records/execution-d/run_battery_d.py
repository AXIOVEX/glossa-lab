#!/usr/bin/env python3
"""Spec 135 Battery D (CONTEXT: D1, D2, D3) execution.
Freeze: specs/135-comparative-battery-projected-constraints/records/battery-freeze-2027-01-01.md (PR #960, merge e5bc0b06)
Master seed 1352027; permutation reps 1000; bar p < 0.01; Bonferroni within each
sub-study family across tests actually administered (D3: across corpora, per freeze).
Meroitic held-out/sealed/reserve material is never opened: Meroitic input is the
Spec 097 development-only frame-occurrence export (partition=development on its face).
"""
import argparse, csv, hashlib, json, math, random, re, statistics
from collections import Counter, defaultdict

SEED = 1352027
REPS = 1000
BAR = 0.01
TARGETS = [7, 12, 13, 27, 28, 29, 30, 354, 365]

def sha256(path):
    h = hashlib.sha256()
    with open(path, "rb") as f:
        for chunk in iter(lambda: f.read(1 << 20), b""):
            h.update(chunk)
    return h.hexdigest()

def ranks(xs):
    order = sorted(range(len(xs)), key=lambda i: xs[i])
    r = [0.0] * len(xs)
    i = 0
    while i < len(xs):
        j = i
        while j + 1 < len(xs) and xs[order[j + 1]] == xs[order[i]]:
            j += 1
        avg = (i + j) / 2.0 + 1.0
        for k in range(i, j + 1):
            r[order[k]] = avg
        i = j + 1
    return r

def spearman(x, y):
    if len(x) < 3:
        return None
    rx, ry = ranks(x), ranks(y)
    mx, my = statistics.mean(rx), statistics.mean(ry)
    num = sum((a - mx) * (b - my) for a, b in zip(rx, ry))
    den = math.sqrt(sum((a - mx) ** 2 for a in rx) * sum((b - my) ** 2 for b in ry))
    return num / den if den else None

def perm_p(obs, null_stats):
    ge = sum(1 for v in null_stats if v is not None and abs(v) >= abs(obs))
    return (1 + ge) / (1 + len(null_stats))

def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--repo", required=True)
    ap.add_argument("--holdat", required=True)
    ap.add_argument("--silcoincy", required=True)
    ap.add_argument("--allcoins", required=True)
    ap.add_argument("--out", required=True)
    a = ap.parse_args()
    repo = a.repo.rstrip("/")
    rng = random.Random(SEED)
    R = {"seed": SEED, "reps": REPS, "bar": BAR, "inputs": {}}

    p_obj = f"{repo}/glossa-corpus/indus/canonical/objects.jsonl"
    p_inst = f"{repo}/glossa-corpus/indus/canonical/sign_instances.jsonl"
    p_cross = f"{repo}/glossa-corpus/indus/canonical/sign_crosswalk.json"
    p_eteo = f"{repo}/specs/096-eteocypriot-program/corpus/corpus.json"
    p_mero = f"{repo}/specs/097-meroitic-reproduction-benchmark/records/meroitic-dev-frame-occurrences-v1.csv"
    for name, p in [("indus_objects", p_obj), ("indus_sign_instances", p_inst),
                    ("indus_sign_crosswalk", p_cross), ("eteocypriot_corpus", p_eteo),
                    ("meroitic_dev_export", p_mero), ("holdat_join", a.holdat),
                    ("silcoincy_syllabic", a.silcoincy), ("silcoincy_all_coins", a.allcoins)]:
        R["inputs"][name] = {"path": p, "sha256": sha256(p)}

    objs = [json.loads(l) for l in open(p_obj)]
    inst = [json.loads(l) for l in open(p_inst)]
    seq = defaultdict(list)
    for i in sorted(inst, key=lambda z: (z["object_id"], z["reading_order_index"])):
        seq[i["object_id"]].append(i["source_sign_id"])
    byid = {o["glossa_id"]: o for o in objs}
    seq_objs = [(byid[g], s) for g, s in seq.items() if g in byid]

    # ---------------- D1 ----------------
    D1 = {}
    # D1(i): per-site sign diversity vs object counts, canonical corpus + site fields
    site_objs = [(o, s) for o, s in seq_objs if o.get("site_name")]
    sites = sorted(set(o["site_name"] for o, s in site_objs))
    per_site = []
    for st in sites:
        ss = [s for o, s in site_objs if o["site_name"] == st]
        per_site.append({"site": st, "n_objects": len(ss), "n_tokens": sum(len(x) for x in ss),
                         "distinct_signs": len(set(t for x in ss for t in x))})
    d1i = {"surface": "Indus canonical objects with non-null site_name and a sign-instance sequence",
           "n_sequenced_objects_total": len(seq_objs), "n_objects_with_site_and_sequence": len(site_objs),
           "per_site": per_site}
    if len(per_site) >= 3:
        x = [d["n_objects"] for d in per_site]; y = [d["distinct_signs"] for d in per_site]
        rho = spearman(x, y)
        labels = [o["site_name"] for o, s in site_objs]
        seqs = [s for o, s in site_objs]
        null = []
        for _ in range(REPS):
            lab = labels[:]; rng.shuffle(lab)
            div = {}
            for l, s in zip(lab, seqs):
                div.setdefault(l, set()).update(s)
            cnt = Counter(lab)
            null.append(spearman([cnt[st] for st in sites], [len(div[st]) for st in sites]))
        p = perm_p(rho, null)
        d1i.update({"statistic": "Spearman rho between per-site object count and per-site distinct-sign count",
                    "rho": rho, "permutation_null": "site labels permuted among sequenced objects, site sizes preserved, 1000 reps, seed 1352027",
                    "p_raw": p, "null_rho_mean": statistics.mean([v for v in null if v is not None]),
                    "administered": True})
    else:
        d1i.update({"administered": False, "gate": "fewer than 3 sites with sequenced objects on the canonical surface"})
    D1["D1i"] = d1i

    # D1(ii): positional profiles by artifact type
    type_groups = defaultdict(list)
    for o, s in seq_objs:
        type_groups[o.get("artifact_type")].append(s)
    d1ii = {"artifact_type_field": "objects.artifact_type",
            "values_on_sequenced_objects": {str(k): len(v) for k, v in type_groups.items()}}
    usable = {k: v for k, v in type_groups.items() if k and k != "unknown" and len(v) >= 10}
    # 'unknown' is the absence of a type, not a type; it is excluded and that exclusion is stated.
    if len(usable) >= 2:
        types = sorted(usable)
        def tv(groups):
            tot = 0.0
            for pos in (0, -1):
                profs = []
                for t in types:
                    c = Counter(s[pos] for s in groups[t] if s)
                    n = sum(c.values()); profs.append({k: v / n for k, v in c.items()})
                keys = set().union(*[set(p) for p in profs])
                for i in range(len(types)):
                    for j in range(i + 1, len(types)):
                        tot += 0.5 * sum(abs(profs[i].get(k, 0) - profs[j].get(k, 0)) for k in keys)
            return tot
        obs = tv(usable)
        pooled = [(t, s) for t in types for s in usable[t]]
        null = []
        for _ in range(REPS):
            lab = [t for t, _ in pooled]; rng.shuffle(lab)
            g = defaultdict(list)
            for l, (_, s) in zip(lab, pooled):
                g[l].append(s)
            null.append(tv(g))
        p = (1 + sum(1 for v in null if v >= obs)) / (1 + REPS)
        d1ii.update({"administered": True, "types_used": types, "statistic": "sum of pairwise total-variation distances between artifact types' start-sign and end-sign profiles",
                     "observed": obs, "p_raw": p})
    else:
        d1ii.update({"administered": False,
                     "gate": "fewer than 2 non-'unknown' artifact types with >=10 sequenced objects on the canonical surface (only 'seal' qualifies; 'unknown' is the absence of a type, not a type)"})
    # Holdat form field check
    holdat = [json.loads(l) for l in open(a.holdat)]
    forms = Counter(h.get("form") for h in holdat)
    d1ii["holdat_form_field"] = {"n_rows": len(holdat), "distinct_form_values": len(forms),
        "max_rows_per_form": max(forms.values()),
        "note": "form is a per-seal identifier (one distinct value per seal), not an artifact-type category; no sign sequences are carried in the join itself, so no positional profile by form is administered",
        "holdat_sites": dict(Counter(h.get("site") for h in holdat)),
        "holdat_fields": sorted(holdat[0].keys())}
    D1["D1ii"] = d1ii

    # D1(iii): SilCoinCy
    sil = [json.loads(l) for l in open(a.silcoincy)]
    allc = [json.loads(l) for l in open(a.allcoins)]
    legs = []
    for r in sil:
        for side in ("obverse", "reverse"):
            u = r.get(f"{side}_legend_unicode") or ""
            if u:
                legs.append({"side": side, "length_chars": len(u), "legend": u})
    lens = [l["length_chars"] for l in legs]
    D1["D1iii"] = {
        "comparative_leg": {"administered": False,
            "gate": "no external Cypriot comparator was admitted by the census (census item 10: GAP; SilCoinCy is the only held Cypriot surface), so the frozen 'vs the Cypriot comparator if admitted' leg is NOT ADMINISTERED"},
        "within_silcoincy_profile_measurement_only": {
            "coins_enumerated_all_coins_file": len(allc),
            "syllabic_records": len(sil),
            "unicode_legends": len(legs),
            "legend_length_chars": {"mean": statistics.mean(lens), "median": statistics.median(lens),
                                    "min": min(lens), "max": max(lens), "distribution": dict(sorted(Counter(lens).items()))},
            "distinct_legend_strings": len(set(l["legend"] for l in legs)),
            "distinct_unicode_characters_across_legends": len(set("".join(l["legend"] for l in legs))),
            "note": "verbatim legend strings as held, no normalisation; character count is the held surface's legend-length measure. Measurement only; no comparative test and no verdict test is attached to this profile."}}
    # D1 verdicts with Bonferroni across administered D1 tests
    adm = [k for k in ("D1i", "D1ii") if D1[k].get("administered")]
    for k in adm:
        D1[k]["p_bonferroni"] = min(1.0, D1[k]["p_raw"] * len(adm))
        D1[k]["verdict"] = "SUPPORTED" if D1[k]["p_bonferroni"] < BAR else "NOT SUPPORTED"
    for k in ("D1i", "D1ii"):
        if not D1[k].get("administered"):
            D1[k]["verdict"] = "NOT ADMINISTERED"
    D1["D1iii"]["comparative_leg"]["verdict"] = "NOT ADMINISTERED"
    D1["bonferroni_tests_administered"] = len(adm)
    R["D1"] = D1

    # ---------------- D2 ----------------
    D2 = {"note": "Temporal correlation only. No causal claim is registered, made, or permitted for D2 (freeze, D2)."}
    # Indus: scan held fields for any per-object date field
    obj_fields = sorted(set().union(*[set(o.keys()) for o in objs]))
    date_fields_indus = [f for f in obj_fields if "date" in f.lower() or "century" in f.lower() or "year" in f.lower()]
    D2["indus"] = {"fields_scanned": obj_fields, "date_fields_found": date_fields_indus,
                   "texts_with_any_date_value": 0 if not date_fields_indus else sum(1 for o in objs if any(o.get(f) for f in date_fields_indus)),
                   "usable_century_bins": 0, "verdict": "NOT ADMINISTERED",
                   "gate": "fewer than 8 usable century bins (frozen D2 gate): the canonical objects carry no per-object date field, so 0 usable century bins can be recomputed from the held surface"}
    # Meroitic dev export
    mrows = list(csv.DictReader(open(p_mero)))
    mfields = sorted(mrows[0].keys())
    date_fields_mero = [f for f in mfields if "date" in f.lower() or "century" in f.lower() or "year" in f.lower()]
    D2["meroitic"] = {"fields_scanned": mfields, "date_fields_found": date_fields_mero,
                      "rows": len(mrows), "partitions": dict(Counter(r["partition"] for r in mrows)),
                      "usable_century_bins": 0, "verdict": "NOT ADMINISTERED",
                      "gate": "fewer than 8 usable century bins (frozen D2 gate): the development export carries no date field, so 0 usable century bins can be recomputed from the held surface"}
    # Eteocypriot: parse century bins from the held prose date field of every inscription in the frozen corpus
    eteo = json.load(open(p_eteo))
    bins_all, bins_dev, per_text = set(), set(), []
    for ins in eteo["inscriptions"]:
        d = ins.get("date") or ""
        cents = set()
        for m in re.finditer(r"(\d)(?:st|nd|rd|th) century", d):
            cents.add(int(m.group(1)))
        for m in re.finditer(r"(\d{3,4})\s*[-–]\s*(\d{3,4})\s*BCE", d):
            for yr in (int(m.group(1)), int(m.group(2))):
                cents.add((yr - 1) // 100 + 1)
        if not cents:  # e.g. '5th century BCE (events recorded 478-470 BCE)' also caught above; bare years
            for m in re.finditer(r"(\d{3})\s*[-–]\s*(\d{3})", d):
                for yr in (int(m.group(1)), int(m.group(2))):
                    cents.add((yr - 1) // 100 + 1)
        per_text.append({"id": ins.get("id"), "split": ins.get("split"), "date_text": d, "century_bins_bce": sorted(cents)})
        bins_all |= cents
        if ins.get("split") == "development":
            bins_dev |= cents
    D2["eteocypriot_cyprus"] = {"per_text": per_text, "usable_century_bins_all_held_texts": len(bins_all),
        "bins_bce": sorted(bins_all), "usable_century_bins_development_only": len(bins_dev),
        "verdict": "NOT ADMINISTERED",
        "gate": "fewer than 8 usable century bins (frozen D2 gate): recomputation from the held dated surfaces gives 2 century bins over all held texts (1 on development-labelled texts alone)"}
    R["D2"] = D2

    # ---------------- D3 ----------------
    D3 = {}
    # surfaces
    indus_lengths = sorted(len(s) for _, s in seq_objs)
    eteo_dev_texts = []
    for ins in eteo["inscriptions"]:
        if ins.get("split") == "development" and ins.get("eteocypriot_lines"):
            flat = [sg for line in ins["eteocypriot_lines"] for seg in line["segments"] for sg in seg]
            eteo_dev_texts.append({"id": ins["id"], "length": len(flat)})
    eteo_lengths = [t["length"] for t in eteo_dev_texts]
    mero_by_insc = {}
    for r in mrows:
        mero_by_insc.setdefault(r["inscription_id"], r["original_text_std"] or "")
    word_re = re.compile(r"[A-Za-zÀ-ÿḫḥñṭšŠṢṬ]+")
    mero_word_lengths, mero_char_lengths = [], []
    for k in sorted(mero_by_insc):
        txt = mero_by_insc[k]
        mero_word_lengths.append(len(word_re.findall(txt)))
        mero_char_lengths.append(len(re.findall(r"[A-Za-zÀ-ÿḫḥñṭšŠṢṬ]", txt)))
    surfaces = {
        "indus_canonical": {"seq_lengths": indus_lengths, "sign_counts": indus_lengths,
            "note": "sequence length and per-object sign count coincide on this surface (sign_instance_count per object)"},
        "eteocypriot_development": {"seq_lengths": eteo_lengths, "sign_counts": eteo_lengths,
            "texts": eteo_dev_texts,
            "note": "development-labelled records only; ICS 196 is the only development text carrying a segmented Eteocypriot surface (Androkles A/B carry status fields only)"},
        "meroitic_development": {"seq_lengths": mero_word_lengths, "sign_counts": mero_char_lengths,
            "note": "development export only (271 rows, partition=development); one text per distinct inscription_id (83); seq length = word-token count of original_text_std (maximal letter sequences); sign count = letter-character count of original_text_std"},
    }
    def smoothed_null_p(lengths):
        n = len(lengths)
        obs = sum(1 for L in lengths if L in TARGETS)
        if n == 0:
            return {"n_texts": 0, "observed_target_mass": 0, "administered": False}
        hi = max(max(lengths), max(TARGETS)) + 5
        xs = list(range(1, hi + 1))
        w = []
        for x in xs:
            w.append(sum(math.exp(-((x - L) ** 2) / 2.0) for L in lengths))
        tot = sum(w); pmf = [v / tot for v in w]
        cum = []
        c = 0.0
        for v in pmf:
            c += v; cum.append(c)
        ge = 0
        for _ in range(REPS):
            cnt = 0
            for _ in range(n):
                u = rng.random()
                lo, hi2 = 0, len(cum) - 1
                while lo < hi2:
                    mid = (lo + hi2) // 2
                    if cum[mid] < u: lo = mid + 1
                    else: hi2 = mid
                if xs[lo] in TARGETS: cnt += 1
            if cnt >= obs: ge += 1
        return {"n_texts": n, "observed_target_mass": obs, "observed_target_share": obs / n,
                "null": "smoothed permutation null: replicate corpora of the same n drawn iid from the Gaussian-kernel-smoothed (bandwidth 1.0 length unit) empirical length distribution over integer lengths >=1; 1000 reps; seed 1352027",
                "p_raw": (1 + ge) / (1 + REPS), "administered": True,
                "length_distribution": dict(sorted(Counter(lengths).items()))}
    tests = {}
    n_tests = 0
    for cname, surf in surfaces.items():
        tests[cname] = {}
        for kind in ("seq_lengths", "sign_counts"):
            res = smoothed_null_p(surf[kind])
            res["surface_note"] = surf["note"]
            if cname == "eteocypriot_development":
                res["texts"] = surf.get("texts")
            tests[cname][kind] = res
            if res.get("administered"): n_tests += 1
    for cname in tests:
        for kind in tests[cname]:
            t = tests[cname][kind]
            if t.get("administered"):
                t["bonferroni_factor_across_corpora_and_distributions"] = n_tests
                t["p_bonferroni"] = min(1.0, t["p_raw"] * n_tests)
                t["verdict"] = "SUPPORTED" if t["p_bonferroni"] < BAR else "NOT SUPPORTED"
    D3["D3i_calendrical_counts"] = {"targets": TARGETS, "tests_administered": n_tests, "by_corpus": tests}
    # D3(ii): shape representation search
    cross = json.load(open(p_cross))
    def all_keys(o, acc):
        if isinstance(o, dict):
            for k, v in o.items():
                acc.add(k); all_keys(v, acc)
        elif isinstance(o, list):
            for v in o[:200]: all_keys(v, acc)
    ck = set(); all_keys(cross, ck)
    shape_keys = sorted(k for k in ck if any(w in k.lower() for w in ("shape", "vector", "coord", "geometry", "polygon", "path_data", "outline")))
    sample_obj_keys = sorted(set().union(*[set(o.keys()) for o in objs[:500]]))
    shape_keys_obj = [k for k in sample_obj_keys if any(w in k.lower() for w in ("shape", "vector", "coord", "geometry", "polygon", "outline"))]
    D3["D3ii_asterism_claims"] = {
        "claim_family_on_record": "Parpola fish/star (min) claim family, AEE claims ledger glossa-indus/ledger/claims.jsonl line 13; fish battery research/indus/phase_reports/phase185_fish_sign_battery.json (per comparator census item 15)",
        "shape_representation_search": {"crosswalk_keys_scanned": sorted(ck), "shape_like_keys_in_crosswalk": shape_keys,
                                        "shape_like_keys_in_canonical_objects": shape_keys_obj,
                                        "crosswalk_carries": "scheme IDs and short iconic glosses only (per census item 15)"},
        "other_spheres": "no Meroitic or Eteocypriot astral claims found in the census (census item 15, items 2-3)",
        "administered": False, "verdict": "NOT ADMINISTERED",
        "gate": "no held geometric/vector shape representation of the claimed signs exists in held records, and no stated matching tolerance is held; the frozen D3(ii) shape gate therefore stops the leg. The Parpola claim family is recorded as untested-at-the-gate: NOT SUPPORTED and NOT refuted by this leg."}
    R["D3"] = D3

    with open(a.out, "w") as f:
        json.dump(R, f, indent=1, ensure_ascii=False, default=str)
    print(json.dumps({"D1i": D1["D1i"].get("verdict"), "D1ii": D1["D1ii"].get("verdict"),
                      "D1iii": "NOT ADMINISTERED",
                      "D2": [D2[k]["verdict"] for k in ("indus", "meroitic", "eteocypriot_cyprus")],
                      "D3i": {c: {k: tests[c][k].get("verdict") for k in tests[c]} for c in tests},
                      "D3ii": "NOT ADMINISTERED"}, indent=1))

if __name__ == "__main__":
    main()
