"""271c: tables from results.json (layout, ranking and interpolation only). Run: python -I results/271c-welfare-risk/tables.py [DIR]"""
import json, csv, sys, os
D = sys.argv[1] if len(sys.argv) > 1 else 'results/271c-welfare-risk'
d = json.load(open(f'{D}/results.json'))
SIX = [('flat', 'Flat symmetric WDT'), ('prog', 'Progressive symmetric WDT'), ('inc0', 'Income tax, no offset'), ('incCF', 'Income tax, carry-forward'), ('cgt0', 'CGT, full deferral'), ('cgt3', 'CGT, 3% realised'),
       ('stock', 'Stock wealth tax'), ('cons', 'Consumption tax'), ('flat_env', 'Flat WDT, envelope'), ('cgt10', 'CGT, 10% realised')]
CORE = ['flat', 'prog', 'incCF', 'cgt3', 'stock', 'cons']
NAME = dict(SIX)
by = {}
for r in d['runs']:
    by[(r['case'], r['mult'], r['theta'])] = r
cases, mults, th = ['g0', 'g11', 'g21'], [1, 2, 3], d['thetas']
bp = lambda v: None if v is None else 1e4 * v
tot = lambda r, s, k='p95_o20': r['systems'][s].get('tot', {}).get(k) if r['systems'][s].get('rate') is not None else None
cost = lambda r, s, mode: (bp(r['systems'][s].get('cew')) if mode == 'cew' else tot(r, s)) if r['systems'][s].get('rate') is not None else None
with open(f'{D}/sweep.csv', 'w', newline='') as f:
    w = csv.writer(f)
    w.writerow(['case', 'revenue_multiple', 'price_of_risk', 'system', 'rate', 'cew_bp', 'total_bp_p95_o20', 'buffer_p95_pct_W0', 'buffer_p99_pct_W0', 'cv_receipts', 'share_paths_net_outflow'])
    for r in d['runs']:
        for s, _ in SIX:
            v = r['systems'][s]
            if v.get('rate') is None:
                w.writerow([r['case'], r['mult'], r['theta'], s, '', '', '', '', '', '', ''])
            else:
                w.writerow([r['case'], r['mult'], r['theta'], s, round(v['rate'], 5), round(bp(v['cew']), 1), round(v['tot']['p95_o20'], 1), round(100 * v['buffer']['0.95'], 2), round(100 * v['buffer']['0.99'], 2), round(v['cv'], 3), round(v['share_negative'], 4)])


def order(case, k, t, mode):
    r = by[(case, k, t)]
    xs = [(cost(r, s, mode), s) for s in NAME if cost(r, s, mode) is not None]
    return sorted(xs, reverse=True)                                           # best (least negative) first


def flip(case, k, a, b, mode):
    """Compare system a (flat WDT) with b over the theta grid. Returns (lead at theta 0: True/False/None if out of reach, first theta where the lead changes (linear interpolation) or None, last theta both are reachable)."""
    prev, lead0, last = None, None, None
    for t in th:
        r = by[(case, k, t)]
        ca, cb = cost(r, a, mode), cost(r, b, mode)
        if ca is None or cb is None:
            break
        last = t
        diff = ca - cb                                           # positive: a (flat WDT) is cheaper
        if prev is None:
            lead0 = diff > 0
        elif (prev[1] > 0) != (diff > 0):
            t0, d0 = prev
            return lead0, round(t0 + (t - t0) * d0 / (d0 - diff), 3), last
        prev = (t, diff)
    return lead0, None, last


md = [f"# 271c tables ({d['paths']} paths, B = {d['boot']}, commit {d['commit']}; gamma 2, certainty-equivalent wealth over 30 years against no tax, bp; model revenue level {100 * d['rho_model']:.3f}% of wealth a year; theta the price of risk as a share of the market price)\n"]
md.append(f"Check: receipts() equals wfr.simulate to {d['receipts_check_max_abs_diff']:.1e}; the 259c `q` convention at theta 1, g11, 1x reproduces its flat WDT {d['check_259c_q']['flat']:.0f}, progressive {d['check_259c_q']['prog']:.0f}, income {d['check_259c_q']['inc0']:.0f}, CGT deferral {d['check_259c_q']['cgt0']:.0f}, stock {d['check_259c_q']['stock']:.0f}, consumption {d['check_259c_q']['cons']:.0f}.\n")
for mode, title in (('cew', 'Taxpayer cost with the state\'s risk priced (a): CEW bp [95% interval]'), ('tot', 'Taxpayer cost plus the reserve (a + b): CEW minus the cost of a reserve covering 95% of paths, running cost 20 bp (I-D8m central), bp')):
    for k in mults:
        md.append(f'## {title}, revenue {k}x the model level\n')
        for c in cases:
            md.append(f'### {c}, {k}x\n\n| system | ' + ' | '.join(f'theta {t:g}' for t in d['head']) + ' |\n|---|' + '---|' * len(d['head']))
            for s, nm in SIX:
                row = []
                for t in d['head']:
                    r = by[(c, k, t)]
                    v = r['systems'][s]
                    if v.get('rate') is None:
                        row.append('out of reach')
                    elif mode == 'cew':
                        ci = v.get('cew_ci')
                        row.append(f"{bp(v['cew']):.0f} [{bp(ci[0]):.0f}, {bp(ci[1]):.0f}]" if ci else f"{bp(v['cew']):.0f}")
                    else:
                        row.append(f"{v['tot']['p95_o20']:.0f}")
                md.append(f'| {nm} | ' + ' | '.join(row) + ' |')
            md.append('')
md.append('## Gap to the flat WDT with its 95% interval (CEW bp; positive: the system is cheaper than flat WDT)\n\n| case | x | system | theta 0 | theta 0.2 | theta 0.5 | theta 1 |\n|---|---|---|---|---|---|---|')
for c in cases:
    for k in (1,):
        for s in CORE[1:]:
            row = []
            for t in d['head']:
                v, f0 = by[(c, k, t)]['systems'][s], by[(c, k, t)]['systems']['flat']
                gci = v.get('gap_flat_ci')
                row.append('out' if v.get('rate') is None or f0.get('rate') is None else f"{bp(v['cew'] - f0['cew']):+.0f} [{bp(gci[0]):+.0f}, {bp(gci[1]):+.0f}]")
            md.append(f"| {c} | {k} | {NAME[s]} | " + ' | '.join(row) + ' |')
md.append('\n## Cheapest system by price of risk (CEW alone), as ranges of theta on the grid (a reserve in a); `-` = none can raise the revenue\n\n| case | x | cheapest, CEW alone | cheapest, with the reserve |\n|---|---|---|---|')
def spans(c, k, mode):
    out, cur = [], None
    for t in th:
        o = order(c, k, t, mode)
        n = NAME[o[0][1]] if o else '-'
        if cur and cur[0] == n:
            cur[2] = t
        else:
            cur = [n, t, t]
            out.append(cur)
    return '; '.join(f'{n} {a:g} to {b:g}' for n, a, b in out)
for c in cases:
    for k in mults:
        md.append(f'| {c} | {k} | {spans(c, k, "cew")} | {spans(c, k, "tot")} |')
md.append('\n## Rank at each price of risk: cheapest system for the taxpayer (CEW alone; with the reserve in brackets)\n\n| case | x | ' + ' | '.join(f'theta {t:g}' for t in th) + ' |\n|---|---|' + '---|' * len(th))
for c in cases:
    for k in mults:
        row = []
        for t in th:
            a = order(c, k, t, 'cew')
            b = order(c, k, t, 'tot')
            row.append(f"{NAME[a[0][1]] if a else 'none reachable'} ({NAME[b[0][1]] if b else '-'})")
        md.append(f'| {c} | {k} | ' + ' | '.join(row) + ' |')
md.append("\n## Flip price: the flat WDT against each system, over theta 0 to 1 (leads = cheaper at theta 0; flip = the theta at which the lead changes, linear interpolation; 'none' = no change while both can raise the revenue; 'to x' = the last theta at which both can)\n\n| case | x | vs | leads at 0 | flip, CEW alone | flip, with reserve |\n|---|---|---|---|---|---|")
flips = []
for c in cases:
    for k in mults:
        for s in CORE[1:]:
            la, fa, ea = flip(c, k, 'flat', s, 'cew')
            lb, fb, eb = flip(c, k, 'flat', s, 'tot')
            fmt = lambda f, e: (f'{f}' if f is not None else ('out of reach' if e is None else 'none' if e == 1.0 else f'none to {e:g}'))
            flips.append((c, k, s, la, fmt(fa, ea), fmt(fb, eb)))
            md.append(f"| {c} | {k} | {NAME[s]} | {'yes' if la else 'no' if la is not None else 'out of reach'} | {fmt(fa, ea)} | {fmt(fb, eb)} |")
with open(f'{D}/flips.csv', 'w', newline='') as f:
    w = csv.writer(f)
    w.writerow(['case', 'revenue_multiple', 'versus', 'flat_leads_at_theta0', 'flip_theta_cew', 'flip_theta_with_reserve'])
    for fl in flips:
        w.writerow([fl[0], fl[1], fl[2], fl[3], fl[4], fl[5]])
md.append('\n## Reserve sizes (95% and 99% of paths, per unit of wealth, percent of W0) and the receipts\' risk, g11, 1x, at theta 0 (the rate is the 259c rate)\n\n| system | rate | B95 % | B99 % | cost of B95 at 5 / 20 / 55 bp, bp | sd/mean of PV receipts | share of paths with net outflow |\n|---|---|---|---|---|---|---|')
r = by[('g11', 1, 0.0)]
for s, nm in SIX:
    v = r['systems'][s]
    md.append(f"| {nm} | {100 * v['rate']:.2f}% | {100 * v['buffer']['0.95']:.1f} | {100 * v['buffer']['0.99']:.1f} | " + ' / '.join(f"{v['buffer_cost_bp'][f'p95_o{o}']:.0f}" for o in (5, 20, 55)) + f" | {v['cv']:.2f} | {100 * v['share_negative']:.1f}% |")
open(f'{D}/tables.md', 'w').write('\n'.join(md) + '\n')
print('written tables.md, sweep.csv, flips.csv')
