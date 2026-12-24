"""309c tables. python -I results/309c-cost-of-stopping/tables.py DIR: reads DIR/cell_*.npz and DIR/meta.json; writes DIR/tables.md and DIR/cells.csv. A section that raises says so and the rest runs."""
import sys, os, json, glob, csv, traceback
import numpy as np

D = sys.argv[1] if len(sys.argv) > 1 else 'out'
meta = json.load(open(f'{D}/meta.json'))
NS, ORDER = meta['NS'], ('fixed', 'w10m_n100_log_linear', 'w2m_n100_log_linear', 'w1m_n20_log_linear')
data = {}
for k, c in meta['cells'].items():
    f = f'{D}/cell_{k}.npz'
    if os.path.exists(f):
        data[(c['sit'], c['path'])] = dict(np.load(f))
SITS = sorted({s for s, _ in data})
paths = lambda s: [p for p in ORDER if (s, p) in data]
f1 = lambda v: '-' if v is None or v != v else f'{v:.2f}'
f0 = lambda v: '-' if v is None or v != v else f'{v:.1f}'
pc = lambda v: '-' if v is None or v != v else f'{100 * v:.0f}%'
q90 = lambda a: float(np.nanpercentile(a, 90))
rows = []
L = ['# 309c: the cost of stopping', '',
           f"Run: commit {meta['commit']}, stage {meta['stage']}, {meta['paths']} paths, seed {meta['seed']}, the 268c council at the scenario none, tranche levy net 1% of GDP, x solved per situation, end threshold GBP 150,000. "
           'Definitions: `model-specs/cost-of-stopping.md`. Percentages are of that year\'s GDP unless said. liab20 and liab30 are the unpaid carried refund plus the claim if every payer line\'s wealth fell 20% (A4) or 30% (A2); '
           'A1 and A3 are not falls in wealth and give no claim (spec). The claim is at most (capped by cumulative net WDT paid). Paths: fixed, and log-linear descents from GBP 10m over 100 years, 2m over 100, 1m over 20.', '']
if meta['failed']:
    L.extend(['Failed cells: ' + json.dumps(meta['failed']), ''])
L.append('Check, the largest difference between the lines\' payer share and `B1a` (percentage points): ' + ', '.join(f"{k}: {v['payers_check_max_abs_pp']:.2g}" for k, v in sorted(meta['checks'].items())))
L.append('')


def section(name, fn):
    try:
        fn()
    except Exception:
        L.extend([f'## {name}', '', 'This section failed:', '```', traceback.format_exc()[-1500:], '```', ''])


def per_n():
    for s in SITS:
        L.extend([f'## Situation {s}: by year N and path', '',
                  '| path | N | fund | unpaid | liab20 mean / P90 | liab30 mean / P90 / max | paths with no liability | cover30 median (liab > 0) | fund covers liab30 | D mean / P90 | households paid, % (thousand) | payers now, % of adults | carry median |',
                  '|---|---:|---:|---:|---|---|---:|---:|---:|---|---|---:|---:|'])
        for p in paths(s):
            d = data[(s, p)]
            for j, N in enumerate(NS):
                l30, l20, fund, Dn = d['liab30'][j], d['liab20'][j], d['fund'][j], d['D'][j]
                pos = l30 > 1e-9
                cov = np.where(pos, fund / np.where(pos, l30, 1.0), np.nan)
                L.append(f"| {p} | {N} | {f1(fund.mean())} | {f2(d['unpaid'][j].mean())} | {f2(l20.mean())} / {f2(q90(l20))} | {f2(l30.mean())} / {f2(q90(l30))} / {f2(l30.max())} | {pc(float((~pos).mean()))} | "
                         f"{f1(float(np.nanmedian(cov))) if pos.any() else '-'} | {pc(float((fund >= l30 - 1e-9).mean()))} | {f2(Dn.mean())} / {f2(q90(Dn))} | {f1(d['ever_share'][j].mean())} ({d['ever_k'][j].mean():.0f}) | {f1(d['payers_now'][j].mean())} | "
                         f"{f2(float(np.nanmedian(d['carry'][j]))) if np.isfinite(d['carry'][j]).any() else '-'} |")
                rows.append(dict(sit=s, path=p, N=N, fund=fund.mean(), unpaid=d['unpaid'][j].mean(), liab20_mean=l20.mean(), liab20_p90=q90(l20), liab30_mean=l30.mean(), liab30_p90=q90(l30), liab30_max=l30.max(),
                                 D_mean=Dn.mean(), D_p90=q90(Dn), ever_share=d['ever_share'][j].mean(), payers_now=d['payers_now'][j].mean()))
        L.append('')


f2 = lambda v: '-' if v is None or v != v else f'{v:.3f}'


def worst():
    L.extend(['## The worst year across N', '',
              'N* is the year with the largest cross-path mean (P90) of the quantity among N = ' + ', '.join(map(str, NS)) + '. "Per-path worst" takes each path\'s largest value over the nine N, then the mean and P90 over paths.', '',
              '| situation | path | quantity | N* (mean) | mean at N* | N* (P90) | P90 at N* | per-path worst: mean | per-path worst: P90 |', '|---|---|---|---:|---:|---:|---:|---:|---:|'])
    for s in SITS:
        for p in paths(s):
            d = data[(s, p)]
            for q, lab in (('liab30', 'liab30'), ('liab20', 'liab20'), ('D', 'D')):
                a = d[q]
                m, v = a.mean(axis=1), np.array([q90(a[j]) for j in range(len(NS))])
                w = a.max(axis=0)
                L.append(f"| {s} | {p} | {lab} | {NS[int(m.argmax())]} | {f2(m.max())} | {NS[int(v.argmax())]} | {f2(v.max())} | {f2(w.mean())} | {f2(q90(w))} |")
                rows.append(dict(sit=s, path=p, quantity=lab, N_star_mean=NS[int(m.argmax())], mean_at=m.max(), N_star_p90=NS[int(v.argmax())], p90_at=v.max(), worst_mean=w.mean(), worst_p90=q90(w)))
    L.append('')


def shrink():
    rng = np.random.default_rng(0)
    L.extend(['## Does the high start shrink (a) and (c)?', '',
              'Each descending path against `fixed`, path by path (the same paths and draws): mean difference of the quantity, in percentage points of GDP, with a 95% bootstrap interval over paths (2,000 resamples); and the difference as a share of `fixed`\'s mean. A negative difference with an interval below zero is a smaller cost.', '',
              '| situation | path | N | liab30: diff [95%] | liab30: % of fixed | D: diff [95%] | D: % of fixed | households paid: diff (pp) |', '|---|---|---:|---|---:|---|---:|---:|'])
    for s in SITS:
        if (s, 'fixed') not in data:
            continue
        for p in paths(s):
            if p == 'fixed':
                continue
            for j, N in enumerate(NS):
                cells = []
                for q in ('liab30', 'D'):
                    dif = data[(s, p)][q][j] - data[(s, 'fixed')][q][j]
                    bs = np.array([dif[rng.integers(0, len(dif), len(dif))].mean() for _ in range(2000)])
                    base = data[(s, 'fixed')][q][j].mean()
                    cells.append((dif.mean(), np.percentile(bs, 2.5), np.percentile(bs, 97.5), 100.0 * dif.mean() / base if base > 1e-9 else float('nan')))
                ev = (data[(s, p)]['ever_share'][j] - data[(s, 'fixed')]['ever_share'][j]).mean()
                fmt = lambda c: f'{c[0]:+.3f} [{c[1]:+.3f}, {c[2]:+.3f}]'
                L.append(f"| {s} | {p} | {N} | {fmt(cells[0])} | {f0(cells[0][3])}% | {fmt(cells[1])} | {f0(cells[1][3])}% | {ev:+.1f} |")
                rows.append(dict(sit=s, path=p, N=N, liab30_diff=cells[0][0], liab30_lo=cells[0][1], liab30_hi=cells[0][2], D_diff=cells[1][0], D_lo=cells[1][1], D_hi=cells[1][2], ever_diff_pp=ev))
    L.append('')


for nm, fn in (('per_n', per_n), ('worst', worst), ('shrink', shrink)):
    section(nm, fn)
open(f'{D}/tables.md', 'w').write('\n'.join(L) + '\n')
if rows:
    names = list({k: 0 for r in rows for k in r})
    with open(f'{D}/cells.csv', 'w', newline='') as fh:
        w = csv.DictWriter(fh, fieldnames=names, restval='')
        w.writeheader()
        w.writerows(rows)
print('\n'.join(L))
