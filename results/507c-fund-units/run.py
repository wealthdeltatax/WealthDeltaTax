"""507c S3: fund units on the two centrals. ANALYSIS ONLY. The recommended policy under `assessment_rule area` (505c's cells): refunds as today, 499c's units with no fund ledger, and units with `fund_units` over the loan's size, the A and B unit share
and the holders' behaviour; 3 seeds of 1,000 paths. `lien_refunds` is on in every units cell (author, 507c). Each row adds the fund's side: outside units' share, the price, the claim, money and unit receipts, redemptions paid and deferred.
  NPY_DISABLE_CPU_FEATURES=X86_V4 python -I results/507c-fund-units/run.py --groups 10 --group K --workers 1 --fresh --out out      (--plan; --paths, --horizon, --only: smoke)"""
import importlib.util
import sys
from dataclasses import replace
from pathlib import Path

HERE = Path(__file__).parent
spec = importlib.util.spec_from_file_location('s505', HERE.parent / '505c-area-rule' / 'run.py')
S = importlib.util.module_from_spec(spec)
sys.modules['s505'] = S
spec.loader.exec_module(S)
C, E = S.C, S.E

LOAN = dict(loan_gdp=5, loan_years=20, loan_rate_pct=1.5)
UNITS = dict(refund_form='units', refund_unit_share=0.5, refund_start='low', lien_refunds='on')
FUND = dict(UNITS, fund_units=LOAN)
hold = lambda **k: dict(FUND, unit_holders=k)
FORMS = {
    'today': {},
    'no-ledger': UNITS,
    'base': FUND,                                                    # bills paid in units first, never redeemed
    'loan2': dict(FUND, fund_units=dict(LOAN, loan_gdp=2)),
    'loan20': dict(FUND, fund_units=dict(LOAN, loan_gdp=20)),
    'loan50': dict(FUND, fund_units=dict(LOAN, loan_gdp=50)),
    'share0': dict(FUND, refund_unit_share=0.0),
    'share1': dict(FUND, refund_unit_share=1.0),
    'bills-half': hold(bill_share=0.5),
    'redeem-part-v0': hold(redeem_share=0.25, crash_share=0.25),
    'redeem-part-v5': hold(redeem_share=0.25, crash_share=0.25, vesting_years=5),
    'redeem-part-v10': hold(redeem_share=0.25, crash_share=0.25, vesting_years=10),
    'redeem-all-v5': hold(redeem_share=1.0, crash_share=1.0, vesting_years=5),
    'redeem-crash-v5': hold(redeem_share=0.1, crash_share=1.0, vesting_years=5),
    'all-units-redeem-crash': dict(hold(redeem_share=0.1, crash_share=1.0, vesting_years=5), refund_unit_share=1.0),
}
YEARS = (10, 30, 60, 100, 200, 300)
ENGINE_LEVERS, ENGINE_SETUP, ENGINE_WORK = S.LEVERS, S.SETUP, E.work


def cells():
    have = {c['cell']: c for c in C.cells()}
    return [dict(have[f'{S.T.POLICY}|{s}'], cell=f'{f}|{s}', seeds=list(E.SEEDS), refunds=f) for s in S.CENTRALS for f in FORMS]


def design_levers(c):
    lv = ENGINE_LEVERS(c)
    lv['assessment_rule'] = 'area'
    lv.update(FORMS[c['refunds']])
    return lv


def setup(*a, **k):
    R = ENGINE_SETUP(*a, **k)
    from model_v3.core import units as un                                             # on the path once the engine has loaded the model
    from model_v3.runner import switches as sw
    inner = R.hl.cs.ct.core

    def core(ctx, *x, **y):
        lv = E.ENV['NOW']['lv'] or {}
        more = {}
        if lv.get('refund_form') == 'units':
            more = dict(settle={**(ctx.settle or {}), **sw.settlement(lv)}, funits=un.setting(lv))
        return inner(replace(ctx, area=True, **more), *x, **y)
    R.hl.cs.ct.core = core
    return R


def work(item):
    i, row, series, err = ENGINE_WORK(item)
    if err:
        return i, row, series, err
    import numpy as np
    raw = E.ENV['got']['raw']
    run, f = raw.run, raw.r['fund']
    gdp = np.asarray(raw.r['gdp'], float)
    T = len(gdp)
    ledger = 'units_value' in f
    assert ledger == ('fund_units' in FORMS[item[1]['refunds']]), 'the cell has the wrong ledger'
    if not ledger:
        return i, row, series, err
    n = f['units_outside']
    pct = lambda x: 100.0 * np.asarray(x, float)[:T] / gdp
    cols = dict(share_out=n, claim_gdp=pct(f['units_value']), long_gdp=pct(f['L']), issued_gdp=pct(run['unit_issued']), paid_gdp=pct(run['unit_paid']),
                redeemed_gdp=pct(f['units_redeem_paid']), deferred_gdp=pct(f['units_redeem_deferred']), money_gdp=pct(np.asarray(run['tax'], float)))
    for y in YEARS:
        if y <= T:
            for k, x in cols.items():
                row[f'{k}_y{y}_p50'], row[f'{k}_y{y}_p95'] = round(float(np.median(x[y - 1])), 4), round(float(np.percentile(x[y - 1], 95)), 4)
    peak = n.max(axis=0)
    row.update(state_share_low_p50=round(float(1 - np.median(peak)), 4), state_share_low_p95=round(float(1 - np.percentile(peak, 95)), 4),
               paths_out_of_units_pct=round(float(100 * (f['units_out_year'] > 0).mean()), 3), paths_no_price_pct=round(float(100 * f['units_no_price'].any(axis=0).mean()), 3),
               paths_deferred_pct=round(float(100 * (f['units_redeem_deferred'] > 1e-9).any(axis=0).mean()), 3), loan_gdp_cost_y1=round(float(np.median(pct(np.repeat(f['loan_cost'][:, None], n.shape[1], 1))[0])), 4))
    return i, row, series, err


E.design_levers, E.setup, E.work = design_levers, setup, work

if __name__ == '__main__':
    C.M.selftest()
    E.main('507c', cells(), E.args_parser().parse_args(), lambda j: 160.0)
