"""433c S1: tables from `out/` (cells.csv, traces.json, meta.json written by run.py). Usage: python -I results/433c-pension-lien-default/tables.py out   -> out/tables.md.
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
    # 6. the reconciliation (433c amendment): the wealth gap against the ledger and the tax carried, by line
    if 'LED_bal' in T[on]['series']:
        led = lambda k: ser(on, 'LED_' + k)                                                                                   # (years, lines) closing ledger values of the on cell
        gap = band(on, 'WNEW|all') - band(off, 'WNEW|all')                                                                    # years LO..HI, all lines (the unit-free group's gap is the same up to the lines that hold units on a route)
        pk_open, pl_open = led('PK')[LO - 2:HI - 1].mean(axis=0), led('bal')[LO - 2:HI - 1].mean(axis=0)                      # the year-end before each year read: what the assessment nets (years LO-1 to HI-1)
        pl100 = led('bal')[HI - 1]
        cum = {k: led(k)[:HI].sum(axis=0) for k in ('new', 'accr', 'settled', 'wo', 'setp', 'setc')}
        dr_mean = np.cumsum(led('setp'), axis=0)[LO - 1:HI].mean(axis=0)                                                      # the pension drawn at settlement, cumulated to each year of the band and averaged: the same timing as the gap
        car = ser(on, 'CARRIED|all')[:HI].sum(axis=0)
        L += ['### 6. Reconciliation: the wealth gap against the ledger and the tax carried, by wealth line (all lines)', '',
              f'Billions of pounds. Gap = wealth read by assess, on minus off, mean of years {LO} to {HI}. Netted at the open = the kernel part PK of the lien at the close of the year before, mean of years {LO - 1} to {HI - 1} (what the assessment nets from the pension). Ledger = PL. Cumulated to year {HI}: carried = the pension taken off by `carry`; new, accrued, settled (of which drawn from the pension), written off are the ledger flows. Check = new + accrued - settled - written off - balance at year {HI} (must be 0). Remainder = gap + netted at the open (zero if the gap were only the netting); after draws = remainder + the pension drawn at settlement, cumulated to each year of the band and averaged (the same timing as the gap; undiscounted, so a lower bound on the effect of the draws on a growing pension).', '',
              '| line | gap | netted at the open (PK) | ledger PL at the open | PL at year %d | carried since year 1 | ledger new | accrued | settled | of which drawn from the pension | written off | check | remainder | remainder after draws (timing of the gap) |' % HI, '|---|---|---|---|---|---|---|---|---|---|---|---|---|---|']
        S = np.zeros(14)
        rows = []
        for i, lab in enumerate(T[off]['labels']):
            if abs(pk_open[i]) < 5e-3 and abs(gap[i]) < 5e-3 and abs(cum['new'][i]) < 5e-3:
                continue
            chk = cum['new'][i] + cum['accr'][i] - cum['settled'][i] - cum['wo'][i] - pl100[i]
            rem = gap[i] + pk_open[i]
            rows.append((lab, gap[i], pk_open[i], pl_open[i], pl100[i], car[i], cum['new'][i], cum['accr'][i], cum['settled'][i], cum['setp'][i], cum['wo'][i], chk, rem, rem + dr_mean[i]))
        tots = [sum(r[j] for r in rows) for j in range(1, 14)]
        for r in rows + [('all lines',) + tuple(tots)]:
            L.append(f'| {r[0]} | ' + ' | '.join(f1(x) for x in r[1:]) + ' |')
        L += ['', 'Reading: the gap should track the lien netted at the open (the code carries the real pension whole and takes PK off it, PL and PK at the same deferral rate). What is left is the remainder; the last column removes the part of it that is the pension drawn at settlement (the state collects up to the pension, so the pension is smaller for good in the on cell while PK is cleared).', '']
(OUT / 'tables.md').write_text('\n'.join(L) + '\n')
print(f'wrote {OUT / "tables.md"}')
