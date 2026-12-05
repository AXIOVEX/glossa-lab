#!/usr/bin/env python3
"""TC-119-03 — injection construction check for Spec 119.
Runs on tower-compute against the frozen machinery imported from
the pipeline of record in Spec 119 custody. Payload verdict =
exit code."""
import os, sys

HERE = os.path.dirname(os.path.abspath(__file__))
SPEC_DIR = os.path.dirname(HERE)
sys.path.insert(0, os.path.join(SPEC_DIR, "tools"))
import injection  # noqa: E402

PKG = os.environ.get(
    "SPEC119_PKG",
    "/home/tpierson/.syncyard/worktrees/glossa/glossa-custody/"
    "spec119/codecheck-pkg")

mod = injection.load_pipeline(PKG)
vocab = mod.build_vocab()
fails = injection.verify_construction(mod, vocab)

pools = {}
for name, (langs, s_obs) in injection.POOL_LANGS.items():
    pools[name] = mod.asjp_forms(langs)
    S, _, concepts = mod.gloss_score(vocab, pools[name])
    if S != s_obs:
        fails.append(f"{name}: uninjected S {S} != filed {s_obs}")
    n = sum(len(fs) for fs in pools[name].values())
    want = 374 if name == "R1" else 496
    if n != want:
        fails.append(f"{name}: pool forms {n} != {want}")

# footprint: an injected pool differs by exactly k forms
import random
inj, designated, realised = injection.inject(
    mod, vocab, pools["R1"], "R1", 6, 0.75, random.Random(119000000))
added = sum(len(inj[c]) - len(pools["R1"].get(c, [])) for c in inj)
if added != 6 or len(designated) != 6:
    fails.append(f"injection footprint {added} != k=6")

if fails:
    print("TC-119-03 FAIL")
    for f in fails:
        print(" -", f)
    sys.exit(1)
print("TC-119-03 PASS — for every one of the 12 scored concepts the "
      "realised construction is scored by the frozen match() and the "
      "unrealised construction is scored against no Meroitic form of "
      "its concept; both uninjected pools reproduce the filed S "
      "(R1 4, R2 1) under gloss_score(); an injected pool differs "
      "from the real pool by exactly k added forms.")
sys.exit(0)
