"""421c: the receipts of the wealth delta tax as a product of factors (numpy only; results/421c-receipts-trace/run.py and tests/model/model_v3/test_receipts_trace.py use it).
From run_lines' year sums (each (T, P), billions or thousands of adults), over a window of years and all paths, a ratio of means:
    cash = N x (B / N) x (Wt / B) x (Wg / Wt) x (S / Wg) x (R / S) x (cash / R)
N payers at the start of the year (thousands of adults); B `wbase`, the start-of-year wealth of the lines at or above the threshold after growth; Wt `wtau`, that wealth weighted by the marginal rate at the new wealth; Wg `wgain`, the pre-tax gain
that rate applies to; Q `assessed`, the tax assessed on the declared gains before the routes settle it (positive assessments); X `tax`, what is paid in the year (positive settlements; Route D accrues, C pays in kind); S the in-life net tax (`tax` + `refund`); R the whole assessed net WDT (`tax` + `refund` + death_tax + heir + death_B + death_D); `cash` the receipts the fund is paid, revenue.revenue's `wdt_bn` (R less the pension-secured lien accrued,
plus the lien settled, 132c; equal to R where there is no lien). The factors are named payers, wealth_per_payer, rate_at_new_wealth, gain_per_rate_wealth, assessed_per_gain, paid_per_assessed, net_of_refunds, death_share and cash_share; their product is the cash receipts exactly (each is a ratio of the same window sums, the chain telescopes)."""
import numpy as np

FACTORS = ('payers', 'wealth_per_payer', 'rate_at_new_wealth', 'gain_per_rate_wealth', 'assessed_per_gain', 'paid_per_assessed', 'net_of_refunds', 'death_share', 'cash_share')


def window_mean(x, lo, hi):
    """Mean over years lo..hi (1-based, inclusive) and over paths of a (T, P) array."""
    return float(np.mean(np.asarray(x, float)[lo - 1:hi]))


def chain(run, lo, hi, cash):
    """{factor: value, 'receipts': cash receipts, 'assessed_net': R}: the nine factors of the window and the receipts they multiply to. `run` is run_lines' dict, `cash` (T, P) the fund's receipts in billions (`wdt_bn`)."""
    m = lambda x: window_mean(x, lo, hi)
    N, B, Wt, Wg = m(run['payers']), m(run['wbase']), m(run['wtau']), m(run['wgain'])
    Q, X = m(run['assessed']), m(run['tax'])
    S = m(np.asarray(run['tax'], float) + np.asarray(run['refund'], float))
    R = m(sum(np.asarray(run[k], float) for k in ('tax', 'refund', 'death_tax', 'heir', 'death_B', 'death_D')))
    f = dict(payers=N, wealth_per_payer=B / N, rate_at_new_wealth=Wt / B, gain_per_rate_wealth=Wg / Wt, assessed_per_gain=Q / Wg, paid_per_assessed=X / Q, net_of_refunds=S / X, death_share=R / S, cash_share=m(cash) / R)
    return dict(f, receipts=m(cash), assessed_net=R, gross_tax=X, refunds=m(run['refund']), assessed=Q, gain_rate_wealth=Wg)


def product(f):
    p = 1.0
    for k in FACTORS:
        p *= f[k]
    return p


def ratios(f1, f0):
    """Each factor of a cell over the same factor of its base, and the receipts ratio; `product` of the factor ratios equals the receipts ratio to rounding."""
    return {k: f1[k] / f0[k] for k in FACTORS + ('receipts', 'assessed_net')}
