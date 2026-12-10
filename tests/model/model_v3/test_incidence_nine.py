"""Brief 354c: the lever `incidence_scope`. `six` (default) is the model as before, byte for byte; `nine` adds income tax, NICs and VAT to the non-payer saving (M4a to M4c, DH1c) from the year the replacement rule
has replaced each, spread by the lever `incidence`; the data status of each tax's shares is labelled."""
import json
from dataclasses import replace

import numpy as np
import pytest

from model_v3.core import burden as bd, pack as pk, returns as rt
from model_v3.runner import fund_switches as fs, runner as R
from test_runner import ROOT, SPEC, ctx, lv, out, tier1  # noqa: F401  (the fixtures)

P2 = ('income_tax', 'nics', 'vat')


def test_the_lever_defaults_to_six_takes_nine_and_refuses_anything_else(lv):
    assert R.incidence_scope({}) == 'six' == R.incidence_scope(lv) and lv['incidence_scope'] == 'six' and R.incidence_scope({'incidence_scope': 'nine'}) == 'nine'
    for bad in ('three', 9, None, True):
        with pytest.raises(R.RunnerError, match='incidence_scope'):
            R.incidence_scope({'incidence_scope': bad})


def test_m4_by_hand_the_three_join_from_their_retirement_year():
    inc = np.zeros((9, 10)); inc[[0, 6, 7, 8], 0] = 10.0, 100.0, 200.0, 300.0             # one of the six, then the three, pounds per household in decile 1 only
    years = np.array([[3, 0, 0, 0, 0, 0, 5, 0, 8], [3, 0, 0, 0, 0, 0, 0, 0, 0]])                    # path 0: the six's first tax in year 3, income tax 5, VAT 8; path 1: only the first
    at = np.array([6, 6])
    nine, six = bd.m4(years, at, inc, np.full(10, 1000.0), np.full(10, 2000.0)), bd.m4(years[:, :6], at, inc[:6], np.full(10, 1000.0), np.full(10, 2000.0))
    assert np.allclose(nine['saving_gbp'][:, 0], [10 + 100, 10]) and np.allclose(six['saving_gbp'][:, 0], [10, 10])    # VAT (year 8) is not yet in at year 6; income tax (year 5) is
    assert np.allclose(nine['M4a']['D1'], [11.0, 1.0]) and np.allclose(nine['M4b']['D1'], [5.5, 0.5])
    assert np.allclose(nine['saving_gbp'][:, 1:], 0.0)


def test_the_status_labels_say_where_each_taxs_shares_come_from(ctx):
    parts, payers = ctx.mp['parts'], ctx.mp['payer_taxes']
    order = list(ctx.rec) + list(P2)
    et, pr = bd.incidence_status(ctx.pack, order, parts, payers, 'etb'), bd.incidence_status(ctx.pack, order, parts, payers, 'proportional')
    assert all(et[k] == 'published decile shares' and pr[k] == 'fallback: gross income' for k in P2)
    assert et['cgt'] == pr['cgt'] == et['iht'] == 'payers' and et['council_tax'] == pr['council_tax'] == 'published top decile and bottom five'
    assert et['corporation_tax'] == 'fallback: gross income'


def test_the_nine_incidence_keeps_each_taxs_total_and_etb_moves_pounds_up_for_income_tax(ctx):
    order = list(ctx.rec) + list(P2)
    a, b = (bd.incidence(ctx.pack, order, ctx.mp['parts'], ctx.mp['payer_taxes'], m) for m in ('proportional', 'etb'))
    assert a.shape == b.shape == (9, 10) and np.allclose(a.sum(1), b.sum(1)) and (b[-3:].sum(1) > 0).all()
    assert b[6, 9] > a[6, 9] and b[6, 0] < a[6, 0]                                                    # income tax: the top decile bears more, the bottom less, than in proportion to income


def paths(ctx):
    eps = rt.streams(11)['tornado_crn'].standard_normal((R.T, 6))
    return R.paths(eps, *(ctx.centre[R.RET[k]] for k in ('mean', 'sd', 'phi')))


def test_six_is_the_run_as_before_and_nine_needs_the_replacement_rule(ctx):
    g = paths(ctx)
    go = lambda c: R.core_run(c, ctx.centre, SPEC, g, np.full(g.shape, ctx.gdp_g))
    on = replace(ctx, fund=fs.setting(mode='waterfall', replacement=P2))
    a, b = go(on), go(replace(on, scope='six'))
    assert np.array_equal(a.inc, b.inc) and np.array_equal(a.r['P5'], b.r['P5']) and a.r['P5'].shape[1] == 6 and a.order == tuple(on.rec)
    with pytest.raises(R.RunnerError, match='replacement rule'):
        go(replace(ctx, scope='nine'))


def test_nine_reads_the_nine_years_and_the_three_add_to_the_saving(ctx):
    g = paths(ctx)
    on = replace(ctx, fund=fs.setting(mode='waterfall', replacement=P2))
    run = lambda c: R.core_run(c, ctx.centre, SPEC, g, np.full(g.shape, ctx.gdp_g))
    six, nine = run(on), run(replace(on, scope='nine'))
    assert nine.r['P5'].shape[1] == 9 and nine.inc.shape == (9, 10) and nine.order == tuple(on.rec) + P2 and np.array_equal(nine.r['P5'][:, :6], six.r['P5'])
    bill = bd.pack_deciles(ctx.pack)[0].sum()                                                          # N1: one factor, the nine's pounds equal the household tax bill; the six's run has none
    raw9 = bd.incidence(ctx.pack, list(nine.order), ctx.mp['parts'], ctx.mp['payer_taxes'], ctx.inc)
    assert 0.9 < nine.scale < 0.95 and np.isclose(nine.inc.sum(), bill) and np.allclose(nine.inc, raw9 * nine.scale) and np.isclose(nine.scale, bill / raw9.sum())
    assert nine.arm['incidence']['scale'] == round(nine.scale, 4) and nine.arm['incidence']['scope'] == 'nine' and six.scale == 1.0 and 'incidence' not in six.arm
    y = nine.r['P5'].copy()                                                                           # the fixture's grid does not finish the three in 100 years (columns 6 to 8 are 0): give them years to read the sum
    y[:, 6:] = [3, 5, 7]
    for k in ('transition', 'long'):
        s, n = (bd.m4(yy, nine.hi[k], nine.inc[:len(yy[0])], ctx.bill, ctx.income)['M4a']['overall'] for yy in (nine.r['P5'][:, :6], y))
        assert (n >= s - 1e-12).all() and (n > s).all() and (nine.r['P5'][:, 6:] == 0).all()


def test_the_margin_sweep_reads_the_six_under_nine(ctx):
    """354c: OF1 retires the six with a margin (`revenue.retire`): under `nine` it pairs those six years with the six's incidence rows without the factor (the smoke row `incidence_scope=nine` failed on a shape mismatch)."""
    from model_v3.runner import out_sweeps as sw
    g = paths(ctx)
    on = replace(ctx, fund=fs.setting(mode='waterfall', replacement=P2))
    run = lambda c: R.core_run(c, ctx.centre, SPEC, g, np.full(g.shape, ctx.gdp_g))
    env = type('E', (), {'ctx': ctx})()
    a, b = (sw.per_path(run(c), env, None)['of1'] for c in (on, replace(on, scope='nine')))
    for k in a:
        assert np.array_equal(a[k]['M4a'], b[k]['M4a'], equal_nan=True)
