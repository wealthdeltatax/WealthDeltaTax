"""252c: tables from the case files of gap.py (run it first). Run from the repo root:  python -I results/252c-gap/tables.py [--dir results/252c-gap]
Writes: summary.csv (one row per case: extra pp, match error, success by x, boundary), gap_shares.csv (the gap placed by hypothesis), factors_by_decade.csv (all cases, x 5%), wealth_by_decade.csv, who.csv,
clock.csv, reproduction.json (counts of differences against the stored 237c and 247c outputs), tables.json (all of it, for the report)."""
import json, csv, os, sys, argparse
import numpy as np
ap = argparse.ArgumentParser()
ap.add_argument('--dir', default='results/252c-gap')
A = ap.parse_args()
D = A.dir
XS = tuple(range(1, 11))
names = sorted(f[:-5] for f in os.listdir(D) if f.endswith('.json') and not f.endswith('_points.json') and f not in ('tables.json', 'reproduction.json'))
C = {n: json.load(open(f'{D}/{n}.json')) for n in names}
OK = {n: c for n, c in C.items() if c.get('status') != 'failed'}
FAIL = {n: c['reason'] for n, c in C.items() if c.get('status') == 'failed'}


def boundary(succ, line=0.75):
    """Largest x at which success stays at or above the line, interpolated linearly between the grid points around the crossing (None if it never crosses on 1 to 10; 10+ then)."""
    xs = list(XS)
    for i, x in enumerate(xs):
        if succ[x] < line:
            if i == 0:
                return float(x)
            x0, x1, s0, s1 = xs[i - 1], x, succ[xs[i - 1]], succ[x]
            return float(x0 + (s0 - line) / (s0 - s1) * (x1 - x0))
    return None


rows = []
for n, c in OK.items():
    s = {int(x): v for x, v in c['political_success'].items()}
    c['boundary'] = boundary(s)
    sp = c['spec']
    rows.append(dict(case=n, group=sp['group'], classes='+'.join(sp['cls']), who=sp['who'], profile=sp['prof'], mechanism=sp['mech'], extra_pp=round(c['extra_pp'], 4), realised_growth_pct=round(100 * c['realised_growth'], 4),
                     match_error_bp=round(1e4 * c['match_error'], 3), boundary_x=None if c['boundary'] is None else round(c['boundary'], 3), **{f'success_x{x}': round(s[x], 4) for x in XS},
                     fund_failure_x5=c['measures']['5']['fund_failure_share'], fund_failure_x10=c['measures']['10']['fund_failure_share'], l_backstop_x5=c['measures']['5']['l_backstop_share']))
rows.sort(key=lambda r: (['repro', 'class', 'mech', 'who', 'time'].index(r['group']) if r['group'] in ('repro', 'class', 'mech', 'who', 'time') else 9, r['case']))
with open(f'{D}/summary.csv', 'w', newline='') as fh:
    w = csv.DictWriter(fh, fieldnames=list(rows[0])); w.writeheader(); w.writerows(rows)

B = {n: c['boundary'] for n, c in OK.items()}
S = {n: {int(x): v for x, v in c['political_success'].items()} for n, c in OK.items()}
top, bot = B.get('all_flat'), B.get('finpen')
gap_rows = []
if top is not None and bot is not None:
    gap = top - bot
    gap_s5 = S['all_flat'][5] - S['finpen'][5]
    add = lambda h, a, b, note='': gap_rows.append(dict(hypothesis=h, case_a=a, case_b=b, boundary_a=B.get(a), boundary_b=B.get(b), delta_x=None if B.get(a) is None or B.get(b) is None else round(B[a] - B[b], 3),
                                                      share_of_gap=None if B.get(a) is None or B.get(b) is None else round((B[a] - B[b]) / gap, 3), delta_success_x5=round(S[a][5] - S[b][5], 4) if a in S and b in S else None,
                                                      share_of_gap_success_x5=round((S[a][5] - S[b][5]) / gap_s5, 3) if a in S and b in S else None, note=note))
    add('the gap itself (all classes flat minus net financial + pension)', 'all_flat', 'finpen', f'gap {gap:.3f} x; {100 * gap_s5:.1f} points of success at x 5%')
    add('1 class: property only against net financial + pension', 'property', 'finpen')
    add('1 class: physical only against net financial + pension', 'physical', 'finpen')
    add('1 class: net financial only against net financial + pension', 'netfin', 'finpen')
    add('1 class: pension only against net financial + pension', 'pension', 'finpen')
    add('1 class: all classes scaled to each class gain against net financial + pension', 'all_scaled', 'finpen')
    add('1 class: all classes flat against property only', 'all_flat', 'property')
    for k in ('payers', 'top', 'body'):
        add(f'2 who: all classes, {k} lines only against everyone', f'all_{k}', 'all_flat')
        add(f'2 who: net financial + pension, {k} lines only against everyone', f'finpen_{k}', 'finpen')
    add('3 when: all classes back-loaded against constant', 'all_back', 'all_flat')
    add('3 when: net financial + pension back-loaded against constant', 'finpen_back', 'finpen')
    add('mechanism check: all classes via the per-line hook against the class dict', 'all_flat_ln', 'all_flat')
    add('mechanism check: net financial + pension via the per-line hook against the class dict', 'finpen_ln', 'finpen')
    with open(f'{D}/gap_shares.csv', 'w', newline='') as fh:
        w = csv.DictWriter(fh, fieldnames=list(gap_rows[0])); w.writeheader(); w.writerows(gap_rows)

fr = []
for n, c in OK.items():
    for r in c['factors']:
        if r['stat'] in ('pooled', 'median') and r['decade'] in (1, 2, 3, 5, 7, 10):
            fr.append(dict(case=n, **r))
if fr:
    with open(f'{D}/factors_by_decade.csv', 'w', newline='') as fh:
        w = csv.DictWriter(fh, fieldnames=list(fr[0])); w.writeheader(); w.writerows(fr)
with open(f'{D}/wealth_by_decade.csv', 'w', newline='') as fh:
    w = csv.writer(fh); w.writerow(['case'] + [f'payer_W_over_GDP_d{i}' for i in range(1, 11)] + [f'payers_k_d{i}' for i in range(1, 11)])
    for n, c in OK.items():
        w.writerow([n] + [round(v, 4) for v in c['payer_wealth_over_gdp_decade']] + [round(v, 1) for v in c['payers_k_decade_median']])
with open(f'{D}/who.csv', 'w', newline='') as fh:
    keys = ['case', 'extra_pp', 'extra_pounds_over_wealth_year1', 'share_to_payers_lines', 'share_to_top_lines', 'share_to_body_lines', 'share_property', 'share_net_financial', 'share_physical', 'share_pension']
    w = csv.writer(fh); w.writerow(keys)
    for n, c in OK.items():
        w.writerow([n, round(c['extra_pp'], 4)] + [None if c['who'].get(k) is None else round(c['who'][k], 4) for k in keys[2:]])
with open(f'{D}/clock.csv', 'w', newline='') as fh:
    w = csv.writer(fh); w.writerow(['case', 'm1a_mean_years_1_4_7', 'years_2_5_8', 'years_3_6_9', 'max_over_min'])
    for n, c in OK.items():
        k = c['m1a_year_mod3_mean']; w.writerow([n] + [round(v, 4) for v in k] + [round(max(k) / min(k), 4)])

# reproduction: the stored 237c and 247c outputs against this driver's unmatched cases (the 34 headline measures at each x)
def flat(d, prefix=''):
    out = {}
    for k, v in d.items():
        if isinstance(v, dict):
            out |= flat(v, f'{prefix}{k}.')
        else:
            out[f'{prefix}{k}'] = v
    return out


def compare(case, stored_path):
    if case not in OK or not os.path.exists(stored_path):
        return None
    mine = json.load(open(f'{D}/{case}_points.json'))
    st = json.load(open(stored_path))['points']
    diff, n = [], 0
    for key, p in st.items():
        x = key.split('_')[0][1:]
        a, b = flat(p['measures']), flat(mine[x])
        for k in a:
            n += 1
            va, vb = a[k], b.get(k)
            if va != vb and not (isinstance(va, float) and isinstance(vb, float) and va == vb):
                diff.append(dict(x=int(x), measure=k, stored=va, here=vb))
    return dict(case=case, stored=stored_path, compared=n, differ=len(diff), differences=diff[:20])


rep = {'flat0_vs_237c_flat': compare('flat0', 'results/237c-wealth-growth/flat_points.json'), 'flat0_vs_247c_s0': compare('flat0', 'results/247c-reinvest/s0_points.json'),
       'central237_vs_237c_central': compare('central237', 'results/237c-wealth-growth/central_points.json'), 's50_vs_247c_s50': compare('s50', 'results/247c-reinvest/s50_points.json')}
json.dump(rep, open(f'{D}/reproduction.json', 'w'), indent=1, default=float)
json.dump(dict(summary=rows, gap=gap_rows, failed=FAIL, reproduction={k: (None if v is None else {a: b for a, b in v.items() if a != 'differences'}) for k, v in rep.items()}), open(f'{D}/tables.json', 'w'), indent=1, default=float)
for r in rows:
    print(f"{r['case']:14s} {r['extra_pp']:8.3f} pp  err {r['match_error_bp']:+7.2f} bp  boundary {r['boundary_x']}  success x5 {r['success_x5']}")
for k, v in rep.items():
    print(k, None if v is None else (v['compared'], v['differ']))
print('failed:', FAIL.keys())

# the gap by class composition: the boundary of a mix as the pound-weighted mean of the single-class boundaries (checked against the runs), and the factor log decomposition of M1a
mix = {}
if all(k in B and B[k] is not None for k in ('property', 'physical', 'netfin', 'pension', 'all_flat', 'finpen')):
    wa, wf = OK['all_flat']['who'], OK['finpen']['who']
    ws = lambda w: {'property': w.get('share_property') or 0.0, 'physical': w.get('share_physical') or 0.0, 'netfin': w.get('share_net_financial') or 0.0, 'pension': w.get('share_pension') or 0.0}
    sa, sf = ws(wa), ws(wf)
    lin_a, lin_f = sum(sa[k] * B[k] for k in sa), sum(sf[k] * B[k] for k in sf)
    gap = B['all_flat'] - B['finpen']
    contrib = {k: (sa[k] - sf[k]) * B[k] for k in sa}
    mix = dict(pound_shares_all_flat=sa, pound_shares_finpen=sf, linear_boundary_all_flat=lin_a, linear_boundary_finpen=lin_f, actual_all_flat=B['all_flat'], actual_finpen=B['finpen'], gap=gap, gap_linear=lin_a - lin_f,
               nonadditivity=gap - (lin_a - lin_f), class_contribution_x=contrib, class_contribution_share={k: v / gap for k, v in contrib.items()}, nonadditivity_share=(gap - (lin_a - lin_f)) / gap)
    json.dump(mix, open(f'{D}/composition.json', 'w'), indent=1)
    print('composition', {k: round(v, 3) for k, v in contrib.items()}, 'linear gap', round(lin_a - lin_f, 3), 'actual', round(gap, 3))


def fdec(a, b):
    """Log decomposition of M1a(a) / M1a(b) by factor per decade (pooled rows): ln ratio = ln F1 + ln F2 + ln F3 + ln F4 ratios."""
    out = []
    pa = {r['decade']: r for r in OK[a]['factors'] if r['stat'] == 'pooled'}
    pb = {r['decade']: r for r in OK[b]['factors'] if r['stat'] == 'pooled'}
    for d in sorted(pa):
        ks = ('F1_wealth_over_gdp', 'F2_avg_rate_on_gains', 'F3_gain_over_wealth', 'F4_net_settlement')
        l = {k[:2]: float(np.log(pa[d][k] / pb[d][k])) for k in ks}
        out.append(dict(a=a, b=b, decade=d, M1a_a=pa[d]['M1a_pct_gdp'], M1a_b=pb[d]['M1a_pct_gdp'], ln_M1a_ratio=float(np.log(pa[d]['M1a_pct_gdp'] / pb[d]['M1a_pct_gdp'])), **{f'ln_{k}': v for k, v in l.items()},
                        F4a_a=pa[d]['F4a_inlife_net_over_wgain'], F4a_b=pb[d]['F4a_inlife_net_over_wgain'], F4b_a=pa[d]['F4b_death_over_wgain'], F4b_b=pb[d]['F4b_death_over_wgain']))
    return out


fd = fdec('all_flat', 'finpen') + fdec('property', 'pension') if all(k in OK for k in ('all_flat', 'finpen', 'property', 'pension')) else []
if fd:
    with open(f'{D}/factor_gap_by_decade.csv', 'w', newline='') as fh:
        w = csv.DictWriter(fh, fieldnames=list(fd[0])); w.writeheader(); w.writerows(fd)
