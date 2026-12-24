"""419c: the stock identity of results/419c-productivity-trace/decompose.py closes on a hand-built fund, and a wrong term is caught."""
import sys
from pathlib import Path

import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parents[3] / 'results' / '419c-productivity-trace'))
import decompose as dc


def fund(T=6, P=3, seed=0.5):
    rng = np.random.default_rng(1)
    gdp = 100.0 * 1.02 ** np.arange(T)[:, None] * np.ones((1, P))
    m1a, m1b = rng.uniform(1, 4, (T, P)), rng.uniform(0, 1, (T, P))
    f = {k: rng.uniform(0, 1, (T, P)) for k in ('due', 'paidS', 'paidL', 'carried_paid', 'cost_paid', 'repl_paid', 'dL_plan', 'dC_plan', 'release', 'extra_used', 'gov_repaid')}
    rr = rng.uniform(-0.05, 0.1, (T, P))
    st, prev = np.zeros((T, P)), seed / 100.0 * gdp[0]
    for t in range(T):
        st[t] = (prev * (1.0 + rr[t]) + m1a[t] / 100 * gdp[t] + m1b[t] / 100 * gdp[t] + f['due'][t] - f['paidS'][t] - f['paidL'][t] - f['carried_paid'][t] - f['cost_paid'][t] - f['repl_paid'][t]
                 - f['dL_plan'][t] - f['dC_plan'][t] - f['release'][t] - f['extra_used'][t] - f['gov_repaid'][t])
        prev = st[t]
    return {**f, 'rr': rr, 'stock': st}, m1a, m1b, gdp


def test_the_terms_sum_to_the_stock():
    f, a, b, g = fund()
    assert np.abs(dc.residual(f, a, b, g, 0.5)).max() < 1e-9
    assert set(dc.terms(f, a, b, g, 0.5)) == set(dc.TERMS)
    assert np.allclose(sum(dc.terms(f, a, b, g, 0.5).values()).cumsum(axis=0), f['stock'], rtol=0, atol=1e-9)


def test_a_missing_seed_or_term_shows_in_the_residual():
    f, a, b, g = fund()
    assert np.abs(dc.residual(f, a, b, g, 0.0)).max() > 0.1
    f2 = dict(f, gov_repaid=0.0 * f['gov_repaid'])
    assert np.abs(dc.residual(f2, a, b, g, 0.5)).max() > 0.1
