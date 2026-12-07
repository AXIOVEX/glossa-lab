#!/usr/bin/env python3
"""Spec 128 execution harness -- Eteocypriot Candidate Ranking.

Implements the design registered in
specs/128-eteocypriot-candidate-ranking/spec.md (sections 3, 5, 6, 7)
with no design change. The F1 statistic, the annealing profile, and
the boundary F1 are Spec 116's, carried exactly (spec.md 5.1, 5.2);
the control generation is section 6.1 as registered, including the
third-stem composition (design revision 3) and the realizability
guard in Spec 116's filed form.

Determinism: every corpus's generation uses random.Random(its
registered generation seed); every search over a corpus uses one
random.Random(seed + 700000) consumed in restart order (spec.md 5.2),
so results are independent of scheduling.

Modes:
  preflight  -- assert the pin (KC-1) and the derivation yield,
                generate and search the 40 Part B controls, file
                per-replicate records and the preflight verdict.
  partc      -- read the filed preflight verdict; only on PASS,
                run the 10 Part C runs over the scoreable stream and
                file the ranked candidate set under section 7's map.
  derive     -- print the derivation yield and the section 5.1
                inventory (no search).
"""
import hashlib, json, math, os, random, statistics, sys
from collections import Counter

ALPHA = 0.1
PENALTY_PER_CHOICE = 2.0
PROPOSALS = 20000
RESTARTS = 8
T_START, T_END = 2.0, 0.05
SEARCH_SEED_OFFSET = 700000
LV = [2, 3, 12, 6, 10, 7, 7, 2, 5]
NTOK = 54

TRUE_SEEDS = [128001 + r for r in range(20)]
IID_SEEDS = [128101 + r for r in range(10)]
PERM_SEEDS = [128201 + r for r in range(10)]
PARTC_SEEDS = [128901 + j for j in range(10)]

SPEC_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
REPO = os.path.dirname(os.path.dirname(SPEC_DIR))
CORPUS = os.path.join(REPO, "specs/096-eteocypriot-program/corpus/corpus.json")
CORPUS_SHA256 = "130f5d3a7a3a0ca1b4f6e52be4730f1aee27f5b830b83e1461583e334a44aff8"
OUT = os.path.join(SPEC_DIR, "records/execution-2026-12-07")


# ------------------------------------------------------------ corpus -----

class GuardedDict(dict):
    """Records any read of a sealed field (KC-3 guard, as TC-128-02)."""
    ACCESSED = []

    def __getitem__(self, key):
        if key == "attested_forms_only":
            GuardedDict.ACCESSED.append(key)
        return super().__getitem__(key)

    def get(self, key, default=None):
        if key == "attested_forms_only":
            GuardedDict.ACCESSED.append(key)
        return super().get(key, default)


def load_corpus():
    raw = open(CORPUS, "rb").read()
    digest = hashlib.sha256(raw).hexdigest()
    if digest != CORPUS_SHA256:
        raise SystemExit(f"KC-1: corpus sha256 {digest} != pin {CORPUS_SHA256}")
    data = json.loads(raw, object_pairs_hook=lambda pairs: GuardedDict(pairs))
    if data.get("corpus_id") != "eteocypriot-pilot-corpus":
        raise SystemExit("KC-1: corpus_id mismatch")
    if data.get("version") != "1.2.0":
        raise SystemExit("KC-1: corpus version mismatch")
    return data


def derive(data):
    """The derivation of spec.md section 3, exactly as registered (and
    as executed by TC-128-02)."""
    seqs = []
    for ins in data["inscriptions"]:
        if ins.get("stratum") != "primary-amathus":
            continue
        for ln in ins.get("eteocypriot_lines") or []:
            for seg in ln["segments"]:
                if seg:
                    seqs.append(list(seg))
        side = ins.get("eteocypriot_side")
        if isinstance(side, list):
            for ln in side:
                segs = ln.get("segments") if isinstance(ln, dict) else None
                if segs:
                    for seg in segs:
                        if seg:
                            seqs.append(list(seg))
    if [len(s) for s in seqs] != LV or sum(len(s) for s in seqs) != NTOK:
        raise SystemExit("KC-1: derivation yield is not the frozen profile")
    if GuardedDict.ACCESSED:
        raise SystemExit("KC-3: sealed field read during derivation")
    return seqs


def sign_inventory(data, stream):
    """Section 5.1: the union of the sign types of the scoreable stream
    and of the ICS 217 control excerpt, from the pinned corpus file."""
    types = {t for seg in stream for t in seg}
    for ins in data["inscriptions"]:
        if ins.get("id") == "ICS217":
            for seg in ins["greek_syllabic_excerpt"]["segments"]:
                types.update(seg)
    return sorted(types)


# ------------------------------------------------------------- F1 core ---

def f1_stats(segments, cuts):
    """Spec 116's _f1_stats, verbatim in substance (spec.md 5.1):
    (penalized fit, morphemes per segment)."""
    signs = [t for seg in segments for t in seg]
    V = len(set(signs))
    N = len(signs)
    sc = Counter(signs)
    L_sign = -sum(c * math.log((c + ALPHA) / (N + ALPHA * V))
                  for c in sc.values())
    morphs, counts = [], Counter()
    for si, seg in enumerate(segments):
        ms, prev = [], 0
        for cut in sorted(cuts[si]) + [len(seg)]:
            ms.append(tuple(seg[prev:cut]))
            prev = cut
        morphs.append(ms)
        counts.update(ms)
    T = sum(counts.values())
    M = len(counts)
    L_data = -sum(c * math.log((c + ALPHA) / (T + ALPHA * M))
                  for c in counts.values())
    L_dict = sum(len(t) * math.log(V) for t in counts)
    gain = L_sign - (L_data + L_dict)
    return gain - PENALTY_PER_CHOICE * M, morphs


def anneal_restarts(segments, rng):
    """Spec 116's _anneal + search_f1 operationalization (spec.md 5.2),
    with per-restart bookkeeping for the section 7 ranking protocol.
    RNG consumption is identical to Spec 116's search_f1: init of each
    restart in order, then 20,000 proposals per restart, acceptance
    draws only on negative deltas. Returns (restart_bests, global_best)
    where each best is {restart, fit, cuts, proposals}."""
    n_seg = len(segments)
    internals = [[i for i in range(1, len(seg))] for seg in segments]

    def ev(cuts):
        return f1_stats(segments, cuts)[0]

    def init(restart):
        if restart == 0:
            return tuple(frozenset() for _ in range(n_seg))
        return tuple(frozenset(i for i in internals[si]
                               if rng.random() < 0.3)
                     for si in range(n_seg))

    def prop(cuts, rng):
        si = rng.randrange(n_seg)
        if not internals[si]:
            return None
        i = rng.choice(internals[si])
        new = [set(c) for c in cuts]
        if i in new[si]:
            new[si].discard(i)
        else:
            new[si].add(i)
        return tuple(frozenset(c) for c in new)

    restart_bests = []
    for restart in range(RESTARTS):
        state = init(restart)
        cur = ev(state)
        r_best_fit, r_best_state = cur, state
        consumed = 0
        for p in range(PROPOSALS):
            T = T_START * (T_END / T_START) ** (p / (PROPOSALS - 1))
            new_state = prop(state, rng)
            if new_state is None:
                consumed += 1
                continue
            val = ev(new_state)
            consumed += 1
            d = val - cur
            if d >= 0 or rng.random() < math.exp(d / T):
                state, cur = new_state, val
                if cur > r_best_fit:
                    r_best_fit, r_best_state = cur, state
        restart_bests.append({"restart": restart, "fit": r_best_fit,
                              "cuts": r_best_state, "proposals": consumed})
    g = restart_bests[0]
    for rb in restart_bests[1:]:
        if rb["fit"] > g["fit"]:
            g = rb
    return restart_bests, g


def search(segments, gen_seed):
    rng = random.Random(gen_seed + SEARCH_SEED_OFFSET)
    return anneal_restarts(segments, rng)


def boundary_f1(candidate_boundaries, planted_boundaries):
    """Spec 116's boundary_f1, verbatim."""
    cand = {tuple(x) for x in candidate_boundaries}
    true = {tuple(x) for x in planted_boundaries}
    if not cand and not true:
        return 1.0
    if not cand or not true:
        return 0.0
    tp = len(cand & true)
    prec = tp / len(cand)
    rec = tp / len(true)
    return 2 * prec * rec / (prec + rec) if (prec + rec) else 0.0


def cuts_of(best):
    return [[si, i] for si in range(len(best["cuts"]))
            for i in sorted(best["cuts"][si])]


def candidate_payload(segments, best):
    fit, morphs = f1_stats(segments, best["cuts"])
    endings = sorted({ms[-1] for ms in morphs})
    return {"fit": fit,
            "cut_set": [sorted(c) for c in best["cuts"]],
            "boundaries": cuts_of(best),
            "segmentation": [[list(m) for m in ms] for ms in morphs],
            "ending_inventory": [list(e) for e in endings],
            "proposals": best["proposals"]}


# ------------------------------------------------------- control gen ---

def gen_true(inventory, rep):
    """Section 6.1 true control: isolate corpus at the frozen profile.
    Form per sequence chosen uniformly among the forms (1, 2, or 3
    stems + ending) that can realize the sequence's length; parts then
    drawn until the composed length equals the frozen length."""
    rng = random.Random(TRUE_SEEDS[rep])
    subset = rng.sample(sorted(inventory), 30)
    # Realizability guard (Spec 116's filed form, extended to the
    # three-stem form per design revision 3): redraw stems/endings
    # until every frozen length is realizable.
    while True:
        stems = [[rng.choice(subset) for _ in range(rng.randint(1, 4))]
                 for _ in range(8)]
        endings = [[rng.choice(subset) for _ in range(rng.randint(1, 2))]
                   for _ in range(4)]
        sl = [len(s) for s in stems]
        el = [len(e) for e in endings]
        achievable = {}
        for n_stems in (1, 2, 3):
            sums = {0}
            for _ in range(n_stems):
                sums = {a + b for a in sums for b in sl}
            achievable[n_stems] = {a + b for a in sums for b in el}
        if all(any(L in achievable[n] for n in (1, 2, 3))
               for L in set(LV)):
            break
    segments, planted, forms = [], [], []
    for si, L in enumerate(LV):
        forms_ok = [n for n in (1, 2, 3) if L in achievable[n]]
        n_stems = rng.choice(forms_ok)
        while True:
            parts = [rng.choice(stems) for _ in range(n_stems)]
            parts.append(rng.choice(endings))
            if sum(len(p) for p in parts) == L:
                break
        segments.append([t for part in parts for t in part])
        forms.append(n_stems)
        off = 0
        for part in parts[:-1]:
            off += len(part)
            planted.append([si, off])
    record = {"rep": rep, "kind": "true", "gen_seed": TRUE_SEEDS[rep],
              "subset": subset, "stems": stems, "endings": endings,
              "forms": forms, "segments": segments,
              "planted_boundaries": planted}
    return record


def unseg(flat, lengths=LV):
    out, i = [], 0
    for L in lengths:
        out.append(list(flat[i:i + L]))
        i += L
    return out


def gen_iid(stream, rep):
    rng = random.Random(IID_SEEDS[rep])
    flat = [t for seg in stream for t in seg]
    toks = [rng.choice(flat) for _ in range(NTOK)]
    return {"rep": rep, "kind": "fp_iid", "gen_seed": IID_SEEDS[rep],
            "segments": unseg(toks)}


def gen_perm(true_record, rep):
    rng = random.Random(PERM_SEEDS[rep])
    toks = [t for seg in true_record["segments"] for t in seg]
    rng.shuffle(toks)
    return {"rep": rep, "kind": "fp_perm", "gen_seed": PERM_SEEDS[rep],
            "paired_true_rep": rep, "segments": unseg(toks)}


# ------------------------------------------------------------- drivers ---

def pins_block(inventory):
    return {"corpus": "specs/096-eteocypriot-program/corpus/corpus.json",
            "corpus_id": "eteocypriot-pilot-corpus",
            "corpus_version": "1.2.0",
            "corpus_sha256": CORPUS_SHA256,
            "sign_inventory_size": len(inventory),
            "sign_inventory": inventory,
            "length_vector": LV, "n_tokens": NTOK}


def run_preflight():
    data = load_corpus()
    stream = derive(data)
    inventory = sign_inventory(data, stream)
    os.makedirs(OUT, exist_ok=True)
    records, true_recs = [], []
    for rep in range(20):
        rec = gen_true(inventory, rep)
        _rbs, g = search(rec["segments"], rec["gen_seed"])
        payload = candidate_payload(rec["segments"], g)
        f1 = boundary_f1(payload["boundaries"], rec["planted_boundaries"])
        out = dict(rec)
        out.update({"best_fit": payload["fit"], "boundary_f1": f1,
                    "best_boundaries": payload["boundaries"],
                    "restart_fits": [rb["fit"] for rb in _rbs]})
        records.append(out)
        true_recs.append(rec)
        print(f"true {rep}: fit {payload['fit']:.4f} f1 {f1:.4f}",
              flush=True)
    fp = []
    for rep in range(10):
        rec = gen_iid(stream, rep)
        _rbs, g = search(rec["segments"], rec["gen_seed"])
        out = dict(rec)
        out.update({"best_fit": candidate_payload(rec["segments"], g)["fit"],
                    "restart_fits": [rb["fit"] for rb in _rbs]})
        fp.append(out)
        print(f"fp_iid {rep}: fit {out['best_fit']:.4f}", flush=True)
    for rep in range(10):
        rec = gen_perm(true_recs[rep], rep)
        _rbs, g = search(rec["segments"], rec["gen_seed"])
        out = dict(rec)
        out.update({"best_fit": candidate_payload(rec["segments"], g)["fit"],
                    "restart_fits": [rb["fit"] for rb in _rbs]})
        fp.append(out)
        print(f"fp_perm {rep}: fit {out['best_fit']:.4f}", flush=True)
    f1s = [r["boundary_f1"] for r in records]
    median_f1 = statistics.median(f1s)
    min_true = min(r["best_fit"] for r in records)
    max_fp = max(r["best_fit"] for r in fp)
    passed = bool(median_f1 >= 0.80 and min_true > max_fp)
    verdict = {"bars": {"median_boundary_f1_min": 0.80,
                        "separation": "min true fit strictly > max FP fit"},
               "median_boundary_f1": median_f1,
               "per_replicate_f1": f1s,
               "min_true_fit": min_true, "max_fp_fit": max_fp,
               "separation_margin": min_true - max_fp,
               "admission_line": min_true if passed else None,
               "verdict": "PASS" if passed else "FAIL",
               "pins": pins_block(inventory)}
    with open(os.path.join(OUT, "preflight-replicates.json"), "w") as f:
        json.dump({"true": records, "false_positive": fp}, f,
                  ensure_ascii=False, indent=1, sort_keys=True)
    with open(os.path.join(OUT, "preflight-verdict.json"), "w") as f:
        json.dump(verdict, f, ensure_ascii=False, indent=1, sort_keys=True)
    print(json.dumps({k: verdict[k] for k in
                      ("median_boundary_f1", "min_true_fit", "max_fp_fit",
                       "separation_margin", "verdict")}, indent=1))
    return 0 if passed else 2


def anchor_diagnostic(seg_index, morphs_seg):
    if len(morphs_seg) == 1:
        return {"segment": seg_index + 1, "whole": True,
                "pieces": [list(morphs_seg[0])]}
    return {"segment": seg_index + 1, "whole": False,
            "pieces": [list(m) for m in morphs_seg]}


def run_partc():
    verdict = json.load(open(os.path.join(OUT, "preflight-verdict.json")))
    if verdict["verdict"] != "PASS":
        raise SystemExit("Part C does not run: preflight did not pass (KC-2)")
    line = verdict["admission_line"]
    data = load_corpus()
    stream = derive(data)
    inventory = sign_inventory(data, stream)
    by_cuts = {}
    for j, seed in enumerate(PARTC_SEEDS):
        rbs, _g = search(stream, seed)
        for rb in rbs:
            payload = candidate_payload(stream, rb)
            key = json.dumps(payload["cut_set"])
            prov = {"run": j, "run_seed": seed, "restart": rb["restart"],
                    "search_seed": seed + SEARCH_SEED_OFFSET,
                    "proposals": rb["proposals"]}
            if key in by_cuts:
                by_cuts[key]["provenance"].append(prov)
            else:
                by_cuts[key] = {"fit": payload["fit"],
                                "cut_set": payload["cut_set"],
                                "segmentation": payload["segmentation"],
                                "ending_inventory":
                                    payload["ending_inventory"],
                                "provenance": [prov]}
        print(f"partc run {j} done", flush=True)
    cands = sorted(by_cuts.values(), key=lambda c: -c["fit"])
    ranked = []
    for i, c in enumerate(cands):
        morphs = [[tuple(m) for m in seg] for seg in c["segmentation"]]
        ranked.append({
            "rank": i + 1, "fit": c["fit"],
            "margin_to_next": (c["fit"] - cands[i + 1]["fit"]
                               if i + 1 < len(cands) else None),
            "margin_to_admission_line": c["fit"] - line,
            "at_or_above_line": c["fit"] >= line,
            "cut_set": c["cut_set"],
            "segmentation": c["segmentation"],
            "ending_inventory": c["ending_inventory"],
            "anchor_diagnostic": [anchor_diagnostic(3, morphs[3]),
                                  anchor_diagnostic(4, morphs[4])],
            "provenance": sorted(c["provenance"],
                                 key=lambda p: (p["run"], p["restart"])),
            "data_pins": pins_block(inventory)})
    admitted = sum(1 for c in ranked if c["at_or_above_line"])
    out = {"admission_line": line,
           "slots": 80, "distinct_candidates": len(ranked),
           "admitted_count": admitted,
           "outcome": "A" if admitted else "B",
           "candidates": ranked}
    with open(os.path.join(OUT, "ranked-candidates.json"), "w") as f:
        json.dump(out, f, ensure_ascii=False, indent=1, sort_keys=True)
    print(f"Part C: {len(ranked)} distinct candidates, "
          f"{admitted} at or above the line; outcome {out['outcome']}")
    return 0


if __name__ == "__main__":
    mode = sys.argv[1] if len(sys.argv) > 1 else "derive"
    if mode == "derive":
        data = load_corpus()
        stream = derive(data)
        inv = sign_inventory(data, stream)
        print("derivation:", [len(s) for s in stream],
              "signs:", sum(len(s) for s in stream))
        print("inventory:", len(inv), inv)
        sys.exit(0)
    if mode == "preflight":
        sys.exit(run_preflight())
    if mode == "partc":
        sys.exit(run_partc())
    raise SystemExit(f"unknown mode {mode}")
