"""370c: the per-path values behind the three failure axes (paths.csv of the headline run): the breach rule, the censoring at the horizon, the retired flags beside them as diagnostics, and the read-back of the file against `axes`."""
import ast
from pathlib import Path
from types import SimpleNamespace

import numpy as np

SRC = Path(__file__).resolve().parents[3] / 'results' / '292c-headline' / 'run.py'
WANT_F = ('_spell', 'axes', 'path_axes', 'path_rows', 'axes_from_rows')
WANT_A = ('AX_SEV', 'AX_PER', 'AX_RUN', 'PATH_HDR', 'PATH_LABEL')


def _load():
    tree = ast.parse(SRC.read_text(encoding='utf-8'))
    keep = [n for n in tree.body if (isinstance(n, ast.FunctionDef) and n.name in WANT_F) or (isinstance(n, ast.Assign) and any(getattr(t, 'id', '') in WANT_A for t in n.targets))]
    fr = SimpleNamespace(num=lambda x, final: format(float(x), '.12g') if np.isfinite(float(x)) else '')
    ns = {'np': np, 'fr': fr, 'TOL': 1e-9}
    exec(compile(ast.Module(keep, []), str(SRC), 'exec'), ns)
    return ns


def _case():
    T, P = 300, 6
    g = np.zeros((T, P))
    g[10:15, 1] = 3.0                    # 5 years, max 3: first breach year 11
    g[20:40, 2] = 12.0                   # 20 years, max 12
    g[0:100, 3] = 25.0                   # 100 years, max 25
    g[5, 4] = 0.01                       # exactly the threshold: not a breach (but above 1e-9: the retired flag is set)
    g[299, 5] = 0.5                      # a breach in the last year: censored, but a breach
    pf = np.cumsum(np.where(g > 1e-9, g, 0.0), axis=0)
    s = dict(shortfall_pct_gdp=g, political_failure=pf, refund_peak=np.zeros((T, P)))
    t = dict(six=np.array([50, 60, np.nan, 70, 80, 90.0]), nine=np.array([np.nan, 100, 110, 120, 130, 140.0]), minrw50=np.array([999, 999, 25, 7, 3, 12.0]))
    return s, t


def test_path_axes_values_and_censoring():
    ns = _load()
    s, t = _case()
    a = ns['path_axes'](s, t)
    assert list(a['first_breach_year']) == [0, 11, 21, 1, 0, 300]
    assert list(a['years_in_breach']) == [0, 5, 20, 100, 0, 1]
    assert list(a['longest_spell_years']) == [0, 5, 20, 100, 0, 1]
    assert list(np.round(a['max_gap_pct_gdp'], 6)) == [0, 3, 12, 25, 0.01, 0.5]
    assert list(a['lowest_runway_from_year_50']) == [999, 999, 25, 7, 3, 12]


def test_rows_carry_the_old_flags_as_labelled_diagnostics_and_read_back_to_the_axes():
    ns = _load()
    s, t = _case()
    rows = ns['path_rows'](dict(run='r', brief='370c', commit='c'), 'a', 10.0, 'N1', s, t)
    hdr = ns['PATH_HDR']
    assert len(rows) == 6 and all(len(r) == len(hdr) for r in rows) and all(r[-1] == ns['PATH_LABEL'] for r in rows)
    col = lambda n: [r[hdr.index(n)] for r in rows]
    assert col('diag_political_failure_1e9') == [0, 1, 1, 1, 1, 1]                     # path 4 (a gap of exactly 0.01) is flagged at 1e-9 but is not a breach
    assert col('diag_six_not_by_horizon') == [0, 0, 1, 0, 0, 0] and col('diag_nine_not_by_horizon') == [1, 0, 0, 0, 0, 0]
    assert 'numerical diagnostics, not material' in ns['PATH_LABEL'] and 'censored at the horizon' in ns['PATH_LABEL']
    back, direct = ns['axes_from_rows'](rows), ns['axes'](s, t)
    assert abs(back['paths_with_breach'] - direct['paths_with_breach']) < 1e-12
    for k in ('severity', 'persistence', 'runway'):
        assert all(abs(back[k][n] - direct[k][n]) < 1e-12 for n in direct[k])


def test_no_breach_is_zero_not_never():
    ns = _load()
    s = dict(shortfall_pct_gdp=np.zeros((300, 3)), political_failure=np.zeros((300, 3)), refund_peak=np.zeros((300, 3)))
    a = ns['path_axes'](s, dict(minrw50=np.full(3, 999.0)))
    assert not a['first_breach_year'].any() and not a['years_in_breach'].any() and not a['longest_spell_years'].any()


def _printer():
    """388c: the printer's own reader of paths.csv (`axes_from_paths` of results/292c-headline/dry_tables.py), loaded the same way."""
    src = Path(__file__).resolve().parents[3] / 'results' / '292c-headline' / 'dry_tables.py'
    tree = ast.parse(src.read_text(encoding='utf-8'))
    keep = [n for n in tree.body if (isinstance(n, ast.FunctionDef) and n.name == 'axes_from_paths') or (isinstance(n, ast.Assign) and any(getattr(t, 'id', '') in ('AXN', 'BANDS') for t in n.targets))]
    ns = {'H': {'horizon': 300}}
    exec(compile(ast.Module(keep, []), str(src), 'exec'), ns)
    return ns


def test_the_printer_reads_paths_csv_to_the_same_shares_as_the_run():
    run, pr = _load(), _printer()
    s, t = _case()
    rows = run['path_rows'](dict(run='r', brief='388c', commit='c'), 'a', 10.0, 'N1', s, t)
    dicts = [dict(zip(run['PATH_HDR'], r)) for r in rows]                                   # what csv.DictReader gives: the cells as text
    dicts = [{k: str(v) for k, v in d.items()} for d in dicts]
    got, want = pr['axes_from_paths'](dicts), run['axes_from_rows'](rows)
    assert abs(got['paths_with_breach'] - want['paths_with_breach']) < 1e-9
    for k in ('severity', 'persistence', 'runway'):
        assert set(got[k]) == set(want[k]) and all(abs(got[k][n] - want[k][n]) < 1e-9 for n in want[k])


def test_the_printer_prints_no_axes_and_does_not_fall_back_to_the_old_flag():
    src = Path(__file__).resolve().parents[3] / 'results' / '292c-headline' / 'dry_tables.py'
    text = src.read_text(encoding='utf-8')
    assert "h.get('axes')" in text and "g.get('axes')" in text and 'no axes in this run' in text and 'h[\'axes\']' not in text
