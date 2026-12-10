"""Brief 339c: the three promise regimes (rule with a multi-year floor, backstop, capped). Numpy only; the hand numbers are test_waterfall's: a given A = 4 so S* = L* = 12, r = 0, one path."""
import numpy as np
import pytest

from model_v3.core import replacement as rp
from model_v3.core import waterfall as wf
from model_v3.runner import runner as R

T = 8
GDP = np.full((T, 1), 100.0)


def run(rec, ref, regime=None, S0=12.0, L0=12.0, cfg=None):
    rec, ref = np.array(rec, float)[:, None], np.array(ref, float)[:, None]
    c = {**(cfg or {}), **({'regime': regime} if regime else {})}
    return wf.waterfall_fund(rec, ref, np.zeros_like(rec), gdp=GDP[:len(rec)], cfg=c, A=np.full_like(rec, 4.0), S0=S0, L0=L0)


SHOCK = [0, 0, 50, 0, 0, 0, 0, 0]
LATER = [0, 0, 0, 100, 100, 0, 0, 0]


def test_R1_the_lever_reads_and_refuses():
    assert wf.regime({}) is None and wf.regime({'promise_regime': 'rule'}) is None
    assert wf.regime({'promise_regime': 'backstop', 'promise_ceiling': 2}) == dict(mode='backstop', ceil=2.0)
    assert wf.regime({'promise_regime': 'backstop'}) == dict(mode='backstop', ceil=None)
    assert wf.regime({'promise_regime': 'capped', 'promise_q': 0.5, 'promise_cap_form': 'share', 'promise_defer': False}) == dict(mode='capped', q=0.5, form='share', defer=False)
    for bad in ({'promise_regime': 'x'}, {'promise_regime': 'backstop', 'promise_ceiling': 0}, {'promise_regime': 'backstop', 'promise_ceiling': 'none'}, {'promise_regime': 'capped', 'promise_q': 0},
                {'promise_regime': 'capped', 'promise_q': 2, 'promise_cap_form': 'share'}, {'promise_regime': 'capped', 'promise_cap_form': 'x'}, {'promise_regime': 'capped', 'promise_defer': 1}):
        with pytest.raises(ValueError, match='promise_regime'):
            wf.regime(bad)
    assert wf.attach({}, None) == {} and wf.attach({'waterfall': {'n': 0}}, dict(mode='backstop', ceil=None))['waterfall']['regime']['mode'] == 'backstop'
    with pytest.raises(ValueError, match='waterfall fund'):
        wf.attach({}, dict(mode='backstop', ceil=None))


def test_R2_no_regime_is_the_fund_as_it_was_with_no_new_key():
    a, b = run([0, 0, 0, 10, 0, 0, 0, 0], SHOCK), run([0, 0, 0, 10, 0, 0, 0, 0], SHOCK, cfg={'regime': None})
    assert a.keys() == b.keys() and not {'gov_draw', 'claim_admitted', 'deferred'} & a.keys()
    assert all(np.array_equal(a[k], b[k]) for k in a if isinstance(a[k], np.ndarray))
    assert a['unpaid'][2, 0] == pytest.approx(26.0)                      # 50 due, S 12 and L 12 pay 24 ... the rest is unpaid: 50 - 24 = 26


def test_R3_the_backstop_with_no_ceiling_leaves_no_refund_unpaid_and_the_claim_is_repaid_from_the_surplus():
    f = run(LATER, SHOCK, dict(mode='backstop', ceil=None))
    assert f['refund_unpaid_year'][0] == 0 and (f['unpaid'] == 0).all()
    assert f['gov_draw'][2, 0] == pytest.approx(26.0) and f['gov_debt'][2, 0] == pytest.approx(26.0)
    assert f['gov_debt'][-1, 0] == pytest.approx(0.0) and f['gov_repaid'].sum() == pytest.approx(f['gov_draw'].sum())   # the books balance: every pound drawn is repaid, from the fund's own receipts
    assert (f['gov_repaid'] <= f['surplus'] + 1e-9).all() and (f['gov_debt'] >= -1e-9).all()      # only from the surplus above S* + L*, never more
    assert np.allclose(f['release'], f['surplus'] - f['gov_repaid'])    # what is repaid is not released to the budget
    assert (f['S'] + f['L'] <= f['cap'] + 1e-9).all()


def test_R4_the_backstop_never_exceeds_its_ceiling():
    f = run(LATER, SHOCK, dict(mode='backstop', ceil=10.0))
    assert (f['gov_draw'] <= 10.0 / 100.0 * 100.0 + 1e-9).all() and f['gov_draw'][2, 0] == pytest.approx(10.0)
    assert f['unpaid'][2, 0] == pytest.approx(16.0) and f['refund_unpaid_year'][0] == 3       # 26 short, 10 met: 16 stays a fund failure, as the rule
    g = run(LATER, SHOCK, dict(mode='backstop', ceil=None), cfg={'cap': False})           # cap false (the council's cases): the claim is repaid from what L holds above S* + L*
    assert (g['unpaid'] == 0).all() and g['gov_debt'][-1, 0] == pytest.approx(0.0) and g['gov_repaid'].sum() == pytest.approx(26.0) and (g['release'] == 0).all()
    assert (g['L'] >= 0).all()


@pytest.mark.parametrize('form,q,defer', [('levy', 1.0, True), ('levy', 0.5, False), ('share', 0.5, True), ('share', 0.5, False), ('levy', 2.0, True)])
def test_R5_a_cap_never_pays_more_than_the_claim_and_paid_deferred_and_lost_equal_the_claim(form, q, defer):
    ref = [10, 10, 10, 0, 0, 0, 0, 0]
    f = run([0] * T, ref, dict(mode='capped', q=q, form=form, defer=defer, levy=np.full((T, 1), 4.0)))
    paid, dq, lost = f['claim_admitted'][:, 0], f['deferred'][:, 0], f['claim_lost'][:, 0]
    claim = np.cumsum(ref)
    assert (paid >= 0).all() and (np.cumsum(paid) <= claim + 1e-9).all()
    assert np.allclose(np.cumsum(paid) + dq + np.cumsum(lost), claim)     # in every year: paid + deferred + lost = claim to date
    assert (not defer and (dq == 0).all()) or defer and (lost == 0).all()
    if form == 'levy':
        assert (paid <= q * 4.0 + 1e-9).all()
    assert (f['due'][:, 0] >= paid - 1e-9).all() and 'gov_draw' in f


def test_R6_the_multi_year_liability_is_the_forward_sum_and_k_one_is_today():
    L = np.array([[1.0], [2.0], [4.0], [8.0]])
    assert rp.ahead(L, 1) is L and rp.ahead(None, 3) is None
    assert np.allclose(rp.ahead(L, 2)[:, 0], [3, 6, 12, 8]) and np.allclose(rp.ahead(L, 9)[:, 0], [15, 14, 12, 8])
    gdp = np.full((5, 2), 1000.0)
    with pytest.raises(ValueError, match='cover above 0'):
        rp.Replacement({'a': 10.0}, gdp, dict(n_one=1, ahead=3, cover=0.0))
    with pytest.raises(ValueError, match='whole number'):
        rp.Replacement({'a': 10.0}, gdp, dict(n_one=1, ahead=0, cover=1.0))
    assert rp.Replacement({'a': 10.0}, gdp, dict(n_one=1, ahead=3, cover=1.0)).spec['ahead'] == 3 and rp.Replacement({'a': 10.0}, gdp, dict(n_one=1)).spec['ahead'] == 1


def test_R7_the_runner_reads_promise_k():
    assert R.promise({'promise_cover': 1}) == dict(cover=1.0, fall=0.3) and R.promise({'promise_cover': 1, 'promise_k': 3}) == dict(cover=1.0, fall=0.3, k=3)
    for bad in ({'promise_k': 3}, {'promise_cover': 1, 'promise_k': 0}, {'promise_cover': 1, 'promise_k': 1.5}, {'promise_cover': 1, 'promise_k': True}):
        with pytest.raises(R.RunnerError, match='promise_k'):
            R.promise(bad)
