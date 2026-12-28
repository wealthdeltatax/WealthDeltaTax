"""541c: load 508c's cells and engine from a checkout of its commit (argument `tree`), and work the whole run's r and gdp out from the draws. Nothing under `model/` or a merged driver changes."""
import importlib.util
import os
import sys
from pathlib import Path

POLICY = 'fast-T2-band40-80'
SEED_CELLS = {s: f'area|{POLICY}|{s}' for s in ('W0-a-r4.74-l1', 'W4-a-r3.5-l3', 'res10-a-r4.74', 'X1-1929-y30-a', 'X2-y30-a', 'X3-a', 'X4-1929-y30-a', 'X5-y30-a')}


def load(tree):
    """508c's driver module from `tree`; the working directory and the import path become the tree's."""
    os.chdir(tree)
    sys.path[:0] = [str(Path(tree) / 'model'), str(tree)]
    spec = importlib.util.spec_from_file_location('s508', 'results/508c-new-design/run.py')
    S = importlib.util.module_from_spec(spec)
    sys.modules['s508'] = S
    spec.loader.exec_module(S)
    return S


def job(S, cell):
    c, = [c for c in S.core_cells() + S.central_cells() if c['cell'] == cell]
    return S.E.jobs_of([dict(c, seeds=list(S.E.SEEDS[:1]))])[0]


def from_draws(ctx, theta, g, gdp_g):
    """(r, gdp), (T, P) each, as the council reads them: the steps of runner._core_pass and revenue.revenue up to the fund, with no walk."""
    import numpy as np
    from model_v3.core import effects as ef, fund_design as fd, scenarios as scn
    from model_v3.runner import flow_switches as fsw, fund_switches as fs, runner as rn
    if isinstance(ctx.arm, str) is False and fsw.gdp_paths(ctx.arm) != 'off':
        raise RuntimeError('split refused: gdp_paths draws are shaped to the whole run')
    g, gdp_g = scn.paths(ctx.scen, lambda: rn._history(ctx.pack), np.asarray(g, float), np.asarray(gdp_g, float))
    g, gdp_g, _ = ef.apply(ctx.eff, g, gdp_g)
    kw = fs.kw(ctx, theta['I-D14f']).get('waterfall') or {}
    if theta['I-D14f']:
        raise RuntimeError('split refused: a safe-asset share (not worked out here)')
    if kw.get('return_size'):
        raise RuntimeError('split refused: the return depends on the fund size')
    run10 = sys.modules['run10'].NOW                                              # run 10's wrapper round waterfall_fund adds the cell's mean return shift before the model's own
    if run10['rsize']:
        raise RuntimeError('split refused: the return depends on the fund size')
    r = g + run10['shift']
    shift = kw.get('return_shift')
    r = fd.mix_return(r if shift is None else r + shift)
    gdp = np.cumprod(1.0 + np.broadcast_to(gdp_g, g.shape), axis=0) * ctx.gdp0
    return r, gdp
