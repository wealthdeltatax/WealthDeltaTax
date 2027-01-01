"""563c S2, the policy model: area, end-point and peak side by side on 508c's new design. ANALYSIS ONLY. Cells, engine and row columns are 561c's (508c's walk plus heirs and gift refunds):
the two centrals and 508c's tail scenarios at no gift, and 561c's four scenarios at death_gift_share 0.5 and 1. Added: refunds in crash years apart and the fund's lowest point.
  NPY_DISABLE_CPU_FEATURES=X86_V4 python -I results/563c-peak-rate/run.py --groups N --group K --workers 2 --fresh --out out      (--plan; --paths, --horizon, --only: smoke)"""
import importlib.util
import sys
from dataclasses import replace
from pathlib import Path

HERE = Path(__file__).parent
spec = importlib.util.spec_from_file_location('s561', HERE.parent / '561c-gifting' / 'run.py')
G = importlib.util.module_from_spec(spec)
sys.modules['s561'] = G
spec.loader.exec_module(G)
N, C, E, S = G.N, G.C, G.E, G.S

RULES = ('area', 'endpoint', 'peak')
N.ARMS['peak'] = ('peak', N.NEW)
GIFTS = (0.5, 1.0)
CRASH = -0.10                                                          # the path's return below which a year is a crash year (508c's unit holders' crash_return_pct)
NOW = {}


def scenarios():
    return list(dict.fromkeys(list(S.CENTRALS) + N.chosen()))


def cells(seeds):
    have = {c['cell']: c for c in C.cells()}
    out = []
    for arm in RULES:
        for share, names in [(0.0, scenarios())] + [(g, list(G.SCENARIOS)) for g in GIFTS]:
            for s in names:
                c = N.one(have[f'{S.T.POLICY}|{s}'], arm, 'central', seeds)
                name = f'g{round(100 * share)}'
                out.append(dict(c, cell=f'{name}-{arm}|{S.T.POLICY}|{s}', one=name, new={**c['new'], **({'death_gift_share': share} if share else {})}))
    return out


def watch_returns():
    from model_v3.core import revenue as rv
    if getattr(rv, 'c563', False):
        return
    rv.c563 = True
    walk = rv.run_lines

    def run_lines(base, rate_fn, g, *a, **k):
        NOW['g'], NOW['peak'] = g, bool(getattr(rate_fn, 'peak', False))
        return walk(base, rate_fn, g, *a, **k)
    rv.run_lines = run_lines


SETUP, WORK = G.setup, G.work


def setup(*a, **k):
    R = SETUP(*a, **k)
    inner = R.hl.cs.ct.core

    def core(ctx, *x, **y):                                             # 505c's wrapper sets `area` from the cell's levers; `peak` needs the same, or peak runs as end-point
        lv = E.ENV['NOW']['lv'] or {}
        return inner(replace(ctx, peak=lv.get('assessment_rule') == 'peak'), *x, **y)
    R.hl.cs.ct.core = core
    watch_returns()
    return R


def work(item):
    i, row, ser, err = WORK(item)
    if err:
        return i, row, ser, err
    import numpy as np
    assert NOW['peak'] == (item[1]['rule'] == 'peak'), ('the walk did not get the rule asked for', item[1]['cell'], NOW['peak'])
    raw = E.ENV['got']['raw']
    run, gdp = raw.run, np.asarray(raw.r['gdp'], float)
    T, P = gdp.shape
    g = np.asarray(NOW['g'], float)
    g = np.broadcast_to(g if g.ndim == 2 else g[:, None], (T, P))[:T]
    crash = g < CRASH
    back = 100.0 * -(np.asarray(run['refund'], float) + np.minimum(run['death_tax'], 0))[:T] / gdp
    fund = 100.0 * np.asarray(raw.r['fund']['stock'], float)[:T] / gdp
    low = fund.min(axis=0)
    mean = lambda x: round(float(np.mean(x)), 5) if x.size else float('nan')
    row.update(crash_years_pct=round(100.0 * float(crash.mean()), 3), refunds_crash_year=mean(back[crash]), refunds_other_year=mean(back[~crash]),
               refunds_worst_year_p50=round(float(np.median(back.max(axis=0))), 5), refunds_worst_year_p95=round(float(np.percentile(back.max(axis=0), 95)), 5),
               fund_low_p50=round(float(np.median(low)), 3), fund_low_p5=round(float(np.percentile(low, 5)), 3))
    for s in ser:
        y = s['year'] - 1
        s.update(cash_refund_crash_pct_gdp=mean(back[y][crash[y]]))
    return i, row, ser, None


E.setup, E.work = setup, work
_own = lambda unit, text: ('float64', 'chart', unit, text)
E.OWN.update(crash_years_pct=_own('% of path-years', 'years with a return below -10%'), refunds_crash_year=_own('% of GDP', 'cash refunds in a crash year; mean over crash path-years'),
             refunds_other_year=_own('% of GDP', 'cash refunds in any other year; mean'), refunds_worst_year_p50=_own('% of GDP', "a path's largest year of cash refunds, median path"),
             refunds_worst_year_p95=_own('% of GDP', "a path's largest year of cash refunds, 95th percentile path"), fund_low_p50=_own('% of GDP', "a path's lowest fund stock over all years, median path"),
             fund_low_p5=_own('% of GDP', "a path's lowest fund stock over all years, 5th percentile path"))

if __name__ == '__main__':
    C.M.selftest()
    a = E.args_parser().parse_args()
    todo = cells(E.SEEDS)
    assert len({c['cell'] for c in todo}) == len(todo)
    E.main('563c', todo, a, lambda j: 300.0)
