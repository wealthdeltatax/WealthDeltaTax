"""556c S2: pool the slices (`*/paths.csv`, `*/row.json` under the given folder) into per-cell figures and print `tables.md`. Each path keeps its own result; medians are over the 1,000 pooled paths, means and shares are path-weighted.
    python -I results/556c-spread-retirement/tables.py FOLDER OUT_DIR"""
import csv
import json
import sys
from pathlib import Path

import numpy as np

src, out = Path(sys.argv[1]), Path(sys.argv[2])
rows = [r for f in sorted(src.rglob('paths.csv')) for r in csv.DictReader(open(f))]
means = [json.loads(f.read_text()) for f in sorted(src.rglob('row.json'))]
key = lambda r: (r['scenario'], r['arm'], float(r['sd']))
cells = sorted({key(r) for r in rows})
got = {}
for c in cells:
    mine = [r for r in rows if key(r) == c]
    v = {k: np.array([float(r[k]) for r in mine]) for k in mine[0] if k not in ('arm', 'scenario', 'sd', 'first', 'paths', 'horizon')}
    ms = [m for m in means if key(m) == c]
    assert len({int(r['first']) for r in mine}) == len(ms)
    year = lambda x: np.where(np.isfinite(x) & (x > 0), x, np.inf)                 # never: over the horizon
    d = dict(paths=len(mine))
    for name in ('retired_year', 'six_year'):
        t = year(v[name])
        d.update({f'{name}_p{q}': float(np.percentile(t, q, method='lower')) for q in (10, 50, 90)})
        d[f'{name}_never_pct'] = float(100 * np.isinf(t).mean())
    for k in v:
        if k.startswith('fund_'):
            d.update({f'{k}_p{q}': float(np.percentile(v[k], q)) for q in (10, 50, 90)})
        elif k.startswith(('receipts_', 'lost_', 'unpaid_', 'lien_')):
            d[k] = float(v[k].mean())
        elif k == 'shortfall_peak':
            d['shortfall_peak_p99'] = float(np.percentile(v[k], 99))
    n = np.array([m['paths'] for m in ms], float)
    for k in ms[0]:
        if k.endswith('_pct') or k.endswith('_bn') or k.endswith('_p50'):
            d[k] = float((n * [m[k] for m in ms]).sum() / n.sum())                 # floor_written_off_bn_p50 is a mean of the slices' medians
    d['unmet_share_of_wealth'] = float(sum(m['unmet']['gap'] for m in ms) / max(sum(m['unmet']['wealth'] for m in ms), 1e-12))
    got[c] = d
# the same paths in the spread cell and its representative: the change in retirement year, path by path
for c in cells:
    if c[2] < 0:
        continue
    def by_path(sd):                                                             # a path is (its slice, its row within the slice); files are read in name order, not slice order
        seen, out = {}, {}
        for r in rows:
            if key(r) == (c[0], c[1], sd):
                i = seen[r['first']] = seen.get(r['first'], -1) + 1
                out[(r['first'], i)] = float(r['retired_year'])
        return out
    rep, now = by_path(0.0), by_path(c[2])
    assert rep.keys() == now.keys(), (c, len(rep), len(now))
    both = [(now[k], rep[k]) for k in now if now[k] > 0 and rep[k] > 0]
    diff = np.array([a - b for a, b in both])
    got[c].update(paired_paths=len(both), paired_change_median=float(np.median(diff)) if diff.size else float('nan'), paired_later_pct=float(100 * (diff > 0).mean()) if diff.size else float('nan'))
out.mkdir(parents=True, exist_ok=True)
names = list(dict.fromkeys(k for d in got.values() for k in d))
with open(out / 'cells.csv', 'w') as fh:
    fh.write('scenario,arm,sd,' + ','.join(names) + '\n')
    for c, d in got.items():
        fh.write(','.join(map(str, c)) + ',' + ','.join(f'{d.get(k, float("nan")):.6g}' for k in names) + '\n')
lines = ['# 556c: pooled figures', '', 'The representative is the model\'s cell, in 8 slices like the spread cells; "unsliced" is the same cell as one 1,000-path run. Years: inf is never within the run. Fund in % of GDP; receipts net of refunds in % of GDP; money in GBP bn, mean over paths.', '']
for s, arm in sorted({c[:2] for c in cells}):
    sds = [c[2] for c in cells if c[:2] == (s, arm)]
    lines += [f'## {s}, {arm}', '', '| measure | ' + ' | '.join('representative, unsliced' if x < 0 else 'representative' if x == 0 else f'SD {x:g}' for x in sds) + ' |', '|---' * (len(sds) + 1) + '|']
    lines += [f'| {k} | ' + ' | '.join(f'{got[(s, arm, x)].get(k, float("nan")):.5g}' for x in sds) + ' |' for k in names] + ['']
(out / 'tables.md').write_text('\n'.join(lines))
print('\n'.join(lines))
