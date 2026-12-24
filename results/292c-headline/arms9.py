"""392c S2: the arm cells of run 9, run by `results/292c-headline/run.py --suite run9` (`job()` kind `arm`). READ-ONLY on the model and on the study drivers: the proactive council's control and its study hook are put on the run's own council classes exactly as
results/364c-proactive-council/run.py does it (`with_control`, `FS.repl`), the failure summary is 364c's `summarize` (read from its source, not copied), the 391c cap is set as results/391c-fund-cap-council/run.py sets it, the descents as 385c's `thr` spec, and the 397c cells run through 397c's own driver (`run_chunk`).
One arm cell = the three seeds of the run, 1,000 paths each, one row a seed (arms.csv); the shares are exact when the three rows are averaged, a median is a median of one seed's 1,000 paths. Nothing here chooses a setting: every cell is a scenario."""
import ast
import importlib.util
import sys
from pathlib import Path

import numpy as np

BASE_CTL = dict(levels=5, r_low=10.0, r_high=30.0, k=3, lag=0, ewma=1, dead=0.0, step=None, dwell=0)          # 364c's base control (results/364c-proactive-council/run.py)
THR_CTL = dict(path='controlled', w_start=4.0, w_low=0.5, steps=6, start=1.0, r_low=20.0, r_high=40.0, lag=0, ewma=1, dwell=0, up=True, max_passes=40)   # 386c's threshold control (results/386c-proactive-council-threshold/run.py)
HI = 10_000_000                                                                                              # 385c's start of a descent (results/385c-threshold-grid/run.py)
CTL = [None]                                                                                                 # the pace control of the cell being run (None: off)
_CACHE = {}


def summary_functions():
    """364c's `q`, `times`, `summarize` and BREACH, taken from its source so the arm rows are measured as 364c measured."""
    if 'f' not in _CACHE:
        tree = ast.parse(Path('results/364c-proactive-council/run.py').read_text(encoding='utf-8'))
        keep = [n for n in tree.body if (isinstance(n, ast.FunctionDef) and n.name in ('q', 'times', 'summarize')) or (isinstance(n, ast.Assign) and any(getattr(t, 'id', '') == 'BREACH' for t in n.targets))]
        assert len(keep) == 4, 'results/364c-proactive-council/run.py no longer has q, times, summarize and BREACH'
        ns = {'np': np}
        exec(compile(ast.Module(keep, []), 'results/364c-proactive-council/run.py', 'exec'), ns)
        _CACHE['f'] = ns
    return _CACHE['f']


def install(hr):
    """The control on the run's council classes (inert while a hook has no control: grid, ribbon and cube cells are as in run 8)."""
    from model_v3.runner import fund_switches as FS
    orig = FS.repl
    FS.repl = lambda ctx: {**orig(ctx), **({'council': dict(CTL[0])} if CTL[0] is not None else {})}

    def with_control(base):
        class ProCouncil(base):
            row_by_row = True      # 491c: reads nothing of the walk's series (core/stepping.py)

            def demand(self, t):
                if self.ctl is None:
                    return super().demand(t)
                self._reinstate(t, self._base(t))
                x0 = self.spec['x']
                self.spec['x'] = x0 * np.maximum(self.ctl.f, 0.0)
                try:
                    return super().demand(t)
                finally:
                    self.spec['x'] = x0
        return ProCouncil
    hr.ct.Council = with_control(hr.ct.Council)
    hr.cs.st.Stall = with_control(hr.cs.st.Stall)


def _schedule_driver(smoke=False):
    """397c's driver as a module (it loads 385c's and 288c's and patches the schedule into the council core, inert while SCHED is empty)."""
    if 'sa' not in _CACHE:
        argv = sys.argv
        sys.argv = ['x', '--parts', '4', '--part', '0', '--workers', '1'] + (['--smoke'] if smoke else [])             # 397c's smoke is 288c's dry size
        try:
            s = importlib.util.spec_from_file_location('sa397', 'results/397c-schedule-authority/run.py')
            m = importlib.util.module_from_spec(s)
            sys.modules['sa397'] = m
            s.loader.exec_module(m)
        finally:
            sys.argv = argv
        _CACHE['sa'] = m
    return _CACHE['sa']


def cell_rows(hr, arm, sit, x, setting, seeds, n):
    """The rows of one arm cell, one a seed."""
    from model_v3.core import waterfall as wf
    fn = summary_functions()
    rows = []
    for seed in seeds:
        ctl, run = None, None
        if arm == 'unreactive_pair':
            c = hr.cell(sit, x=x, levy='N1')
        elif arm in ('council', 'fund_cap_gdp'):
            ctl = dict(BASE_CTL, lag=setting['lag'])
            c = hr.cell(sit, x=x, levy='N1')
            if arm == 'fund_cap_gdp':
                c = dict(c, fcap=wf.cap_setting(dict(fund_cap_gdp=setting['g'], cap_release='replace')))
        elif arm == 'council_threshold':
            ctl = dict(BASE_CTL, lag=setting['lag'])
            c = hr.cell(sit, x=x, levy='N1', end=150_000.0, thr=dict(THR_CTL))
        elif arm == 'descent':
            c = hr.cell(sit, x=x, levy='N1', end=setting['end'], thr=dict(path='descending', w_start=HI / setting['end'], years=setting['years'], shape='log_linear'))
        elif arm == 'rate_control':
            ctl = dict(BASE_CTL, lag=1)
            c = dict(hr.cell(sit, x=x, levy='N1'), rate=dict(hr.RATE_REF))
        elif arm == 'schedule_397':
            sa = _schedule_driver(hr.DRY)
            sid = setting['shape']
            q = next((s for s in sa.shapes() if s['sid'] == sid), None) or sa.shape(sid, 'flat', level=0.1, end={'75k': 75_000, '300k': 300_000}[sid.rsplit('_', 1)[1]])      # flat 0.1 crossed with the threshold (the guru, 2026-12-13)
            run = lambda: sa.run_chunk(q, 1.0, sit, 0, n, seed=seed, x=x)
        else:
            raise ValueError(f'unknown arm {arm}')
        CTL[0] = ctl
        try:
            if run is None:
                raw, hk, ctx0, th2, _x = hr.run_cell(c, seed, 0, n)
                horizon = hr.H
            else:
                _c, raw, hk, ctx0, th2, _x = run()
                horizon = sa.hr.H
        finally:
            CTL[0] = None
            if arm == 'schedule_397':
                sa.SCHED.clear()
                sa.MU[0] = 1.0
        if ctl is not None and (hk.ctl is None or type(hk).__name__ != 'ProCouncil'):
            raise RuntimeError(f'the run built {type(hk).__mro__[:4]}, not the study hook with the control: the level would not act')
        if arm == 'council_threshold' and raw.thr is None:
            raise RuntimeError('the controlled threshold did not run (raw.thr is empty)')
        row = fn['summarize'](raw, hk, horizon)
        row.update(arm=arm, sit=sit, x=x, levy='N1', seed=seed, **{k: ('' if v is None else v) for k, v in setting.items()})
        rows.append(row)
        del raw, hk, ctx0, th2
    return rows
