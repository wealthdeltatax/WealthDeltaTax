"""Brief 450c: the fund cap that follows the residual replacement gap (core/fund_gap.py). The setting refuses bad values; off changes nothing; margin 0 holds the fund at F* on a toy path; the margin, the window and the two switches do what they say."""
import numpy as np
import pytest

from model_v3.core import fund_gap as fg, waterfall as wf

ON = dict(fund_cap_gap='on', fund_cap_margin=0.0)


def test_setting_is_none_off_and_refuses_bad_values():
    assert fg.setting({}) is None and fg.setting(dict(fund_cap_gap='off', fund_cap_margin=7)) is None
    assert fg.setting(ON) == dict(margin=0.0, p='r_minus_g', k=3, start=0, ahead=0)
    assert fg.setting(dict(ON, fund_cap_margin=0.5, fund_cap_p='r', fund_cap_k=5, fund_cap_gap_from=10, fund_cap_gap_ahead=5, fund_cap_gap_note='x')) == dict(margin=0.5, p='r', k=5, start=10, ahead=5)
    assert fg.setting(dict(ON, fund_cap_p='off', fund_cap_k='off', fund_cap_gap_from='off', fund_cap_gap_ahead='off'))['k'] == 3      # levers.json holds 'off' for a value not set
    for bad in (dict(fund_cap_gap='yes'), dict(fund_cap_gap='on'), dict(fund_cap_gap='on', fund_cap_margin=-0.1), dict(fund_cap_gap='on', fund_cap_margin=1.5), dict(ON, fund_cap_margin=True),
                dict(ON, fund_cap_p='g'), dict(ON, fund_cap_k=0), dict(ON, fund_cap_k=2.5), dict(ON, fund_cap_gap_from=-1), dict(ON, fund_cap_gap_ahead=1.5)):
        with pytest.raises(ValueError, match='fund_cap'):
            fg.setting(bad)


def test_cap_setting_takes_the_gap_form_and_refuses_a_second_cap():
    assert wf.cap_setting({}) is None
    assert wf.cap_setting(dict(ON, cap_release='rebate')) == dict(multiple=1.0, use='rebate', gap=dict(margin=0.0, p='r_minus_g', k=3, start=0, ahead=0))
    for second in (dict(fund_cap=2), dict(fund_cap_gdp=3), dict(fund_size_rule='on', commit_basis='full')):
        with pytest.raises(ValueError, match='forms of one cap'):
            wf.cap_setting(dict(ON, **second))


class Council(wf.NoHook):
    """A stand-in council: the replaced revenue D a year (pounds), the next step `delta` and the full schedule."""
    def __init__(self, D, delta=0.0, full=0.0, P=1):
        super().__init__(P)
        self.D, self.delta, self.full = np.full(P, float(D)), np.full(P, float(delta)), np.full(P, float(full))

    def demand(self, t):
        return self.D, self.delta

    def full_demand(self, t):
        return self.full


R, G, DD, TT = 0.05, 0.02, 30.0, 10.0           # return, growth, D, T = rec - ref: p = 0.03, F* = (30 - 10) / 0.03


def go(gap=None, T=8, D=DD, o=0.0, S0=50.0, L0=2000.0, council=None, use='rebate', P=1):
    ones = np.ones((T, P))
    fcap = None if gap is None else dict(multiple=1.0, use=use, gap=gap)
    gdp = 1000.0 * (1 + G) ** np.arange(T)[:, None] * ones
    return wf.waterfall_fund(ones * (TT + 5.0), ones * 5.0, ones * R, gdp=gdp, cfg=dict(cap=False, o=o, **({} if fcap is None else dict(fund_cap=fcap))), A=ones * 40.0, S0=S0, L0=L0,
                             hook=Council(D, P=P) if council is None else council)


def gap(margin=0.0, k=1, p='r_minus_g', start=0, ahead=0):
    return dict(margin=margin, p=p, k=k, start=start, ahead=ahead)


def test_off_changes_nothing():
    base, off = go(None), go(None)
    assert all(np.array_equal(base[k], off[k]) for k in ('S', 'L', 'stock', 'release'))
    assert not any(k.startswith('gap_') for k in base)


def test_margin_zero_holds_the_fund_at_the_break_even_fund_on_a_toy_path():
    f = go(gap(0.0, k=1))
    F = (DD - TT) / (R - G)                                                     # year 1 reads the floor (no growth seen yet): its ceiling is looser, so test from year 2
    assert np.allclose((f['S'] + f['L'])[1:, 0], F, rtol=1e-9) and np.allclose(f['gap_F'][1:, 0], F)
    assert (f['rebate'][1:, 0] > 0).all() and f['L'][0, 0] > F - 50.0
    f5 = go(gap(0.5, k=1))
    assert np.allclose((f5['S'] + f5['L'])[1:, 0], 1.5 * F, rtol=1e-9)            # margin: (1 + m) F*
    full = go(gap(1.0, k=1))
    assert np.allclose((full['S'] + full['L'])[1:, 0], 2.0 * F, rtol=1e-9)


def test_p_is_net_of_the_running_cost_and_r_alone_is_tighter():
    f = go(gap(0.0, k=1), o=20.0)
    assert np.allclose(f['gap_p'][1:, 0], R - G - 0.002)
    fr = go(gap(0.0, k=1, p='r'))
    assert np.allclose(fr['gap_p'][1:, 0], R) and fr['gap_F'][-1, 0] < f['gap_F'][-1, 0]


def test_the_ceiling_never_falls_below_the_target_L_star_and_s_is_never_cut():
    f = go(gap(0.0, k=1), D=1.0, L0=500.0, S0=50.0)                          # D below T: F* = 0, the ceiling is L*
    assert np.allclose(f['L'][1:, 0], f['Lt'][1:, 0]) and (f['S'][:, 0] >= 50.0 - 1e-9).all()


def test_the_window_smooths_D_and_a_year_before_from_is_not_capped():
    class Rising(Council):
        def demand(self, t):
            return self.D * (t + 1), self.delta
    f = go(gap(0.0, k=3), council=Rising(10.0), T=6)
    assert np.allclose(f['gap_D'][:, 0], [10, 15, 20, 30, 40, 50])             # mean of the last three of 10, 20, ... 60
    late = go(gap(0.0, k=1, start=5))
    assert np.allclose(late['L'][:4, 0], go(None)['L'][:4, 0]) and late['rebate'][:4].sum() == 0 and late['rebate'][4:].sum() > 0


def test_ahead_adds_planned_steps_up_to_the_full_schedule_and_needs_the_council():
    c = lambda: Council(DD, delta=4.0, full=DD + 6.0)
    base, a1, a5 = (go(gap(0.0, k=1, ahead=h), council=c(), T=4) for h in (0, 1, 5))
    assert np.allclose(a1['gap_D'][:, 0], DD + 4.0) and np.allclose(a5['gap_D'][:, 0], DD + 6.0) and np.allclose(base['gap_D'][:, 0], DD)    # linear, cut at the full schedule
    with pytest.raises(ValueError, match='planned steps'):
        wf.waterfall_fund(np.full((3, 1), 15.0), np.full((3, 1), 5.0), np.full((3, 1), R), gdp=np.full((3, 1), 1000.0), cfg=dict(cap=False, fund_cap=dict(multiple=1.0, use='rebate', gap=gap(ahead=2))), A=np.full((3, 1), 40.0), S0=50.0, L0=500.0)


def test_a_council_reversal_year_skips_the_release():
    class Reverse(Council):
        def reversal(self, t):
            return np.array([t == 3])
    f = go(gap(0.0, k=1), council=Reverse(DD))
    assert f['cap_skipped'][3, 0] > 0 and f['rebate'][3, 0] == 0 and f['rebate'][2, 0] > 0


def test_the_gap_form_needs_gdp():
    with pytest.raises(ValueError, match='needs gdp'):
        wf.waterfall_fund(np.full((3, 1), 15.0), np.full((3, 1), 5.0), np.full((3, 1), R), cfg=dict(cap=False, fund_cap=dict(multiple=1.0, use='rebate', gap=gap())), A=np.full((3, 1), 40.0))


def test_the_rate_floor_is_the_size_rule_floor():
    from model_v3.core import fund_size
    assert fg.RG_MIN == fund_size.RG_MIN
