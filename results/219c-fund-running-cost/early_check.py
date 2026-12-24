"""219c early check: the running cost `o` (basis points of fund assets a year) at 0, 5, 20, 55. Legacy arm, `median_mid`, seed 20261118, 200 paths, the 208c early-check settings (waterfall n 3,
replacement rule with p 0.75, step x 5% a year, extra cut E1; the 207c schedule). Reported: the year both reserves fill (median over paths that fill, and paths that never do), paths with an unpaid
refund and with an unpaid cost, and L (median, pounds billions, real) at years 25 and 100. A study driver; it patches `waterfall=` and `repl=` into `revenue()` as 208c's does (the runner passes neither, 216c).
Run from the repo root:  NPY_DISABLE_CPU_FEATURES=X86_V4 python -I results/219c-fund-running-cost/early_check.py [paths]"""
import sys, types, json
sys.path.insert(0, 'model')
from model_v3 import numerics  # noqa: F401
import numpy as np
from model_v3 import run as RUN
from model_v3.core import pack as pk, returns as rt, revenue as rv
from model_v3.runner import runner as R

n = int(sys.argv[1]) if len(sys.argv) > 1 else 200
SPEC = dict(k_ln=1.0, tau_0=0.04, tau_m=0.9, ratio=0.5)
g = RUN.setup(types.SimpleNamespace(size='rough', arm='legacy', point=None, paths=n, o1e_draws=0))
ctx = RUN.arm_ctx(g, None)
th = ctx.centre
gr = rt.ar1_paths(rt.streams(20261118)['tornado_crn'], th[R.RET['mean']], th[R.RET['sd']], th[R.RET['phi']], R.T, n)
gd = np.full(gr.shape, ctx.gdp_g)
bases = {k: pk.lookup(ctx.pack, 'receipts', line=k)[0]['pct_gdp'] for k in ('income_tax', 'nics', 'vat')}
orig = rv.revenue


def go(o, hook):
    wf = dict(n=3.0, o=float(o))
    kw = dict(waterfall=wf)
    if hook:
        kw['repl'] = dict(x=0.05, extra='E1', bases=bases)
    rv.revenue = lambda run, *a, **k: orig(run, *a, **k, **kw)
    try:
        return R.core_run(ctx, th, SPEC, gr, gd, full=True).r
    finally:
        rv.revenue = orig


out = {}
for hook in (True, False):
    for o in (0, 5, 20, 55):
        f = go(o, hook)['fund']
        fill = f['fill']
        L = f['L']
        out[f"{'hook' if hook else 'no hook'} o={o}"] = dict(
            fill_median=float(np.median(fill[fill > 0])) if (fill > 0).any() else None, fill_never=int((fill == 0).sum()),
            refund_unpaid_paths=int((f['refund_unpaid_year'] > 0).sum()), cost_unpaid_paths=int((f['cost_unpaid_year'] > 0).sum()),
            L_y25_y100_median=[float(np.median(L[y - 1])) for y in (25, 100)])
print(json.dumps(dict(arm='legacy', paths=n, seed=20261118, schedule=SPEC, waterfall_n=3.0, results=out), indent=1))
