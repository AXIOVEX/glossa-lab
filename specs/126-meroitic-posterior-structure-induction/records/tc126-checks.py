#!/usr/bin/env python3
"""Spec 126 - registration-time executable test cases.

Executes TC-126-01 (package form), TC-126-03 (design and gate
form), and the pin half of TC-126-02 (custody pins recompute to
the values spec.md section 2 registers) over the package as
filed. The execution-half test cases (TC-126-02 ground-truth
re-extraction, TC-126-04..06) run at the execution freeze under
the frozen harness. Deterministic; standard library only.
"""
import hashlib
import json
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
SPEC_DIR = os.path.dirname(HERE)
CUSTODY = ("/home/tpierson/.syncyard/worktrees/glossa/glossa-custody/"
           "spec097/meroitic-kovetsky-src/data")
JOIN_DIR = ("/home/tpierson/.syncyard/worktrees/glossa/"
            "corpus-join-2026-12-04/work/fulljoin")
CONTROL = ("/home/tpierson/.syncyard/worktrees/glossa/"
           "spec126-structure-induction-2026-12-07/custody/"
           "gutenberg-218.txt")

FAILURES = []


def check(name, ok, detail=""):
    print(("PASS " if ok else "FAIL ") + name +
          ((" - " + detail) if detail else ""))
    if not ok:
        FAILURES.append(name)


def sha256_file(path):
    with open(path, "rb") as fh:
        return hashlib.sha256(fh.read()).hexdigest()


def read(name):
    with open(os.path.join(SPEC_DIR, name)) as fh:
        return fh.read()


# ------------------------------------------------------- TC-126-01
def tc01():
    claims_md = read("claims.md")
    bundle = json.loads(read("aee-claims.json"))
    ids = [c["id"] for c in bundle["claims"]]
    check("TC-126-01 bundle ids/order",
          ids == ["C126-%d" % i for i in range(1, 8)], str(ids))
    for c in bundle["claims"]:
        cid = c["id"]
        check("TC-126-01 %s in claims.md" % cid, cid.replace("C126", "C126") in claims_md
              and ("**" + cid + " ") in claims_md)
        check("TC-126-01 %s falsifier in bundle" % cid,
              bool(c.get("falsification_tests")))
        check("TC-126-01 %s does-not-establish in bundle" % cid,
              "Does not establish" in c["text"])
    n_fals = claims_md.count("*Falsifier:*")
    n_dne = claims_md.count("*Does not establish:*")
    check("TC-126-01 claims.md falsifiers", n_fals == 7, str(n_fals))
    check("TC-126-01 claims.md does-not-establish", n_dne == 7,
          str(n_dne))
    spec = read("spec.md")
    for needle in ["## 1. The study", "## 2. The corpus, pinned",
                   "## 3. The design", "## 4. The fixture proofs",
                   "## 5. The preflight", "## 6. Relation to Spec 102",
                   "## 7. Execution sequence", "## 8. Kill criteria",
                   "## 9. What this study does not do",
                   "2026-12-07", "C114-5", "Q-M-1"]:
        check("TC-126-01 spec.md states %r" % needle, needle in spec)


# ------------------------------------------------------- TC-126-03
def tc03():
    spec = read("spec.md")
    for needle in ["positional-unigram DP",
                   "sequence-anchored positional",
                   "joint semi-Markov span Viterbi",
                   "excluded as filed",
                   "α = 1.0", "q = 0.6", "60 sweeps",
                   "30 discarded as burn-in", "20261207",
                   "0.90", "2%", "ibus, orum, arum, erum, ebus",
                   "KC-1", "KC-2", "KC-3", "KC-4", "KC-5", "KC-6"]:
        check("TC-126-03 spec.md states %r" % needle, needle in spec)
    for floor in ["0.80", "0.90", "0.20"]:
        check("TC-126-03 floor value %s present" % floor, floor in spec)
    for seed in ["20261208", "20261209", "20261210", "20261211",
                 "20261212", "20261213", "20261214", "20261215",
                 "20261216"]:
        check("TC-126-03 seed %s registered" % seed, seed in spec)
    tc = read("test-cases.md")
    for i in range(1, 7):
        check("TC-126-03 test case TC-126-0%d present" % i,
              ("TC-126-0%d" % i) in tc)


# ------------------------------------------------- TC-126-02 (pins)
def tc02_pins():
    pins = [
        (os.path.join(CUSTODY, "inscriptions.jsonl"),
         "1e91e3a0c52626482bc4015b597df862e7818602dab48a7e8702"
         "40ab2e567bc4"),
        (os.path.join(CUSTODY, "gold_morphology.json"),
         "644a148d55adb1a72d2179cffebc9357fd14f3e750b34b5c54ce9"
         "cb5f943362d"),
        (os.path.join(CUSTODY, "gold_lexicon.json"),
         "1215f194be37d3c03c22638a0710e55f4e5d80bc306b6fbd61b42e"
         "a7cc0c4055"),
        (CONTROL,
         "84ac8411841a4d8f5f4a49b6a2cd1f466917c6a5af72916d5e0b2b1"
         "ecb2f659c"),
    ]
    for path, want in pins:
        got = sha256_file(path) if os.path.exists(path) else "MISSING"
        check("TC-126-02 pin %s" % os.path.basename(path), got == want,
              got[:16])
    # join artifacts: prefix pins as registered in spec.md section 2
    for name, prefix in [("texts-full.csv", "b731c7dd"),
                         ("attestations-full.jsonl", "3de92a48")]:
        path = os.path.join(JOIN_DIR, name)
        got = sha256_file(path) if os.path.exists(path) else "MISSING"
        check("TC-126-02 join pin %s" % name,
              got.startswith(prefix), got[:16])
    # Otten corpus source hash (mero-corpus.txt inside the custody repo)
    otten = ("/home/tpierson/.syncyard/worktrees/glossa/glossa-custody/"
             "spec097/otten-corpus/Data/mero-corpus.txt")
    if os.path.exists(otten):
        got = sha256_file(otten)
        check("TC-126-02 pin mero-corpus.txt",
              got == "b7f3350c2f2118a8223854462a8e881c424cba6b26c01e"
              "bfb676efa92ea253ce", got[:16])
    else:
        check("TC-126-02 pin mero-corpus.txt", False, "MISSING " + otten)


if __name__ == "__main__":
    tc01()
    tc03()
    tc02_pins()
    print("RESULT:", "ALL PASS" if not FAILURES else
          "FAILURES: %s" % FAILURES)
    sys.exit(1 if FAILURES else 0)
