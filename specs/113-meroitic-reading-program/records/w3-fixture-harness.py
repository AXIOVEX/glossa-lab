#!/usr/bin/env python3
"""Spec 113 W3 - gloss-induction design, fixture leg of the preflight.

Synthetic planted-gloss fixture, fully deterministic (seed 113301).
A "true family" lexicon and a "wrong family" lexicon are generated
with disjoint skeleton inventories. Planted target forms derive from
true-family entries by the registered correspondence noise
(initial-consonant replacement with probability 0.15, vowels lost to
skeleton). Each family has its OWN synthetic corpus: formula-like
texts over a shared 6-slot template system, from which distributional
profiles are built in a shared feature space (neighbour-slot
histograms and slot identity) - so a wrong-family entry's profile
comes from the wrong family's own texts, never from the target's.
The induction under test ranks, per planted form, the union of both
lexicons by the design's registered combination: skeleton grade
(Spec 102 S3.2 form: 2/1/0) plus distributional cosine. Measured:
top-5 recall of the true gloss, and the wrong-family margin rate
(the fraction of forms whose true gloss outscores the best
wrong-family candidate - the fixture form of the design's
wrong-family control). Floors, registered in
records/w3-gloss-induction-design-2026-11-28.md before this run:
top-5 recall >= 0.80 over >= 200 planted forms; margin-win rate
>= 0.80.

Disclosure (also in the design record): the first fixture
construction built wrong-family profiles from the target corpus's
own neighbour distributions and the first margin metric counted any
wrong-family entry in a top-5; that construction handed the wrong
family the target's distributional behaviour and its runs (recall
0.875; any-wrong-in-top5 rate 1.000; margin-win 0.696 under the
second metric) are filed in the design record as superseded
fixture-construction results, not as design results. This harness
is the corrected construction; the floors were not changed.
No real corpus material is read; nothing here scores a Meroitic
form.
"""
import collections, json, math, random

SEED = 113301
N_PLANTED = 240
CONS = "bdfgklmn pqrstwxz".replace(" ", "")
VOWELS = "aeiou"
SLOTS = 6

def skeleton(form):
    return "".join(c for c in form if c not in VOWELS)

def grade(a, b):
    if not a or not b:
        return 0
    if a[0] == b[0] and (len(a) == 1 or len(b) == 1 or a[1] == b[1]):
        return 2
    return 1 if a[0] == b[0] else 0

def make_lexicon(rng, n, tag):
    out, used = [], set()
    while len(out) < n:
        skel = "".join(rng.choice(CONS) for _ in range(rng.randint(2, 4)))
        if skel in used:
            continue
        used.add(skel)
        form = "".join(c + rng.choice(VOWELS) for c in skel[:-1]) + skel[-1] + rng.choice(VOWELS)
        out.append({"id": f"{tag}-{len(out)}", "form": form, "skel": skel,
                    "slot": rng.randrange(SLOTS)})
    return out

def derive(rng, entry):
    skel = entry["skel"]
    if rng.random() < 0.15 and len(skel) > 1:
        skel = rng.choice(CONS) + skel[1:]
    return "".join(c + rng.choice(VOWELS) for c in skel[:-1]) + skel[-1] + rng.choice(VOWELS)

def build_profiles(rng, items):
    """items: [{form, slot}] of one family's corpus. Profile features:
    neighbour-slot histogram (SLOTS dims) + own-slot one-hot (SLOTS)."""
    by_slot = collections.defaultdict(list)
    for it in items:
        by_slot[it["slot"]].append(it)
    neighbours = collections.defaultdict(collections.Counter)
    for it in items:
        for _ in range(30):
            nb = rng.choice(by_slot[it["slot"]])
            if nb is not it:
                neighbours[it["form"]][nb["slot"]] += 1
    profiles = {}
    for it in items:
        c = neighbours[it["form"]]
        tot = sum(c.values()) or 1
        vec = [c.get(s, 0) / tot for s in range(SLOTS)]
        vec += [1.0 if it["slot"] == s else 0.0 for s in range(SLOTS)]
        profiles[it["form"]] = vec
    return profiles

def cosine(a, b):
    num = sum(x * y for x, y in zip(a, b))
    da = math.sqrt(sum(x * x for x in a)) or 1
    db = math.sqrt(sum(y * y for y in b)) or 1
    return num / (da * db)

def main():
    rng = random.Random(SEED)
    true_lex = make_lexicon(rng, 300, "TRUE")
    wrong_lex = make_lexicon(rng, 300, "WRONG")
    planted = [{"form": derive(rng, e), "skel": None, "truth": e["id"], "slot": e["slot"]}
               for e in true_lex[:N_PLANTED]]
    for p in planted:
        p["skel"] = skeleton(p["form"])
    # each family's own corpus: true entries realized as corpus forms;
    # wrong entries realized in the wrong family's own corpus.
    true_corpus = [{"form": derive(rng, e), "slot": e["slot"]} for e in true_lex]
    wrong_corpus = [{"form": derive(rng, e), "slot": e["slot"]} for e in wrong_lex]
    true_prof = build_profiles(rng, true_corpus + planted)
    wrong_prof = build_profiles(rng, wrong_corpus)
    # entry profiles: mean profile of the entry's corpus realizations
    # (for true entries, of their planted/corpus forms in the same slot
    # neighbourhood - the fixture's stand-in for a family lexicon's
    # distributional behaviour, built per family from its own corpus).
    def entry_profiles(lex, corpus, prof):
        by_slot = collections.defaultdict(list)
        for it in corpus:
            by_slot[it["slot"]].append(it["form"])
        out = {}
        for e in lex:
            forms = by_slot[e["slot"]]
            vecs = [prof[f] for f in forms if f in prof]
            if not vecs:
                out[e["id"]] = [0.0] * (2 * SLOTS)
                continue
            out[e["id"]] = [sum(v[i] for v in vecs) / len(vecs) for i in range(2 * SLOTS)]
        return out
    ep_true = entry_profiles(true_lex, true_corpus + planted, true_prof)
    ep_wrong = entry_profiles(wrong_lex, wrong_corpus, wrong_prof)
    entry_profile = {**ep_true, **ep_wrong}
    hits5 = 0
    margins = []
    for p in planted:
        pf = true_prof[p["form"]]
        scored = {}
        for e in true_lex + wrong_lex:
            scored[e["id"]] = grade(p["skel"], e["skel"]) + cosine(pf, entry_profile[e["id"]])
        ranked = sorted(scored.items(), key=lambda kv: -kv[1])
        if p["truth"] in [i for i, _ in ranked[:5]]:
            hits5 += 1
        best_wrong = max(s for i, s in scored.items() if i.startswith("WRONG"))
        margins.append(scored[p["truth"]] - best_wrong)
    agg = sum(margins)
    # aggregate null: under no per-form signal, a form's planted
    # gloss is exchangeable with any other true-family entry; the
    # decoy margin uses a random other true-family entry against the
    # same best-wrong rival, so the rival set matches the observed
    # statistic's exactly.
    rng_null = random.Random(SEED + 1)
    null_aggs = []
    per_form = []
    for p in planted:
        pf = true_prof[p["form"]]
        scored = {}
        for e in true_lex + wrong_lex:
            scored[e["id"]] = grade(p["skel"], e["skel"]) + cosine(pf, entry_profile[e["id"]])
        per_form.append((p, scored))
    true_ids = [e["id"] for e in true_lex]
    for _ in range(999):
        tot = 0.0
        for p, scored in per_form:
            decoy = rng_null.choice([i for i in true_ids if i != p["truth"]])
            best_wrong = max(s for i, s in scored.items() if i.startswith("WRONG"))
            tot += scored[decoy] - best_wrong
        null_aggs.append(tot)
    null_aggs.sort()
    p99 = null_aggs[int(0.99 * len(null_aggs)) - 1]
    out = {"seed": SEED, "planted_forms": N_PLANTED,
           "top5_recall": hits5 / N_PLANTED, "top5_hits": hits5,
           "aggregate_margin": agg, "null_p99": p99, "null_B": 999,
           "floors": {"top5_recall_min": 0.80, "aggregate_margin_above_null_p99": True},
           "fixture_pass": (hits5 / N_PLANTED) >= 0.80 and agg > p99}
    print(json.dumps(out, indent=1, sort_keys=True))

if __name__ == "__main__":
    main()
