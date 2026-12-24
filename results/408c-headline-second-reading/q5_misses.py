"""Question 5: any pattern in the predictions that missed.

The cell-level predictions (1 to 7, 9, 10 of `results/292c-headline/run9-predictions.md`) are re-scored here from the stored files against the ranges as the guru wrote them (typed below),
so the pattern is read from numbers and not from the report's wording. Predictions 8, 11 to 14 are qualitative, or need data the run 9 files lack (13: the arm rows have no runway; 12:
run 8's files), and are carried from the report with their report scores, marked so.
"""
from __future__ import annotations

import numpy as np
import pandas as pd

from common import Table, cell_mean, council

INF = float('inf')


def verdict(v, lo, hi):
    if v < lo - 1e-9:
        return 'under'
    if v > hi + 1e-9:
        return 'over'
    return 'hit'


def scored(run) -> pd.DataFrame:
    rows = []
    H = run.headline['grid']
    add = lambda p, sit, x, measure, lo, hi, v: rows.append({'prediction': p, 'sit': sit, 'x': x, 'measure': measure, 'low': lo, 'high': hi, 'result': v, 'verdict': verdict(v, lo, hi)})
    # 1 and 2: unreactive N1, x 40, 50, 70
    r1 = {'a': {40: (90, 95), 50: (95, 99), 70: (99, 100)}, 'b': {40: (80, 88), 50: (90, 96), 70: (98, 100)}}
    r2 = {'a': {40: (31, 35), 50: (26, 29), 70: (19, 22)}, 'b': {40: (26, 30), 50: (22, 25), 70: (16, 19)}}
    for sit in 'ab':
        for x in (40, 50, 70):
            c = H[f'{sit}|{x}|N1']
            add(1, sit, x, 'unreactive breach %', *r1[sit][x], 100.0 * c['political_failure_share'])
            add(2, sit, x, 'six median year', *r2[sit][x], c['six']['median'])
    # 3: ordering N1 > N2 > N3 > constant at the new x (40, 50, 70), counted over all 14 cells in `order3`
    # 4 and 5: council lag 1
    cl1 = cell_mean(council(run.arms, 1.0), ['fail_pct'])
    r5 = {'a': {40: (1, 4), 50: (3, 10), 70: (8, 25)}, 'b': {40: (0, 1), 50: (0, 2), 70: (1, 5)}}
    for sit in 'ab':
        for x in (5, 10, 20, 30):
            add(4, sit, x, 'council lag 1 breach %', 0, 1, cl1.loc[(sit, float(x)), 'fail_pct'])
        for x in (40, 50, 70):
            add(5, sit, x, 'council lag 1 breach %', *r5[sit][x], cl1.loc[(sit, float(x)), 'fail_pct'])
    # 7: council plus threshold within 1 point of the council alone, x up to 30
    ct = cell_mean(run.arms[run.arms.arm == 'council_threshold'], ['fail_pct'])
    for sit in 'ab':
        for x in (5, 10, 20, 30):
            d = ct.loc[(sit, float(x)), 'fail_pct'] - cl1.loc[(sit, float(x)), 'fail_pct']
            add(7, sit, x, 'council + threshold minus council alone, points', -1, 1, d)
    # 9: cap 2 x GDP
    cap = run.arms[(run.arms.arm == 'fund_cap_gdp') & (run.arms.g == 2)]
    cp = cell_mean(cap, ['fail_pct'])
    for sit, rng in (('a', (40, 100)), ('b', (10, 80))):
        for x in (10, 20, 30):
            add(9, sit, x, 'council, cap 2 x GDP, breach %', *rng, cp.loc[(sit, float(x)), 'fail_pct'])
    # 10: flat 0.1 against default
    sc = cell_mean(run.arms[run.arms.arm == 'schedule_397'], ['fail_pct'], by=('sit', 'x', 'shape'))
    for sit, rng in (('a', (3, 10)), ('b', (-INF, 3))):
        for x in (10, 20):
            d = sc.loc[(sit, float(x), 'flat_0.1'), 'fail_pct'] - sc.loc[(sit, float(x), 'default'), 'fail_pct']
            add(10, sit, x, 'flat 0.1 minus as built, points', *rng, d)
    return pd.DataFrame(rows)


def order3(run) -> pd.DataFrame:
    H = run.headline['grid']
    rows = []
    for sit in 'ab':
        for x in (5, 10, 20, 30, 40, 50, 70):
            v = [100.0 * H[f'{sit}|{x}|{lv}']['political_failure_share'] for lv in ('N1', 'N2', 'N3', 'constant')]
            rows.append({'sit': sit, 'x': x, 'N1': v[0], 'N2': v[1], 'N3': v[2], 'constant': v[3], 'N1>N2>N3': v[0] > v[1] > v[2],
                         'full order N1>N2>N3>constant': v[0] > v[1] > v[2] > v[3], 'constant above N3': v[3] > v[2]})
    return pd.DataFrame(rows)


def lag_order(run) -> pd.DataFrame:
    c = run.arms[(run.arms.arm == 'council')]
    m = cell_mean(c.assign(lag=c.lag), ['fail_pct'], by=('sit', 'x', 'lag')).fail_pct.unstack('lag')
    m.columns = [f'lag {int(c_)}' for c_ in m.columns]
    m = m.reset_index()
    m['lag 3 - lag 0'] = m['lag 3'] - m['lag 0']
    m['weak order'] = (m['lag 0'] <= m['lag 1'] + 1e-9) & (m['lag 1'] <= m['lag 3'] + 1e-9)
    return m


def build(run) -> list[Table]:
    s = scored(run)
    tab = s.copy()
    tab['range'] = [f'{lo:g} to {hi:g}' if np.isfinite(lo) and np.isfinite(hi) else (f'under {hi:g}' if np.isfinite(hi) else f'over {lo:g}') for lo, hi in zip(tab.low, tab.high)]
    t1 = Table('q5_scored', 'The cell-level predictions re-scored from the stored files', 'headline.json grid cases (1, 2), arms.csv arms council, council_threshold, fund_cap_gdp, schedule_397 (4, 5, 7, 9, 10); '
               'ranges from results/292c-headline/run9-predictions.md', tab[['prediction', 'sit', 'x', 'measure', 'range', 'result', 'verdict']], {'x': '.0f', 'result': '.2f'},
               '"under" and "over" are against the range as written.')
    summ = s.groupby('prediction').verdict.value_counts().unstack(fill_value=0).reindex(columns=['hit', 'under', 'over'], fill_value=0).reset_index()
    summ['cells'] = summ[['hit', 'under', 'over']].sum(axis=1)
    t2 = Table('q5_summary', 'Hits and misses by prediction (cells scored here)', 'q5_scored', summ[['prediction', 'cells', 'hit', 'under', 'over']], {'prediction': '.0f'})
    o = order3(run)
    t3 = Table('q5_order3', 'Prediction 3: the levy order in breach share by cell (unreactive, %)', 'headline.json grid cases, political_failure_share', o,
               {'x': '.0f', 'N1': '.1f', 'N2': '.1f', 'N3': '.1f', 'constant': '.1f'})
    t4 = Table('q5_lag', 'Prediction 6: council breach by lag (N1, %)', 'arms.csv arm `council`, fail_pct, mean of three seeds', lag_order(run), {'x': '.0f', 'lag 0': '.2f', 'lag 1': '.2f', 'lag 3': '.2f', 'lag 3 - lag 0': '.2f'})
    return [t1, t2, t3, t4]
