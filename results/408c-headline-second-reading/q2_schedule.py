"""Question 2: why the schedule shape moved the breach far more than predicted (flat 0.1 at b x 20: +28 points; k_4 at a x 20: -35).

Reading, in three steps, every number from the stored run 9 files:
  1. the response itself (arm `schedule_397`), by pace;
  2. the self-carrying fund l* = (D - take) / (r - g) of the median path (the identity the guru's question names), against the stored fund distribution of
     the default schedule: where the distribution sits against l* sorts the 14 default cells into three regimes, and the shapes move breach most in the middle one;
  3. across the shape cells, breach as a function of the median year-100 fund over l*.
The shape cells store no fan (only L100 and Lmax medians) and no per-path outcome, so the paths where a shape acts are read at the reference point (`paths.csv`) only.
"""
from __future__ import annotations

import numpy as np
import pandas as pd

from common import SITS, XS, Table, cell_mean

G = 0.015704        # real GDP growth a year, model-specs/pace.md ("1.5704% a year real in the model, both situations")
NINE = 30.958       # the nine taxes, % of GDP (the rebased pack)
WIN = (91, 110)     # the window around year 100, as the arm rows' L100


def response(run) -> Table:
    s = run.arms[run.arms.arm == 'schedule_397']
    m = cell_mean(s, ['fail_pct', 'L100_p50', 'first_breach_med', 'six_p50', 'nine_p50', 'nine_never_pct'], by=('sit', 'x', 'shape')).reset_index()
    base = m[m['shape'] == 'default'].set_index(['sit', 'x']).fail_pct
    m['vs default, points'] = [r.fail_pct - base[(r.sit, r.x)] for r in m.itertuples()]
    order = ['default', 'k_4', 'k_2', 'k_0.5', 'end_75k', 'end_300k', 'flat_0.1', 'flat_0.1_end_75k', 'flat_0.1_end_300k']
    m['o'] = m['shape'].map({k: i for i, k in enumerate(order)})
    m = m.sort_values(['sit', 'x', 'o']).drop(columns='o')
    m = m.rename(columns={'fail_pct': 'breach %', 'L100_p50': 'median L y100, % GDP', 'first_breach_med': 'first breach, median year',
                          'six_p50': 'six p50', 'nine_p50': 'nine p50', 'nine_never_pct': 'nine never %'})
    f = {'x': '.0f', 'breach %': '.1f', 'vs default, points': '+.1f', 'median L y100, % GDP': '.0f', 'first breach, median year': '.0f',
         'six p50': '.0f', 'nine p50': lambda v: '>300' if v >= 300.5 else f'{v:.0f}', 'nine never %': '.1f'}
    return Table('q2_response', 'The schedule shapes (arm 397c, unreactive, N1): breach and the fund at year 100, three seeds of 1,000 paths a cell', 'arms.csv, arm `schedule_397`; '
                 'columns fail_pct, L100_p50, first_breach_med, six_p50, nine_p50, nine_never_pct; mean of the three seeds', m, f,
                 'Prediction 10 (guru, 2026-12-13): flat 0.1 against as built moves breach under 3 points in b and 3 to 10 in a.')


def _window(frame, lo, hi):
    return frame.loc[lo:hi]


def regimes(run) -> Table:
    rows = []
    sched = run.arms[run.arms.arm == 'schedule_397']
    spread = sched.groupby(['sit', 'x', 'shape']).fail_pct.mean().groupby(['sit', 'x']).agg(['min', 'max'])
    for sit in SITS:
        for x in XS:
            fan = run.fan[(run.fan.situation == sit) & (run.fan.x == x) & (run.fan.levy == 'N1')]
            met = lambda k: fan[fan.metric == k].set_index('year')
            fund, share, take = met('fund_pct_gdp'), met('nine_share'), met('net_wdt_pct_gdp')
            fl = run.flows[(run.flows.situation == sit) & (run.flows.x == x) & (run.flows.levy == 'N1')].pivot(index='year', columns='flow', values='mean_pct_gdp')
            lo, hi = WIN
            prev = (fl.closing_stock.shift(1) / (1 + G)).loc[lo:hi]
            r = fl.returns.loc[lo:hi].sum() / prev.sum()
            D = float((_window(share.p50, lo, hi) * NINE).mean())
            T = float(_window(take.p50, lo, hi).mean())
            lstar = (D - T) / (r - G) if D > T else np.nan
            p10, p50, p90 = (float(_window(fund[c], lo, hi).mean()) for c in ('p10', 'p50', 'p90'))
            breach = 100.0 * run.case(sit, x)['political_failure_share']
            if np.isnan(lstar):
                reg = 'take covers D'
            elif p10 > lstar:
                reg = '1: p10 above l*'
            elif p50 > lstar:
                reg = '2: l* between p10 and p50'
            else:
                reg = '3: p50 below l*'
            row = dict(sit=sit, x=x, D=D, take=T, r=r, lstar=lstar, p10=p10, p50=p50, p90=p90, regime=reg, breach=breach)
            if (sit, x) in spread.index:
                row['shape spread, points'] = float(spread.loc[(sit, x), 'max'] - spread.loc[(sit, x), 'min'])
            rows.append(row)
    d = pd.DataFrame(rows).rename(columns={'D': 'D, median path', 'take': 'take, median path', 'r': 'fund return r', 'lstar': 'l*', 'p10': 'fund p10', 'p50': 'fund p50',
                                           'p90': 'fund p90', 'breach': 'breach %'})
    f = {'x': '.0f', 'D, median path': '.1f', 'take, median path': '.1f', 'fund return r': '.4f', 'l*': '.0f', 'fund p10': '.0f', 'fund p50': '.0f', 'fund p90': '.0f',
         'breach %': '.1f', 'shape spread, points': '.1f'}
    return Table('q2_regimes', 'The default schedule: where the fund sits against the self-carrying level l* (years 91 to 110, N1, unreactive)',
                 'fan.csv (metrics fund_pct_gdp p10/p50/p90, nine_share p50, net_wdt_pct_gdp p50), flows.csv (returns, closing_stock; r = sum of returns over sum of the previous stock '
                 'in the same GDP units), headline.json grid (political_failure_share), arms.csv arm `schedule_397` (spread = highest minus lowest breach over the nine shapes)',
                 d, f, 'l* = (D - take) / (r - g), D = nine_share p50 x 30.958, g = 1.5704%; fund and l* in % of GDP. A median-path identity from medians of separate series: it places the '
                 'fund against l*, it does not predict a path. "take covers D": D does not exceed the take, l* is not defined.')


def curve(run) -> tuple[Table, float]:
    reg = regimes(run).df
    lstar = reg.set_index(['sit', 'x'])['l*']
    s = run.arms[run.arms.arm == 'schedule_397']
    m = cell_mean(s, ['fail_pct', 'L100_p50'], by=('sit', 'x', 'shape')).reset_index()
    cells = run.schedule_cells()
    cells = cells[(cells.kind == 'asbuilt') & (cells.x == 10)].set_index(['situation', 'shape'])
    m['l* (default)'] = [lstar[(r.sit, r.x)] for r in m.itertuples()]
    m['L100 / l*'] = m.L100_p50 / m['l* (default)']
    m['M2, 397c (x 10)'] = [cells.M2.get((r.sit, r.shape), np.nan) if r.x == 10 else np.nan for r in m.itertuples()]
    m = m.sort_values('L100 / l*').reset_index(drop=True)
    rho = float(m['L100 / l*'].rank().corr(m.fail_pct.rank()))
    m = m.rename(columns={'fail_pct': 'breach %', 'L100_p50': 'median L y100'})
    f = {'x': '.0f', 'breach %': '.1f', 'median L y100': '.0f', 'l* (default)': '.0f', 'L100 / l*': '.2f', 'M2, 397c (x 10)': '.2f'}
    t = Table('q2_curve', f'Breach against the median year-100 fund over l*, the {len(m)} shape cells (nine shapes where run in a situation and pace)',
              'arms.csv arm `schedule_397` (fail_pct, L100_p50); l* of the default schedule from q2_regimes; M2 from results/397c-schedule-authority/cells.csv (397c, run 8 settings, x 10, as built; '
              'a dash where 397c did not run the shape)', m, f,
              f'Spearman rank correlation of breach with L100 / l*: {rho:.3f} ({len(m)} cells). l* uses the default schedule\'s take; a shape changes the take, so the ratio is a placement, not an exact test.')
    return t, rho


def runway_reference(run) -> Table:
    p = run.paths
    bins = [0, 5, 10, 20, 30, 50, 100, 500, 998, 1001]
    labels = ['under 5', '5 to 10', '10 to 20', '20 to 30', '30 to 50', '50 to 100', '100 to 500', '500 to 998', 'no structural gap (999)']
    rows = []
    for sit in SITS:
        d = p[p.situation == sit]
        cut = pd.cut(d.lowest_runway_from_year_50, bins, right=False, labels=labels)
        vc = cut.value_counts().reindex(labels)
        for lab in labels:
            br = int(((cut == lab) & (d.first_breach_year > 0)).sum())
            rows.append({'sit': sit, 'lowest runway from year 50 (years)': lab, 'paths': int(vc[lab]), 'share of paths %': 100.0 * vc[lab] / len(d), 'of which in breach': br})
    d = pd.DataFrame(rows)
    return Table('q2_runway_reference', 'Where the paths sit at the reference point (x 10, N1, unreactive, default schedule, 10,000 paths a situation): the lowest runway from year 50',
                 'paths.csv, columns lowest_runway_from_year_50 and first_breach_year', d, {'paths': '.0f', 'share of paths %': '.2f', 'of which in breach': '.0f'},
                 'Runway is years the long reserve covers the gap; 999 marks no structural gap.')


def build(run) -> list[Table]:
    c, _ = curve(run)
    return [response(run), regimes(run), c, runway_reference(run)]
