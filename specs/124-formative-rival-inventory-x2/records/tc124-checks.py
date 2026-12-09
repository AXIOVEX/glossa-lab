#!/usr/bin/env python3
"""Spec 124 registration checks: TC-124-01..TC-124-04, executed at
registration (TC-124-05 belongs to the execution landing).

Honesty note (audit F-4): TC-120-04 claimed a no-gap property and
implemented it as substring checks on the spec text, which cannot
detect a gap. These checks are scoped to what they can actually
prove: TC-124-01 proves the package's form; TC-124-02 proves the
filed inventory reproduces from the pinned custody files;
TC-124-03 EXECUTES the registered percentile estimator on synthetic
distributions with known percentiles (it does not inspect text);
TC-124-04 verifies that every decision point the audit enumerated
is pinned in spec.md and that the inventory's basis block agrees
with the basis decision points. TC-124-04 is a completeness check
over an enumerated list, not a proof that the prose admits no other
ambiguity; that residue is what the audit process is for."""
import json, hashlib, math, os, re, subprocess, sys, tempfile
HERE = os.path.dirname(os.path.abspath(__file__))
SPEC_DIR = os.path.dirname(HERE)
KOV = "/home/tpierson/.syncyard/worktrees/glossa/glossa-custody/spec097/meroitic-kovetsky-src/data"
fails = []
def check(name, cond, detail=""):
    print(("PASS " if cond else "FAIL ") + name + ((" :: " + detail) if detail else ""))
    if not cond: fails.append(name)

# ---------- TC-124-01 package form ----------
claims_md = open(os.path.join(SPEC_DIR, "claims.md"), encoding="utf-8").read()
spec_md = open(os.path.join(SPEC_DIR, "spec.md"), encoding="utf-8").read()
bundle = json.load(open(os.path.join(SPEC_DIR, "aee-claims.json"), encoding="utf-8"))
ids_md = re.findall(r"\*\*(C124-\d) —", claims_md)
ids_json = [c["id"] for c in bundle["claims"]]
check("TC-124-01 ids/order", ids_md == ids_json == [f"C124-{i}" for i in range(1, 7)], str(ids_json))
check("TC-124-01 falsifiers in claims.md", claims_md.count("*Falsifier:*") == 6 and claims_md.count("*Does not establish:*") == 6)
check("TC-124-01 falsifiers in bundle", all(c["falsification_tests"] and "Does not establish" in c["text"] for c in bundle["claims"]))
for token in ["E-1", "E-7", "G-124-1", "RD-1", "RD-6", "KC-1", "KC-5", "nearest-rank",
              "Random(12401)", "validated-template", "Non-interference"]:
    check(f"TC-124-01 spec carries {token}", token in spec_md)

# ---------- TC-124-02 inventory reproduction ----------
def sha(p):
    h = hashlib.sha256()
    with open(p, "rb") as f:
        for chunk in iter(lambda: f.read(1 << 20), b""): h.update(chunk)
    return h.hexdigest()
check("TC-124-02 lexicon pin", sha(f"{KOV}/gold_lexicon.json") == "1215f194be37d3c03c22638a0710e55f4e5d80bc306b6fbd61b42ea7cc0c4055")
check("TC-124-02 morphology pin", sha(f"{KOV}/gold_morphology.json") == "644a148d55adb1a72d2179cffebc9357fd14f3e750b34b5c54ce9cb5f943362d")
check("TC-124-02 corpus pin", sha(f"{KOV}/inscriptions.jsonl") == "1e91e3a0c52626482bc4015b597df862e7818602dab48a7e870240ab2e567bc4")
filed = json.load(open(os.path.join(HERE, "control-inventory-2026-12-07.json"), encoding="utf-8"))
with tempfile.NamedTemporaryFile("w", suffix=".json", delete=False) as tf:
    tmp = tf.name
r = subprocess.run([sys.executable, os.path.join(HERE, "build_inventory.py"), tmp], capture_output=True, text=True)
check("TC-124-02 builder reruns", r.returncode == 0, r.stderr[-200:] if r.returncode else "")
rebuilt = json.load(open(tmp, encoding="utf-8"))
check("TC-124-02 reproduction (parsed content equal)", rebuilt == filed)
def pooled(sec, part): return sum(e[part]["occurrences"] for e in filed[sec])
check("TC-124-02 basis texts", filed["basis"]["distinct_texts"] == 368 and filed["basis"]["dev_texts"] == 335 and filed["basis"]["held_texts"] == 33)
check("TC-124-02 lexical 15 / 643 / 40", len(filed["lexical_controls"]) == 15 and pooled("lexical_controls", "dev") == 643 and pooled("lexical_controls", "held") == 40)
check("TC-124-02 formative 8 / 177 / 30", len(filed["formative_controls"]) == 8 and pooled("formative_controls", "dev") == 177 and pooled("formative_controls", "held") == 30)
check("TC-124-02 tier2 3, uncounted", len(filed["formative_tier2_not_counted"]) == 3)
check("TC-124-02 name 13 / 200 / 25", len(filed["name_template_controls"]) == 13 and pooled("name_template_controls", "dev") == 200 and pooled("name_template_controls", "held") == 25)
check("TC-124-02 formula 3 / 6 / 0", len(filed["formula_template_controls"]) == 3 and pooled("formula_template_controls", "dev") == 6 and pooled("formula_template_controls", "held") == 0)
check("TC-124-02 exclusions 49 + 14", len(filed["excluded_register"]["lexicon"]) == 49 and len(filed["excluded_register"]["morphology"]) == 14)
gold = json.load(open(f"{KOV}/gold_lexicon.json")); morph = json.load(open(f"{KOV}/gold_morphology.json"))
accounted_lex = ({e["form"] for e in filed["lexical_controls"]} | {"qo", "kelw"}
                 | {e["form"] for e in filed["name_template_controls"]}
                 | {e["form"] for e in filed["formula_template_controls"]} | set(filed["excluded_register"]["lexicon"]))
check("TC-124-02 all 82 lexicon entries accounted", accounted_lex == {e["form"] for e in gold}, f"{len(accounted_lex)} accounted")
accounted_morph = ({e["form"] for e in filed["formative_controls"] if e["form"].startswith("-")}
                   | {e["form"] for e in filed["formative_tier2_not_counted"] if e["form"].startswith("-")}
                   | set(filed["excluded_register"]["morphology"]) | {"tedḫe", "terike", "yetmde"})
check("TC-124-02 all 26 morphology entries accounted", accounted_morph == {e["form"] for e in morph}, f"{len(accounted_morph)} accounted")
cands = {c["form"]: (c["dev"]["occurrences"], c["held"]["occurrences"]) for c in filed["candidates"]}
check("TC-124-02 candidate profiles", cands == {"soreyi": (137, 10), "asoreyi": (23, 2), "xolkete": (23, 1), "pxolkete": (20, 0), "xolkte": (16, 2), "wisi": (10, 0)}, str(cands))
check("TC-124-02 gap filed", filed["gap"]["counted"] == 8 and filed["gap"]["required"] == 10)

# ---------- TC-124-03 estimator correctness (executed, not inspected) ----------
def nearest_rank_p99(values):
    s = sorted(values)
    return s[math.ceil(0.99 * len(s)) - 1]
check("TC-124-03 p99 of 1..999 is 990", nearest_rank_p99(list(range(1, 1000))) == 990)
check("TC-124-03 p99 of constant is the constant", nearest_rank_p99([4.46] * 999) == 4.46)
check("TC-124-03 p99 of 1..100 is 99", nearest_rank_p99(list(range(1, 101))) == 99)
check("TC-124-03 filed (wrong) index differs", sorted(range(1, 1000))[int(0.99 * 999) - 1] == 989)

# ---------- TC-124-04 decision-point completeness ----------
DECISIONS = {
 "F-1 remainder basis": "on\nthe basis of §3",
 "F-2 reporting duties": "discharge item by item",
 "F-3 exclusion set exhaustive": "Exactly four filed counting forms are excluded",
 "F-4 percentile estimator": "nearest-rank",
 "F-4 null size": "B = 999",
 "F-4/F-5 RNG stream": "Random(12401)",
 "F-5 decomposition priority": "in the order **ps, a,",
 "F-6 self-check comparison set": "The comparison set is the\nfour pooled templates only",
 "F-7 zero-occurrence artefact rule": "no\nbest rival exists",
 "F-8 norm_form operative definition": "defined operatively",
 "F-9 validated-template rule": "not a\nvalidated template",
 "bar leg (i)": "≥ 3",
 "bar leg (ii)": "≥ 10 nats",
 "self-check threshold": "≥ 10 pooled held",
 "smoothing basis": "per feature\ncategory",
}
for name, pin in DECISIONS.items():
    check(f"TC-124-04 pinned: {name}", pin in spec_md, pin.replace("\n", " "))
check("TC-124-04 inventory basis agrees", filed["basis"]["partition"].startswith("SHA-256(text) mod 10") and "norm_form" in filed["basis"]["matching"])

print("RESULT:", "FAIL " + str(fails) if fails else "ALL PASS")
sys.exit(1 if fails else 0)
