"""381c: the failure-share columns of ribbons.csv equal the same numbers computed from the path records.

`results/292c-headline/run.py` is a script, so `cell_shares` and its constants are taken from its source and run on their own."""
import ast
from pathlib import Path

import numpy as np

SRC = Path(__file__).resolve().parents[3] / 'results' / '292c-headline' / 'run.py'


def _load():
    tree = ast.parse(SRC.read_text(encoding='utf-8'))
    keep = [n for n in tree.body if (isinstance(n, ast.FunctionDef) and n.name == 'cell_shares') or (isinstance(n, ast.Assign) and any(getattr(t, 'id', '') == 'SHARE_COLUMNS' for t in n.targets))]
    assert len(keep) == 2
    ns = {'np': np, 'TOL': 1e-9}
    exec(compile(ast.Module(keep, []), str(SRC), 'exec'), ns)
    return ns


def _cell(T=40, P=300, seed=5):
    rng = np.random.default_rng(seed)
    gap = np.where(rng.random((T, P)) < 0.02, rng.random((T, P)), 0.0)                          # yearly shortfall, rare
    done = np.minimum(1.0, np.cumsum(rng.random((T, P)) * 0.05, axis=0))
    return dict(political_failure=np.cumsum(gap, axis=0), six_share=done, nine_share=done * 0.5, borrowing_on=(rng.random((T, P)) < 0.01).astype(float))


def test_columns_are_five_and_named():
    assert _load()['SHARE_COLUMNS'] == ['political_failure_share', 'six_not_done_share', 'nine_not_done_share', 'government_draw_share', 'paths']


def test_shares_equal_the_path_by_path_count():
    ns, s = _load(), _cell()
    T, P = s['six_share'].shape
    for year in (1, 10, 25, 40, 300):                                                          # a year beyond the horizon is the horizon
        y = min(year, T)
        got = ns['cell_shares'](s, year)
        fail = sum(1 for p in range(P) if s['political_failure'][y - 1, p] > 1e-9)
        six = sum(1 for p in range(P) if s['six_share'][y - 1, p] < 1 - 1e-9)
        nine = sum(1 for p in range(P) if s['nine_share'][y - 1, p] < 1 - 1e-9)
        draw = sum(1 for p in range(P) if any(s['borrowing_on'][t, p] > 0 for t in range(y)))
        assert got == [fail / P, six / P, nine / P, draw / P, P], year


def test_failure_to_date_never_falls():
    ns, s = _load(), _cell(seed=9)
    shares = [ns['cell_shares'](s, y)[0] for y in range(1, 41)]
    assert all(b >= a for a, b in zip(shares, shares[1:]))
