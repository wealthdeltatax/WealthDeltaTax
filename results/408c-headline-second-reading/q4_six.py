"""Question 4: why the six flatten near 22 to 25 years, and what a pace above x 70 would add.

The floor of the brief, 6 x ceil(100 / x), is the carry-OFF floor (model-specs/pace.md). Run 9 ran with `pace_carry` ON (results/292c-headline/run.py: carry=True), where the unused
part of a finishing tax's step opens the next tax in the same year, so the six take about pounds-weighted 100 n / x years. `carry_years` below re-plays that rule
(core/replacement.py `demand`, `_carried`) for the six taxes of the pack, unconstrained by funding, to give the floor of the rule actually run. It is a computation from the pack,
not a stored run 9 number, and is labelled so; the observed times are the stored ones.
"""
from __future__ import annotations

import csv
import math

import numpy as np
import pandas as pd

from common import ROOT, SITS, XS, Table, cell_mean

TOL = 1e-9
SIX = ('iht', 'stamp_duties', 'cgt', 'business_rates', 'council_tax', 'corporation_tax')     # phase one, as the pack lists them; the queue is ascending by receipts


def six_receipts() -> list[float]:
    got = {}
    with open(ROOT / 'data/country-packs/GBR/receipts.csv') as fh:
        for row in csv.reader(fh):
            if row and row[0] in SIX:
                got[row[0]] = float(row[2])
    assert set(got) == set(SIX), got
    return sorted(got.values())          # ascending, as `Replacement.queue`


def carry_years(x_pct: float, carry: bool = True) -> int:
    """Years of steps until the six are fully replaced, every year funded, one tax open at a time ('share' pace, ascending), `carry` as pace_carry."""
    base = np.array(six_receipts())
    n = len(base)
    mx = x_pct / 100.0
    phi = np.zeros(n)
    years = 0
    while (phi < 1.0 - TOL).any():
        years += 1
        step = np.zeros(n)
        i0 = int(np.argmax(phi < 1.0 - TOL))                         # the first unfinished tax of the queue is the open one
        step[i0] = min(1.0 - phi[i0], mx)
        if carry:
            left = 0.0
            for i in range(n):
                if phi[i] < 1.0 - TOL and i != i0 and left > 0:
                    take = min(min(1.0 - phi[i], mx), left / base[i])
                    step[i] += take
                    left -= take * base[i]
                if i == i0:
                    left += (mx - step[i0]) * base[i0]
        phi = np.minimum(phi + step, 1.0)
        if years > 10000:
            raise RuntimeError('no completion')
    return years


def floors() -> pd.DataFrame:
    rows = []
    for x in (5, 10, 20, 30, 40, 50, 70, 80, 90, 99, 100):
        rows.append({'x': x, 'step floor 6 ceil(100/x)': 6 * math.ceil(100.0 / x), 'carry-on floor (re-played)': carry_years(x, True), 'carry-off, re-played': carry_years(x, False)})
    return pd.DataFrame(rows)


def observed(run) -> Table:
    u = run.arms[run.arms.arm == 'unreactive_pair']
    m = cell_mean(u, ['start_p50', 'six_p10', 'six_p50', 'six_p90', 'six_from_start_p50']).reset_index()
    fl = floors().set_index('x')
    m['step floor'] = [fl.loc[int(x), 'step floor 6 ceil(100/x)'] for x in m.x]
    m['carry floor'] = [fl.loc[int(x), 'carry-on floor (re-played)'] for x in m.x]
    m['above carry floor, years'] = m.six_from_start_p50 - m['carry floor']
    m['floor share of from-start time %'] = 100.0 * m['carry floor'] / m.six_from_start_p50
    m = m.rename(columns={'start_p50': 'first step, median year', 'six_p10': 'six p10', 'six_p50': 'six p50', 'six_p90': 'six p90', 'six_from_start_p50': 'six p50 from first step'})
    f = {'x': '.0f', 'first step, median year': '.0f', 'six p10': '.0f', 'six p50': '.0f', 'six p90': '.0f', 'six p50 from first step': '.1f', 'step floor': '.0f', 'carry floor': '.0f',
         'above carry floor, years': '.1f', 'floor share of from-start time %': '.0f'}
    return Table('q4_six_observed', 'The six, unreactive, N1: observed years against the two floors (calendar years from launch; "from first step" counts the first step year as 1)',
                 'arms.csv, arm `unreactive_pair`, columns start_p50, six_p10, six_p50, six_p90, six_from_start_p50 (mean of three seeds); floors from `carry_years` over data/country-packs/GBR/receipts.csv '
                 '(the six: iht 0.277, stamp_duties 0.694, cgt 0.792, business_rates 1.094, council_tax 1.642, corporation_tax 3.202, % of GDP)', m, f,
                 'The council arm gives the same six within 0.5 years at every cell except the p90 (q1). "carry floor" is the six with every year funded and carry on, the rule run 9 used.')


def faster(run) -> Table:
    u = run.arms[run.arms.arm == 'unreactive_pair']
    at70 = cell_mean(u[u.x == 70], ['start_p50', 'six_p50', 'six_from_start_p50']).reset_index().set_index('sit')
    fl = floors().set_index('x')
    rows = []
    for sit in SITS:
        for x in (70, 80, 90, 99, 100):
            cf = int(fl.loc[x, 'carry-on floor (re-played)'])
            saved = int(fl.loc[70, 'carry-on floor (re-played)']) - cf
            rows.append({'sit': sit, 'x': x, 'step floor': int(fl.loc[x, 'step floor 6 ceil(100/x)']), 'carry floor': cf, 'most years saved against x 70': saved,
                         'six p50 at x 70 (observed)': at70.loc[sit, 'six_p50'], 'bound on six p50 if the rest stayed': at70.loc[sit, 'six_p50'] - saved,
                         'first step (observed, any x)': at70.loc[sit, 'start_p50']})
    d = pd.DataFrame(rows)
    return Table('q4_faster', 'A pace above x 70: the most it can take off the six (floors re-played; the observed time above the floor and the first-step year held at their x 70 values)',
                 'arms.csv arm `unreactive_pair` (x 70 cells) and `carry_years`', d, {'x': '.0f', 'six p50 at x 70 (observed)': '.1f', 'bound on six p50 if the rest stayed': '.1f',
                                                                                       'first step (observed, any x)': '.0f'},
                 'x above 70 was not run: this is a bound from the floors, not a result. The observed excess over the floor shrank with x in the data (previous table), so it may not stay fixed.')


def build(run) -> list[Table]:
    return [observed(run), Table('q4_floors', 'The floors of the six by pace (every year funded)', '`carry_years` over the pack receipts (a computation, not a stored run 9 number)', floors(), {'x': '.0f'}), faster(run)]
