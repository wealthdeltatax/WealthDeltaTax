"""498c: the size of the short reserve S (brief 498c). ANALYSIS ONLY. The recommended policy (Fast T2, band 40 to 80) on 489c's six scenarios and the two centrals, three seeds of 1,000 paths.
Arms of S, ADDED to today's reserve (L's target unchanged): s6 (today: S* = 6 A, the control, 488c's cells), s9, s12, s18, s24, and sb1.5 (S* = 1.5 x the largest refund of the last 10 years, row I-D8g).
The brief's second way, MOVED from L (the same total target), has no lever (L* = max(l A, n (D + Delta)) has no term to take the added S off) and is not here: see report.md.
s and s_b are set through the fund rows of the headline design (results/headline/run.py `_Rows`), so nothing under model/ changes. The L draws are read from each walk (`dL_refund`).
  NPY_DISABLE_CPU_FEATURES=X86_V4 python -I results/498c-reserve-size/run.py --groups 144 --group K --workers 1 --fresh --out out      (--plan: counts and hours; --paths, --horizon, --only: smoke)"""
import importlib.util
import sys
from pathlib import Path

HERE = Path(__file__).parent
spec = importlib.util.spec_from_file_location('c488', HERE.parent / '488c-confirmation' / 'run.py')
C = importlib.util.module_from_spec(spec)
sys.modules['c488'] = C
spec.loader.exec_module(C)
E = C.E

ARMS = {'s6': {}, 's9': {'I-D8f': 9.0}, 's12': {'I-D8f': 12.0}, 's18': {'I-D8f': 18.0}, 's24': {'I-D8f': 24.0}, 'sb1.5': {'I-D8g': 1.5}}
SCEN = ['W0-a-r4.74-l1', 'W0-b-r4.74-l1', 'X2-y30-a', 'X5-y30-a', 'res10-a-r5.5', 'res10-a-r4.74', 'res10-a-r3.5', 'X1-1929-y5-a']
MINE, SEEN = {}, {}
SETUP, WORK = E.setup, E.work


def cells():
    have = {c['cell']: c for c in C.cells()}
    return [dict(have[f'fast-T2-band40-80|{s}'], cell=f'{a}|{s}', s_rows=rows) for a, rows in ARMS.items() for s in SCEN]


def setup(*a, **k):
    R = SETUP(*a, **k)
    fs = R.hl.cs.ct.fs
    inner = fs.setting

    def setting(*x, **y):
        out = inner(*x, **y)
        out['rows'].update(MINE)
        SEEN['rows'] = dict(out['rows'])
        return out
    fs.setting = setting
    return R


def draws(f, gdp):
    """The refunds L paid, per path: years, total and largest year (% of GDP), first year, longest run of years. Over paths: medians and P90 among the paths with a draw."""
    np = E.ENV['np']
    d = 100.0 * np.asarray(f['dL_refund'], float) / gdp
    on = np.asarray(f['dL_refund'], float) > 1e-9
    hit = on.any(axis=0)
    per = dict(years=on.sum(axis=0), total_pct_gdp=d.sum(axis=0), peak_pct_gdp=d.max(axis=0), first_year=on.argmax(axis=0) + 1, longest_years=C.M.longest(on))
    out = {f'draw_{n}_p{q}': float(np.percentile(v[hit], q)) if hit.any() else float('nan') for n, v in per.items() for q in (10, 50, 90)}
    for y in (30, 100, 300):
        if y <= on.shape[0]:
            out[f'draw_paths_pct_by_y{y}'] = 100.0 * float(on[:y].any(axis=0).mean())
    return out


def work(item):
    MINE.clear()
    MINE.update(item[1]['s_rows'])
    SEEN.clear()
    i, row, ser, err = WORK(item)
    if row is not None:
        f = E.ENV['got']['raw'].r['fund']
        d = f['design']
        assert SEEN['rows'] and all(SEEN['rows'][k] == v for k, v in MINE.items())
        row.update(s_mult=float(d['s']), s_b=float(d['s_b'] or 0.0), l_mult=float(d['l']), n_mult=float(f['n']))
        row.update(draws(f, E.ENV['got']['raw'].r['gdp']))
    return i, row, ser, err


E.setup, E.work = setup, work

if __name__ == '__main__':
    C.M.selftest()
    E.main('498c', cells(), E.args_parser().parse_args(), lambda j: 140.0)
