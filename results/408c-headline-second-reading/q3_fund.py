"""Question 3: how much of the fund's growth is the return on the fund itself, by decade, years 21 to 300.

`flows.csv` holds the mean over paths of each flow as % of GDP, for the 56 grid cases (unreactive, 10,000 paths of the reference point are not used; each case is three seeds
of 1,000). The fund's stock identity closes on those means (checked below to the stored precision):
    stock_t = stock_{t-1} / (1 + g) + receipts + returns - replacement_paid - refunds_paid_by_fund - carried_refunds_paid - costs_paid + government_grant
              - rebate - cap_cut - release,     g = 1.5704% a year (real GDP growth of the model).
The decade figures are sums of annual means. `receipts` has a 3-year pulse (years 3, 6, 9, ...), so a decade holds 3 or 4 pulse years; a 30-year window holds 10.
"""
from __future__ import annotations

import numpy as np
import pandas as pd

from common import SITS, XS, Table

G = 0.015704
IN_OUT = ['replacement_paid', 'refunds_paid_by_fund', 'carried_refunds_paid', 'costs_paid', 'rebate', 'cap_cut', 'release']   # paid out of the fund


def case_frame(run, sit, x, levy='N1') -> pd.DataFrame:
    d = run.flows[(run.flows.situation == sit) & (run.flows.x == x) & (run.flows.levy == levy)].pivot(index='year', columns='flow', values='mean_pct_gdp').sort_index()
    out = d[IN_OUT].sum(axis=1) - d.government_grant
    d = d.assign(other_out=out - d.replacement_paid, dilution=G / (1 + G) * d.closing_stock.shift(1).fillna(0.0))
    d['net'] = d.receipts + d.returns - out
    d['stock_pred'] = d.closing_stock.shift(1) / (1 + G) + d.net
    return d


def identity_gap(run) -> tuple[float, float]:
    """The largest relative gap between the stored closing stock and the stock the identity gives over all 56 cases: years 2 to 300, and years 100 to 300."""
    worst, late = 0.0, 0.0
    for sit in SITS:
        for x in XS:
            for levy in ('N1', 'N2', 'N3', 'constant'):
                d = case_frame(run, sit, x, levy).iloc[1:]
                g = (d.closing_stock - d.stock_pred).abs() / d.closing_stock.abs().clip(lower=1e-9)
                worst, late = max(worst, float(g.max())), max(late, float(g.loc[100:].max()))
    return worst, late


def decades(run, sit, x, width=10) -> pd.DataFrame:
    d = case_frame(run, sit, x)
    d = d.loc[21:300].copy()
    d['blk'] = (d.index - 21) // width
    g = d.groupby('blk')
    out = pd.DataFrame({'from': 21 + g.size().index * width, 'take': g.receipts.mean(), 'return': g.returns.mean(), 'dilution': g.dilution.mean(), 'replacement': g.replacement_paid.mean(),
                        'other out': g.other_out.mean(), 'stock end': g.closing_stock.last()})
    out['to'] = out['from'] + width - 1
    out['return share of gross additions %'] = 100.0 * out['return'] / (out['return'] + out['take'])
    ownnet = out['return'] - out['dilution']
    out['own net return share %'] = 100.0 * ownnet / (ownnet + out['take'])
    out['return / take'] = out['return'] / out['take']
    return out.reset_index(drop=True)


def share_table(run, sit) -> Table:
    bands = [(21, 30), (31, 40), (41, 50), (51, 60), (61, 70), (71, 80), (81, 90), (91, 100), (101, 150), (151, 200), (201, 250), (251, 300)]
    cols = {}
    for x in XS:
        d = case_frame(run, sit, x)
        col = []
        for lo, hi in bands:
            w = d.loc[lo:hi]
            col.append(100.0 * w.returns.sum() / (w.returns.sum() + w.receipts.sum()))
        cols[f'x {x}'] = col
    t = pd.DataFrame(cols, index=[f'{lo}-{hi}' for lo, hi in bands])
    t.index.name = 'years'
    return Table(f'q3_return_share_{sit}', f'Situation {sit} (N1, unreactive): the fund\'s return as a share of its gross additions (return + take), %, by decade to year 100 and by 50 years after',
                 'flows.csv, flows `returns` and `receipts`, mean of the three seeds; share = sum of returns / (sum of returns + sum of receipts) over the years of the band', t.reset_index(),
                 {c: '.1f' for c in t.columns}, 'The take is `receipts`, the wealth-tax and levy receipts into the fund; the return is `returns`. Bands after year 100 are 50 years wide.')


def crossover(run) -> Table:
    rows = []
    for sit in SITS:
        for x in XS:
            d = case_frame(run, sit, x).loc[21:300]
            ratio = d.returns / d.receipts
            above = ratio > 1.0
            dec = decades(run, sit, x)
            dec_above = dec['return / take'] > 1.0
            tail = dec_above[::-1].cumprod()[::-1].astype(bool)               # True from the first decade after which every later decade is above
            first_dec = int(dec['from'][tail].iloc[0]) if tail.any() else np.nan
            rows.append({'sit': sit, 'x': x, 'years 21-300 with return > take, %': 100.0 * above.mean(), 'decades with return > take, of 28': int(dec_above.sum()),
                         'return > take in every decade from year': first_dec, 'lowest decade return / take': float(dec['return / take'].min()),
                         'at decade': int(dec['from'][dec['return / take'].idxmin()])})
    d = pd.DataFrame(rows)
    return Table('q3_crossover', 'Years 21 to 300 (N1, unreactive): where the fund\'s return exceeds the take', 'flows.csv, flows `returns` and `receipts`; years and decades 21 to 300',
                 d, {'x': '.0f', 'years 21-300 with return > take, %': '.1f', 'decades with return > take, of 28': '.0f', 'return > take in every decade from year': '.0f',
                     'lowest decade return / take': '.2f', 'at decade': '.0f'}, 'A year with a receipts pulse (every third) can sit above the return in a year-by-year count; the decade columns smooth that.')


def accounts(run, sit, x) -> Table:
    wide = []
    d = decades(run, sit, x)
    bands = list(range(0, 8)) + [8, 9, 10, 11]
    rows = []
    for lo, hi in [(21, 30), (31, 40), (41, 50), (51, 60), (61, 70), (71, 80), (81, 90), (91, 100), (101, 150), (151, 200), (201, 250), (251, 300)]:
        c = case_frame(run, sit, x)
        w = c.loc[lo:hi]
        before = c.closing_stock.loc[lo - 1]
        rows.append({'years': f'{lo}-{hi}', 'take': w.receipts.mean(), 'return': w.returns.mean(), 'dilution': w.dilution.mean(), 'replacement paid': w.replacement_paid.mean(),
                     'other out': w.other_out.mean(), 'stock at start': before, 'stock at end': c.closing_stock.loc[hi],
                     'stock change': c.closing_stock.loc[hi] - before,
                     'own net return, % of own net return + take': 100.0 * (w.returns.sum() - w.dilution.sum()) / (w.returns.sum() - w.dilution.sum() + w.receipts.sum())})
    t = pd.DataFrame(rows)
    f = {c_: '.1f' for c_ in t.columns if c_ != 'years'}
    f.update({'stock at start': '.0f', 'stock at end': '.0f', 'stock change': '.0f'})
    return Table(f'q3_accounts_{sit}_x{x}', f'The fund\'s account, situation {sit}, x {x} (N1, unreactive): mean annual flows in % of GDP, stocks in % of GDP',
                 'flows.csv, flows receipts, returns, replacement_paid, refunds_paid_by_fund, carried_refunds_paid, costs_paid, government_grant, rebate, cap_cut, release, closing_stock', t, f,
                 'dilution = g/(1+g) x the previous stock (what GDP growth takes from the ratio). Mean over paths: the stock mean is carried by the few paths where the fund compounds.')


def build(run) -> list[Table]:
    gap, late = identity_gap(run)
    out = [share_table(run, 'a'), share_table(run, 'b'), crossover(run), accounts(run, 'a', 30), accounts(run, 'a', 10)]
    out[0].note += f' The stock identity closes to {gap:.1e} at worst (year 20, x 70) and {late:.1e} from year 100 on (relative gap, all 56 cases).'
    return out
