"""Brief 336c: the fund cap (levers fund_cap, cap_release). Off changes nothing; a release never takes L below c x L* nor S + L below the promise floor; the books balance; the two uses."""
from dataclasses import replace

import numpy as np
import pytest

from model_v3.core import replacement as rp, waterfall as wf
from model_v3.runner import fund_switches as fs, runner as R
from test_effects import GD, P2, SPEC
from test_runner import ctx, lv, out, tier1  # noqa: F401  (the fixtures)

CAP = lambda use='rebate', c=2.0: dict(multiple=c, use=use)
one = lambda v: np.array(v, float)[:, None]


def run(L0, fcap=CAP(), hook=None, S0=12.0):          # A = 4, so S* = L* = 12
    cfg = dict(cap=False, **({'fund_cap': fcap} if fcap else {}))
    return wf.waterfall_fund(one([0.0]), one([0.0]), one([0.0]), cfg=cfg, hook=hook, A=one([4.0]), S0=S0, L0=L0)


def test_the_lever_off_is_none_and_bad_values_are_refused():
    assert wf.cap_setting({}) is None and wf.cap_setting(dict(fund_cap='off', cap_release='rebate')) is None
    assert wf.cap_setting(dict(fund_cap=3)) == dict(multiple=3.0, use='replace')
    for bad in (dict(fund_cap=0.5), dict(fund_cap=True), dict(fund_cap='2'), dict(fund_cap=2, cap_release='spend'), dict(cap_release='spend')):
        with pytest.raises(ValueError, match='fund_cap'):
            wf.cap_setting(bad)


def test_only_what_is_above_the_multiple_of_the_target_is_released():
    f = run(100.0)
    assert f['rebate'][0, 0] == pytest.approx(76.0) and f['L'][0, 0] == pytest.approx(24.0) and f['S'][0, 0] == pytest.approx(12.0) and f['cap_bound_year'][0] == 1
    for L0, S0 in ((20.0, 12.0), (5.0, 0.0)):
        g = run(L0, S0=S0)
        assert g['rebate'][0, 0] == 0 and g['cap_bound_year'][0] == 0
    assert 'rebate' not in run(100.0, None) and run(100.0, None)['L'][0, 0] == pytest.approx(100.0)


def test_the_promise_floor_wins():
    class Floor(wf.NoHook):
        def floor(self, t):
            return np.array([50.0])
    f = run(100.0, hook=Floor(1))
    assert f['rebate'][0, 0] == pytest.approx(62.0) and f['stock'][0, 0] == pytest.approx(50.0)
    r = rp.Replacement({'a': 10.0}, np.full((2, 1), 100.0), dict(n_one=1, cover=1.5))
    r.liab = np.full((2, 1), 8.0)
    assert r.floor(0)[0] == 12.0 and rp.Replacement({'a': 10.0}, np.ones((2, 1)), dict(n_one=1)).floor(0) == 0.0


def test_the_books_balance_and_L_stays_above_its_target_on_random_paths():
    rng = np.random.default_rng(5)
    ref = np.abs(1.0 + rng.standard_normal((60, 8)))
    rec, r = ref + 3.0 + rng.standard_normal((60, 8)), 0.05 + 0.08 * rng.standard_normal((60, 8))
    f = wf.waterfall_fund(rec, ref, r, cfg=dict(cap=False, a='A2', fund_cap=CAP()))
    prev = np.vstack([np.zeros((1, 8)), f['stock'][:-1]])
    paid = f['paidS'] + f['paidL'] + f['carried_paid'] + f['cost_paid'] + f['repl_paid'] + f['release'] + f['rebate']
    assert np.allclose(f['stock'], prev * (1.0 + r) + rec - paid)
    hit = f['rebate'] > 1e-9
    assert hit.any() and np.allclose(f['L'][hit], 2.0 * f['L_target'][hit])


def test_replace_buys_cuts_and_returns_only_what_no_tax_can_take():
    r = rp.Replacement({'a': 10.0, 'b': 5.0}, np.full((3, 1), 100.0), dict(n_one=2))
    r.demand(0)
    r.STARTED[0] = True
    spent, back = r.cap_cut(0, np.array([3.0]))
    assert spent[0] == pytest.approx(3.0) and back[0] == 0 and np.allclose(r.PHI[0], 0.2) and r.EXTRA[0, 0] == pytest.approx(3.0)
    r.PAUSED[0] = True
    assert r.cap_cut(0, np.array([3.0]))[0][0] == 0 and r.cap_cut(0, np.array([3.0]))[1][0] == 0
    r.PAUSED[0] = False
    spent, back = r.cap_cut(0, np.array([100.0]))
    assert spent[0] == pytest.approx(12.0) and back[0] == pytest.approx(88.0) and np.allclose(r.PHI[0], 1.0)


@pytest.mark.parametrize('use', ['replace', 'rebate', 'replace_safe'])
def test_the_runner_with_the_surplus_held(ctx, use):
    g = np.full((100, 6), 0.05)
    c = replace(ctx, fund=fs.setting('waterfall', P2, {'I-D8s': 0}))
    base, capped = (R.core_run(replace(c, fcap=x), c.centre, SPEC, g, GD, full=True).r for x in (None, CAP(use)))
    f = capped['fund']
    moved = f['cap_cut'] + f['rebate']
    hit = moved > 1e-6
    assert hit.any() and (moved >= 0).all() and (f['L'][hit] >= f['L_target'][hit] - 1e-6).all() and f['stock'].max() < base['fund']['stock'].max()
    assert (f['unmet'] >= 0).all() and np.isfinite(capped['M1']).all()
    Sp = np.vstack([np.zeros((1, 6)), f['stock'][:-1]])
    assert np.allclose(capped['M1c'], 100 * (Sp * f['rr'] - np.vstack([np.zeros((1, 6)), f['S_short'][:-1]]) * (f['rr'] - f['S_rate']) - (f['stock'] - Sp) - f['rebate']) / capped['gdp'])
    if use == 'replace':
        assert (capped['repl']['phi_all'] >= base['repl']['phi_all'] - 1e-9).mean() == pytest.approx(0.47)   # 389c: 0.9, then 0.70; 497c: 0.47 with S at 1.46 (the cap is behind from year 47, by up to 0.06)


class Carry(wf.NoHook):
    """A hook with a constant replaced revenue D = 5 (and no next step): cap_cut spends the whole release on cuts, safe_room is the 361c formula for n = 2."""
    def demand(self, t):
        return np.array([5.0]), np.array([0.0])

    def cap_cut(self, t, X):
        return X, np.zeros(1)

    def safe_room(self, t, L):
        return np.maximum((L - 2.0 * 5.0) / 3.0, 0.0)


def test_replace_safe_limits_the_release_where_replace_leaves_the_cliff():       # 361c: the 360c cliff, by hand
    cfg = lambda use: dict(cap=False, n=2.0, fund_cap=CAP(use))
    go = lambda use: wf.waterfall_fund(one([0.0]), one([0.0]), one([0.0]), cfg=cfg(use), hook=Carry(1), A=one([4.0]), S0=12.0, L0=100.0)
    f, g = go('replace'), go('replace_safe')
    assert f['cap_cut'][0, 0] == pytest.approx(95.0 - 24.0) and f['L'][0, 0] == pytest.approx(24.0)      # D 5 is paid first: L 95, released down to 2 x 12
    assert f['L'][0, 0] < 2.0 * (5.0 + f['cap_cut'][0, 0])                                              # the cliff: next year's L* would be 2 (D + X) = 152
    assert g['cap_cut'][0, 0] == pytest.approx((95.0 - 10.0) / 3.0) and g['L'][0, 0] == pytest.approx(2.0 * (5.0 + g['cap_cut'][0, 0]))   # limited by the new term, L meets 2 (D + X) exactly
    assert wf.cap_setting(dict(fund_cap=2, cap_release='replace_safe')) == dict(multiple=2.0, use='replace_safe')


def test_safe_room_reads_the_replaced_revenue_after_this_years_cuts():
    r = rp.Replacement({'a': 10.0, 'b': 5.0}, np.full((3, 1), 100.0), dict(n_one=2, n=2.0))
    r.demand(0)
    L = np.array([100.0])
    assert r.safe_room(0, L)[0] == pytest.approx((100.0 - 2.0 * r.delta[0]) / 3.0)                      # nothing replaced yet
    r.phi = np.array([[0.1], [0.1]])
    assert r.safe_room(0, L)[0] == pytest.approx((100.0 - 2.0 * (1.5 + r.delta[0])) / 3.0)
    assert r.safe_room(0, np.array([1.0]))[0] == 0.0
    r0 = rp.Replacement({'a': 10.0}, np.full((3, 1), 100.0), dict(n_one=1, n=0.0))
    r0.demand(0)
    assert np.isinf(r0.safe_room(0, L)[0]) and np.isinf(wf.NoHook(1).safe_room(0, L)[0])


def test_the_cap_needs_the_waterfall(ctx):
    with pytest.raises(R.RunnerError, match='fund_cap'):
        R.core_run(replace(ctx, fcap=CAP()), ctx.centre, SPEC, np.zeros((100, 6)), GD)
