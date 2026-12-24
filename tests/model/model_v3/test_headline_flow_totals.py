"""380c: the flow means of the headline run do not depend on how the paths were chunked.

`results/292c-headline/run.py` is a script (it parses its arguments on import), so the two functions under test are taken from its source and executed on their own.
"""
import ast
import math
from pathlib import Path

import numpy as np

SRC = Path(__file__).resolve().parents[3] / 'results' / '292c-headline' / 'run.py'


def _load():
    tree = ast.parse(SRC.read_text(encoding='utf-8'))
    keep = [n for n in tree.body if (isinstance(n, ast.FunctionDef) and n.name == 'exact_totals') or (isinstance(n, ast.Assign) and any(getattr(t, 'id', '') == 'FLOW_SCALE' for t in n.targets))]
    assert len(keep) == 2, 'FLOW_SCALE and exact_totals must be in run.py'
    ns = {'np': np}
    exec(compile(ast.Module(keep, []), str(SRC), 'exec'), ns)
    return ns


def _mean(ns, chunks):
    """The merge of run.py: integer totals added over chunks, then one int over int division."""
    totals = [ns['exact_totals'](c) for c in chunks]
    n = sum(c.shape[1] for c in chunks)
    return [sum(t[i] for t in totals) / (2 ** ns['FLOW_SCALE'] * n) for i in range(len(totals[0]))]


def _data(seed=7, T=12, P=1000):
    rng = np.random.default_rng(seed)
    return rng.normal(0.0, 1.0, (T, P)) * 10.0 ** rng.integers(-6, 4, (T, P))                  # signs, and sizes over ten orders of magnitude


def test_two_chunkings_give_the_same_bytes():
    ns, a = _load(), _data()
    one = _mean(ns, [a])
    for size in (1000, 500, 250, 100, 37, 1):
        chunks = [a[:, i:i + size] for i in range(0, a.shape[1], size)]
        assert [repr(v) for v in _mean(ns, chunks)] == [repr(v) for v in one], size
    rev = [a[:, i:i + 250] for i in range(0, a.shape[1], 250)][::-1]
    assert [repr(v) for v in _mean(ns, rev)] == [repr(v) for v in one]                              # nor does the order of the chunks


def test_the_mean_is_the_mean():
    ns, a = _load(), _data(seed=3)
    got = _mean(ns, [a[:, :400], a[:, 400:]])
    for i, row in enumerate(a):
        want = math.fsum(row.tolist()) / a.shape[1]
        assert abs(got[i] - want) <= 1e-12 * max(1.0, abs(want)) + 1e-15, i


def test_a_non_finite_flow_is_refused():
    ns = _load()
    bad = np.ones((2, 3))
    bad[1, 1] = np.nan
    try:
        ns['exact_totals'](bad)
    except ValueError:
        return
    raise AssertionError('nan was summed')
