#!/usr/bin/env python3
"""Spec 119 — the registered (k, r) injection construction.

This module is the single implementation of spec.md §3 used by
both TC-119-03 (registration) and the execution driver (T009).
It builds synthetic comparator forms and injected pools; it
never computes or touches the statistic S. Scoring is done
only by the frozen pipeline's gloss_score() / perm_p(),
imported unchanged from the pipeline of record.

Construction (spec.md §3):
- realised form for concept c: the normalised form of the
  first Meroitic vocabulary form of c (build_vocab() order),
  entered under the pool's first-listed language.
- unrealised form for concept c: the realised form's
  consonant skeleton with its first consonant replaced by
  the first consonant of REPLACEMENTS whose resulting form
  the frozen match() scores against no Meroitic form of c.
"""
import collections
import copy
import random

REPLACEMENTS = ["z", "b", "q", "g", "d", "s", "n", "l", "r", "m",
                "p", "k", "t", "w", "x"]

POOL_LANGS = {
    "R1": (["OLD_NUBIAN", "NOBIIN", "DONGOLESE_NUBIAN",
            "KUNUZ_NUBIAN", "MEIDOB_NUBIAN", "NARA"], 4),
    "R2": (["COPTIC", "LATE_EGYPTIAN", "MIDDLE_EGYPTIAN",
            "AKKADIAN", "BIBLICAL_HEBREW", "AMHARIC",
            "HAUSA"], 1),
}

KS = [0, 3, 6, 9, 12]
RS = [0.50, 0.75, 1.00]


def load_pipeline(pkg_dir):
    """Import the frozen pipeline of record as a module."""
    import importlib.util
    import os
    import sys
    spec = importlib.util.spec_from_file_location(
        "pipeline_v2_frozen", os.path.join(pkg_dir, "pipeline-v2.py"))
    mod = importlib.util.module_from_spec(spec)
    argv = sys.argv
    sys.argv = [os.path.join(pkg_dir, "pipeline-v2.py"), "none"]
    try:
        spec.loader.exec_module(mod)
    finally:
        sys.argv = argv
    return mod


def scored_concepts(mod, vocab):
    _, _, concepts = mod.gloss_score(
        vocab, collections.defaultdict(list))
    return concepts


def first_form_by_concept(mod, vocab):
    by_concept = collections.defaultdict(list)
    for v in vocab:
        if v["concept"]:
            by_concept[v["concept"]].append(v)
    return {c: vs[0] for c, vs in by_concept.items()}


def realised_form(mod, vocab, concept):
    """The matching synthetic comparator form string."""
    v = first_form_by_concept(mod, vocab)[concept]
    return v["norm"]


def unrealised_form(mod, vocab, concept):
    """A non-matching synthetic comparator form string, or
    None if none can be constructed (KC-2)."""
    by_concept = collections.defaultdict(list)
    for v in vocab:
        if v["concept"]:
            by_concept[v["concept"]].append(v)
    mer_skels = [mod.skeleton(v["norm"]) for v in by_concept[concept]]
    base = mod.skeleton(realised_form(mod, vocab, concept))
    if not base:
        return None
    for rep in REPLACEMENTS:
        if rep == base[0]:
            continue
        cand_skel = rep + base[1:]
        if all(not mod.match(ms, cand_skel) for ms in mer_skels):
            return cand_skel
    return None


def verify_construction(mod, vocab):
    """TC-119-03 core: returns a list of failures (empty = the
    construction is expressible for every scored concept)."""
    fails = []
    concepts = scored_concepts(mod, vocab)
    if len(concepts) != 12:
        fails.append(f"scored concepts {concepts} != 12 concepts")
    by_concept = collections.defaultdict(list)
    for v in vocab:
        if v["concept"]:
            by_concept[v["concept"]].append(v)
    for c in concepts:
        rf = realised_form(mod, vocab, c)
        mer_skel = mod.skeleton(first_form_by_concept(mod, vocab)[c]["norm"])
        if not mod.match(mer_skel, mod.asjp_skel(rf)):
            fails.append(f"concept {c}: realised form {rf!r} not scored")
        uf = unrealised_form(mod, vocab, c)
        if uf is None:
            fails.append(f"concept {c}: no unrealised form constructible")
        elif any(mod.match(mod.skeleton(v["norm"]), mod.asjp_skel(uf))
                 for v in by_concept[c]):
            fails.append(f"concept {c}: unrealised form {uf!r} is scored")
    return fails


def inject(mod, vocab, pool, pool_name, k, r, rng):
    """Return (injected_pool, designated, realised_flags).
    Adds exactly one form per designated concept."""
    langs, _ = POOL_LANGS[pool_name]
    concepts = scored_concepts(mod, vocab)
    designated = rng.sample(concepts, k) if k else []
    injected = {c: list(fs) for c, fs in pool.items()}
    realised = {}
    for c in designated:
        realised[c] = rng.random() < r
        form = (realised_form(mod, vocab, c) if realised[c]
                else unrealised_form(mod, vocab, c))
        injected.setdefault(c, []).append((langs[0], form))
    return injected, designated, realised
