"""Brief 150c: pool.pmap and the sweeps that take `workers`. Serial and parallel give byte-identical results (same units, same seeds)."""
import json
from pathlib import Path

import numpy as np
import pytest
import yaml

from model_v3.core import pack as pk
from model_v3.runner import out_sweeps, pool, runner as R, sweeps as S

ROOT = Path(__file__).parents[3]
SPEC = dict(tau_0=0.04, tau_m=0.9, k_ln=1.0, ratio=0.5)
ROW = lambda lo, c, hi: pk.Row('x', lo, c, hi, '%', False)


def raw(x):
    """The bytes of a nested result: floats by hex, arrays by dtype, shape and buffer. (Not pickle: its bytes differ with how objects are shared, not with their values.)"""
    if isinstance(x, dict):
        return b'{' + b','.join(raw(k) + b':' + raw(v) for k, v in x.items()) + b'}'
    if isinstance(x, (list, tuple)):
        return b'[' + b','.join(raw(v) for v in x) + b']'
    if isinstance(x, np.ndarray):
        return x.dtype.str.encode() + repr(x.shape).encode() + x.tobytes()
    return float(x).hex().encode() if isinstance(x, (float, np.floating)) else repr(x).encode()


same = lambda a, b: raw(a) == raw(b)


def noisy(spec, over=None, g=None):
    """A cheap evaluator whose arrays depend on every input and carry noise seeded by them, so a unit run in the wrong place or order would show."""
    o = over or {}
    r = np.random.default_rng(int(1e6 * (sum(o.values()) + spec['tau_m'] + 7 * spec['k_ln']))).standard_normal(8)
    v = lambda x: x + 0.01 * r
    return dict(M1={h: v(o.get('m', 0.0) - 3.55 + o.get('a', 0.0)) for h in R.HORIZONS}, M2={h: {'overall': v(1.0)} for h in R.HORIZONS}, M4a={h: {'overall': v(2.0)} for h in R.HORIZONS},
                M3=v(3.0), P3h={h: np.where(r > 0, 0.0, 1.0) for h in R.HORIZONS},
                sweeps={'of1': {(m, h): dict(p3=np.where(r > 0, 0.0, 1.0 + m), M2=v(1.0), M4a=v(2.0)) for m in out_sweeps.MARGINS for h in ('transition', 'short')}})


def test_pmap_keeps_the_order_and_the_serial_default():
    f = lambda x: x * x
    assert pool.pmap(f, range(9)) == pool.pmap(f, range(9), 3) == [x * x for x in range(9)] and pool.pmap(f, [], 4) == []
    assert (pool.n_workers(None), pool.n_workers(1), pool.n_workers(3)) == (1, 1, 3) and pool.n_workers(0) >= 1


def test_a_unit_that_raises_raises_in_the_caller():
    def f(x):
        if x == 2:
            raise ValueError('unit 2')
        return x
    for w in (1, 2):
        with pytest.raises(ValueError, match='unit 2'):
            pool.pmap(f, range(4), w)


@pytest.mark.equality
def test_roots_tornado_and_map_are_byte_identical_serial_and_parallel():
    rows, sp = {'a': ROW(0, 5, 10), 'b': ROW(0, 5, 10), 'c': ROW(0, 5, 10)}, {'S_low': SPEC, 'S_high': dict(SPEC, tau_m=0.5)}
    draws = {'z': np.array([1.0, 2.0, 3.0, 4.0]), 'a': np.array([0.5, 1.0, 1.5, 2.0])}
    be = lambda w: S.breakeven_return(noisy, sp, 'm', draws=draws, tol=1e-3, workers=w)
    to = lambda w: S.tornado(noisy, sp, rows, {'a', 'b'}, workers=w)
    fe = lambda w: S.feasibility(noisy, S.grid(json.loads((ROOT / 'model' / 'model_v3' / 'levers.json').read_text()))[:5], workers=w)
    for f in (be, to, fe):
        assert same(f(1), f(2)) and same(f(2), f(3))
    assert all(len(r[1]) == 4 for r in be(2).values()) and any(np.isfinite(r[0]) for r in be(2).values())


@pytest.mark.equality
def test_the_model_tornado_is_byte_identical_serial_and_parallel():
    lv, out = json.loads((ROOT / 'model' / 'model_v3' / 'levers.json').read_text()), yaml.safe_load((ROOT / 'model-specs' / 'outputs.yml').read_text())
    tier1 = next(o for o in out['outputs'] if o['id'] == 'OT1')['by']['input']
    ctx = R.context(pk.load_pack(ROOT / 'data' / 'country-packs' / 'GBR'), pk.load_register(ROOT / 'data' / 'input-register' / 'inputs.json'), lv, tier1, [o['id'] for o in out['outputs']])
    ev, rows = R.make_ev(ctx, np.random.default_rng(5).standard_normal((100, 3))), {i: ctx.reg[i] for i in ('I-D1a',)}
    one, two = (S.tornado(ev, {'S': SPEC}, rows, {'I-D1a'}, workers=w) for w in (1, 2))
    assert same(one, two) and any(r['low'] != 0.0 for r in one)


@pytest.mark.equality
@pytest.mark.slow
def test_level_1_is_byte_identical_for_workers_1_2_and_3():
    """Brief 154c: the chunks' paths are drawn in order and the evaluations go through pmap: the Samples and the info do not depend on the worker count."""
    lv, out = json.loads((ROOT / 'model' / 'model_v3' / 'levers.json').read_text()), yaml.safe_load((ROOT / 'model-specs' / 'outputs.yml').read_text())
    tier1 = next(o for o in out['outputs'] if o['id'] == 'OT1')['by']['input']
    ctx = R.context(pk.load_pack(ROOT / 'data' / 'country-packs' / 'GBR'), pk.load_register(ROOT / 'data' / 'input-register' / 'inputs.json'), lv, tier1, [o['id'] for o in out['outputs']])
    specs = {'S_low': dict(SPEC, tau_m=0.5), 'S_high': SPEC}
    run = lambda w: R.level1(ctx, specs, np.random.default_rng(7), n=30, chunk=10, workers=w)
    one = run(1)
    assert same(one, run(2)) and same(one, run(3)) and one[1]['paths'] == 30


def test_a_shortfall_met_in_a_unit_reaches_the_callers_store_first_chunk_first(monkeypatch):
    """The cap store is module state: a forked unit records into its own copy, so the record must travel back and merge in chunk order (the first record stands)."""
    from types import SimpleNamespace
    from model_v3.core import support as U
    ctx = SimpleNamespace(centre={R.RET['mean']: 0.05, R.RET['sd']: 0.1, R.RET['phi']: 0.0}, gdp_g=0.01, ids=(), once=())
    def fake(ctx, th, spec, g, gdp_g, seq=None, key=()):
        if key[0] >= 1 and U._CAP is not None: U._CAP.setdefault('gains', (key[0], g.shape[1]))
        return dict(unfilled=np.zeros(g.shape[1]))
    monkeypatch.setattr(R, 'evaluate', fake); monkeypatch.setattr(R, 'cat', lambda parts: {'unfilled': np.concatenate([p['unfilled'] for p in parts])})
    monkeypatch.setattr(R, 'samples', lambda *a: {}); monkeypatch.setattr(R, 'statics', lambda *a: 0)
    for w in (1, 2, 3):
        store = {}
        with U.capping(store):
            R.level1(ctx, {'S': SPEC}, np.random.default_rng(1), n=30, chunk=10, workers=w, cap=store)
        assert store == {'gains': (1, 10)}, (w, store)           # chunk 1 is the first that met a shortfall, whatever the worker count
    R.level1(ctx, {'S': SPEC}, np.random.default_rng(1), n=30, chunk=10, workers=2)   # no store: nothing is recorded, nothing breaks


def test_a_spec_two_named_schedules_share_is_computed_once_and_read_under_both_names(monkeypatch):
    """191c: level 1, the tornado and the roots evaluate each distinct spec once; the shared spec's result is the same bytes under both names, and the other schedule is unchanged."""
    from types import SimpleNamespace
    assert pool.reps({'a': SPEC, 'b': dict(SPEC), 'c': dict(SPEC, tau_m=0.5), 'd': dict(SPEC, tau_m=0.5), 'e': SPEC}) == {'a': 'a', 'b': 'a', 'c': 'c', 'd': 'c', 'e': 'a'}
    sp, calls = {'S_low': SPEC, 'S_central': dict(SPEC), 'S_high': dict(SPEC, tau_m=0.5)}, []
    ev = lambda spec, over=None, g=None: (calls.append(spec['tau_m']), noisy(spec, over, g))[1]
    rows = {'a': ROW(0, 5, 10), 'b': ROW(0, 5, 10)}
    for run, per in ((lambda w: S.tornado(ev, sp, rows, {'a', 'b'}, workers=w), 5), (lambda w: S.breakeven_return(ev, sp, 'm', draws={'z': np.array([1.0, 2.0])}, tol=1e-2, workers=w), None)):
        calls.clear(); got = run(1)
        alone = S.tornado(noisy, {'S_low': SPEC}, rows, {'a', 'b'}) if per else S.breakeven_return(noisy, {'S_low': SPEC}, 'm', draws={'z': np.array([1.0, 2.0])}, tol=1e-2)
        if per:
            assert calls.count(0.9) == per and calls.count(0.5) == per   # one run per distinct spec: central plus a low and a high for each of two inputs
            r = lambda n: [{k: v for k, v in x.items() if k != 'schedule'} for x in got if x['schedule'] == n]
            assert r('S_low') == r('S_central') and same(r('S_low'), [{k: v for k, v in x.items() if k != 'schedule'} for x in alone])
        else:
            assert same(got['S_low'], got['S_central']) and same(got['S_low'], alone['S_low']) and len(set(calls)) == 2
        assert same(got, run(2))
    ctx = SimpleNamespace(centre={R.RET['mean']: 0.05, R.RET['sd']: 0.1, R.RET['phi']: 0.0}, gdp_g=0.01, ids=(), once=())
    seen = []
    def fake(ctx, th, spec, g, gdp_g, seq=None, key=()):
        seen.append((key, spec['tau_m'])); return dict(unfilled=np.zeros(g.shape[1]), m=np.full(g.shape[1], spec['tau_m']))
    monkeypatch.setattr(R, 'evaluate', fake); monkeypatch.setattr(R, 'cat', lambda parts: {k: np.concatenate([p[k] for p in parts]) for k in parts[0]})
    monkeypatch.setattr(R, 'samples', lambda ev, *a: ev); monkeypatch.setattr(R, 'statics', lambda *a: 0)
    ev1, info = R.level1(ctx, sp, np.random.default_rng(1), n=30, chunk=10)
    assert len(seen) == 6 and list(ev1) == list(sp) and same(ev1['S_low'], ev1['S_central']) and (ev1['S_high']['m'] == 0.5).all() and set(info['unfilled_paths']) == set(sp)   # 3 chunks x 2 distinct specs
