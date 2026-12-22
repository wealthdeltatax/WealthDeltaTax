"""485c: rank the screen's scenarios by the brief's rule and print the report's tables. Reads rows.csv (run 51025376211), writes ranked.csv.
  python -I results/485c-scenarios/rank.py
The rule: (1) % of paths with tier 2, then (2) tier 1, then (3) % of paths whose peak shortfall exceeds 0.5% of GDP. Each is the mean over the three seeds (equal paths, so the pooled share of 3,000).
Year percentiles are the middle seed's (9999 is over the horizon and must not be averaged)."""
import csv
from pathlib import Path
from statistics import mean, median

HERE = Path(__file__).parent
CURVE = ('0p01', '0p1', '0p5', '1', '2')
SHARES = ['tier2_paths_pct', 'tier1_paths_pct'] + [f'shortfall_paths_pct_gt_{k}' for k in CURVE] + ['unfinished_paths_pct']
YEARS = ['retired_year_p50', 'retired_year_p90']

rows = list(csv.DictReader(open(HERE / 'rows.csv')))
cells = {}
for r in rows:
    cells.setdefault(r['cell'], []).append(r)
out = []
for name, rs in cells.items():
    assert len(rs) == 3, name
    d = dict(cell=name, group=rs[0]['group'], sit=rs[0]['sit'], paths=sum(int(r['paths']) for r in rs))
    d.update({k: mean(float(r[k]) for r in rs) for k in SHARES})
    d.update({k: median(float(r[k]) for r in rs) for k in YEARS})
    d['tier2_n'] = round(d['tier2_paths_pct'] * d['paths'] / 100)
    out.append(d)


def key(d):
    return (-round(d['tier2_paths_pct'], 6), -round(d['tier1_paths_pct'], 6), -round(d['shortfall_paths_pct_gt_0p5'], 6), d['cell'])


out.sort(key=key)
for i, d in enumerate(out, 1):
    d['rank'] = i
with open(HERE / 'ranked.csv', 'w', newline='') as fh:
    w = csv.DictWriter(fh, fieldnames=['rank'] + [k for k in out[0] if k != 'rank'], lineterminator='\n')
    w.writeheader()
    w.writerows([{k: (format(v, '.6g') if isinstance(v, float) else v) for k, v in d.items()} for d in out])

central = ['W0-a-r4.74-l1', 'W0-b-r4.74-l1']
worst = [d['cell'] for d in out if d['group'] != 'stress' and d['cell'] not in central][:4]
stress = [d['cell'] for d in out if d['group'] == 'stress'][:2]
EIGHT = central + worst + stress
by = {d['cell']: d for d in out}
year = lambda v: 'over 300' if v > 300 else f'{v:.0f}'


def table(names):
    print('| rank | scenario | tier 2 % (paths of 3,000) | tier 1 % | shortfall paths % over 0.01 / 0.1 / 0.5 / 1 / 2% of GDP | nine retired P50 / P90 | unfinished % |')
    print('|---|---|---|---|---|---|---|')
    for n in names:
        d = by[n]
        curve = ' / '.join(f'{d[f"shortfall_paths_pct_gt_{k}"]:.2f}' for k in CURVE)
        print(f'| {d["rank"]} | {n} | {d["tier2_paths_pct"]:.2f} ({d["tier2_n"]}) | {d["tier1_paths_pct"]:.1f} | {curve} | {year(d["retired_year_p50"])} / {year(d["retired_year_p90"])} | {d["unfinished_paths_pct"]:.1f} |')


print('THE EIGHT'); table(EIGHT)
print('\nTOP 16'); table([d['cell'] for d in out[:16]])
print('\nRESAMPLED'); table([d['cell'] for d in out if d['group'] == 'resampled'])
print('\nSTRESS'); table([d['cell'] for d in out if d['group'] == 'stress'])
print('\ncells with any tier-2 path', sum(d['tier2_n'] > 0 for d in out), 'of', len(out))
print('by tier 1 first, the four worst non-stress:', [d['cell'] for d in sorted([d for d in out if d['group'] != 'stress'], key=lambda d: -d['tier1_paths_pct'])][:8])
print('\nAXES: mean tier 1 %, tier 2 paths, shortfall>0.5 % over the grid')
g = [r for r in rows if r['group'] == 'grid']
for axis in ('sit', 'window', 'R', 'lag'):
    for v in sorted({r[axis] for r in g}):
        for s in 'ab':
            sel = [r for r in g if r[axis] == v and r['sit'] == s]
            if sel:
                print(axis, v, s, round(mean(float(r['tier1_paths_pct']) for r in sel), 2), round(sum(float(r['tier2_paths_pct']) for r in sel) * 10), round(mean(float(r['shortfall_paths_pct_gt_0p5']) for r in sel), 3))
