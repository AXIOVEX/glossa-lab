#!/usr/bin/env python3
"""Spec 119 T009 execution driver (2026-12-07).

Executes the registered design of specs/119-permutation-native-power-audit
exactly: section 6 reproduction gate first (KC-1/KC-3), the TC-119-03
construction verification re-run as the grid preflight (KC-2), then the
30-cell grid of section 4 under the section 5 replicate protocol
(derived seeds, frozen perm_p at B = 10,000, pass = p < 0.01 AND S >= 5).

Modes:
  gate                 pins + reproduction gate + TC-119-03 preflight
  grid POOL C0 C1      run cells [C0, C1) of POOL (R1 or R2), JSONL out
  summarize            per-cell figures from the filed replicates

The frozen machinery is imported unchanged from the pipeline of record
(Spec 119 custody package); the injection construction is the registered
tools/injection.py. Nothing here computes S except gloss_score().
"""
import hashlib
import json
import math
import os
import random
import sys
import time

HERE = os.path.dirname(os.path.abspath(__file__))
SPEC_DIR = os.path.dirname(HERE)
sys.path.insert(0, os.path.join(SPEC_DIR, "tools"))
import injection  # noqa: E402

PKG = os.environ.get(
    "SPEC119_PKG",
    "/home/tpierson/.syncyard/worktrees/glossa/glossa-custody/"
    "spec119/codecheck-pkg")
OUT = os.environ.get(
    "SPEC119_OUT", os.path.join(HERE, "execution-2026-12-07"))

PIPELINE_SHA = ("2320efb2fc79cf2fd976ebf24310555bb38c0661ae9674c8ac"
                "51add8823843fb")
FORMS_SHA = ("4ee30b771a2cba59e7e904587f7f60dc3d823824a7b9aae9dd6"
             "f73a960139321")
LEXICON_SHA = "a7d0b0a9ea0ce0a0bdc6648025bf3661126073df252750cb72109b09b87fbb99"
# Custody root, derived as the registration's own test scripts derive
# it: the glossa-custody tree beside the worktree root.
_REPO = os.path.dirname(os.path.dirname(SPEC_DIR))
CUSTODY = os.environ.get(
    "SPEC119_CUSTODY", os.path.join(os.path.dirname(_REPO),
                                    "glossa-custody"))
FILED = {"R1": (4, 0.032596740325967405), "R2": (1, 0.824017598240176)}
FROZEN_SEED = 20261120


def sha256(path):
    h = hashlib.sha256()
    with open(path, "rb") as f:
        for chunk in iter(lambda: f.read(1 << 20), b""):
            h.update(chunk)
    return h.hexdigest()


def find_forms_csv():
    for root, _dirs, files in os.walk(PKG):
        if "forms.csv" in files:
            return os.path.join(root, "forms.csv")
    return None


def cells():
    out = []
    for k in injection.KS:
        for r in injection.RS:
            out.append((k, r))
    return out  # index = cell serial c, k-major then r


def gate(mod, vocab, pools):
    """Section 6 reproduction gate + TC-119-03 preflight.
    Returns a list of failures (empty = gate passed)."""
    fails = []
    p_sha = sha256(os.path.join(PKG, "pipeline-v2.py"))
    if p_sha != PIPELINE_SHA:
        fails.append(f"KC-3 pipeline sha {p_sha} != registered pin")
    # The registered forms.csv pin is the Spec 097 custody file (the
    # registration's TC-119-02 hashes that path), not the package's
    # internal derived copy under data/asjp/.
    forms = os.path.join(CUSTODY, "spec097", "forms.csv")
    if not os.path.exists(forms):
        fails.append(f"KC-3 custody forms.csv not reachable at {forms}")
    elif sha256(forms) != FORMS_SHA:
        fails.append("KC-3 custody forms.csv sha != registered pin")
    lexicon = os.path.join(PKG, "data", "kovetsky", "data",
                           "gold_lexicon.json")
    if not os.path.exists(lexicon):
        fails.append(f"KC-3 gold lexicon not reachable at {lexicon}")
    elif sha256(lexicon) != LEXICON_SHA:
        fails.append("KC-3 gold lexicon sha != registered pin")
    for name, (s_filed, p_filed) in FILED.items():
        S, _, _ = mod.gloss_score(vocab, pools[name])
        if S != s_filed:
            fails.append(f"KC-1 {name}: S {S} != filed {s_filed}")
            continue
        p = mod.perm_p(vocab, pools[name], S, nperm=10000,
                       seed=FROZEN_SEED)
        if p != p_filed:
            fails.append(f"KC-1 {name}: p {p!r} != filed {p_filed!r}")
    fails += ["KC-2 " + f for f in injection.verify_construction(mod, vocab)]
    for name, (langs, s_obs) in injection.POOL_LANGS.items():
        n = sum(len(fs) for fs in pools[name].values())
        want = 374 if name == "R1" else 496
        if n != want:
            fails.append(f"KC-2 {name}: pool forms {n} != {want}")
    rng = random.Random(119000000)
    inj, designated, _ = injection.inject(
        mod, vocab, pools["R1"], "R1", 6, 0.75, rng)
    added = sum(len(inj[c]) - len(pools["R1"].get(c, [])) for c in inj)
    if added != 6 or len(designated) != 6:
        fails.append(f"KC-2 injection footprint {added} != k=6")
    return fails


def load_all():
    mod = injection.load_pipeline(PKG)
    vocab = mod.build_vocab()
    pools = {name: mod.asjp_forms(langs)
             for name, (langs, _s) in injection.POOL_LANGS.items()}
    return mod, vocab, pools


def run_gate():
    mod, vocab, pools = load_all()
    t0 = time.time()
    fails = gate(mod, vocab, pools)
    dt = time.time() - t0
    if fails:
        print(f"GATE FAIL ({dt:.1f}s)")
        for f in fails:
            print(" -", f)
        return 1
    print(f"GATE PASS ({dt:.1f}s) - pins verify; R1 S=4 "
          f"p=0.032596740325967405 and R2 S=1 p=0.824017598240176 "
          f"reproduce exactly at the frozen seed; TC-119-03 "
          f"construction verified for all 12 concepts.")
    return 0


def run_grid(pool_name, c0, c1):
    mod, vocab, pools = load_all()
    fails = gate(mod, vocab, pools)
    if fails:
        print("GATE FAIL - grid does not run")
        for f in fails:
            print(" -", f)
        return 1
    pi = 0 if pool_name == "R1" else 1
    s_obs = injection.POOL_LANGS[pool_name][1]
    os.makedirs(OUT, exist_ok=True)
    grid = cells()
    for c in range(c0, c1):
        k, r = grid[c]
        path = os.path.join(OUT, f"replicates-{pool_name}-cell{c:02d}.jsonl")
        t0 = time.time()
        done = 0
        if os.path.exists(path):
            with open(path) as f:
                done = sum(1 for _ in f)
        with open(path, "a") as f:
            for j in range(done, 500):
                inj_seed = 119000000 + pi * 1000000 + c * 1000 + j
                perm_seed = 219000000 + pi * 1000000 + c * 1000 + j
                rng = random.Random(inj_seed)
                injected, designated, realised = injection.inject(
                    mod, vocab, pools[pool_name], pool_name, k, r, rng)
                S, _, _ = mod.gloss_score(vocab, injected)
                p = mod.perm_p(vocab, injected, S, nperm=10000,
                               seed=perm_seed)
                rec = {"pool": pool_name, "cell": c, "k": k, "r": r,
                       "j": j, "inj_seed": inj_seed,
                       "perm_seed": perm_seed, "S": S, "p": p,
                       "pass": bool(p < 0.01 and S >= 5),
                       "designated": designated,
                       "realised": sorted(x for x, v in realised.items() if v)}
                f.write(json.dumps(rec) + "\n")
                f.flush()
        print(f"[{time.strftime('%H:%M:%S')}] {pool_name} cell {c} "
              f"(k={k}, r={r}) done in {time.time() - t0:.0f}s "
              f"(resumed at {done})", flush=True)
    return 0


def mcse(x, n):
    if n == 0:
        return None
    return math.sqrt(x * (1 - x) / n)


def run_summarize():
    grid = cells()
    summary = {}
    for name in ("R1", "R2"):
        s_obs = injection.POOL_LANGS[name][1]
        summary[name] = {}
        for c, (k, r) in enumerate(grid):
            path = os.path.join(
                OUT, f"replicates-{name}-cell{c:02d}.jsonl")
            if not os.path.exists(path):
                summary[name][c] = {"k": k, "r": r, "n": 0}
                continue
            recs = [json.loads(line) for line in open(path)]
            n = len(recs)
            p_pass = sum(x["pass"] for x in recs) / n
            p_le = sum(x["S"] <= s_obs for x in recs) / n
            hist = {}
            for x in recs:
                hist[x["S"]] = hist.get(x["S"], 0) + 1
            summary[name][c] = {
                "k": k, "r": r, "n": n, "P_pass": p_pass,
                "P_pass_mcse": mcse(p_pass, n), "P_S_le_Sobs": p_le,
                "P_S_le_Sobs_mcse": mcse(p_le, n),
                "mean_S": sum(x["S"] for x in recs) / n,
                "hist_S": dict(sorted(hist.items()))}
    os.makedirs(OUT, exist_ok=True)
    with open(os.path.join(OUT, "cell-summary.json"), "w") as f:
        json.dump(summary, f, indent=1)
    for name in ("R1", "R2"):
        for c, s in sorted(summary[name].items(),
                           key=lambda kv: int(kv[0])):
            if s["n"]:
                print(f"{name} cell {c:>2} k={s['k']:>2} r={s['r']:.2f} "
                      f"n={s['n']} P(pass)={s['P_pass']:.3f} "
                      f"P(S<=Sobs)={s['P_S_le_Sobs']:.3f} "
                      f"meanS={s['mean_S']:.2f}")
            else:
                print(f"{name} cell {c:>2} k={s['k']:>2} r={s['r']:.2f} "
                      f"n=0 MISSING")
    return 0


if __name__ == "__main__":
    mode = sys.argv[1]
    if mode == "gate":
        sys.exit(run_gate())
    if mode == "grid":
        sys.exit(run_grid(sys.argv[2], int(sys.argv[3]), int(sys.argv[4])))
    if mode == "summarize":
        sys.exit(run_summarize())
    print("unknown mode", mode)
    sys.exit(2)
