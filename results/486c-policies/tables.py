"""486c: frontiers and tables from the run's rows.csv (results/484c-pilot/fetch.py) and the baseline's rows (485c, the same eight cells and seeds).
Shares are pooled as the mean over seeds; a year is the median over seeds (9999: over 300). Situations a and b apart.
  python -I results/486c-policies/tables.py      -> frontier.csv, sweeps.csv, tables.md, frontier.png (matplotlib)"""
import csv
import statistics
from pathlib import Path

HERE = Path(__file__).parent
S8 = ['W0-a-r4.74-l1', 'W2-a-r3.5-l3', 'W5-a-r3.5-l3', 'W3-a-r3.5-l3', 'W1-a-r3.5-l3', 'X5-y30-a', 'X3-a', 'W0-b-r4.74-l1']
POLICIES = ['baseline'] + [f'{c}-{t}' for c in ('fast', 'light75', 'light50') for t in ('T0', 'T1', 'T2')]
SHARES = ['tier2_paths_pct', 'tier1_paths_pct', 'shortfall_paths_pct_gt_0p5', 'shortfall_paths_pct_gt_2', 'unfinished_paths_pct', 'shortfall_peak_p99', 'fund_pct_gdp_p50_y100', 'net_tax_pct_gdp_y91_100']
YEARS = ['retired_year_p50', 'retired_year_p90', 'retired_year_p99']
HEAD = ['tier 2 %', 'tier 1 %', 'short >0.5% %', 'short >2% %', 'unfinished %', 'peak short P99, % GDP', 'fund y100 P50, % GDP', 'net tax y91-100, % GDP', 'retired P50', 'P90', 'P99']


def pool(rs):
    out = {k: sum(float(r[k]) for r in rs) / len(rs) for k in SHARES}
    out.update({k: statistics.median(float(r[k]) for r in rs) for k in YEARS})
    return dict(out, seeds=len(rs))


def fmt(k, v):
    if k in YEARS:
        return 'over 300' if v > 300 else f'{v:.0f}'
    return f'{v:.1f}' if k not in ('fund_pct_gdp_p50_y100',) else f'{v:.0f}'


def write(name, rows):
    with open(HERE / name, 'w', newline='') as fh:
        w = csv.DictWriter(fh, fieldnames=list(rows[0]))
        w.writeheader()
        w.writerows([{k: round(v, 3) if isinstance(v, float) else v for k, v in r.items()} for r in rows])


rows = list(csv.DictReader(open(HERE / 'rows.csv')))
by = {}
for r in rows:
    v, s = r['cell'].split('|')
    p, var = v.rsplit('-', 1) if not v.endswith('band20-40') and not v.endswith('band40-80') else (v[:-len('-band20-40')], v[-len('band20-40'):])
    by.setdefault((p, var, s), []).append(r)
for r in csv.DictReader(open(HERE.parent / '485c-scenarios' / 'rows.csv')):
    if r['cell'] in S8:
        by.setdefault(('baseline', 'centre', r['cell']), []).append(r)

front = [dict(policy=p, scenario=s, **pool(by[p, 'centre', s])) for p in POLICIES for s in S8]
assert all(f['seeds'] == 3 for f in front)
write('frontier.csv', front)
get = {(f['policy'], f['scenario']): f for f in front}
sweeps = []
for (p, var, s), rs in sorted(by.items()):
    if var != 'centre':
        base = [r for r in by[p, 'centre', s] if r['seed'] == rs[0]['seed']]
        sweeps.append(dict(policy=p, variant=var, scenario=s, **pool(rs), **{'centre_' + k: v for k, v in pool(base).items() if k != 'seeds'}))
write('sweeps.csv', sweeps)

cols = SHARES + YEARS


def table(first, lines):
    return ['| ' + ' | '.join(first + HEAD) + ' |', '|' + '---|' * (len(first) + len(HEAD))] + ['| ' + ' | '.join([*a, *[fmt(k, d[k]) for k in cols]]) + ' |' for a, d in lines] + ['']


out = ['# 486c tables', '', 'Run 51052707731, commit 7b3867d; baseline: run 51025376211. 1,000 paths a seed. Centre settings unless named.', '']
a = S8[:-1]
worst = {p: {k: max(get[p, s][k] for s in a) for k in cols} for p in POLICIES}
for p in POLICIES:
    worst[p]['fund_pct_gdp_p50_y100'] = min(get[p, s]['fund_pct_gdp_p50_y100'] for s in a)
out += ['## Situation a: central (W0-a)', ''] + table(['policy'], [([p], get[p, S8[0]]) for p in POLICIES])
out += ['## Situation a: the worst of the seven scenarios, column by column (fund: the smallest)', ''] + table(['policy'], [([p], worst[p]) for p in POLICIES])
out += ['## Situation b: central (W0-b, the only b scenario)', ''] + table(['policy'], [([p], get[p, S8[-1]]) for p in POLICIES])
for s in S8[1:-1]:
    out += [f'## {s}', ''] + table(['policy'], [([p], get[p, s]) for p in POLICIES])
sw = {(x['policy'], x['variant'], x['scenario']): x for x in sweeps}
for p in ('fast-T2', 'light75-T2'):
    lines = []
    for var in sorted({v for q, v, _ in sw if q == p}):
        lines += [([var, s], sw[p, var, s]) for s in ('W0-a-r4.74-l1', 'W2-a-r3.5-l3', 'X5-y30-a', 'W0-b-r4.74-l1') if (p, var, s) in sw]
    out += [f'## Sweeps of {p} (one seed; compare sweeps.csv centre_ columns)', ''] + table(['variant', 'scenario'], lines)
(HERE / 'tables.md').write_text('\n'.join(out))

try:
    import matplotlib
    matplotlib.use('Agg')
    import matplotlib.pyplot as plt
except ImportError:
    raise SystemExit('tables written; matplotlib not installed, no figure')
metrics = [('shortfall_paths_pct_gt_0p5', 'paths short by over 0.5% of GDP, %'), ('tier2_paths_pct', 'paths with tier 2 (unpaid refund), %')]
fig, ax = plt.subplots(2, 2, figsize=(11, 8), sharex=True)
colour = {'baseline': 'black', 'fast': '#c0392b', 'light75': '#2471a3', 'light50': '#17a589'}
mark = {'baseline': 'X', 'T0': 'o', 'T1': 's', 'T2': '^'}
for col, (scen, title) in enumerate(((S8[0], 'a, central'), (S8[-1], 'b, central'))):
    for row, (k, label) in enumerate(metrics):
        for p in POLICIES:
            c, t = (p, p) if p == 'baseline' else p.split('-')
            d = get[p, scen]
            ax[row, col].scatter(min(d['retired_year_p50'], 320), d[k], color=colour[c], marker=mark[t], s=60, alpha=0.8, label=p)
        ax[row, col].set_title(title)
        ax[row, col].set_ylabel(label)
        ax[row, col].grid(alpha=0.3)
    ax[1, col].set_xlabel('year all nine retired, P50 (320 = over 300)')
ax[0, 1].legend(fontsize=7, loc='upper right', ncol=2)
fig.tight_layout()
fig.savefig(HERE / 'frontier.png', dpi=130)
