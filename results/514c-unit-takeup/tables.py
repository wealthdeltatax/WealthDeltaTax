"""514c: per cell, mean over seeds: what a unit is worth against cash (certainty equivalent; at least 1 is worth taking) and each lever's cost to the fund against `base` at the same take-up and scenario. usage: python -I tables.py OUTDIR"""
import csv
import sys
from pathlib import Path

out = Path(sys.argv[1])
by = {}
for r in csv.DictReader(open(out / 'rows.csv')):
    name, policy, s = r['cell'].split('|')
    lever, u = name.rsplit('-', 1)
    by.setdefault((s, u, lever), []).append(r)


def mean(rows, k):
    try:
        return sum(float(r[k]) for r in rows) / len(rows)
    except (ValueError, KeyError):
        return None


cell = lambda x: '' if x is None else f'{x:.3g}'
keys = list(next(iter(by.values()))[0])
text = ['# 514c: units, mean over seeds', '', '## Holder value of a unit (certainty equivalent against cash = 1), take-up 50%']
for (s, u, lever), rows in sorted(by.items()):
    if u != 'u50':
        continue
    text += ['', f'### {lever}, {s}', '', '| issue, held | ' + ' | '.join(f'g{g} {n}' for g in (0, 2, 5) for n in ('q0', 'q10k25', 'q25k25')) + ' | bill g2 | paths priced |', '|' + '---|' * 12]
    for y in (1, 10, 30):
        for h in (5, 10, 20):
            vals = [mean(rows, f'v_y{y}_h{h}_g{g}_{n}') for g in (0, 2, 5) for n in ('q0', 'q10k25', 'q25k25')] + [mean(rows, f'vbill_y{y}_h{h}_g2'), mean(rows, f'vpaths_y{y}_h{h}')]
            text.append(f'| y{y}, {h} | ' + ' | '.join(map(cell, vals)) + ' |')
want = [k for k in keys if any(w in k for w in ('management_failure', 'tier1', 'tier2', 'retire', 'state_share_low', 'paths_deferred', 'paths_out_of_units', 'paths_no_price', 'net_revenue', 'receipts'))]
text += ['', '## Fund and receipts: base, and each lever less base']
for (s, u, lever), rows in sorted(by.items()):
    if lever != 'base':
        continue
    others = sorted(l for (s2, u2, l) in by if (s2, u2) == (s, u) and l != 'base')
    text += ['', f'### {s}, {u}', '', '| measure | base | ' + ' | '.join(others) + ' |', '|' + '---|' * (2 + len(others))]
    for k in want:
        b = mean(rows, k)
        if b is None:
            continue
        d = [mean(by[s, u, l], k) for l in others]
        text.append(f'| {k} | {b:.4g} | ' + ' | '.join('' if x is None else f'{x - b:+.3g}' for x in d) + ' |')
(out / 'tables.md').write_text('\n'.join(text) + '\n')
