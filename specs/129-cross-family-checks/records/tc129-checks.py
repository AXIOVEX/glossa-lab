#!/usr/bin/env python3
"""TC-129-01..04 — registration checks for Spec 129. Payload verdict = exit code.

Usage: tc129-checks.py [tc01|tc02|tc03|tc04|all]   (default: all)

Custody objects are located through GLOSSA_LEXICON_PATH,
GLOSSA_CORPUS_PATH, GLOSSA_POOLS_DIR and GLOSSA_PIPELINE_PATH.
The Spec 119 grid is read from the repository tree (this script lives
in specs/129-cross-family-checks/records/).
"""
import hashlib, json, os, re, sys

HERE = os.path.dirname(os.path.abspath(__file__))
SPEC_DIR = os.path.dirname(HERE)
REPO = os.path.abspath(os.path.join(HERE, "..", "..", ".."))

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


def sha256_file(p):
    h = hashlib.sha256()
    with open(p, "rb") as f:
        for chunk in iter(lambda: f.read(1 << 20), b""):
            h.update(chunk)
    return h.hexdigest()


def norm_ws(text):
    return re.sub(r"\s+", " ", text)


def tc01():
    fails = []
    claims_md = open(os.path.join(SPEC_DIR, "claims.md"), encoding="utf-8").read()
    spec_md = open(os.path.join(SPEC_DIR, "spec.md"), encoding="utf-8").read()
    bundle = json.load(open(os.path.join(SPEC_DIR, "aee-claims.json"), encoding="utf-8"))
    ids = [c["id"] for c in bundle["claims"]]
    want = [f"C129-{i}" for i in range(1, 8)]
    if ids != want:
        fails.append(f"aee-claims ids {ids} != {want}")
    for cid in want:
        if f"**{cid} " not in claims_md and f"**{cid} —" not in claims_md:
            fails.append(f"claims.md lacks {cid}")
    if claims_md.count("*Falsifier:*") != 7:
        fails.append("claims.md falsifier count != 7")
    if claims_md.count("*Does not establish:*") != 7:
        fails.append("claims.md does-not-establish count != 7")
    for c in bundle["claims"]:
        if not c.get("falsification_tests"):
            fails.append(f"{c['id']} lacks falsification_tests")
        if "Does not establish" not in c.get("text", ""):
            fails.append(f"{c['id']} text lacks does-not-establish")
    markers = [
        "## 1. Objective and commission", "## 2. The objects and the pins",
        "## 3. Per-slot family priors", "## 4. The governing rules",
        "## 5. Method M-1", "## 6. Method M-2", "## 7. Method M-3",
        "## 8. Conformance preflights", "## 9. Thresholds",
        "## 10. Sequencing and closure", "## 11. Non-interference",
        "## 12. Kill criteria",
        "Rule Q", "Rule A", "Rule L", "Rule B", "Rule N",
        "PF-0", "PF-1", "PF-2", "PF-3",
        "TH-1", "TH-2", "TH-3", "TH-4", "TH-5", "TH-6",
        "KC-1", "KC-2", "KC-3", "KC-4", "KC-5", "KC-6", "KC-7",
        "M-1", "M-2", "M-3",
    ]
    flat = norm_ws(spec_md)
    for m in markers:
        if norm_ws(m) not in flat:
            fails.append(f"spec.md lacks marker: {m}")
    return fails


def tc02():
    fails = []
    lex = os.environ.get("GLOSSA_LEXICON_PATH", "")
    if not lex or not os.path.exists(lex):
        fails.append(f"gold lexicon absent: {lex}")
    else:
        if sha256_file(lex) != LEX_PIN:
            fails.append("gold lexicon sha256 != pin")
        entries = json.load(open(lex, encoding="utf-8"))
        if isinstance(entries, dict):
            entries = entries.get("entries", [])

        def cites_rilly(e):
            for s in e.get("sources", []):
                a = s.get("author", "")
                y = s.get("year")
                if "Rilly" in a and y == 2016:
                    return True
                if "Rilly" in a and "Voogt" in a and y == 2012:
                    return True
            return False

        anchors = sorted(e["form"] for e in entries
                         if e.get("confidence") == "certain" and cites_rilly(e))
        if len(anchors) != 40:
            fails.append(f"freeze rule returns {len(anchors)} anchors != 40")
    corpus = os.environ.get("GLOSSA_CORPUS_PATH", "")
    if not corpus or not os.path.exists(corpus):
        fails.append(f"corpus absent: {corpus}")
    elif sha256_file(corpus) != CORPUS_PIN:
        fails.append("corpus sha256 != pin")
    pipe = os.environ.get("GLOSSA_PIPELINE_PATH", "")
    if not pipe or not os.path.exists(pipe):
        fails.append(f"pipeline absent: {pipe}")
    elif sha256_file(pipe) != PIPE_PIN:
        fails.append("pipeline sha256 != pin")
    pools = os.environ.get("GLOSSA_POOLS_DIR", "")
    if not pools or not os.path.isdir(pools):
        fails.append(f"pools dir absent: {pools}")
    else:
        for name, pin in POOL_PINS.items():
            p = os.path.join(pools, name)
            if not os.path.exists(p):
                fails.append(f"pool file absent: {p}")
            elif sha256_file(p) != pin:
                fails.append(f"{name} sha256 != pin")
        total, quar = 0, 0
        unq_anchors = set()
        unq = 0
        for name in ("contact-pool.json", "comparative-pool.json"):
            d = json.load(open(os.path.join(pools, name), encoding="utf-8"))
            rows = d if isinstance(d, list) else d.get("entries", [])
            total += len(rows)
            quar += sum(1 for r in rows if r.get("quarantine") is True)
            if name.startswith("comparative"):
                for r in rows:
                    if r.get("quarantine") is not True:
                        unq += 1
                        unq_anchors.add(r["anchor"])
        if total != 141:
            fails.append(f"pool entries {total} != 141")
        if quar != 55:
            fails.append(f"quarantine-flagged {quar} != 55")
        if unq != 86:
            fails.append(f"unquarantined comparative {unq} != 86")
        want_anchors = {"abr", "asr", "ato", "kdi", "ked", "l-", "mlo", "qo", "st"}
        if unq_anchors != want_anchors:
            fails.append(f"unquarantined anchors {sorted(unq_anchors)} != {sorted(want_anchors)}")
    grid = os.path.join(REPO, GRID_REL)
    if not os.path.exists(grid):
        fails.append(f"grid absent: {grid}")
    elif sha256_file(grid) != GRID_PIN:
        fails.append("grid sha256 != pin")
    return fails


def tc03():
    fails = []
    grid = json.load(open(os.path.join(REPO, GRID_REL), encoding="utf-8"))
    bounds = {}
    for pool in ("R1", "R2"):
        best = None
        for cell in grid[pool].values():
            if cell["k"] >= 3 and cell["P_S_le_Sobs"] >= 0.05:
                v = cell["k"] * cell["r"]
                if best is None or v > best:
                    best = v
        bounds[pool] = best
    if bounds["R1"] != 3.0:
        fails.append(f"NES bound derived {bounds['R1']} != 3.0")
    if bounds["R2"] != 1.5:
        fails.append(f"Afroasiatic bound derived {bounds['R2']} != 1.5")
    return fails


DECISION_TABLE = [
    ("M-1 population", ["The R1 and R2 pools of record over the frozen 12-concept frame"]),
    ("M-2 population", ["The 86 unquarantined comparative entries of §2 (9 anchors, 21 NES languages)"]),
    ("M-3 population", ["The population is the 335 development texts of the frozen partition"]),
    ("concept-to-anchor mapping rule", ["a concept is *anchor-mapped* if the vocab carries for it a gold-lexicon form of one of the 40 frozen anchors"]),
    ("M-1 statistic", ["concentration statistic X_F = |hits_F ∩ anchor- mapped| − S_F × 7/12"]),
    ("M-2 statistic", ["the entry hit rate R over the 86"]),
    ("M-3 language-to-context statistic", ["the class's dominant-stratum share"]),
    ("M-3 context-to-language statistic", ["the dominant class share of anchor-attestation events in that stratum"]),
    ("M-1 null", ["hit labels permuted uniformly over the 12 concepts"]),
    ("M-2 null", ["entry forms permuted across entries preserving per-anchor entry counts"]),
    ("M-3 null", ["anchor class labels permuted over attested anchors preserving class sizes"]),
    ("permutation count", ["B = 999"]),
    ("percentile estimator", ["nearest-rank: the 990th smallest of B = 999"]),
    ("margin floor", ["Δ ≥ 0.05"]),
    ("RNG stream M-1", ["Random(12901)"]),
    ("RNG stream M-2", ["Random(12902)"]),
    ("RNG stream M-3", ["Random(12903)"]),
    ("M-2 anchor floor", ["≥ 5 scored anchors (9 as filed)"]),
    ("M-3 anchor floor", ["≥ 10 attested anchors overall"]),
    ("M-3 class floor", ["≥ 2 attested anchors per class read"]),
    ("M-3 stratum floor", ["≥ 10 texts per stratum read"]),
    ("attribution rule", ["longest-prefix match against every frozen anchor's gold forms and variants"]),
    ("ambiguity rule", ["counted in the ambiguity tally, which is filed"]),
    ("propagation rule", ["or the entry is flagged `concept_adjacent` in the pool as built, in which case it is filed as adjacent supply, not a violation"]),
    ("disagreement filing", ["in the order the execution encounters them"]),
    ("prior-consistency rule", ["no reading requires detectable signal above the family's bound to explain it"]),
    ("asymmetry rule", ["its coverage is a supply outcome, not independent evidence"]),
    ("NES prior bound", ["the bound is **3.0 expected detectable correspondences over the 12-concept frame (rate 0.250)**"]),
    ("Afroasiatic prior bound", ["**1.5 over the frame (rate 0.125)**"]),
]


def tc04():
    fails = []
    spec_md = norm_ws(open(os.path.join(SPEC_DIR, "spec.md"), encoding="utf-8").read())
    for name, literals in DECISION_TABLE:
        for lit in literals:
            if norm_ws(lit) not in spec_md:
                fails.append(f"decision point unpinned: {name} (literal absent: {lit[:60]}...)")
    return fails


CHECKS = {"tc01": tc01, "tc02": tc02, "tc03": tc03, "tc04": tc04}


def main():
    which = sys.argv[1] if len(sys.argv) > 1 else "all"
    names = list(CHECKS) if which == "all" else [which]
    rc = 0
    for name in names:
        fails = CHECKS[name]()
        if fails:
            rc = 1
            print(f"{name.upper()} FAIL")
            for f in fails:
                print(f"  - {f}")
        else:
            print(f"{name.upper()} PASS")
    return rc


if __name__ == "__main__":
    sys.exit(main())
