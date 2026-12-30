#!/usr/bin/env python3
"""Study R-2 (Spec 097): Meroitic prediction-error attribution over the
Round D FROZEN outputs only. No fitting, no new predictions: every
number is arithmetic over the frozen workbook's Predictions,
Opportunities, Per_text, Macro_scores and Dev_texts sheets.

Design: records/r2-error-attribution-design-2026-12-30.md.
Standard library only (xlsx read via zipfile + XML; the workbook's
cached values are the frozen values).

Usage:
    python3 r2_attribution_analysis.py WORKBOOK.xlsx OUTDIR

Writes OUTDIR/r2_results.json and the six filed CSVs
(per-target / per-text / per-prefix, LOTO_PURGED, C1 and C3),
and prints the claim-bearing summary.
"""
import csv, json, re, sys, zipfile
import xml.etree.ElementTree as ET

NS = {'m': 'http://schemas.openxmlformats.org/spreadsheetml/2006/main'}
M = '{http://schemas.openxmlformats.org/spreadsheetml/2006/main}'

def col_to_idx(ref):
    s = re.match(r'([A-Z]+)', ref).group(1); n = 0
    for ch in s: n = n * 26 + (ord(ch) - 64)
    return n - 1

def load(path):
    z = zipfile.ZipFile(path)
    shared = []
    if 'xl/sharedStrings.xml' in z.namelist():
        root = ET.fromstring(z.read('xl/sharedStrings.xml'))
        for si in root.findall('m:si', NS):
            shared.append(''.join(t.text or '' for t in si.iter(M + 't')))
    wb = ET.fromstring(z.read('xl/workbook.xml'))
    rels = ET.fromstring(z.read('xl/_rels/workbook.xml.rels'))
    relmap = {rel.get('Id'): rel.get('Target') for rel in rels}
    sheets = []
    for sh in wb.find('m:sheets', NS):
        rid = sh.get('{http://schemas.openxmlformats.org/officeDocument/2006/relationships}id')
        target = relmap[rid]
        if not target.startswith('xl/'): target = 'xl/' + target.lstrip('/')
        sheets.append((sh.get('name'), target))
    return z, shared, dict(sheets)

def rows(z, shared, target):
    root = ET.fromstring(z.read(target))
    out = []
    for row in root.iter(M + 'row'):
        cells = {}; maxc = -1
        for c in row.findall('m:c', NS):
            idx = col_to_idx(c.get('r')); maxc = max(maxc, idx)
            t = c.get('t'); v = c.find('m:v', NS); isn = c.find('m:is', NS)
            if t == 's' and v is not None: val = shared[int(v.text)]
            elif isn is not None: val = ''.join(x.text or '' for x in isn.iter(M + 't'))
            elif v is not None: val = v.text
            else: val = None
            cells[idx] = val
        out.append([cells.get(i) for i in range(maxc + 1)])
    return out

def main():
    xlsx, outdir = sys.argv[1], sys.argv[2]
    z, shared, sheetmap = load(xlsx)
    def get(name):
        rs = rows(z, shared, sheetmap[name]); hdr = rs[0]
        return [dict(zip(hdr, r)) for r in rs[1:] if any(v is not None for v in r)]
    preds, opps, macro, pertext = get('Predictions'), get('Opportunities'), get('Macro_scores'), get('Per_text')
    dev = {d['group_id']: d for d in get('Dev_texts')}
    def label(g):
        d = dev.get(g, {})
        return d.get('inscription_ids') or d.get('held_inscription_ids') or g
    prefixes_of = {o['opportunity_id']: [p.strip() for p in (o['query_prefixes'] or '').split(';') if p.strip()] for o in opps}
    all_prefixes = sorted({p for v in prefixes_of.values() for p in v})
    n_per_text = {}
    for o in opps: n_per_text[o['group_id']] = n_per_text.get(o['group_id'], 0) + 1
    EVAL_TEXTS, TOTAL_TEXTS = len(n_per_text), 78
    def f(x): return float(x) if x is not None else None
    results = {'all_prefixes': all_prefixes, 'evaluable_texts': EVAL_TEXTS,
               'scheduled_texts': TOTAL_TEXTS, 'n_targets': len(opps), 'policies': {}}
    c23 = {}
    for p in preds:
        if p['model'] in ('C2', 'C3'):
            c23.setdefault((p['policy'], p['opportunity_id']), {})[p['model']] = (f(p['delta_log_loss']), f(p['delta_brier']))
    results['c2_c3_identical'] = all(v['C2'] == v['C3'] for v in c23.values())
    for policy in ('LOTO_PURGED', 'LOTO'):
        pol = {'models': {}}
        base = [p for p in preds if p['policy'] == policy]
        for model in ('C1', 'C2', 'C3'):
            mp = [p for p in base if p['model'] == model]
            assert len(mp) == 49, (policy, model, len(mp))
            items = []
            for p in mp:
                g = p['held_group_id']; w = 1.0 / (EVAL_TEXTS * n_per_text[g])
                items.append({'opp': p['opportunity_id'], 'group': g, 'inscriptions': p['held_inscription_ids'],
                              'target': p['target'], 'prefixes': prefixes_of[p['opportunity_id']], 'w': w,
                              'dll': f(p['delta_log_loss']), 'dbrier': f(p['delta_brier']),
                              'c_ll': w * f(p['delta_log_loss']), 'c_brier_imp': -w * f(p['delta_brier'])})
            R = sum(i['c_ll'] for i in items); B = sum(i['c_brier_imp'] for i in items)
            mrow = [m for m in macro if m['policy'] == policy and m['model'] == model][0]
            pt = {r['held_group_id']: r for r in pertext if r['policy'] == policy and r['model'] == model and r['log_loss'] is not None}
            entry = {'macro_delta_log_loss': R, 'macro_brier_improvement': B,
                     'checks': {'macro_ll_reproduced': abs(R - f(mrow['delta_log_loss'])) < 1e-9,
                                'macro_brier_reproduced': abs(B - (-f(mrow['delta_brier']))) < 1e-9,
                                'per_text_crosscheck': abs(sum(f(r['delta_log_loss']) for r in pt.values()) / len(pt) - f(mrow['delta_log_loss'])) < 1e-9},
                     'gross_positive_ll': sum(i['c_ll'] for i in items if i['c_ll'] > 0),
                     'gross_positive_brier_imp': sum(i['c_brier_imp'] for i in items if i['c_brier_imp'] > 0)}
            def text_axis(key):
                agg = {}
                for i in items: agg[i['group']] = agg.get(i['group'], 0.0) + i[key]
                return agg
            def prefix_axis(key):
                agg = {}
                for i in items:
                    share = i[key] / len(i['prefixes'])
                    for p in i['prefixes']: agg[p] = agg.get(p, 0.0) + share
                return agg
            def minimal_subset(agg, total):
                pos = sorted(((k, v) for k, v in agg.items() if v > 0), key=lambda kv: -kv[1])
                cum, chosen = 0.0, []
                for k, v in pos:
                    chosen.append((k, v)); cum += v
                    if cum >= 0.5 * total: break
                return chosen, cum
            def combined_greedy(key, total):
                sel_texts, sel_pfx, captured, covered = [], [], 0.0, set()
                def marginal_text(g):
                    return sum(i[key] for i in items if i['group'] == g and i['opp'] not in covered)
                def marginal_pfx(p):
                    return sum(i[key] / len(i['prefixes']) for i in items
                               if p in i['prefixes'] and i['opp'] not in covered and i['group'] not in sel_texts)
                while captured < 0.5 * total:
                    cand = []
                    for g in {i['group'] for i in items} - set(sel_texts):
                        m = marginal_text(g)
                        if m > 0: cand.append((m, 'text', g))
                    for p in all_prefixes:
                        if p in sel_pfx: continue
                        m = marginal_pfx(p)
                        if m > 0: cand.append((m, 'prefix', p))
                    if not cand: break
                    cand.sort(key=lambda x: -x[0]); m, kind, name = cand[0]
                    if kind == 'text':
                        sel_texts.append(name)
                        for i in items:
                            if i['group'] == name: covered.add(i['opp'])
                    else: sel_pfx.append(name)
                    captured += m
                return sel_texts, sel_pfx, captured
            for axis_name, aggfun in (('text', text_axis), ('prefix', prefix_axis)):
                for key, total, tag in (('c_ll', R, 'll'), ('c_brier_imp', B, 'brier')):
                    agg = aggfun(key); chosen, cum = minimal_subset(agg, total)
                    entry[f'{axis_name}_{tag}_subset'] = [{'unit': k, 'contribution': v} for k, v in chosen]
                    entry[f'{axis_name}_{tag}_subset_size'] = len(chosen)
                    entry[f'{axis_name}_{tag}_subset_share_of_total'] = cum / total
                    entry[f'{axis_name}_{tag}_table'] = [{'unit': k, 'contribution': v} for k, v in sorted(agg.items(), key=lambda kv: -kv[1])]
            for key, total, tag in (('c_ll', R, 'll'), ('c_brier_imp', B, 'brier')):
                st, sp, cap = combined_greedy(key, total)
                entry[f'combined_{tag}_subset'] = {'texts': st, 'prefixes': sp, 'captured': cap,
                                                  'share_of_total': cap / total, 'size': len(st) + len(sp)}
            s_ll = {d['unit'] for d in entry['text_ll_subset']}; s_b = {d['unit'] for d in entry['text_brier_subset']}
            entry['r2_2_text_axis'] = {'ll_subset': sorted(s_ll), 'brier_subset': sorted(s_b), 'identical': s_ll == s_b,
                                       'jaccard': len(s_ll & s_b) / len(s_ll | s_b) if (s_ll | s_b) else 1.0}
            cll = set(entry['combined_ll_subset']['texts']) | {('pfx:' + p) for p in entry['combined_ll_subset']['prefixes']}
            cb = set(entry['combined_brier_subset']['texts']) | {('pfx:' + p) for p in entry['combined_brier_subset']['prefixes']}
            entry['r2_2_combined_axis'] = {'ll_subset': sorted(cll), 'brier_subset': sorted(cb), 'identical': cll == cb,
                                           'jaccard': len(cll & cb) / len(cll | cb) if (cll | cb) else 1.0}
            entry['per_target'] = items
            pol['models'][model] = entry
        results['policies'][policy] = pol
    with open(f'{outdir}/r2_results.json', 'w') as fh: json.dump(results, fh, indent=1)
    for model in ('C1', 'C3'):
        e = results['policies']['LOTO_PURGED']['models'][model]
        with open(f'{outdir}/r2-per-target-loto-purged-{model.lower()}.csv', 'w', newline='') as fh:
            w = csv.writer(fh, lineterminator="\n")
            w.writerow(['opportunity_id', 'held_group_id', 'inscriptions', 'target', 'prefixes', 'macro_weight', 'delta_log_loss', 'll_contribution', 'brier_improvement_contribution'])
            for i in sorted(e['per_target'], key=lambda x: -x['c_ll']):
                w.writerow([i['opp'], i['group'], label(i['group']), i['target'], '; '.join(i['prefixes']), f"{i['w']:.8f}", f"{i['dll']:.6f}", f"{i['c_ll']:.6f}", f"{i['c_brier_imp']:.6f}"])
        with open(f'{outdir}/r2-per-text-loto-purged-{model.lower()}.csv', 'w', newline='') as fh:
            w = csv.writer(fh, lineterminator="\n")
            w.writerow(['held_group_id', 'inscriptions', 'll_contribution', 'share_of_regression', 'brier_improvement_contribution', 'share_of_brier_improvement'])
            for d in e['text_ll_table']:
                b = next((x['contribution'] for x in e['text_brier_table'] if x['unit'] == d['unit']), 0.0)
                w.writerow([d['unit'], label(d['unit']), f"{d['contribution']:.6f}", f"{d['contribution']/e['macro_delta_log_loss']:.4f}", f"{b:.6f}", f"{b/e['macro_brier_improvement']:.4f}"])
        with open(f'{outdir}/r2-per-prefix-loto-purged-{model.lower()}.csv', 'w', newline='') as fh:
            w = csv.writer(fh, lineterminator="\n")
            w.writerow(['forward_prefix', 'll_contribution_equal_split', 'share_of_regression', 'brier_improvement_contribution_equal_split', 'share_of_brier_improvement'])
            for d in e['prefix_ll_table']:
                b = next((x['contribution'] for x in e['prefix_brier_table'] if x['unit'] == d['unit']), 0.0)
                w.writerow([d['unit'], f"{d['contribution']:.6f}", f"{d['contribution']/e['macro_delta_log_loss']:.4f}", f"{b:.6f}", f"{b/e['macro_brier_improvement']:.4f}"])
    for model in ('C1', 'C2', 'C3'):
        e = results['policies']['LOTO_PURGED']['models'][model]
        print(f"LOTO_PURGED {model}: dLL={e['macro_delta_log_loss']:+.6f} BrierImp={e['macro_brier_improvement']:+.6f} checks={e['checks']}")
        print(f"  LL text k={e['text_ll_subset_size']} share={e['text_ll_subset_share_of_total']:.3f}; prefix k={e['prefix_ll_subset_size']} share={e['prefix_ll_subset_share_of_total']:.3f}; combined size={e['combined_ll_subset']['size']} share={e['combined_ll_subset']['share_of_total']:.3f}")
        print(f"  Brier text k={e['text_brier_subset_size']} share={e['text_brier_subset_share_of_total']:.3f}; combined size={e['combined_brier_subset']['size']} share={e['combined_brier_subset']['share_of_total']:.3f}")
        print(f"  R2-2 text identical={e['r2_2_text_axis']['identical']} jaccard={e['r2_2_text_axis']['jaccard']:.3f}; combined identical={e['r2_2_combined_axis']['identical']} jaccard={e['r2_2_combined_axis']['jaccard']:.3f}")
    print('C2==C3 per-target:', results['c2_c3_identical'])

if __name__ == '__main__':
    main()
