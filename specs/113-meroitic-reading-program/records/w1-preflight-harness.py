#!/usr/bin/env python3
"""Spec 113 W1 - Channel 1 comparanda assembly + conformance preflight.

Assembly: extracts the Channel 1 comparator material from the ASJP
lists of record (custody spec097, CC BY 4.0) and the frozen vocabulary
of record (Spec 097 freeze v3, repo record) into the Spec 113 custody
home, with a hash manifest. Preflight: the design and floors are filed
in records/w1-comparanda-assembly-and-preflight-2026-11-28.md BEFORE
this harness's preflight section is run; the harness refuses to run
the preflight unless invoked with --run-preflight after the design
record's hash is supplied via --design-pin.

Machinery of record: Spec 097 pipeline-v2 (skeleton, asjp_skel,
norm_form, match, gloss_score) imported unchanged from the
meroitic-scratch pin; the graded pair score is Spec 102 spec.md S3.2.
No Meroitic candidate is scored. The preflight runs on comparator
control pairs and on the frozen vocabulary's filed Stage 4.2 behaviour.
No Otten material is read.
"""
import argparse, collections, csv, hashlib, json, os, random, sys

TOWER_BASE = "/home/tpierson/.syncyard/worktrees/glossa"
PIPELINE = f"{TOWER_BASE}/meroitic-scratch/campaign/pipeline-v2.py"
ASJP_DIR = f"{TOWER_BASE}/glossa-custody/spec097"
REPO = f"{TOWER_BASE}/spec113-reg-20261128"
FREEZE_V3 = f"{REPO}/specs/097-meroitic-reproduction-benchmark/records/freeze-v3-vocabulary-2026-11-22.json"
APPENDIX_DIR = f"{TOWER_BASE}/glossa-custody/spec102/prep-2026-11-27"
OUT = f"{TOWER_BASE}/glossa-custody/spec113/channel1-comparanda-2026-11-28"

sys.path.insert(0, os.path.dirname(PIPELINE))
# pipeline-v2 dispatches on sys.argv[1] at import; an unregistered mode
# string imports its functions without executing any mode (disclosed in
# the W1 record: the design mode's own data paths are pre-Syncyard and
# no mode of the pipeline is executed by this harness).
_OWN_ARGV = sys.argv[:]
sys.argv = ["pipeline-v2.py", "import-only"]
import importlib.util
spec = importlib.util.spec_from_file_location("pipeline_v2", PIPELINE)
p2 = importlib.util.module_from_spec(spec)
spec.loader.exec_module(p2)
sys.argv = _OWN_ARGV

SETS = {
    "nes_nubian": ["OLD_NUBIAN", "NOBIIN", "DONGOLESE_NUBIAN", "KUNUZ_NUBIAN", "MEIDOB_NUBIAN"],
    "nes_nara": ["NARA"],
    "nes_taman": ["TAMA", "MIISIIRII_TAMA", "ASSANGORI", "MARARIT"],
    "nes_nyima": ["AFITTI", "AMA_AFRICA"],
    "reconstructions": ["PROTO_NILE_NUBIAN", "PROTO_NUBIAN"],
    "afroasiatic_r2": ["COPTIC", "LATE_EGYPTIAN", "MIDDLE_EGYPTIAN", "AKKADIAN", "BIBLICAL_HEBREW", "AMHARIC", "HAUSA"],
    "egyptian_contact_layer": ["MIDDLE_EGYPTIAN", "LATE_EGYPTIAN", "COPTIC"],
}
ALL_LANGS = sorted({l for s in SETS.values() for l in s})

DESCENT_PAIRS = [("MIDDLE_EGYPTIAN", "LATE_EGYPTIAN"), ("LATE_EGYPTIAN", "COPTIC"),
                 ("OLD_NUBIAN", "NOBIIN"), ("DONGOLESE_NUBIAN", "KUNUZ_NUBIAN"),
                 ("NOBIIN", "DONGOLESE_NUBIAN"), ("AFITTI", "AMA_AFRICA")]
UNRELATED_PAIRS = [("NOBIIN", "HAUSA"), ("NARA", "AKKADIAN"),
                   ("DONGOLESE_NUBIAN", "AMHARIC"), ("MEIDOB_NUBIAN", "BIBLICAL_HEBREW"),
                   ("TAMA", "COPTIC")]
CONCEPT_FLOOR = 30  # preflight measurability floor, registered in the W1 record
FORWARD_FLOOR = 40  # any future Channel 1 scoring comparison (registered, not run)
PREFLIGHT_SEED = 113101
NPERM_PAIRS = 10000

def sha256(path):
    h = hashlib.sha256()
    with open(path, "rb") as fh:
        for chunk in iter(lambda: fh.read(1 << 20), b""):
            h.update(chunk)
    return h.hexdigest()

def load_asjp(lang_ids):
    want = set(lang_ids)
    out = collections.defaultdict(lambda: collections.defaultdict(list))
    with open(f"{ASJP_DIR}/forms.csv", encoding="utf-8") as fh:
        for r in csv.DictReader(fh):
            if r["Language_ID"] in want:
                out[r["Language_ID"]][int(r["Parameter_ID"])].append(r["Form"])
    return {k: dict(v) for k, v in out.items()}

def assemble():
    os.makedirs(OUT, exist_ok=True)
    data = load_asjp(ALL_LANGS)
    comp = {}
    for set_name, langs in SETS.items():
        for lang in langs:
            entry = data.get(lang, {})
            comp[lang] = {"sets": [s for s, ls in SETS.items() if lang in ls],
                          "concepts_covered": len(entry),
                          "forms_total": sum(len(v) for v in entry.values()),
                          "forms_by_concept": {str(c): fs for c, fs in sorted(entry.items())}}
    with open(f"{OUT}/comparanda.json", "w", encoding="utf-8") as fh:
        json.dump(comp, fh, ensure_ascii=False, indent=1, sort_keys=True)
    vocab = json.load(open(FREEZE_V3, encoding="utf-8"))
    s4 = [e for e in vocab if e.get("concept")]
    with open(f"{OUT}/frozen-vocabulary-s4.json", "w", encoding="utf-8") as fh:
        json.dump(s4, fh, ensure_ascii=False, indent=1, sort_keys=True)
    app_cov = json.load(open(f"{APPENDIX_DIR}/coverage-summary.json", encoding="utf-8"))
    with open(f"{OUT}/appendix-comparator-summary.json", "w", encoding="utf-8") as fh:
        json.dump({"source": "Rilly & de Voogt 2012 Appendix extraction, custody spec102/prep-2026-11-27",
                   "coverage_summary": app_cov}, fh, ensure_ascii=False, indent=1, sort_keys=True)
    manifest = {"assembled": "2026-11-28", "workstream": "Spec 113 W1 (Channel 1 comparanda assembly)",
                "sources": {
                    "asjp_forms_csv": {"path": "glossa-custody/spec097/forms.csv", "sha256": sha256(f"{ASJP_DIR}/forms.csv")},
                    "asjp_languages_csv": {"path": "glossa-custody/spec097/languages.csv", "sha256": sha256(f"{ASJP_DIR}/languages.csv")},
                    "asjp_parameters_csv": {"path": "glossa-custody/spec097/parameters.csv", "sha256": sha256(f"{ASJP_DIR}/parameters.csv")},
                    "freeze_v3_vocabulary": {"path": "specs/097-meroitic-reproduction-benchmark/records/freeze-v3-vocabulary-2026-11-22.json", "sha256": sha256(FREEZE_V3)},
                    "appendix_extraction_coverage": {"path": "glossa-custody/spec102/prep-2026-11-27/coverage-summary.json", "sha256": sha256(f"{APPENDIX_DIR}/coverage-summary.json")},
                    "appendix_mapping_table": {"path": "glossa-custody/spec102/prep-2026-11-27/mapping-table.csv", "sha256": sha256(f"{APPENDIX_DIR}/mapping-table.csv")},
                    "pipeline_v2": {"path": "meroitic-scratch/campaign/pipeline-v2.py", "sha256": sha256(PIPELINE)}},
                "outputs": {}}
    for fn in sorted(os.listdir(OUT)):
        if fn != "manifest.json":
            manifest["outputs"][fn] = sha256(f"{OUT}/{fn}")
    with open(f"{OUT}/manifest.json", "w", encoding="utf-8") as fh:
        json.dump(manifest, fh, ensure_ascii=False, indent=1, sort_keys=True)
    summary = {lang: {"concepts": comp[lang]["concepts_covered"], "forms": comp[lang]["forms_total"]} for lang in ALL_LANGS}
    summary["__s4__"] = {"entries": len(s4), "concepts": len({e["concept"] for e in s4})}
    return summary

def graded_pair_score(skel_a, skel_b):
    if not skel_a or not skel_b:
        return 0
    if p2.match(skel_a, skel_b):
        return 2
    return 1 if skel_a[0] == skel_b[0] else 0

def pair_T(forms_a, forms_b, concepts):
    total = 0
    for c in concepts:
        best = 0
        for fa in forms_a.get(c, []):
            for fb in forms_b.get(c, []):
                s = graded_pair_score(p2.asjp_skel(fa), p2.asjp_skel(fb))
                if s > best:
                    best = s
        total += best
    return total

def pair_preflight(forms_a, forms_b):
    concepts = sorted(set(forms_a) & set(forms_b))
    if len(concepts) < CONCEPT_FLOOR:
        return {"shared_concepts": len(concepts), "measured": False}
    t_obs = pair_T(forms_a, forms_b, concepts)
    rng = random.Random(PREFLIGHT_SEED)
    pool = [(c, f) for c in concepts for f in forms_b.get(c, [])]
    counts = {c: len(forms_b.get(c, [])) for c in concepts}
    ge = 0
    for _ in range(NPERM_PAIRS):
        shuffled = [f for (_, f) in pool]
        rng.shuffle(shuffled)
        sh, idx = {}, 0
        for c in concepts:
            sh[c] = shuffled[idx:idx + counts[c]]
            idx += counts[c]
        if pair_T(forms_a, sh, concepts) >= t_obs:
            ge += 1
    return {"shared_concepts": len(concepts), "measured": True, "T": t_obs,
            "p": (1 + ge) / (1 + NPERM_PAIRS), "nperm": NPERM_PAIRS, "seed": PREFLIGHT_SEED}

def preflight():
    data = load_asjp(ALL_LANGS)
    out = {"concept_floor": CONCEPT_FLOOR, "descent": {}, "unrelated": {}}
    for a, b in DESCENT_PAIRS:
        out["descent"][f"{a}->{b}"] = pair_preflight(data.get(a, {}), data.get(b, {}))
    for a, b in UNRELATED_PAIRS:
        out["unrelated"][f"{a}->{b}"] = pair_preflight(data.get(a, {}), data.get(b, {}))
    # Leg B: frozen vocabulary Stage 4.2 behaviour, pipeline-v2 unchanged.
    vocab = json.load(open(FREEZE_V3, encoding="utf-8"))
    # asjp_forms in pipeline-v2 reads its own DATA path; rebuild the same
    # shape from the custody CSV (hash-pinned in the manifest).
    def pool(lang_ids):
        want = set(lang_ids)
        byc = collections.defaultdict(list)
        with open(f"{ASJP_DIR}/forms.csv", encoding="utf-8") as fh:
            for r in csv.DictReader(fh):
                if r["Language_ID"] in want:
                    byc[int(r["Parameter_ID"])].append((r["Language_ID"], r["Form"]))
        return dict(byc)
    leg_b = {}
    for name, langs in (("R1", p2.NES_LANGS), ("R2", p2.AA_LANGS)):
        comp_forms = pool(langs)
        s, per, concepts = p2.gloss_score(vocab, comp_forms)
        p = p2.perm_p(vocab, comp_forms, s, nperm=100000, seed=20261120)
        leg_b[name] = {"S": s, "of_concepts": len(concepts), "concepts": concepts, "p": p,
                       "per_concept": {str(k): v for k, v in per.items()}}
    out["leg_b_frozen_vocabulary"] = leg_b
    return out

if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("--run-preflight", action="store_true")
    ap.add_argument("--design-pin", default="")
    a = ap.parse_args()
    result = {"assembly": assemble()}
    if a.run_preflight:
        if not a.design_pin:
            print("REFUSED: preflight requires the filed design record pin")
            sys.exit(2)
        result["design_pin_supplied"] = a.design_pin
        result["preflight"] = preflight()
    print(json.dumps(result, ensure_ascii=False, indent=1, sort_keys=True))
