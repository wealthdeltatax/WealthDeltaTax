"""342c S2: the three failure axes of 382c (shares of all paths; breach above 0.01% of GDP)."""
import ast
from pathlib import Path

import numpy as np

SRC = Path(__file__).resolve().parents[3] / 'results' / '292c-headline' / 'run.py'


def _load():
    tree = ast.parse(SRC.read_text(encoding='utf-8'))
    keep = [n for n in tree.body if (isinstance(n, ast.FunctionDef) and n.name == 'axes') or (isinstance(n, ast.Assign) and any(getattr(t, 'id', '') in ('AX_SEV', 'AX_PER', 'AX_RUN') for t in n.targets))]
    ns = {'np': np}
    exec(compile(ast.Module(keep, []), str(SRC), 'exec'), ns)
    return ns


def test_axes_tiers():
    T, P = 120, 6
    g = np.zeros((T, P))
    g[10:15, 1] = 3.0           # 5 years, max 3  -> persistence 1 to 9, severity under 5
    g[20:40, 2] = 12.0          # 20 years, max 12 -> 10 to 49, severity 10 to 20
    g[0:100, 3] = 25.0          # 100 years, max 25 -> 100 or more, 20 or more
    g[5, 4] = 0.01              # exactly the threshold: not a breach
    rw = np.array([999, 999, 25, 7, 3, 12.0])
    a = _load()['axes'](dict(shortfall_pct_gdp=g), dict(minrw50=rw))
    assert a['paths_with_breach'] == 3 / 6 and a['never_breach'] == 3 / 6
    assert a['severity']['under 5'] == 1 / 6 and a['severity']['10 to 20'] == 1 / 6 and a['severity']['20 or more'] == 1 / 6 and a['severity']['5 to 10'] == 0
    assert a['persistence']['1 to 9'] == 1 / 6 and a['persistence']['10 to 49'] == 1 / 6 and a['persistence']['100 or more'] == 1 / 6
    assert a['runway'] == {'30 or more': 2 / 6, '20 to 30': 1 / 6, '10 to 20': 1 / 6, '5 to 10': 1 / 6, 'under 5': 1 / 6}
    assert abs(sum(a['runway'].values()) - 1) < 1e-12
