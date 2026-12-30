#!/usr/bin/env python3
"""R-6 Indus transcription priority table — execution script (2026-12-30).

Implements records/r6-indus-priority-design-2026-12-30.md exactly.
Standard library only. Run from the repo root of the execution clone.
Outputs: records/r6-results-2026-12-30.json,
         records/r6-sign-ranking-2026-12-30.csv,
         records/r6-queue-2026-12-30.csv
"""
import csv, json, itertools, sys
from collections import Counter, defaultdict

REPO = "."
NINE = [("M336","M089"),("M065","M067"),("M087","M059"),("M342","M001"),
        ("M150","M123"),("M067","M216"),("M089","M211"),("M296","M342"),
        ("M387","M065")]
NINE_SET = set(NINE)
EXCLUDED = {"M-23A","M-38A","M-10A","M-67A","M-79A","M-95A","M-142A"}

# ---------- load inputs ----------
reg = {}
with open(f"{REPO}/data/crosswalks/canonical_sign_registry_v2.csv") as f:
    for row in csv.DictReader(f):
        reg[row["sign_id"]] = [x.strip() for x in (row["mahadevan_ids"] or "").split("|") if x.strip()]
core_label = {p: (ms[0] if len(ms) == 1 else None) for p, ms in reg.items()}

xw_rows = list(csv.DictReader(open(f"{REPO}/data/crosswalks/parpola_mahadevan_crosswalk_v1.csv")))
assert len(xw_rows) == 766, len(xw_rows)

corp = json.load(open(f"{REPO}/data/indus_cisi_corpus.json"))
sides = corp["inscriptions"]
assert len(sides) == 179 and corp["n_sign_tokens"] == 1003

s3 = json.load(open(f"{REPO}/specs/105-elsewhere-sandbox/records/stage-3-output-2026-11-25.json"))
ind = s3["sandboxes"]["indus"]
inventory = set()
for p in ind["pairs"]:
    inventory.add(p["first"]); inventory.add(p["second"])
assert ind["shape"]["inventory_size"] == 372 and len(inventory) == 372

# ---------- domains ----------
dom_core = {p: set(ms) for p, ms in reg.items()}
dom_adm = {p: set(ms) for p, ms in reg.items()}
dom_wc  = {p: set(ms) for p, ms in reg.items()}
for r in xw_rows:
    p, m = r["parpola_id"], r["mahadevan_id"]
    if r["candidate_only"] == "True":
        dom_wc.setdefault(p, set()).add(m)
    else:
        dom_adm.setdefault(p, set()).add(m)
        dom_wc.setdefault(p, set()).add(m)
for p in dom_adm:
    dom_wc.setdefault(p, set()) | dom_adm[p]
# ensure wc superset of adm
for p, s in dom_adm.items():
    dom_wc.setdefault(p, set()).update(s)

def dom(policy, p):
    if policy == "CORE": return dom_core.get(p, set())
    if policy == "ADM":  return dom_adm.get(p, set())
    if policy == "WC":   return dom_wc.get(p, set())
    raise ValueError(policy)

# ---------- frame (G1) ----------
def side_frame_pairs(signs):
    labs = [core_label.get(p) for p in signs]
    elig = [(i, l) for i, l in enumerate(labs) if l is not None and l in inventory]
    pos = dict(elig)
    pairs = [(pos[i+1], pos[i]) for i in range(len(signs)-1) if i in pos and i+1 in pos]
    return elig, pairs

def frame_stats(exclude):
    toks = 0; labs = set(); pairs = Counter(); sp = 0
    for sd in sides:
        if sd["id"] in exclude: continue
        elig, prs = side_frame_pairs(sd["signs"])
        toks += len(elig); labs |= {l for _, l in elig}; pairs.update(prs)
        if prs: sp += 1
    return dict(tokens=toks, labels=len(labs), pairs=sum(pairs.values()),
                types=len(pairs), sides_with_pairs=sp, counter=pairs)

all_sides = frame_stats(set())
filtered = frame_stats(EXCLUDED)
nine_filtered = [filtered["counter"].get(pr, 0) for pr in NINE]

# ---------- conditional scope, runs (G2) ----------
single_sides = [sd for sd in sides if sd["id"] not in EXCLUDED]
edges = []  # dicts: side, i (stored left idx), right_sign, left_sign, core_status (pair or None)
for sd in single_sides:
    signs = sd["signs"]
    labs = [core_label.get(p) for p in signs]
    for i in range(len(signs)-1):
        rl, ll = labs[i+1], labs[i]
        status = None
        if rl is not None and ll is not None and rl in inventory and ll in inventory:
            if (rl, ll) in NINE_SET: status = (rl, ll)
        edges.append(dict(side=sd["id"], i=i, right_sign=signs[i+1], left_sign=signs[i],
                          core_status=status))
core_counts = Counter(e["core_status"] for e in edges if e["core_status"])
nine_core_cond = [core_counts.get(pr, 0) for pr in NINE]

runs = []  # (side, start_idx, tuple of CORE labels, [token idxs])
for sd in single_sides:
    signs = sd["signs"]; labs = [core_label.get(p) for p in signs]
    cur = []
    for i, l in enumerate(labs):
        if l is not None and l in inventory:
            cur.append(i)
        else:
            if cur: runs.append((sd["id"], cur[0], tuple(labs[j] for j in cur), list(cur)))
            cur = []
    if cur: runs.append((sd["id"], cur[0], tuple(labs[j] for j in cur), list(cur)))
n_runs = len(runs)
n_singleton_runs = sum(1 for r in runs if len(r[3]) == 1)
pair_runs = [r for r in runs if len(r[3]) >= 2]
# run lookup: (side, token idx) -> run index
run_of = {}
for k, (sid, start, tup, idxs) in enumerate(runs):
    for j in idxs: run_of[(sid, j)] = k

# ---------- templates (G3) ----------
exact_classes = defaultdict(list)  # tuple -> [run indices into pair_runs]
for k, r in enumerate(pair_runs):
    exact_classes[r[2]].append(k)
n_exact = len(exact_classes)

def compatible(t1, t2):
    return len(t1) == len(t2) and sum(1 for a, b in zip(t1, t2) if a != b) == 1

clusters = []  # list of lists of exact-class tuples
for t in sorted(exact_classes.keys()):
    placed = False
    for cl in clusters:
        if all(compatible(t, m) for m in cl):
            cl.append(t); placed = True; break
    if not placed:
        clusters.append([t])
n_near = len(clusters)
cluster_of_tuple = {}
for ci, cl in enumerate(clusters):
    for t in cl: cluster_of_tuple[t] = ci

# dependence blocks: link sides sharing a near cluster
parent = {}
def find(x):
    parent.setdefault(x, x)
    while parent[x] != x:
        parent[x] = parent[parent[x]]; x = parent[x]
    return x
def union(a, b):
    ra, rb = find(a), find(b)
    if ra != rb: parent[rb] = ra
side_ids = [sd["id"] for sd in single_sides]
for x in side_ids: find(x)
cluster_sides = defaultdict(set)
for k, r in enumerate(pair_runs):
    cluster_sides[cluster_of_tuple[r[2]]].add(r[0])
for ci, ss in cluster_sides.items():
    ss = sorted(ss)
    for other in ss[1:]: union(ss[0], other)
def natkey(sid):
    body = sid.split("-", 1)[1]
    num = int("".join(ch for ch in body if ch.isdigit()))
    suf = "".join(ch for ch in body if ch.isalpha())
    return (num, suf)
block_of = {}
blocks = defaultdict(list)
for x in side_ids: blocks[find(x)].append(x)
for root, members in blocks.items():
    bid = sorted(members, key=natkey)[0]
    for m in members: block_of[m] = bid

pair_bearing_sides = sorted({e["side"] for e in edges if e["core_status"]} |
                            {r[0] for r in pair_runs})
# whole-side distinctness: recorded sequences (P tuples) of pair-bearing sides
seq_by_side = {sd["id"]: tuple(sd["signs"]) for sd in single_sides}
n_distinct_wholeside = len({seq_by_side[s] for s in pair_bearing_sides})

# ---------- per-pair extrema (G4) ----------
def pair_extrema(policy, A, B):
    rel = sorted({p for p in set(itertools.chain.from_iterable(sd["signs"] for sd in single_sides))
                  if A in dom(policy, p) or B in dom(policy, p)})
    opts = {}
    for p in rel:
        d = dom(policy, p); o = []
        if A in d: o.append("A")
        if B in d: o.append("B")
        if any(x not in (A, B) for x in d) or not d: o.append("O")
        opts[p] = o
    relset = set(rel)
    mn, mx = None, None
    for combo in itertools.product(*[opts[p] for p in rel]):
        ch = dict(zip(rel, combo))
        cnt = 0
        for e in edges:
            cr = ch.get(e["right_sign"], "O"); cl = ch.get(e["left_sign"], "O")
            if cr == "A" and cl == "B": cnt += 1
        mn = cnt if mn is None else min(mn, cnt)
        mx = cnt if mx is None else max(mx, cnt)
    return mn, mx

extrema = {}
for policy in ("CORE", "ADM", "WC"):
    extrema[policy] = {}
    for (A, B) in NINE:
        extrema[policy][f"{A}|{B}"] = pair_extrema(policy, A, B)

# ---------- one-sign-varied impact (G5) ----------
def counts_under(assign):
    c = Counter()
    for e in edges:
        rl = assign.get(e["right_sign"]); ll = assign.get(e["left_sign"])
        if rl is not None and ll is not None and rl in inventory and ll in inventory:
            if (rl, ll) in NINE_SET: c[(rl, ll)] += 1
    return c

def status_under(assign, e):
    rl = assign.get(e["right_sign"]); ll = assign.get(e["left_sign"])
    if rl is not None and ll is not None and rl in inventory and ll in inventory:
        return (rl, ll) if (rl, ll) in NINE_SET else None
    return None

baseline_assign = {p: core_label.get(p) for sd in sides for p in sd["signs"]}
baseline_counts = counts_under(baseline_assign)
assert [baseline_counts.get(pr, 0) for pr in NINE] == nine_core_cond

corpus_signs = sorted({p for sd in sides for p in sd["signs"]})
sign_impact = {}
for S in corpus_signs:
    ref = baseline_assign[S]
    alts = [c for c in dom("ADM", S) if c != ref]
    if not alts: continue
    dec_pairs = set(); changed_edges = set(); per_alt = {}
    for c in alts:
        a2 = dict(baseline_assign); a2[S] = c
        c2 = counts_under(a2)
        changed = {pr for pr in NINE if c2.get(pr, 0) != baseline_counts.get(pr, 0)}
        per_alt[c] = sorted(f"{a}|{b}" for a, b in changed)
        dec_pairs |= changed
        for ei, e in enumerate(edges):
            if e["right_sign"] == S or e["left_sign"] == S:
                if status_under(a2, e) != e["core_status"]:
                    changed_edges.add(ei)
    if dec_pairs or changed_edges:
        # units
        bu, eu = set(), set()
        for ei in changed_edges:
            e = edges[ei]
            involved = set()
            if e["core_status"]: involved.add(e["core_status"])
            for c in alts:
                a2 = dict(baseline_assign); a2[S] = c
                st = status_under(a2, e)
                if st: involved.add(st)
            for pr in involved:
                bu.add((pr, block_of[e["side"]]))
                rk = run_of.get((e["side"], e["i"]))
                if rk is not None and run_of.get((e["side"], e["i"]+1)) == rk:
                    eu.add((pr, runs[rk][2]))
        sign_impact[S] = dict(decisions=len(dec_pairs), decision_pairs=sorted(f"{a}|{b}" for a, b in dec_pairs),
                              edges=len(changed_edges), changed_edge_idx=sorted(changed_edges),
                              block_units=len(bu), exact_units=len(eu), per_alt=per_alt,
                              alternatives=sorted(alts))

impact_signs = sorted(sign_impact.keys(),
                      key=lambda s: (-sign_impact[s]["decisions"], -sign_impact[s]["block_units"],
                                     -sign_impact[s]["exact_units"], -sign_impact[s]["edges"],
                                     int(s[1:])))
ranking = impact_signs + [s for s in corpus_signs if s not in sign_impact]

# ---------- witnesses and at-risk (G6) ----------
def can_carry(e, A, B):
    rs, ls = e["right_sign"], e["left_sign"]
    if rs == ls:
        return False  # would require A == B
    return A in dom("ADM", rs) and B in dom("ADM", ls)

witness_idx = set(); at_risk_idx = set()
for ei, e in enumerate(edges):
    pairs_can = [pr for pr in NINE if can_carry(e, *pr)]
    if not pairs_can: continue
    witness_idx.add(ei)
    if e["core_status"] is not None:
        A, B = e["core_status"]
        forced = dom("ADM", e["right_sign"]) == {A} and dom("ADM", e["left_sign"]) == {B}
        if not forced: at_risk_idx.add(ei)
    else:
        at_risk_idx.add(ei)

# attribution: at-risk edge attributable to S iff S in impact set and edge changed under S
attrib = defaultdict(set)
for S, imp in sign_impact.items():
    for ei in imp["changed_edge_idx"]:
        if ei in at_risk_idx: attrib[S].add(ei)
top10 = ranking[:10]
union_top10 = set()
for S in top10: union_top10 |= attrib.get(S, set())
n_at_risk = len(at_risk_idx)
union_share = len(union_top10 & at_risk_idx) / n_at_risk if n_at_risk else 0.0
sum_share = sum(len(attrib.get(S, set())) for S in top10) / n_at_risk if n_at_risk else 0.0
unattributed = at_risk_idx - set().union(*[attrib.get(S, set()) for S in sign_impact]) if sign_impact else at_risk_idx

# ---------- gates ----------
gates = {}
gates["G1"] = (all_sides["tokens"] == 723 and all_sides["labels"] == 138 and all_sides["pairs"] == 415
               and all_sides["types"] == 285 and all_sides["sides_with_pairs"] == 146
               and filtered["tokens"] == 678 and filtered["labels"] == 130 and filtered["pairs"] == 384
               and filtered["types"] == 263 and filtered["sides_with_pairs"] == 139
               and nine_filtered == [10, 8, 7, 9, 6, 5, 5, 5, 4])
gates["G2"] = (len(edges) == 772 and len(single_sides) == 172 and nine_core_cond == nine_filtered
               and n_runs == 294 and n_singleton_runs == 118 and len(pair_runs) == 176)
gates["G3"] = (n_exact == 167 and n_near == 166 and len(pair_bearing_sides) == 139
               and n_distinct_wholeside == 139)
adm = extrema["ADM"]; wc = extrema["WC"]; core_ex = extrema["CORE"]
def ex(tab, pr): return tab[f"{pr[0]}|{pr[1]}"]
gates["G4"] = (sum(1 for pr in NINE if ex(adm, pr)[0] == 0) == 7
               and ex(adm, ("M067","M216")) == (5, 5) and ex(adm, ("M296","M342")) == (5, 5)
               and all(ex(adm, pr)[1] == nine_filtered[k] for k, pr in enumerate(NINE))
               and all(ex(wc, pr)[0] == 0 for pr in NINE)
               and all(ex(core_ex, pr) == (nine_filtered[k], nine_filtered[k]) for k, pr in enumerate(NINE)))
six = {s for s, v in sign_impact.items() if v["decisions"] > 0}
gates["G5"] = (six == {"P013","P050","P060","P120","P145","P147"}
               and sign_impact["P060"]["decisions"] == 2 and sign_impact["P060"]["edges"] == 14
               and sign_impact["P147"]["decisions"] == 2 and sign_impact["P147"]["edges"] == 15
               and all(sign_impact[s]["decisions"] == 1 for s in ("P013","P050","P145","P120")))
gates["G6"] = (len(witness_idx) == 61)
gates_pass = all(gates.values())

# ---------- queue (only if gates pass) ----------
queue_rows = []; queue_objects = []; targets_met = None
if gates_pass:
    primary = [s for s in impact_signs if sign_impact[s]["decisions"] > 0]
    nominee = defaultdict(list)  # side -> [ (pos1based, sign) ]
    for ei in at_risk_idx:
        e = edges[ei]
        for pos, sgn in ((e["i"]+2, e["right_sign"]), (e["i"]+1, e["left_sign"])):
            if sgn in primary:
                nominee[e["side"]].append((pos, sgn))
    for sid in nominee: nominee[sid] = sorted(set(nominee[sid]))
    filled = {s: set() for s in primary}
    selected = []
    def obj_units(sid):
        us = set()
        for ei in at_risk_idx:
            e = edges[ei]
            if e["side"] != sid: continue
            involved = set()
            if e["core_status"]: involved.add(e["core_status"])
            for pr in NINE:
                if can_carry(e, *pr): involved.add(pr)
            for pr in involved:
                us.add((pr, block_of[sid]))
        return us
    covered_units = set()
    for step in range(8):
        if all(len(filled[s]) >= 2 for s in primary): break
        best = None
        for sid in sorted(nominee.keys(), key=natkey):
            if sid in selected: continue
            toks = nominee[sid]
            fills = {(s, block_of[sid]) for (pos, s) in toks
                     if block_of[sid] not in filled[s] and len(filled[s]) < 2}
            new_units = obj_units(sid) - covered_units
            decs = {pr for (pr, b) in obj_units(sid)}
            score = (len(fills), len(new_units), len(decs), -len(toks))
            cand = (score, sid)
            if best is None or score > best[0] or (score == best[0] and natkey(sid) < natkey(best[1])):
                best = (score, sid)
        if best is None: break
        sid = best[1]
        selected.append(sid)
        for (pos, s) in nominee[sid]:
            if len(filled[s]) < 2: filled[s].add(block_of[sid])
        covered_units |= obj_units(sid)
    targets_met = {s: len(filled[s]) for s in primary}
    queue_objects = selected
    signs_by_side = {sd["id"]: sd["signs"] for sd in single_sides}
    rank = 0
    for sid in selected:
        for (pos, s) in nominee[sid]:
            rank += 1
            pairs_here = set()
            for ei in at_risk_idx:
                e = edges[ei]
                if e["side"] == sid and ((e["i"]+2 == pos and e["right_sign"] == s) or (e["i"]+1 == pos and e["left_sign"] == s)):
                    # pairs this token's edges can carry / carry
                    for pr in NINE:
                        if can_carry(e, *pr): pairs_here.add(f"{pr[0]}|{pr[1]}")
                    if e["core_status"]: pairs_here.add(f"{e['core_status'][0]}|{e['core_status'][1]}")
            queue_rows.append(dict(rank=rank, side=sid, token_key=f"{sid}:{pos}", sign=s,
                                   core_label=core_label.get(s),
                                   alternatives="|".join(sorted(dom("ADM", s) - {core_label.get(s)} - {None})),
                                   pairs=";".join(sorted(pairs_here)), block=block_of[sid]))
    # R6-2 verification
    corpus_map = {sd["id"]: sd["signs"] for sd in sides}
    r62_ok = all(corpus_map[r["side"]][int(r["token_key"].split(":")[1]) - 1] == r["sign"] for r in queue_rows)
else:
    r62_ok = None

# ---------- verdicts ----------
if gates_pass:
    r61 = "SUPPORTED" if union_share > 0.5 else ("FALSIFIED" if union_share < 0.25 else "NOT SUPPORTED AND NOT FALSIFIED")
    r62 = "SUPPORTED" if r62_ok else "FALSIFIED"
else:
    r61 = r62 = "UNTESTED (gate)"

results = dict(
    gates=gates, gates_pass=gates_pass,
    frame=dict(all_sides={k: v for k, v in all_sides.items() if k != "counter"},
               filtered={k: v for k, v in filtered.items() if k != "counter"},
               nine_filtered=nine_filtered),
    scope=dict(edges=len(edges), single_sides=len(single_sides), nine_core_conditional=nine_core_cond,
               runs=n_runs, singleton_runs=n_singleton_runs, pair_bearing_runs=len(pair_runs)),
    templates=dict(exact=n_exact, near=n_near, pair_bearing_sides=len(pair_bearing_sides),
                   distinct_wholeside=n_distinct_wholeside, blocks=len(set(block_of.values()))),
    extrema=extrema,
    sign_impact={s: {k: v for k, v in imp.items() if k != "changed_edge_idx"} for s, imp in sign_impact.items()},
    ranking_top10=top10,
    witnesses=len(witness_idx), at_risk=n_at_risk,
    at_risk_unattributed_to_any_single_sign=len(unattributed),
    union_share_top10=union_share, sum_share_top10=sum_share,
    queue_objects=queue_objects, queue_rows=queue_rows, targets_met=targets_met,
    verdicts=dict(R6_1=r61, R6_2=r62),
)
with open(f"{REPO}/specs/109-generative-decipherment-engine/records/r6-results-2026-12-30.json", "w") as f:
    json.dump(results, f, indent=1, sort_keys=True)

with open(f"{REPO}/specs/109-generative-decipherment-engine/records/r6-sign-ranking-2026-12-30.csv", "w", newline="") as f:
    w = csv.writer(f)
    w.writerow(["rank", "sign", "core_label", "decision_impact", "decision_pairs", "block_units", "exact_units", "edge_impact", "at_risk_attributed"])
    for k, s in enumerate(ranking, 1):
        imp = sign_impact.get(s)
        if imp:
            w.writerow([k, s, core_label.get(s), imp["decisions"], ";".join(imp["decision_pairs"]),
                        imp["block_units"], imp["exact_units"], imp["edges"], len(attrib.get(s, set()))])
        else:
            w.writerow([k, s, core_label.get(s), 0, "", 0, 0, 0, 0])

with open(f"{REPO}/specs/109-generative-decipherment-engine/records/r6-queue-2026-12-30.csv", "w", newline="") as f:
    w = csv.writer(f)
    w.writerow(["rank", "side", "token_key", "sign", "core_label", "alternatives", "pairs", "block"])
    for r in queue_rows:
        w.writerow([r["rank"], r["side"], r["token_key"], r["sign"], r["core_label"], r["alternatives"], r["pairs"], r["block"]])

print(json.dumps({k: results[k] for k in ("gates", "gates_pass", "frame", "scope", "templates",
                                          "witnesses", "at_risk", "union_share_top10", "sum_share_top10",
                                          "at_risk_unattributed_to_any_single_sign", "verdicts")}, indent=1))
print("extrema ADM:", extrema["ADM"])
print("extrema WC mins:", {k: v[0] for k, v in extrema["WC"].items()})
print("sign_impact summary:", {s: (v["decisions"], v["edges"], v["block_units"], v["exact_units"]) for s, v in sign_impact.items()})
print("queue objects:", queue_objects, "rows:", len(queue_rows), "targets:", targets_met)
