"""433c S1: tables from `out/` (cells.csv, traces.json, meta.json written by run.py). Usage: python -I results/pension-lien-default/tables.py out   -> out/tables.md.
The question: why does the assessed gain tax fall when the pension-gain lien is on (425c: 699.1 to 625.1, index gdp_pc; 1,278.2 to 1,012.7, held in pounds)? Everything is billions of pounds a year, mean over the paths, years 91 to 100 unless a table says otherwise."""
import sys, json, csv
from pathlib import Path

import numpy as np

OUT = Path(sys.argv[1] if len(sys.argv) > 1 else 'out')
T = json.load(open(OUT / 'traces.json'))
M = json.load(open(OUT / 'meta.json'))
ROWS = {r['cell']: r for r in csv.DictReader(open(OUT / 'cells.csv'))}
LO, HI = M['lo'], M['hi']
f1 = lambda x: f'{x:,.1f}'
pc = lambda x: f'{x:+.1f}%'


def ser(cell, key):
    return np.array(T[cell]['series'][key], float)              # (years, lines)


def band(cell, key, lo=LO, hi=HI):
    a = ser(cell, key)
    return a[lo - 1:hi].mean(axis=0)                            # (lines,)


def tot(cell, key, **kw):
    return float(band(cell, key, **kw).sum())


def change(a, b):
    return 100.0 * (b - a) / a if a else float('nan')


L = ['# 433c S1: why the assessed gain tax falls with the pension-gain lien on', '',
     f'Cells: situation a, x 10, productivity none, {M["paths"]} paths, seed {M["seed"]}, switch `pension_gain_lien` off and on, the payment threshold index gdp_pc and none (held in pounds). Billions of pounds a year, mean over paths, years {LO} to {HI} unless said. '
     f'Smoke run: {M["smoke"]}.', '',
     f'**Early check (425c, off, gdp_pc, none):** assessed {M["early"]["assessed"]} (425c 699.1), charged to no route {M["early"]["uncharged"]} (294.0), breach {M["early"]["breach"]}% (22.7).', '']
ix_names = {'gdp_pc': 'index gdp_pc', 'none': 'threshold held in pounds'}
for ix in ('gdp_pc', 'none'):
    off, on = f'none_{ix}_off', f'none_{ix}_on'
    if off not in T:
        continue
    a_off, a_on = float(ROWS[off]['assessed_bn']), float(ROWS[on]['assessed_bn'])
    L += [f'## {ix_names[ix]}: assessed {f1(a_off)} off, {f1(a_on)} on ({pc(change(a_off, a_on))})', '']
    # 1. where: the groups
    L += ['### 1. Where the drop is (all lines, the lines with no units on any route, the rest)', '',
          '| group | assessed off | assessed on | change | refunds off | refunds on | positive delta off | on | effective rate off | on | wealth read by assess off | on | tax carried to the lien (on) |', '|---|---|---|---|---|---|---|---|---|---|---|---|---|']
    g = {}
    for name, keys in (('all lines', ('all',)), ('no units (unit-free)', ('nou',)), ('units on a route', ('all', 'nou'))):
        def v(cell, m):
            if name == 'units on a route':
                return tot(cell, f'{m}|all') - tot(cell, f'{m}|nou')
            return tot(cell, f'{m}|{keys[0]}')
        d = {m: (v(off, m), v(on, m)) for m in ('ASSESSED', 'REFUND', 'DELTAUP', 'WNEW', 'CARRIED')}
        g[name] = d
        r0, r1 = d['ASSESSED'][0] / d['DELTAUP'][0], d['ASSESSED'][1] / d['DELTAUP'][1]
        L.append(f'| {name} | {f1(d["ASSESSED"][0])} | {f1(d["ASSESSED"][1])} | {pc(change(*d["ASSESSED"]))} | {f1(d["REFUND"][0])} | {f1(d["REFUND"][1])} | {f1(d["DELTAUP"][0])} | {f1(d["DELTAUP"][1])} | {r0:.3f} | {r1:.3f} | {f1(d["WNEW"][0])} | {f1(d["WNEW"][1])} | {f1(d["CARRIED"][1])} |')
    L.append('')
    # 2. the decomposition of the unit-free group
    d = g['no units (unit-free)']
    ass0, ass1 = d['ASSESSED']
    de0, de1 = d['DELTAUP']
    r0, r1 = ass0 / de0, ass1 / de1
    base_part, rate_part = r0 * (de1 - de0), de1 * (r1 - r0)
    L += ['### 2. The unit-free lines: the drop is a smaller base and a lower rate', '',
          'assessed = effective rate x positive delta. The change in assessed splits exactly into the rate off times the change in delta (the base) and the delta on times the change in rate.', '',
          '| | billions | share of the drop |', '|---|---|---|', f'| change in assessed, unit-free lines | {f1(ass1 - ass0)} | 100% |',
          f'| of which base: rate off x change in positive delta | {f1(base_part)} | {100 * base_part / (ass1 - ass0):.0f}% |', f'| of which rate: delta on x change in effective rate | {f1(rate_part)} | {100 * rate_part / (ass1 - ass0):.0f}% |',
          f'| the units-on-a-route lines, change in assessed | {f1(g["units on a route"]["ASSESSED"][1] - g["units on a route"]["ASSESSED"][0])} | (not part of the drop) |', '']
    # 3. by line
    labs = T[off]['labels']
    A0, A1, W0, W1, D0, D1, C1 = (band(off, 'ASSESSED|nou'), band(on, 'ASSESSED|nou'), band(off, 'WNEW|nou'), band(on, 'WNEW|nou'), band(off, 'DELTAUP|nou'), band(on, 'DELTAUP|nou'), band(on, 'CARRIED|nou'))
    L += ['### 3. By wealth line, the unit-free group', '', '| line | wealth off | wealth on | change | assessed off | on | change | effective rate off | on | carried to the lien |', '|---|---|---|---|---|---|---|---|---|---|']
    for i, lab in enumerate(labs):
        if A0[i] == 0 and A1[i] == 0 and W0[i] == 0:
            continue
        e0, e1 = (A0[i] / D0[i] if D0[i] else float('nan')), (A1[i] / D1[i] if D1[i] else float('nan'))
        L.append(f'| {lab} | {f1(W0[i])} | {f1(W1[i])} | {pc(change(W0[i], W1[i]))} | {f1(A0[i])} | {f1(A1[i])} | {pc(change(A0[i], A1[i]))} | {e0:.3f} | {e1:.3f} | {f1(C1[i])} |')
    L.append('')
    # 4. over time
    Y = T[off]['years']
    cw = np.cumsum(ser(on, 'CARRIED|nou').sum(axis=1))
    L += ['### 4. Over the years, the unit-free group (decades; wealth is the mean of the decade)', '',
          '| years | wealth off | wealth on | gap (on - off) | tax carried in the decade (on) | carried since year 1 (on) | assessed off | on | change |', '|---|---|---|---|---|---|---|---|---|']
    for lo in range(1, min(Y, 300), 10):
        hi = min(lo + 9, Y)
        w0, w1 = ser(off, 'WNEW|nou').sum(axis=1)[lo - 1:hi].mean(), ser(on, 'WNEW|nou').sum(axis=1)[lo - 1:hi].mean()
        a0, a1 = ser(off, 'ASSESSED|nou').sum(axis=1)[lo - 1:hi].mean(), ser(on, 'ASSESSED|nou').sum(axis=1)[lo - 1:hi].mean()
        c = ser(on, 'CARRIED|nou').sum(axis=1)[lo - 1:hi].mean()
        L.append(f'| {lo} to {hi} | {f1(w0)} | {f1(w1)} | {f1(w1 - w0)} | {f1(c)} | {f1(cw[hi - 1])} | {f1(a0)} | {f1(a1)} | {pc(change(a0, a1))} |')
    L += ['', 'The gap in wealth read by assess is what the lien nets from the pension: `carry` sets `book.pen = book.pen - ex` and the next assessment takes the netted pension as the basis. The carried column accumulates the tax before settlements; the lien is paid down at deaths, so the gap grows by less than the cumulated tax.', '']
    # 5. refunds and ties
    L += ['### 5. No double count, no lost line', '', f'- Tax assessed less carried, unit-free lines, on: {f1(g["no units (unit-free)"]["ASSESSED"][1] - g["no units (unit-free)"]["CARRIED"][1])} (zero means every pound assessed on a unit-free line is carried once to the lien).',
          f'- Refunds assessed (the negative part of the assessment), all lines: {f1(g["all lines"]["REFUND"][0])} off, {f1(g["all lines"]["REFUND"][1])} on; unit-free {f1(g["no units (unit-free)"]["REFUND"][0])} off, {f1(g["no units (unit-free)"]["REFUND"][1])} on. A basis that was not netted would show a refund on the lien in the on cell.',
          f'- Lines holding units on a route: assessed {f1(g["units on a route"]["ASSESSED"][0])} off, {f1(g["units on a route"]["ASSESSED"][1])} on (their tax is not touched by the switch).', '']
(OUT / 'tables.md').write_text('\n'.join(L) + '\n')
print(f'wrote {OUT / "tables.md"}')
