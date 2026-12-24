"""Question 1: which cells drive the council's remaining slowness (the nine, the six), and in which decade do failures start.

Stored per-path outputs exist only for the unreactive reference point (`paths.csv`, x 10, N1); the council cells are stored as quantiles and
shares (`arms.csv`, three seeds of 1,000 paths), so "which paths" is answered as far as a quantile and a share can: the fastest decile, the
median, the share that never completes. Nothing here identifies a council path.
"""
from __future__ import annotations

import math

import numpy as np
import pandas as pd

from common import SITS, XS, Table, council, decade_of, cell_mean

BREACH = 0.01       # % of GDP, the run's breach threshold (headline.json axes.breach_threshold_pct_gdp)


def _t(v):          # 301 is the run's marker for "not by year 300"
    return '>300' if v >= 300.5 else f'{v:.0f}'


def cells(run) -> Table:
    c = council(run.arms)
    u = run.arms[run.arms.arm == 'unreactive_pair']
    cols = ['six_p10', 'six_p50', 'six_p90', 'six_never_pct', 'nine_p10', 'nine_p50', 'nine_p90', 'nine_never_pct', 'fail_pct']
    m = cell_mean(c, cols)
    mu = cell_mean(u, ['six_p50', 'nine_p50', 'nine_never_pct', 'fail_pct'])
    d = m.join(mu, rsuffix='_unreactive').reset_index()
    d['pace_only_phase2'] = 100.0 / d.x
    d['nine_p10_minus_six_p10'] = d.nine_p10 - d.six_p10
    out = d[['sit', 'x', 'six_p10', 'six_p50', 'six_p90', 'six_never_pct', 'nine_p10', 'nine_p50', 'nine_p90', 'nine_never_pct',
             'nine_p50_unreactive', 'nine_never_pct_unreactive', 'nine_p10_minus_six_p10', 'pace_only_phase2', 'fail_pct', 'fail_pct_unreactive']]
    out = out.rename(columns={'six_never_pct': 'six never %', 'nine_never_pct': 'nine never %', 'nine_p50_unreactive': 'nine p50 unreact.',
                              'nine_never_pct_unreactive': 'nine never % unreact.', 'nine_p10_minus_six_p10': 'nine p10 - six p10',
                              'pace_only_phase2': '100/x', 'fail_pct': 'breach %', 'fail_pct_unreactive': 'breach % unreact.'})
    f = {c_: _t for c_ in ('six_p10', 'six_p50', 'six_p90', 'nine_p10', 'nine_p50', 'nine_p90', 'nine p50 unreact.')}
    f.update({'x': '.0f', 'six never %': '.2f', 'nine never %': '.1f', 'nine never % unreact.': '.1f', 'nine p10 - six p10': '.0f', '100/x': '.1f',
              'breach %': '.2f', 'breach % unreact.': '.1f'})
    return Table('q1_council_cells', 'Council (lag 1, N1) by cell: years to the six and the nine, calendar years from launch, next to the unreactive cell on the same paths',
                 'arms.csv, arm `council` lag 1 and arm `unreactive_pair`; mean of the three seeds; columns six_*, nine_*, fail_pct',
                 out, f, '">300" is the run\'s 301 marker: not by year 300. "100/x" is the years phase two (the three large taxes, open together) needs at pace alone.')


def behaviour(run) -> Table:
    c = council(run.arms)
    cols = ['top_share_pct', 'zero_share_pct', 'neg_share_pct', 'changes_mean', 'any_reversal_pct', 'reinstated_gdp_years_pct',
            'rev_settled_by300_pct', 'phi_six_mean_y100', 'phi_nine_mean_y100', 'phi_nine_mean_end']
    d = cell_mean(c, cols).reset_index()
    d = d.rename(columns={'top_share_pct': 'years at full pace %', 'zero_share_pct': 'years held %', 'neg_share_pct': 'years reinstating %',
                          'changes_mean': 'level changes', 'any_reversal_pct': 'paths that reinstate %', 'reinstated_gdp_years_pct': 'reinstated, % GDP-years',
                          'rev_settled_by300_pct': 'reinstaters settled by y300 %', 'phi_six_mean_y100': 'six replaced, mean y100',
                          'phi_nine_mean_y100': 'nine replaced, mean y100', 'phi_nine_mean_end': 'nine replaced, mean y300'})
    f = {c_: '.1f' for c_ in d.columns if c_ not in ('sit', 'x')}
    f.update({'x': '.0f', 'level changes': '.1f', 'six replaced, mean y100': '.2f', 'nine replaced, mean y100': '.2f', 'nine replaced, mean y300': '.2f'})
    return Table('q1_council_behaviour', 'What the council does with its years (lag 1, N1; started years only for the three shares)',
                 'arms.csv, arm `council` lag 1; mean of the three seeds; columns top_share_pct, zero_share_pct, neg_share_pct, changes_mean, any_reversal_pct, '
                 'reinstated_gdp_years_pct, rev_settled_by300_pct, phi_*_mean_*', d, f,
                 'phi is the share of the group\'s receipts replaced (1 = fully replaced). "Reinstaters settled" is the share of paths that reinstated at least once and then rest at one level to the end.')


def failure_start_unreactive(run) -> Table:
    rows = []
    sf = run.shortfall[run.shortfall.series == 'shortfall, % of GDP a year']
    for sit in SITS:
        for x in XS:
            case = run.case(sit, x)
            fb = case['severity']['shortfall']['first_breach_year']
            s = sf[(sf.situation == sit) & (sf.x == x) & (sf.levy == 'N1')].sort_values('year')
            row = {'sit': sit, 'x': x, 'breach %': 100.0 * case['political_failure_share']}
            for q, col in (('5% of paths', 'p95'), ('25%', 'p75'), ('50%', 'p50')):
                hit = s[s[col] > BREACH]
                row[f'first year {q} in breach at once'] = int(hit.year.iloc[0]) if len(hit) else np.nan
            row['first breach year, p10 of all paths'] = fb['p10'] if fb['p10'] < fb['horizon'] else np.nan
            row['first breach year, median of all paths'] = fb['p50'] if fb['p50'] < fb['horizon'] else np.nan
            rows.append(row)
    d = pd.DataFrame(rows)
    f = {'x': '.0f', 'breach %': '.1f'}
    for c_ in d.columns[3:]:
        f[c_] = lambda v: f'{v:.0f}'
    return Table('q1_failure_start_unreactive', 'Unreactive cells (N1): when failure starts',
                 'shortfall_fan.csv (series "shortfall, % of GDP a year", percentiles p50, p75, p95 across paths, breach above 0.01% of GDP) and headline.json grid cases '
                 '(political_failure_share, severity.shortfall.first_breach_year)',
                 d, f, 'A year is the first in which the stated share of paths is in breach in the same year. The two first-breach columns read all paths of the case, '
                 'a path that never breaches counted at year 300; a dash means that percentile is the horizon.')


def failure_start_reference(run) -> Table:
    p = run.paths
    rows = []
    for sit in SITS:
        d = p[p.situation == sit]
        br = d[d.first_breach_year > 0]
        dec = ((br.first_breach_year - 1) // 10) * 10 + 1
        vc = dec.value_counts().sort_index()
        for lo, n in vc.items():
            rows.append({'sit': sit, 'decade': f'{lo}-{lo + 9}', 'paths first breaching': int(n), 'share of all paths %': 100.0 * n / len(d),
                         'share of breaching paths %': 100.0 * n / len(br)})
    d = pd.DataFrame(rows)
    return Table('q1_failure_start_reference', 'Reference point (x 10, N1, unreactive, 10,000 paths a situation): the decade of first breach',
                 'paths.csv, column first_breach_year', d, {'paths first breaching': '.0f', 'share of all paths %': '.2f', 'share of breaching paths %': '.1f'})


def failure_council(run) -> Table:
    c = council(run.arms)
    rows = []
    for (sit, x), g in c.groupby(['sit', 'x']):
        n = (g.fail_pct * g.paths / 100.0).round().astype(int)
        for _, r in g.sort_values('seed').iterrows():
            k = int(round(r.fail_pct * r.paths / 100.0))
            rows.append({'sit': sit, 'x': x, 'seed': int(r.seed), 'paths in breach (of 1,000)': k,
                         'first-breach year, median of those': r.first_breach_med if k else np.nan, 'decade': decade_of(r.first_breach_med) if k else '-'})
    d = pd.DataFrame(rows)
    d = d[d['paths in breach (of 1,000)'] > 0]
    return Table('q1_failure_council', 'Council (lag 1, N1): the paths that still breach, by seed', 'arms.csv, arm `council` lag 1; columns fail_pct, paths, first_breach_med, seed',
                 d, {'x': '.0f', 'first-breach year, median of those': '.0f'},
                 'A cell not listed has no breaching path in any seed. Seeds draw the same paths at every x (common random numbers), so a one-path cell with the same year at several x is, '
                 'by this file alone, consistent with one path but not proof of it.')


def build(run) -> list[Table]:
    return [cells(run), behaviour(run), failure_start_unreactive(run), failure_start_reference(run), failure_council(run)]
