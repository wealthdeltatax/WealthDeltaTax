"""213c early check: the waterfall fund at `median_mid`, legacy arm, plain 3 A, no hook, o = 0, against the 207c capped fund (fill year 6, short fill 3, cap 41, 31, 23, 16.5% of GDP at years 10, 25, 50, 100).
A study driver, not a run: it calls `core_run` for the 207c schedule on `n` paths and patches `waterfall=` into `revenue()` (the runner does not pass it).
Run from the repo root:  NPY_DISABLE_CPU_FEATURES=X86_V4 python -I results/213c-fund-waterfall/early_check.py [paths]"""
import sys, types, json
sys.path.insert(0, 'model')
from model_v3 import numerics  # noqa: F401
import numpy as np
from model_v3 import run as RUN
from model_v3.core import returns as rt, revenue as rv, waterfall as wf
from model_v3.runner import runner as R

n = int(sys.argv[1]) if len(sys.argv) > 1 else 200
SPEC = dict(k_ln=1.0, tau_0=0.04, tau_m=0.9, ratio=0.5)      # the 207c schedule
g = RUN.setup(types.SimpleNamespace(size='rough', arm='legacy', point=None, paths=n, o1e_draws=0))
ctx = RUN.arm_ctx(g, None)
th = ctx.centre
gr = rt.ar1_paths(rt.streams(20261118)['tornado_crn'], th[R.RET['mean']], th[R.RET['sd']], th[R.RET['phi']], R.T, n)
gd = np.full(gr.shape, ctx.gdp_g)
orig = rv.revenue


def go(cfg):
    rv.revenue = lambda run, *a, **k: orig(run, *a, **k, waterfall=dict(cfg))
    try:
        return R.core_run(ctx, th, SPEC, gr, gd, full=True).r
    finally:
        rv.revenue = orig


q = lambda x, p: float(np.percentile(x, p))
out = {}
for label, cfg in (('waterfall plain 3A, cap', {}), ('waterfall cap off', dict(cap=False)), ('waterfall s_b=1.5', dict(s_b=1.5)), ('waterfall A1', dict(a='A1')), ('waterfall s=6', dict(s=6.0))):
    try:
        r = go(cfg)
    except ValueError as e:
        out[label] = dict(refused=str(e)[:100]); continue
    f, gdp = r['fund'], r['gdp']
    fill = lambda k: dict(median=float(np.median(f[k][f[k] > 0])) if (f[k] > 0).any() else None, p10_p90=[q(f[k][f[k] > 0], 10), q(f[k][f[k] > 0], 90)] if (f[k] > 0).any() else None, never=int((f[k] == 0).sum()))
    after = np.arange(1, R.T + 1)[:, None] > f['fill'][None, :]                                  # years after both reserves first filled (a fill year of 0, never, leaves none)
    after &= f['fill'][None, :] > 0
    post = {e: dict(paths=int((f[e + '_flag'] & after).any(axis=0).sum()), mean_years=float((f[e + '_flag'] & after).sum(axis=0).mean())) for e in wf.EVENTS}
    ev = {e: dict(paths=int((f[e + '_year'] > 0).sum()), share=float((f[e + '_year'] > 0).mean()), first_year_median=float(np.median(f[e + '_year'][f[e + '_year'] > 0])) if (f[e + '_year'] > 0).any() else None, mean_years_with_event=float(f[e + '_n'].mean())) for e in wf.EVENTS}
    y = (10, 25, 50, 100)
    out[label] = dict(s_fill=fill('s_fill'), l_fill=fill('l_fill'), both_fill=fill('fill'), events=ev, events_after_fill=post, cap_violations=int(f['cap_violations'].sum()), min_release=float(f['release'].min()),
                      cap_gdp=[float(np.median(100 * f['cap'][i - 1] / gdp[i - 1])) for i in y], stock_gdp=[float(np.median(100 * f['stock'][i - 1] / gdp[i - 1])) for i in y],
                      release_gdp_pct_mean=float(np.median(100 * f['release'].mean(axis=0) / gdp.mean(axis=0))), L_draw_refund_total_mean=float(f['dL_refund'].sum(axis=0).mean()), L_draw_S_total_mean=float(f['dL_S'].sum(axis=0).mean()),
                      L_above_gdp_y50=float(np.median(100 * f['L_above'][49] / gdp[49])))
print(json.dumps(dict(arm='legacy', paths=n, schedule=SPEC, results=out), indent=1))
