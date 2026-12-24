"""340c tables: python results/340c-fund-targets/tables.py DIR  (reads DIR/runs.jsonl and meta.json, writes DIR/tables_<situation>.md). Seeds are pooled (the paths of the three seeds together)."""
import sys, json
import numpy as np

D = sys.argv[1]
rows = [json.loads(l) for l in open(f'{D}/runs.jsonl')]
meta = json.load(open(f'{D}/meta.json'))
sit = meta['situation']
YS = meta['years']


def pool(levy, lines):
    return [r for r in rows if r['levy'] == levy and r['lines'] == lines]


def ser(rs, k, q=50):
    out = []
    for i in range(len(YS)):
        v = np.array([x for r in rs for x in r['series'][k][i] if x is not None], float)
        out.append(float(np.percentile(v, q)) if v.size else np.nan)
    return out


def f(v, d=1):
    return 'n/a' if v is None or not np.isfinite(v) else f'{v:,.{d}f}'


def q3(v):
    v = np.array([x for x in v if x is not None and np.isfinite(x)], float)
    return 'none' if not v.size else f'{np.percentile(v, 50):.0f} ({np.percentile(v, 10):.0f} to {np.percentile(v, 90):.0f})'


def events(rs):
    n = sum(r['n'] for r in rs)
    o = []
    names = {'s_below_after_fill': 'S below S* at the year end, after S has first filled', 'l_tops_s_after_fill': 'L tops S up, after S has first filled', 's_zero_after_refunds': 'S zero after the refunds (L backstop at work)', 'l_backstop': 'L pays a refund',
             'l_below_after_fill': 'L below L*, after L has first filled', 's_below': 'S below S* at the year end, all years (includes the fill)', 'l_below': 'L below L*, all years (includes the fill)'}
    for k, lab in names.items():
        paths = sum(r['events'][k]['paths'] for r in rs) / n
        py = np.mean([r['events'][k]['share_py'] for r in rs if r['events'][k]['share_py'] is not None])
        fy = [y for r in rs for y in r['events'][k]['first_year'] if y > 0]
        yrs = [y for r, ys in ((r, r['events'][k]['years']) for r in rs) for y in ys]
        o.append(f"| {lab} | {100 * paths:.1f}% | {100 * py:.1f}% | {q3(fy)} | {np.mean(yrs):.1f} |")
    return o


def amounts(rs):
    g = lambda k: [x for r in rs for x in r['amounts'][k]]
    p = lambda v, q: float(np.percentile(np.array(v, float), q))
    return [f"| L's top-ups of S, total over the horizon, % of GDP | {p(g('topup_gdp_sum'), 50):.1f} | {p(g('topup_gdp_sum'), 90):.1f} |",
            f"| largest top-up in a year, multiple of S* | {p(g('topup_mult_max'), 50):.2f} | {p(g('topup_mult_max'), 90):.2f} |",
            f"| largest shortfall of S below S* (year end), % of GDP | {p(g('short_gdp_max'), 50):.1f} | {p(g('short_gdp_max'), 90):.1f} |",
            f"| largest shortfall of S below S*, multiple of S* | {p(g('short_mult_max'), 50):.2f} | {p(g('short_mult_max'), 90):.2f} |",
            f"| L paid to refunds, total, % of GDP | {p(g('paid_L_gdp_sum'), 50):.2f} | {p(g('paid_L_gdp_sum'), 90):.2f} |"]


def table(rs, cols, d=1):
    h = ['| Year | ' + ' | '.join(c[1] for c in cols) + ' |', '|---:|' + '---:|' * len(cols)]
    S = {c[0]: ser(rs, c[0]) for c in cols}
    for i, y in enumerate(YS):
        h.append(f'| {y} | ' + ' | '.join(f(S[c[0]][i], c[2] if len(c) > 2 else d) for c in cols) + ' |')
    return h


o = [f"# 340c: fund targets, situation {sit} (commit {meta['commit']}, {meta['paths']} paths by {len(meta['seeds'])} seeds, {meta['horizon']} years, smoke {meta['smoke']})", '',
     'Fixed threshold, the author\'s point (reserve 0.5%, government pays the running cost for 20 years, carry on, etb). Medians over the pooled paths. The waterfall as run: ' +
     ', '.join(f"{k} {rows[0][k]}" for k in ('s', 'l', 'w', 'a', 'n_param', 'o_param')) + f", cap on {rows[0]['cap_on']}.", '']
for levy in ('N3', 'N2', 'N1'):
    for lines in ('persons', 'cohort'):
        rs = pool(levy, lines)
        if not rs:
            continue
        n = sum(r['n'] for r in rs)
        fail = sum(sum(1 for y in r['refund_unpaid'] if y > 0) for r in rs) / n
        pol = sum(sum(1 for y in r['political'] if y > 0) for r in rs) / n
        fill = [y for r in rs for y in r['fill'] if y > 0]
        o += [f'## Levy {levy}, lines {lines}', '', f"x {rs[0]['x']}; paths {n}; refund unpaid in {100 * fail:.1f}% of paths; political failure in {100 * pol:.1f}%; both reserves filled in {100 * len(fill) / n:.0f}% of paths (median year {f(np.median(fill) if fill else None, 0)}); the six replaced in {100 * np.mean([y > 0 for r in rs for y in r['y6']]):.0f}% of paths (median year {f(np.median([y for r in rs for y in r['y6'] if y > 0]) if any(y > 0 for r in rs for y in r['y6']) else None, 0)}).", '',
              '**How often S is short** (live years: A above 0; amounts count the years after S first filled)', '', '| Event | paths ever | path-years | first year, median (P10 to P90) | years per path |', '|---|---:|---:|---|---:|', *events(rs), '',
              '| Amount | median path | P90 path |', '|---|---:|---:|', *amounts(rs), '',
              '**The base and the receipts**', '', *table(rs, [('gdp_bn', 'GDP, bn', 0), ('payers_pct', 'payers %'), ('wealth_gdp', 'all wealth / GDP', 2), ('wbase_gdp', 'payers\' wealth / GDP', 2), ('wealth_growth10', 'wealth growth, 10-yr % a year', 2), ('gdp_growth10', 'GDP growth, 10-yr % a year', 2),
                                                 ('gross_gdp', 'gross receipts % GDP'), ('rate_on_base', 'receipts / payers\' wealth %', 2), ('A_gdp', 'A % GDP')]), '',
              '**The targets and the fund**', '', *table(rs, [('S_t_gdp', 'S* % GDP'), ('L_t_gdp', 'L* % GDP'), ('l_part_gdp', 'l A % GDP'), ('n_part_gdp', 'n D % GDP'), ('delta_in_L_gdp', 'n Delta in L* % GDP (when L* = n(D+Delta))', 2), ('S_gdp', 'S % GDP'), ('L_gdp', 'L % GDP'), ('S_over_t', 'S / S*', 2), ('L_over_t', 'L / L*', 2)]), '']
        # spread of the ratios
        o += ['| Year | S / S* P10 | P90 | L / L* P10 | P90 |', '|---:|---:|---:|---:|---:|']
        a, b, c, d = ser(rs, 'S_over_t', 10), ser(rs, 'S_over_t', 90), ser(rs, 'L_over_t', 10), ser(rs, 'L_over_t', 90)
        o += [f'| {y} | {f(a[i], 2)} | {f(b[i], 2)} | {f(c[i], 2)} | {f(d[i], 2)} |' for i, y in enumerate(YS)] + ['']
o += ['## persons against cohort (levy N3): the ratio cohort / persons of the medians', '', '| Year | wealth / GDP | A % GDP | L* % GDP | S* % GDP | L % GDP |', '|---:|---:|---:|---:|---:|---:|']
P, C = pool('N3', 'persons'), pool('N3', 'cohort')
if P and C:
    k = ('wealth_gdp', 'A_gdp', 'L_t_gdp', 'S_t_gdp', 'L_gdp')
    sp, sc = {x: ser(P, x) for x in k}, {x: ser(C, x) for x in k}
    o += [f'| {y} | ' + ' | '.join(f(sc[x][i] / sp[x][i] if sp[x][i] else None, 2) for x in k) + ' |' for i, y in enumerate(YS)]
open(f'{D}/tables_{sit}.md', 'w').write('\n'.join(o) + '\n')
print('\n'.join(o))
