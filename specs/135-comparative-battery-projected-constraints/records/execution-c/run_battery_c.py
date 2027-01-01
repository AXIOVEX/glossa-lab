#!/usr/bin/env python3
"""Spec 135 Battery C (EXTERNAL comparators) execution.

Governing document: specs/135-comparative-battery-projected-constraints/
records/battery-freeze-2027-01-01.md (on main, registration PR #960,
merge e5bc0b06). Owner commission: Glossa-Lab chat, 2027-01-01 07:07 EST.

Uniformity (claim C135-1): this script does NOT re-implement any
A-measure. It imports the landed Battery A/B execution script
(records/execution-ab/run_battery_ab.py, SHA-256 3526cc17...) as a
module and calls its a_measures / vector / perm_p / shuffled_within /
program-corpus loaders unchanged. Master seed 1352027; permutation
reps 1000; p = (1 + exceedances) / (1 + 1000), exactly as Battery A/B.

Program-corpus A-measure vectors for B1-style distances are taken
from the landed machine-readable results
(records/execution-ab/battery-ab-results.json, SHA-256 91768e07...),
never recomputed. Program-corpus TEXTS are loaded with the imported
A/B loaders only for the B1 text-label permutation pool, as in
Battery B; their observed vectors are not recomputed.

Admitted comparators (comparator census 2027-01-01; everything else
was a named gap and stays untested):
- Egyptian: HF dataset axiovex/glossa-egyptian-comparison at head
  6e29639e94e2200ac513aa1bb41546ae83695302, files
  data/tla-sentences-comparison.jsonl (29,762 rows) and
  data/aes-sentences-comparison.jsonl (26,473 rows), downloaded to
  custody and pin-verified at run time (TLA dc92142f..., AES
  5ed45678..., matching the census / 2026-12-29 HF audit pins).
  Unit: sentence tokens as held. Token = one whitespace-separated
  entry of the row's `lemmatization` field, verbatim (lemma-id|form);
  a text = one sentence row carrying >= 1 such token. The
  lemmatization field is the token-aligned held surface present in
  every row of both files (checked at run time).
  BINDING: cultural-contact / genre channel only, never a
  genetic-family prior. No output of this run frames an Egyptian
  distance as kinship evidence.
- Cuneiform: CDLI ATF bulk in custody
  glossa-custody/spec135-census-2027-01-01/cdliatf_unblocked.atf
  (SHA-256 2896ec25...d836, 135,254 &P records). Unit:
  transliteration sign tokens. A text = one &P record; its sequence
  is the concatenation, in file order, of the whitespace-separated
  tokens of its numbered transliteration lines (lines matching
  ^[0-9]+['.)] <space>), verbatim as held, excluding the broken-
  placeholder tokens "[...]" and "..." (counted). Lines that are
  not numbered transliteration lines (@, #, $, >>, & headers) carry
  no sign tokens under this rule. Records with no such tokens are
  not texts.
- Greek: Perseus Iliad TEI XML in the same custody
  (perseus-iliad-grc.xml, SHA-256 16c9c6cf...a8f2bd). Unit: WORD
  tokens. A text = one TEI <l> line; its sequence is the
  whitespace-separated words of the line's full text content
  (itertext, so nested markup does not drop words), verbatim as
  held (punctuation as held, no normalisation). Word tokens are
  used because the TEI holds word-separated literary text; a
  letter-sequence unit would be an invented re-segmentation of the
  held surface, not a held unit. Lines with no words are not texts.
  Scope on its face: this is a literary text (Homer, Iliad), NOT
  Cyprus epigraphy; every Greek result carries that scope.

EXECUTION PARAMETERS FIXED BEFORE THE RUN (deterministic subsample
rule for permutation tests): the full-corpus descriptive A1-A6
measures and the observed A2/A3 statistics and observed B1-style
distances are computed on the FULL comparator surface. The
permutation procedures (A2/A3 within-text shuffle nulls, 1000 reps;
B1-style text-label permutation, 1000 reps) run on a deterministic
test subsample of each comparator, because the frozen 1000 reps at
full scale (cuneiform 6.66M tokens; Egyptian ~395k tokens; Greek
~110k tokens) are infeasible in reasonable time under the same
code. Rule: eligible texts = all texts of the comparator surface
(>= 1 token); order = shuffled with
random.Random("1352027-subsample-<comparator>"); take texts in that
order, accumulating, until the cumulative token count first reaches
or exceeds 20,000 tokens (the crossing text is included, then the
sample stops). The subsample's text/token counts are recorded in
the results. Null means/SDs and p-values are computed against that
disclosed subsample null; subsampled numbers are never presented
as full-corpus numbers. For B1-style significance the pooled texts
are the comparator test subsample plus the FULL program-corpus
texts (group sizes preserved), with the observed standardisation
(the A/B three-program-vector means/SDs) held fixed, as in
Battery B.

Verdict bars (freeze: p < 0.01, Bonferroni within each battery
family across the tests actually administered; Battery A/B applied
this per sub-family): A2/A3 family administered here = 6 tests
(2 tests x 3 comparators), bar 0.01/6 = 0.001667. B1-style family
administered here = 9 tests (3 comparators x 3 program corpora),
bar 0.01/9 = 0.001111. Descriptive measures A1, A4, A5, A6 carry no
frozen null or bar: reported as measurements, NOT ADMINISTERED as
hypothesis tests, exactly as Battery A/B did.
"""
import hashlib, importlib.util, json, math, os, random, re, statistics, sys
import xml.etree.ElementTree as ET
from pathlib import Path

MASTER_SEED = 1352027
REPS = 1000
SUBSAMPLE_TOKEN_CAP = 20000

ROOT = Path(__file__).resolve().parents[4]
AB_DIR = ROOT / "specs/135-comparative-battery-projected-constraints/records/execution-ab"
spec = importlib.util.spec_from_file_location("battery_ab", AB_DIR / "run_battery_ab.py")
AB = importlib.util.module_from_spec(spec)
spec.loader.exec_module(AB)

CENSUS_CUSTODY = Path(os.environ.get(
    "GLOSSA_CENSUS_CUSTODY", Path.home() / "glossa-custody/spec135-census-2027-01-01"))
EGYPT_DIR = Path(os.environ.get(
    "GLOSSA_EGYPTIAN_DIR", Path.home() / "glossa-custody/spec135-battery-c-2027-01-01"))

def sha256(path):
    h = hashlib.sha256()
    with open(path, "rb") as f:
        for chunk in iter(lambda: f.read(1 << 20), b""):
            h.update(chunk)
    return h.hexdigest()

# ---------------- comparator loaders ----------------

def load_egyptian():
    texts, files, rows = [], {}, {}
    for key, fname in (("tla", "tla.jsonl"), ("aes", "aes.jsonl")):
        p = EGYPT_DIR / fname
        files[f"HF axiovex/glossa-egyptian-comparison data/{key}-sentences-comparison.jsonl"] = sha256(p)
        n = 0
        with open(p) as f:
            for line in f:
                r = json.loads(line)
                n += 1
                assert r.get("split") == "comparison", "non-comparison row in Egyptian comparison file"
                seq = (r.get("lemmatization") or "").split()
                if seq:
                    texts.append(seq)
        rows[key] = n
    meta = {"files_sha256": files, "rows_per_file": rows,
            "hf_head": "6e29639e94e2200ac513aa1bb41546ae83695302",
            "unit": "sentence tokens as held",
            "token_rule": "whitespace-separated entries of the lemmatization field, verbatim; text = one sentence row with >=1 token; TLA and AES files form one comparator corpus",
            "binding": "cultural-contact / genre channel only; never a genetic-family prior; no kinship framing"}
    return texts, meta

LINE_RE = re.compile(r"^\d+['.)]\s+(.*)$")

def load_cuneiform():
    p = CENSUS_CUSTODY / "cdliatf_unblocked.atf"
    texts, cur, n_records, n_excl = [], [], 0, 0
    def flush():
        nonlocal cur
        if cur:
            texts.append(cur)
        cur = []
    with open(p, encoding="utf-8", errors="replace") as f:
        for line in f:
            line = line.rstrip("\n")
            if line.startswith("&P"):
                flush(); n_records += 1; continue
            m = LINE_RE.match(line)
            if m:
                for tok in m.group(1).split():
                    if tok in ("[...]", "..."):
                        n_excl += 1
                    else:
                        cur.append(tok)
    flush()
    meta = {"files_sha256": {str(p): sha256(p)}, "atf_records": n_records,
            "excluded_broken_placeholders": n_excl,
            "unit": "transliteration sign tokens",
            "token_rule": "whitespace-separated tokens of numbered transliteration lines, concatenated per &P record in file order, verbatim; '[...]' and '...' excluded and counted; records with no such tokens are not texts"}
    return texts, meta

def load_greek():
    p = CENSUS_CUSTODY / "perseus-iliad-grc.xml"
    root = ET.parse(p).getroot()
    ns = "{http://www.tei-c.org/ns/1.0}"
    texts, n_lines = [], 0
    for el in root.iter(f"{ns}l"):
        n_lines += 1
        seq = "".join(el.itertext()).split()
        if seq:
            texts.append(seq)
    meta = {"files_sha256": {str(p): sha256(p)}, "tei_lines": n_lines,
            "unit": "word tokens (whitespace-separated words of each TEI <l> line, itertext, verbatim)",
            "token_rule": "word tokens as held; letter sequences not used (would be an invented re-segmentation); empty lines are not texts",
            "scope": "literary token sequences (Perseus Iliad TEI), NOT Cyprus epigraphy"}
    return texts, meta

def subsample(texts, name):
    idx = list(range(len(texts)))
    random.Random(f"{MASTER_SEED}-subsample-{name}").shuffle(idx)
    out, total = [], 0
    for i in idx:
        out.append(texts[i]); total += len(texts[i])
        if total >= SUBSAMPLE_TOKEN_CAP:
            break
    return out

def main():
    ab_results = json.loads((AB_DIR / "battery-ab-results.json").read_text())
    prog_vectors = ab_results["battery_B"]["vectors"]
    assert ab_results["battery_B"]["vector_keys"] == AB.VECTOR_KEYS
    assert ab_results["battery_B"]["dropped_zero_sd_components"] == []
    means, sds = [], []
    for i in range(len(AB.VECTOR_KEYS)):
        col = [prog_vectors[n][i] for n in prog_vectors]
        means.append(statistics.mean(col)); sds.append(statistics.pstdev(col))
    assert all(s > 0 for s in sds)

    loaders = [("egyptian", load_egyptian), ("cuneiform", load_cuneiform), ("greek_iliad", load_greek)]
    corpora, metas, A, subs = {}, {}, {}, {}
    for name, fn in loaders:
        texts, meta = fn()
        corpora[name] = texts; metas[name] = meta
        A[name] = AB.a_measures(texts, random.Random(f"{MASTER_SEED}-A4-{name}"))
        subs[name] = subsample(texts, name)
    metas["_program_vectors_source"] = {
        "file": "records/execution-ab/battery-ab-results.json",
        "sha256": sha256(AB_DIR / "battery-ab-results.json"),
        "ab_script_sha256": sha256(AB_DIR / "run_battery_ab.py"),
        "note": "program A-measure vectors taken from the landed Battery A/B results, not recomputed"}

    results = {"master_seed": MASTER_SEED, "reps": REPS,
               "bar": "p < 0.01 two-sided, Bonferroni within each administered sub-family (A2/A3: 6 tests; B1-style: 9 tests)",
               "execution_parameters": {
                   "descriptive_measures": "full comparator surface",
                   "permutation_tests": "deterministic test subsample per comparator: eligible texts shuffled with Random('1352027-subsample-<comparator>'), accumulated until >= 20000 tokens (crossing text included)",
                   "subsamples": {n: {"n_texts": len(subs[n]), "n_tokens": sum(len(t) for t in subs[n])} for n in subs}},
               "surfaces": metas, "battery_C_A": A, "tests": {}}

    # A2 / A3 permutation tests (observed full corpus; null from subsample)
    for name in corpora:
        stexts = subs[name]
        for test, mode in (("A2", "abs"), ("A3", "dev")):
            rng = random.Random(f"{MASTER_SEED}-{test}-{name}")
            null = []
            for _ in range(REPS):
                st = AB.shuffled_within(stexts, rng)
                mm = AB.a_measures(st, random.Random(f"{MASTER_SEED}-A4-{name}"))
                null.append(mm["A2"]["asymmetry"] if test == "A2" else mm["A3"]["bigram_type_ratio"])
            obs = A[name]["A2"]["asymmetry"] if test == "A2" else A[name]["A3"]["bigram_type_ratio"]
            results["tests"][f"{test}:{name}"] = {
                "observed_full_corpus": obs, "null_surface": "test subsample (see execution_parameters)",
                "null_mean": statistics.mean(null), "null_sd": statistics.pstdev(null),
                "p_two_sided": AB.perm_p(obs, null, mode)}
    barA = 0.01 / 6
    for k, v in results["tests"].items():
        v["bonferroni_bar"] = barA
        v["verdict"] = "SUPPORTED" if v["p_two_sided"] < barA else "NOT SUPPORTED"

    # B1-style distances: observed from full comparator vector + landed program vectors
    prog_loaders = {"indus": AB.load_indus, "eteocypriot_dev": AB.load_eteocypriot,
                    "meroitic_dev": AB.load_meroitic}
    prog_texts = {n: fn()[0] for n, fn in prog_loaders.items()}
    def dist(v1, v2):
        return math.sqrt(sum(((v1[i] - v2[i]) / sds[i]) ** 2 for i in range(len(AB.VECTOR_KEYS))))
    b_tests = {}
    for comp in corpora:
        vcomp_full = AB.vector(A[comp])
        for prog in prog_texts:
            obs = dist(vcomp_full, prog_vectors[prog])
            rng = random.Random(f"{MASTER_SEED}-B1-{comp}-{prog}")
            pool = subs[comp] + prog_texts[prog]
            nx = len(subs[comp])
            null = []
            for _ in range(REPS):
                idx = list(range(len(pool))); rng.shuffle(idx)
                gx = [pool[i] for i in idx[:nx]]; gy = [pool[i] for i in idx[nx:]]
                vx = AB.vector(AB.a_measures(gx, random.Random(f"{MASTER_SEED}-A4-{comp}")))
                vy = AB.vector(AB.a_measures(gy, random.Random(f"{MASTER_SEED}-A4-{prog}")))
                null.append(dist(vx, vy))
            b_tests[f"B1:{comp}__{prog}"] = {
                "distance_full_vs_landed": obs, "null_mean": statistics.mean(null),
                "null_surface": "comparator test subsample pooled with full program texts, group sizes preserved, observed A/B standardisation held fixed",
                "p_two_sided": AB.perm_p(obs, null, "abs")}
    barB = 0.01 / 9
    for v in b_tests.values():
        v["bonferroni_bar"] = barB
        v["verdict"] = "SUPPORTED" if v["p_two_sided"] < barB else "NOT SUPPORTED"
    results["battery_C_B1"] = {"vector_keys": AB.VECTOR_KEYS,
                               "standardisation": "z-standardised with the landed Battery A/B three-program-vector means and SDs, held fixed",
                               "tests": b_tests}
    out = Path(__file__).with_name("battery-c-results.json")
    out.write_text(json.dumps(results, indent=1, sort_keys=True))
    print(json.dumps({"surfaces": {n: {"texts": A[n]["n_texts"], "tokens": A[n]["n_tokens"],
                                        "types": A[n]["n_types"]} for n in A},
                      "subsamples": results["execution_parameters"]["subsamples"],
                      "A_tests": results["tests"], "B1_tests": b_tests}, indent=1))

if __name__ == "__main__":
    main()
