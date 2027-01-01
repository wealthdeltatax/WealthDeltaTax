"""Brief 200c: the phases walk as one book (`run_lines(batch=True)`) and every output is bit for bit that of the phase loop: the year's flows, the ledger, the burden tap and the hook's final state."""
from pathlib import Path

import numpy as np
import pytest

from model_v3.core import base as bs, burden as bd, pack as pk, revenue as rv, schedule as S
from model_v3.runner import arm

ROOT = Path(__file__).resolve().parents[3]
PACK, REG = pk.load_pack(ROOT / 'data' / 'country-packs' / 'GBR'), pk.load_register(ROOT / 'data' / 'input-register' / 'inputs.json')
BASE = bs.build_base(PACK, REG, 1.0)
ST = arm.line_state(BASE, PACK.tables['decile_composition'], REG, 0.0101)
GAIN = dict(property=0.016455, net_financial=0.0094, physical=0.0, pension=0.0094)
RATE = S.rate_function(k=0.01, tau_0=0.05, tau_m=0.50, W_min=BASE.w_min)


def same(a, b, path=''):
    """Equal to the last bit (signed zeros and nan positions included)."""
    if isinstance(a, dict):
        assert a.keys() == b.keys(), path
        for k in a:
            same(a[k], b[k], f'{path}/{k}')
    else:
        a, b = np.asarray(a), np.asarray(b)
        assert a.shape == b.shape and a.tobytes() == b.tobytes(), path


def walk(batch, years, G, n_phase, P, mu, **book):
    g = np.random.default_rng(7).normal(0.0474, 0.03, (years, P))
    gg = np.full((years, P), 0.0157)
    h = arm.HouseholdHook(ST, GAIN, 0.0157, mu=mu)
    tap = bd.Tap(BASE, gg, 14, P, n_phase=n_phase)
    out = rv.run_lines(BASE, RATE, g, gg, 0.0, G=G, n_phase=n_phase, hook=h, tap=tap, batch=batch, **book)
    return out, tap.flows(), h


@pytest.mark.parametrize('years, G, n_phase, P, mu', [(13, 6, 6, 2, None), (40, 12, 5, 3, 0.0474), (31, 30, 10, 2, 0.0474)])
def test_the_batched_walk_is_bit_identical_to_the_phase_loop(years, G, n_phase, P, mu):
    a, fa, ha = walk(False, years, G, n_phase, P, mu)
    b, fb, hb = walk(True, years, G, n_phase, P, mu)
    same(a, b)
    same(fa, fb)
    same(ha.class_paths(years, P), hb.class_paths(years, P))                                     # the hook is left as the last phase leaves it
    same({k: v for k, v in ha.q.items()}, {k: v for k, v in hb.q.items()})
    n = 14 * P
    same({k: np.zeros(n) + v for k, v in ha.lien().items()}, {k: np.zeros(n) + v for k, v in hb.lien().items()})     # (a scalar where no phase needed a lien, an array where one did: the same numbers)
    assert a['death_D'].sum() > 0 or years < G


@pytest.mark.parametrize('sale', [None, 3])
def test_batched_equals_the_phase_loop_under_the_lower_cap(sale):
    """540c: the share tranches (lines by years) are written back after a death or the horizon."""
    book = dict(refund_units=True, unit_share=1.0, cap_shares='lower', share_sale=sale)
    (a, fa, _), (b, fb, _) = (walk(batch, 40, 12, 5, 3, 0.0474, **book) for batch in (False, True))
    same(a, b)
    same(fa, fb)


def test_batched_equals_the_phase_loop_with_route_moves_under_the_lower_cap():
    """546c: 536c's moves and sales also change the share tranches."""
    book = dict(refund_units=True, unit_share=1.0, cap_shares='lower', share_sale=3, d_timing='reset', b_to_d=0.1, d_sale=0.1)
    (a, fa, _), (b, fb, _) = (walk(batch, 40, 12, 5, 3, 0.0474, **book) for batch in (False, True))
    same(a, b)
    same(fa, fb)


def test_the_switch_default_follows_the_path_count(monkeypatch):
    called = []
    monkeypatch.setattr(rv, '_walk_batched', lambda *a, **k: called.append(1) or (_ for _ in ()).throw(StopIteration))
    for env, P, want in [(None, 2, True), (None, rv.BATCH_PATHS + 1, False), ('1', rv.BATCH_PATHS + 1, True), ('0', 2, False)]:
        called.clear()
        monkeypatch.delenv('WDT_PHASE_BATCH', raising=False) if env is None else monkeypatch.setenv('WDT_PHASE_BATCH', env)
        try:
            rv.run_lines(BASE, RATE, np.zeros((3, P)), np.full((3, P), 0.0157), 0.0, n_phase=1, hook=arm.HouseholdHook(ST, GAIN, 0.0157))
        except StopIteration:
            pass
        assert bool(called) is want, (env, P)


def test_the_death_part_is_split_into_the_heirs_tax_the_assessment_at_death_and_the_settlement():
    """473c: `heir` and `assess` are kept apart from `death` (which is unchanged): they fall only in death years, the heir's tax is paid, and what is left of `death` (the settlement of the deferred balances) is not nothing."""
    years, G, n_phase, P = 40, 12, 5, 3
    _, f, _ = walk(False, years, G, n_phase, P, 0.0474)
    L = 14
    assert f['heir'].shape == f['assess'].shape == f['death'].shape
    for b in range(n_phase):
        ph = int(np.ceil((b + 1) * G / n_phase))
        dy = [y for y in range(ph, years, G)]
        off = np.ones(years, bool)
        off[[y - 1 for y in dy]] = False
        blk = slice(b * L, (b + 1) * L)
        for k in ('heir', 'assess', 'death'):
            m = off.copy()
            if k == 'death':
                m[-1] = False                                                                    # the horizon's terminal settlement is in `death`, not in the heir's tax or the assessment
            assert np.all(f[k][m][:, blk] == 0.0), (k, b)
    assert np.abs(f['death'][-1]).sum() > 0.0 and f['heir'][-1].sum() == 0.0 and f['assess'][-1].sum() == 0.0
    assert f['heir'].sum() > 0.0
    assert np.abs(f['death'] - f['heir'] - f['assess']).sum() > 0.0
