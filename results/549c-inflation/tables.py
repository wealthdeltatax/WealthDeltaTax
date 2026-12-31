"""549c: every numeric measure of rows.csv, mean over seeds, at p = 0 and the change at 2% and 4%, by arm and scenario. usage: python -I tables.py OUTDIR (writes tables.md there)"""
import csv
import sys
from pathlib import Path

out = Path(sys.argv[1])
by = {}
for r in csv.DictReader(open(out / 'rows.csv')):
    armp, policy, s = r['cell'].split('|')
    arm, p = armp.rsplit('-p', 1)
    by.setdefault((arm, s), {}).setdefault(int(p), []).append(r)


def mean(rows, k):
    try:
        return sum(float(r[k]) for r in rows) / len(rows)
    except (ValueError, KeyError):
        return None


text = ['# 549c: taxing inflation, change against p = 0 (mean over seeds)']
for (arm, s), at in sorted(by.items()):
    text += ['', f'## {arm}, {s}', '', '| measure | p = 0 | change at 2% | change at 4% |', '|---|---|---|---|']
    for k in next(iter(at.values()))[0]:
        v = {p: mean(at[p], k) if p in at else None for p in (0, 2, 4)}
        if k in ('seed', 'paths') or v[0] is None or all(v[p] in (None, v[0]) for p in (2, 4)):
            continue
        d = ['' if v[p] is None else f'{v[p] - v[0]:+.4g}' for p in (2, 4)]
        text.append(f'| {k} | {v[0]:.4g} | {d[0]} | {d[1]} |')
(out / 'tables.md').write_text('\n'.join(text) + '\n')
