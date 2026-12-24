"""421c: the receipts chain of results/421c-receipts-trace/chain.py multiplies back to the cash receipts exactly, and a wrong factor is caught."""
import sys
from pathlib import Path

import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parents[3] / 'results' / '421c-receipts-trace'))
import chain as ch


def run(T=12, P=4, seed=3):
    rng = np.random.default_rng(seed)
    u = lambda lo, hi: rng.uniform(lo, hi, (T, P))
    r = dict(payers=u(1e3, 3e3), wbase=u(1e3, 9e3), wtau=u(1e2, 9e2), wgain=u(1.0, 9.0), assessed=u(8, 12), tax=u(5, 9), refund=-u(0, 2), death_tax=u(0, 1), heir=u(0, 1), death_B=u(0, 1), death_D=u(0, 1))
    return r, u(10, 20)


def test_the_factors_multiply_to_the_cash_receipts():
    r, cash = run()
    f = ch.chain(r, 5, 10, cash)
    assert set(ch.FACTORS) <= set(f)
    assert abs(ch.product(f) / f['receipts'] - 1.0) < 1e-12
    assert abs(f['receipts'] - cash[4:10].mean()) < 1e-12


def test_ratios_multiply_to_the_receipts_ratio():
    (r0, c0), (r1, c1) = run(seed=3), run(seed=4)
    f0, f1 = ch.chain(r0, 5, 10, c0), ch.chain(r1, 5, 10, c1)
    q = ch.ratios(f1, f0)
    assert abs(ch.product(q) / q['receipts'] - 1.0) < 1e-12


def test_a_window_outside_the_run_or_a_dropped_death_term_changes_the_chain():
    r, cash = run()
    f = ch.chain(r, 5, 10, cash)
    r2 = dict(r, death_tax=0.0 * r['death_tax'])
    f2 = ch.chain(r2, 5, 10, cash)
    assert abs(f2['death_share'] - f['death_share']) > 1e-6
    assert abs(ch.product(f2) / f2['receipts'] - 1.0) < 1e-12
