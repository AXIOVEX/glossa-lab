"""R-6 re-execution, stage 1: identification gate re-run against the retrieved ledgers' own figures.
Fresh code, stdlib only. Inputs: the four custody workbooks (local copies, hash-verified)."""
import json, sys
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
WIT = '/tmp/r6/indus-pair-extreme-witnesses.xlsx'
TPL = '/tmp/r6/indus-pair-template-dependence.xlsx'
SEA = '/tmp/r6/seal_inventory_coverage.xlsx'

PAIRS = ['M336→M089','M065→M067','M087→M059','M342→M001','M150→M123','M067→M216','M089→M211','M296→M342','M387→M065']
PAIRSET = set(PAIRS)
out = {}

# ---------- G1: frame ----------
summary = get(SEA, 'Summary')
out['summary_rows'] = [{k: r[k] for k in ('scenario','tokens_in_frame','usable_tokens','usable_adjacencies','usable_pair_types','pair_bearing_sides','matched_signs')} for r in summary]
core_rtl = [r for r in summary if r['scenario'] == 'CORE_RTL'][0]
out['G1_filtered'] = dict(tokens=core_rtl['usable_tokens'], labels=core_rtl['matched_signs'],
                         pairs=core_rtl['usable_adjacencies'], types=core_rtl['usable_pair_types'],
                         sides=core_rtl['pair_bearing_sides'])
# nine frozen counts per pair, envelope Possible target edges, CORE + conditional scope
pte = get(ENV, 'Possible target edges')
frozen = {}
for r in pte:
    if r['policy'] == 'CORE' and r['pair'] in PAIRSET:
        frozen[r['pair']] = int(r['possible_original_edges'])
out['G1_frozen_counts'] = {p: frozen.get(p) for p in PAIRS}
out['G1_frozen_sum'] = sum(v for v in frozen.values() if v is not None)

# ---------- G2: scopes ----------
edges = get(ENV, 'Original 772 edges')
out['G2_edge_rows'] = len(edges)
out['G2_sides'] = len(set(r['side_id'] for r in edges))
segs = get(ENV, 'Original 294 segments')
out['G2_segments'] = len(segs)
out['G2_singleton_runs'] = sum(1 for r in segs if int(r['length']) == 1)
out['G2_pairbearing_runs'] = sum(1 for r in segs if int(r['length']) >= 2)

# ---------- G3: templates ----------
runs = get(TPL, 'Run membership')
pb_runs = [r for r in runs if int(r['pair_edges']) > 0]
out['G3_pairbearing_runs'] = len(pb_runs)
out['G3_run_exact_templates'] = len(set(r['RUN_EXACT_template'] for r in pb_runs))
out['G3_run_near_templates'] = len(set(r['RUN_NEAR_template'] for r in pb_runs))
sides_mem = get(TPL, 'Side membership')
pb_sides = [r for r in sides_mem if r['grouping_status'] and 'pair-bearing' in r['grouping_status']]
out['G3_pairbearing_sides'] = len(pb_sides)
out['G3_distinct_side_sequences'] = len(set(r['core_rtl'] for r in pb_sides))
cat = get(TPL, 'Template catalogue')
from collections import Counter
out['G3_catalogue_counts'] = dict(Counter(r['rule'] for r in cat))
out['G3_catalogue_near_counts'] = {}
for rule in ('SIDE_NEAR', 'RUN_NEAR'):
    out['G3_catalogue_near_counts'][rule] = sum(1 for r in cat if r['rule'] == rule)

# ---------- G4: envelope extrema from Exact pair bounds ----------
bounds = get(ENV, 'Exact pair bounds')
def bounds_for(policy, scope='conditional_original_neighbours'):
    d = {}
    for r in bounds:
        if r['policy'] == policy and r['scope'] == scope and r['pair'] in PAIRSET:
            d[r['pair']] = (int(r['count_lower']), int(r['count_upper']), int(r['recorded_CORE_count']))
    return d
aa = bounds_for('ALL_ADMITTED'); wc = bounds_for('WITH_CANDIDATES'); co = bounds_for('CORE')
out['G4_ALL_ADMITTED'] = {p: aa.get(p) for p in PAIRS}
out['G4_WITH_CANDIDATES_min'] = {p: (wc.get(p) or (None,))[0] for p in PAIRS}
out['G4_CORE_invariant'] = {p: (co.get(p) is not None and co[p][0] == co[p][1] == co[p][2]) for p in PAIRS}
out['G4_AA_min0_count'] = sum(1 for p in PAIRS if aa.get(p) and aa[p][0] == 0)
out['G4_AA_max_eq_frozen'] = {p: (aa.get(p) and aa[p][1] == frozen.get(p)) for p in PAIRS}
out['G4_AA_invariant_pairs'] = {p: (aa.get(p) and aa[p][0] == aa[p][1]) for p in PAIRS}

# ---------- tokens: per-token domains ----------
slots = get(ENV, 'Original 1003 slots')
tok = {}
for r in slots:
    aa_set = set(r['all_admitted_candidates'].split('|')) if r['all_admitted_candidates'] else set()
    tok[r['token_key']] = dict(side=r['side_id'], object=r['object_id'], p=r['source_p'],
                               singleline=r['singleline'] == '1',
                               core=r['core_unique_m'], aa=aa_set,
                               segment=r['segment_id'])
out['tokens'] = len(tok)

# per-token vs per-sign domain divergence census (the named mechanism, checked on the ledgers)
from collections import defaultdict
by_sign = defaultdict(set)
for t in tok.values():
    by_sign[t['p']].add(frozenset(t['aa']))
out['signs_with_per_token_variance'] = {p: len(s) for p, s in by_sign.items() if len(s) > 1}

# ---------- edges with CORE status ----------
E = []
for r in edges:
    lm, rm = r['left_m'], r['right_m']
    core_pair = f'{lm}→{rm}' if lm and rm else None
    E.append(dict(edge_id=r['edge_id'], side=r['side_id'], object=r['object_id'],
                  lt=r['left_token'], rt=r['right_token'], lp=r['left_p'], rp=r['right_p'],
                  core_pair=core_pair))
out['edges'] = len(E)

def can_carry(e, dom):
    """dom: token_key -> set of labels. Edge can carry pair (A,B) iff A in dom(lt), B in dom(rt)."""
    res = set()
    for A in dom[e['lt']]:
        for B in dom[e['rt']]:
            p = f'{A}→{B}'
            if p in PAIRSET:
                res.add(p)
    return res

aa_dom = {k: v['aa'] for k, v in tok.items()}
# ---------- G6: witnesses under per-token ALL_ADMITTED ----------
wit = {}
for e in E:
    c = can_carry(e, aa_dom)
    if c:
        wit[e['edge_id']] = c
out['G6_witness_count_pertoken'] = len(wit)
# filed sheet
npw = get(TPL, 'Nine pair witnesses')
out['G6_filed_sheet_rows'] = len(npw)
filed_ids = set(r['edge_id'].replace('>', ' -> ') for r in npw)
out['G6_filed_vs_computed'] = dict(filed=len(filed_ids), computed=len(wit),
                                   filed_minus_computed=sorted(filed_ids - set(wit)),
                                   computed_minus_filed=sorted(set(wit) - filed_ids))
# CORE-carried edges among computed witnesses
core_carried = {e['edge_id']: e['core_pair'] for e in E if e['core_pair'] in PAIRSET}
out['G6_core_carried'] = len(core_carried)
out['G6_gain_only'] = sorted(set(wit) - set(core_carried))

# status-forced: witness whose both endpoint AA domains are singletons equal to CORE labels
def core_label(tkey):
    return tok[tkey]['core']
forced = []
for e in E:
    if e['edge_id'] in wit:
        lt, rt = e['lt'], e['rt']
        if aa_dom[lt] == {core_label(lt)} and core_label(lt) is not None and \
           aa_dom[rt] == {core_label(rt)} and core_label(rt) is not None and e['core_pair'] in PAIRSET:
            forced.append(e['edge_id'])
out['forced_witnesses'] = sorted(forced)
out['at_risk_count'] = len(wit) - len(forced)

json.dump(out, open('/tmp/r6/stage1_out.json', 'w'), indent=1, ensure_ascii=False)
print(json.dumps(out, indent=1, ensure_ascii=False))
