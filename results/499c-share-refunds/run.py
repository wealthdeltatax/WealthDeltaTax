"""499c S2: refunds in fund units on the two centrals. ANALYSIS ONLY. The recommended policy under `assessment_rule area` (505c's cells) with `refund_form` today, and units with the A and B unit share 0, 0.5, 1 (start entry) and 0.5 (start low);
3 seeds of 1,000 paths. Each row adds the unit record: units passed to holders, paid back as tax, held, and held past a vesting period of 0, 5, 10 years (held less what was issued in the last v years, at value: a first-in-first-out
approximation), in % of GDP summed over years 1-30, 31-100, 101-300 (flows) or averaged (stocks).
  NPY_DISABLE_CPU_FEATURES=X86_V4 python -I results/499c-share-refunds/run.py --groups 10 --group K --workers 1 --fresh --out out      (--plan; --paths, --horizon, --only: smoke)"""
import importlib.util
import sys
from dataclasses import replace
from pathlib import Path

HERE = Path(__file__).parent
spec = importlib.util.spec_from_file_location('s505', HERE.parent / '505c-area-rule' / 'run.py')
S = importlib.util.module_from_spec(spec)
sys.modules['s505'] = S
spec.loader.exec_module(S)
C, E = S.C, S.E

FORMS = {'today': {}, 'units-0': dict(refund_form='units', refund_unit_share=0.0), 'units-0p5': dict(refund_form='units', refund_unit_share=0.5),
         'units-1': dict(refund_form='units', refund_unit_share=1.0), 'units-0p5-low': dict(refund_form='units', refund_unit_share=0.5, refund_start='low')}
SPANS = ((1, 30), (31, 100), (101, 300))
ENGINE_LEVERS, ENGINE_SETUP, ENGINE_WORK = S.LEVERS, S.SETUP, E.work


def cells():
    have = {c['cell']: c for c in C.cells()}
    return [dict(have[f'{S.T.POLICY}|{s}'], cell=f'{f}|{s}', seeds=list(E.SEEDS), refunds=f) for s in S.CENTRALS for f in FORMS]


def design_levers(c):
    lv = ENGINE_LEVERS(c)
    lv['assessment_rule'] = 'area'
    lv.update(FORMS[c['refunds']])
    return lv


def setup(*a, **k):
    R = ENGINE_SETUP(*a, **k)
    from model_v3.runner import switches as sw                                       # on the path once the engine has loaded the model
    inner = R.hl.cs.ct.core

    def core(ctx, *x, **y):
        lv = E.ENV['NOW']['lv'] or {}
        units = sw.settlement(lv) if lv.get('refund_form') == 'units' else None
        return inner(replace(ctx, area=True, settle={**(ctx.settle or {}), **units} if units else ctx.settle), *x, **y)
    R.hl.cs.ct.core = core
    return R


def work(item):
    i, row, series, err = ENGINE_WORK(item)
    if err:
        return i, row, series, err
    import numpy as np
    raw = E.ENV['got']['raw']
    run = raw.run
    gdp = np.asarray(raw.r['gdp'], float)
    if 'unit_held' not in run:
        assert item[1]['refunds'] == 'today', 'a units cell with no unit record'
        run = {k: np.zeros_like(gdp) for k in ('unit_issued', 'unit_paid', 'unit_held')}
    pct = {k: 100.0 * np.asarray(run[k], float)[:len(gdp)] / gdp for k in ('unit_issued', 'unit_paid', 'unit_held')}
    cum = np.cumsum(np.asarray(run['unit_issued'], float)[:len(gdp)], axis=0)
    for v in (0, 5, 10):
        recent = cum - np.concatenate((np.zeros((v, gdp.shape[1])), cum[:-v])) if v else 0.0
        pct[f'unit_redeemable{v}'] = 100.0 * np.maximum(np.asarray(run['unit_held'], float)[:len(gdp)] - recent, 0.0) / gdp
    for a, b in SPANS:
        if a > len(gdp):
            continue
        for k, x in pct.items():
            part = x[a - 1:b]
            path = part.sum(0) if k in ('unit_issued', 'unit_paid') else part.mean(0)
            row[f'{k}_{a}_{b}_mean'], row[f'{k}_{a}_{b}_p95'] = round(float(path.mean()), 4), round(float(np.percentile(path, 95)), 4)
    return i, row, series, err


E.design_levers, E.setup, E.work = design_levers, setup, work

if __name__ == '__main__':
    C.M.selftest()
    E.main('499c', cells(), E.args_parser().parse_args(), lambda j: 160.0)
