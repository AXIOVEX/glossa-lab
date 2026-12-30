"""R-6 re-execution, stage 2: G5 sign identification (per-token, ledger-native), at-risk set,
attribution, ranking; stage 3: queue per design s9 and R6-2 mechanical verification.
Fresh code, stdlib only, over the four retrieved ledgers."""
import json, sys
from collections import defaultdict
sys.path.insert(0, '/tmp/r6')
from xlsx_reader import load, sheet_rows

def get(path, sheetname):
    z, shared, sheets = load(path)
    for name, target in sheets:
        if name == sheetname:
            rows = sheet_rows(z, shared, target)
            hdr = rows[0]
            return [dict(zip(hdr, r + [None] * (len(hdr) - len(r)))) for r in rows[1:]]
    raise KeyError(sheetname)

ENV = '/tmp/r6/indus-pair-crosswalk-envelope.xlsx'
TPL = '/tmp/r6/indus-pair-template-dependence.xlsx'
SEA = '/tmp/r6/seal_inventory_coverage.xlsx'
PAIRS = ['M336→M089','M065→M067','M087→M059','M342→M001','M150→M123','M067→M216','M089→M211','M296→M342','M387→M065']
PAIRSET = set(PAIRS)
out = {}

slots = get(ENV, 'Original 1003 slots')
tok = {}
for r in slots:
    tok[r['token_key']] = dict(side=r['side_id'], object=r['object_id'], p=r['source_p'],
                               core=r['core_unique_m'],
                               aa=set(r['all_admitted_candidates'].split('|')) if r['all_admitted_candidates'] else set(),
                               index=int(r['source_index']))
edges = []
for r in get(ENV, 'Original 772 edges'):
    lm, rm = r['left_m'], r['right_m']
    edges.append(dict(edge_id=r['edge_id'], side=r['side_id'], object=r['object_id'],
                      lt=r['left_token'], rt=r['right_token'], lp=r['left_p'], rp=r['right_p'],
                      core_pair=f'{lm}→{rm}' if lm and rm else None))
E = {e['edge_id']: e for e in edges}

def attainable(e, vary_sign):
    """Statuses (nominated pair or None) attainable when only tokens of vary_sign on e vary
    within their per-token ALL_ADMITTED sets; the other endpoint stays at its CORE label."""
    lt, rt = e['lt'], e['rt']
    ls, rs = tok[lt]['p'], tok[rt]['p']
    res = set()
    # a varied endpoint whose per-token ALL_ADMITTED set is empty has no label to vary to:
    # it stays unmapped, so the edge's status cannot change through that endpoint
    if ls == vary_sign and not tok[lt]['aa']:
        return {status0(e)}
    if rs == vary_sign and ls != vary_sign and not tok[rt]['aa']:
        return {status0(e)}
    if ls == vary_sign and rs == vary_sign:
        for A in tok[lt]['aa']:
            for B in tok[rt]['aa']:
                p = f'{A}→{B}'
                res.add(p if p in PAIRSET else None)
    elif ls == vary_sign:
        B0 = tok[rt]['core']
        if B0 is None:
            res.add(None)
        else:
            for A in tok[lt]['aa']:
                p = f'{A}→{B0}'
                res.add(p if p in PAIRSET else None)
    elif rs == vary_sign:
        A0 = tok[lt]['core']
        if A0 is None:
            res.add(None)
        else:
            for B in tok[rt]['aa']:
                p = f'{A0}→{B}'
                res.add(p if p in PAIRSET else None)
    else:
        res.add(e['core_pair'] if e['core_pair'] in PAIRSET else None)
    return res

def status0(e):
    return e['core_pair'] if e['core_pair'] in PAIRSET else None

signs = sorted(set(t['p'] for t in tok.values()), key=lambda s: int(s[1:]))
impact = {}
for S in signs:
    changed = []
    dec_pairs = set()
    for e in edges:
        if tok[e['lt']]['p'] != S and tok[e['rt']]['p'] != S:
            continue
        att = attainable(e, S)
        s0 = status0(e)
        if att != {s0}:
            changed.append(e['edge_id'])
            for p in att:
                if p is not None and p != s0:
                    dec_pairs.add(p)
            if s0 is not None and any(x != s0 for x in att):
                dec_pairs.add(s0)
    if changed:
        impact[S] = dict(decision=len(dec_pairs), pairs=sorted(dec_pairs), edge=len(changed), changed=sorted(changed))
out['G5_impact'] = {S: dict(decision=v['decision'], edge=v['edge'], pairs=v['pairs']) for S, v in impact.items()}
out['G5_nonzero_signs'] = sorted(impact.keys())

# witnesses / forced / at-risk (recompute, per-token)
def can_carry(e):
    res = set()
    for A in tok[e['lt']]['aa']:
        for B in tok[e['rt']]['aa']:
            p = f'{A}→{B}'
            if p in PAIRSET:
                res.add(p)
    return res
wit = {e['edge_id']: can_carry(e) for e in edges}
wit = {k: v for k, v in wit.items() if v}
forced = set()
for eid in wit:
    e = E[eid]
    if tok[e['lt']]['aa'] == {tok[e['lt']]['core']} and tok[e['lt']]['core'] is not None and \
       tok[e['rt']]['aa'] == {tok[e['rt']]['core']} and tok[e['rt']]['core'] is not None and e['core_pair'] in PAIRSET:
        forced.add(eid)
at_risk = sorted(set(wit) - forced)
out['witnesses'] = len(wit); out['forced'] = sorted(forced); out['at_risk'] = at_risk
out['forced_pairs'] = {eid: E[eid]['core_pair'] for eid in sorted(forced)}

# attribution of at-risk edges to signs
attr = defaultdict(set)
for eid in at_risk:
    e = E[eid]
    for S in {tok[e['lt']]['p'], tok[e['rt']]['p']}:
        if attainable(e, S) != {status0(e)}:
            attr[S].add(eid)
out['attribution'] = {S: sorted(v) for S, v in attr.items()}
unattributed = [eid for eid in at_risk if not any(eid in v for v in attr.values())]
out['at_risk_unattributed'] = unattributed

# units for ranking: (pair, RUN_NEAR block), (pair, RUN_EXACT template) among changed edges
npw = get(TPL, 'Nine pair witnesses')
wit_sheet = {}
for r in npw:
    eid = r['edge_id'].replace('>', ' -> ')
    wit_sheet[eid] = r
out['witness_sheet_missing_changed'] = []
def units_for(S):
    ub, ut = set(), set()
    for eid in impact[S]['changed']:
        e = E[eid]
        row = wit_sheet.get(eid)
        if row is None:
            out['witness_sheet_missing_changed'].append(eid)
            continue
        pairs_here = set()
        s0 = status0(e)
        if s0 is not None:
            pairs_here.add(s0)
        for p in attainable(e, S):
            if p is not None:
                pairs_here.add(p)
        for p in pairs_here:
            ub.add((p, row['RUN_NEAR_block']))
            ut.add((p, row['RUN_EXACT_template']))
    return ub, ut

ranking = []
for S, v in impact.items():
    ub, ut = units_for(S)
    ranking.append(dict(sign=S, decision=v['decision'], block_units=len(ub), template_units=len(ut),
                        edge=v['edge'], block_units_list=sorted(ub), template_units_list=sorted(ut)))
ranking.sort(key=lambda r: (-r['decision'], -r['block_units'], -r['template_units'], -r['edge'], int(r['sign'][1:])))
out['ranking'] = [{k: r[k] for k in ('sign','decision','block_units','template_units','edge')} for r in ranking]

top10 = [r['sign'] for r in ranking[:10]]
union_top10 = set()
for S in top10:
    union_top10 |= attr.get(S, set())
sum_top10 = sum(len(attr.get(S, set())) for S in top10)
out['R6-1'] = dict(at_risk_total=len(at_risk), top10=top10,
                   union_covered=len(union_top10), union_share=len(union_top10)/len(at_risk),
                   sum_counts=sum_top10, sum_share=sum_top10/len(at_risk))

# ---------------- queue (design s9) ----------------
primary = [r['sign'] for r in ranking if r['decision'] > 0]
# nominee tokens: tokens of a primary sign endpoint of >=1 at-risk edge
nominee = defaultdict(set)  # object_id -> set(token_key)
edge_block = {}
for eid, row in wit_sheet.items():
    edge_block[eid] = row['RUN_NEAR_block']
# side -> block fallback from Run membership
runs = get(TPL, 'Run membership')
side_block = {}
for r in runs:
    if r['RUN_NEAR_block']:
        side_block.setdefault(r['side_id'], r['RUN_NEAR_block'])
for eid in at_risk:
    if eid not in edge_block:
        edge_block[eid] = side_block.get(E[eid]['side'])
for eid in at_risk:
    e = E[eid]
    for tk in (e['lt'], e['rt']):
        if tok[tk]['p'] in primary:
            nominee[e['object']].add(tk)
# contexts: (sign, block) fillable by an object
def obj_contexts(obj):
    ctx = set()
    for tk in nominee.get(obj, ()):
        for eid in at_risk:
            e = E[eid]
            if tk in (e['lt'], e['rt']):
                ctx.add((tok[tk]['p'], edge_block[eid]))
    return ctx
def obj_units(obj):
    u = set()
    for tk in nominee.get(obj, ()):
        for eid in at_risk:
            e = E[eid]
            if tk in (e['lt'], e['rt']):
                s0 = status0(e)
                if s0 is not None:
                    u.add((s0, edge_block[eid]))
                for S in {tok[e['lt']]['p'], tok[e['rt']]['p']}:
                    for p in attainable(e, S):
                        if p is not None:
                            u.add((p, edge_block[eid]))
    return u
def obj_decisions(obj):
    d = set()
    for tk in nominee.get(obj, ()):
        for eid in at_risk:
            e = E[eid]
            if tk in (e['lt'], e['rt']):
                for S in {tok[e['lt']]['p'], tok[e['rt']]['p']}:
                    if attainable(e, S) != {status0(e)}:
                        d |= set(impact[S]['pairs'])
    return d

def natkey(obj):
    n = obj.split('-')[1]
    return (int(n), obj)
targets = {(S, b) for S in primary for b in set(edge_block[e] for e in at_risk
           if any(tok[tk]['p'] == S for tk in (E[e]['lt'], E[e]['rt'])))}
# target = 2 distinct blocks per sign: cap targets per sign at the 2 blocks where the sign has contexts;
# greedy stops when every sign has 2 filled blocks or budget out. Track filled per sign.
filled = defaultdict(set)  # sign -> set(blocks)
covered_units = set()
selected = []
budget = 8
candidates = sorted(nominee.keys(), key=natkey)
while len(selected) < budget:
    def score(obj):
        ctx = obj_contexts(obj)
        new_ctx = [(S, b) for (S, b) in ctx if b not in filled[S] and len(filled[S]) < 2]
        per_sign_new = defaultdict(int)
        for (S, b) in new_ctx:
            per_sign_new[S] += 1
        fills = sum(min(per_sign_new[S], 2 - len(filled[S])) for S in per_sign_new)
        new_units = len(obj_units(obj) - covered_units)
        dec = len(obj_decisions(obj))
        return (fills, new_units, dec, -len(nominee[obj]))
    best, best_score = None, None
    for obj in candidates:
        if obj in selected:
            continue
        s = score(obj)
        if best_score is None or s > best_score:
            best, best_score = obj, s
    if best is None or best_score[0] == 0 and all(len(filled[S]) >= 2 for S in primary):
        break
    if best_score == (0, 0, 0, -10**9):
        break
    selected.append(best)
    for (S, b) in obj_contexts(best):
        if len(filled[S]) < 2:
            filled[S].add(b)
    covered_units |= obj_units(best)
    if all(len(filled[S]) >= 2 for S in primary):
        break
out['queue'] = dict(primary=primary, selected_objects=selected,
                    filled_contexts={S: sorted(filled[S]) for S in primary},
                    contexts_filled_total=sum(len(filled[S]) for S in primary),
                    contexts_target_total=2 * len(primary))
# token requests: all nominee tokens of selected objects
requests = []
for obj in selected:
    for tk in sorted(nominee[obj]):
        e_pairs = sorted({status0(E[eid]) for eid in at_risk if tk in (E[eid]['lt'], E[eid]['rt']) and status0(E[eid])} |
                         {p for eid in at_risk if tk in (E[eid]['lt'], E[eid]['rt']) for p in wit[eid]})
        requests.append(dict(object=obj, side=tok[tk]['side'], token=tk, sign=tok[tk]['p'],
                             core=tok[tk]['core'], alternatives=sorted(tok[tk]['aa']),
                             run_block=edge_block[[eid for eid in at_risk if tk in (E[eid]['lt'], E[eid]['rt'])][0]],
                             pairs=e_pairs))
out['token_requests'] = requests
# R6-2 mechanical verification against the slots ledger
r62 = []
for q in requests:
    t = tok.get(q['token'])
    ok = t is not None and t['side'] == q['side'] and t['p'] == q['sign'] and t['object'] == q['object']
    r62.append(dict(token=q['token'], ok=bool(ok)))
out['R6-2'] = dict(all_ok=all(x['ok'] for x in r62), rows=r62)

json.dump(out, open('/tmp/r6/stage2_out.json', 'w'), indent=1, ensure_ascii=False)
print('G5:', json.dumps(out['G5_impact'], ensure_ascii=False))
print('nonzero signs:', out['G5_nonzero_signs'])
print('witnesses', out['witnesses'], 'forced', len(out['forced']), 'at_risk', len(out['at_risk']))
print('forced pairs:', out['forced_pairs'])
print('unattributed at-risk:', out['at_risk_unattributed'])
print('ranking:', out['ranking'])
print('R6-1:', out['R6-1'])
print('queue:', out['queue'])
print('token requests:', len(out['token_requests']))
print('R6-2 all ok:', out['R6-2']['all_ok'])
