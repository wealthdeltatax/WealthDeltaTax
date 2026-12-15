"""421c: the receipts of the wealth delta tax as a product of factors (numpy only; results/receipts-trace/run.py and tests/model/model_v3/test_receipts_trace.py use it).
From run_lines' year sums (each (T, P), billions or thousands of adults), over a window of years and all paths, a ratio of means:
    cash = N x (B / N) x (Wt / B) x (Wg / Wt) x (S / Wg) x (R / S) x (cash / R)
N payers at the start of the year (thousands of adults); B `wbase`, the start-of-year wealth of the lines at or above the threshold after growth; Wt `wtau`, that wealth weighted by the marginal rate at the new wealth; Wg `wgain`, the pre-tax gain
that rate applies to; S the in-life net tax (`tax` + `refund`); R the whole assessed net WDT (`tax` + `refund` + death_tax + heir + death_B + death_D); `cash` the receipts the fund is paid, revenue.revenue's `wdt_bn` (R less the pension-secured lien accrued,
plus the lien settled, 132c; equal to R where there is no lien). The factors are named payers, wealth_per_payer, rate_at_new_wealth, gain_per_rate_wealth, realised_per_gain, death_share and cash_share; their product is the cash receipts exactly (each is a ratio of the same window sums, the chain telescopes)."""
import numpy as np

FACTORS = ('payers', 'wealth_per_payer', 'rate_at_new_wealth', 'gain_per_rate_wealth', 'realised_per_gain', 'death_share', 'cash_share')


def window_mean(x, lo, hi):
    """Mean over years lo..hi (1-based, inclusive) and over paths of a (T, P) array."""
    return float(np.mean(np.asarray(x, float)[lo - 1:hi]))


def chain(run, lo, hi, cash):
    """{factor: value, 'receipts': cash receipts, 'assessed': R}: the seven factors of the window and the receipts they multiply to. `run` is run_lines' dict, `cash` (T, P) the fund's receipts in billions (`wdt_bn`)."""
    m = lambda x: window_mean(x, lo, hi)
    N, B, Wt, Wg = m(run['payers']), m(run['wbase']), m(run['wtau']), m(run['wgain'])
    S = m(np.asarray(run['tax'], float) + np.asarray(run['refund'], float))
    R = m(sum(np.asarray(run[k], float) for k in ('tax', 'refund', 'death_tax', 'heir', 'death_B', 'death_D')))
    f = dict(payers=N, wealth_per_payer=B / N, rate_at_new_wealth=Wt / B, gain_per_rate_wealth=Wg / Wt, realised_per_gain=S / Wg, death_share=R / S, cash_share=m(cash) / R)
    return dict(f, receipts=m(cash), assessed=R)


def product(f):
    p = 1.0
    for k in FACTORS:
        p *= f[k]
    return p


def ratios(f1, f0):
    """Each factor of a cell over the same factor of its base, and the receipts ratio; `product` of the factor ratios equals the receipts ratio to rounding."""
    return {k: f1[k] / f0[k] for k in FACTORS + ('receipts', 'assessed')}
