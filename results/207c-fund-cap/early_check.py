"""207c early check (swf-redesign.md 13.1): at `median_mid`, A, the cap and the fill year of the capped fund against the v2 fill years (3 and 7) and a capped stock of about
23 to 31% of GDP. A study driver, not a run: it calls `core_run` for one schedule on `n` paths and patches `design=` into `revenue()` (the runner does not pass it).
Run from the repo root:  NPY_DISABLE_CPU_FEATURES=X86_V4 python -I results/207c-fund-cap/early_check.py [arm] [paths]   (arm: legacy or household; household drops the public ledger, see the report)."""
import sys, types
sys.path.insert(0, 'model')
from model_v3 import numerics  # noqa: F401
import json
from dataclasses import replace
import numpy as np
from model_v3 import run as RUN
from model_v3.core import returns as rt, revenue as rv
from model_v3.runner import runner as R

arm = sys.argv[1] if len(sys.argv) > 1 else 'legacy'
n = int(sys.argv[2]) if len(sys.argv) > 2 else 40
SPEC = dict(k_ln=1.0, tau_0=0.04, tau_m=0.9, ratio=0.5)      # a fixed schedule (the rule's grid centre); the check is on the fund, not on the schedule
g = RUN.setup(types.SimpleNamespace(size='rough', arm=arm, point=['median_mid'] if arm == 'household' else None, paths=n, o1e_draws=0))
ctx = RUN.arm_ctx(g, g.pts[0])
th = ctx.centre
gr = rt.ar1_paths(rt.streams(20261118)['tornado_crn'], th[R.RET['mean']], th[R.RET['sd']], th[R.RET['phi']], R.T, n)
gd = np.full(gr.shape, ctx.gdp_g)
orig = rv.revenue
out = {}
for label, design in (('today', None), ('A2 s=l=3 w=5', {}), ('A1', dict(a='A1')), ('A3 w=5', dict(a='A3')), ('A2 s_b=1.5', dict(s_b=1.5)), ('A2 ratchet 0.05', dict(delta=0.05))):
    def patched(run, *a, **k):
        if design is not None and run.get('ledger') is not None:
            run = {**run, 'ledger': None}                                                        # household arm: the ledger is refused by the design, so the check reads the cash lines without it
        return orig(run, *a, **k, design=design) if design is not None else orig(run, *a, **k)
    rv.revenue = patched
    try:
        raw = R.core_run(ctx, th, SPEC, gr, gd, full=True)      # full: the refund line is needed by A3
    except ValueError as e:
        out[label] = dict(refused=str(e)[:90])
        continue
    finally:
        rv.revenue = orig
    f, r = raw.r['fund'], raw.r
    gdp = r['gdp']
    med = lambda x: float(np.median(x))
    row = dict(fill_median=med(f['fill']), fill_p10_p90=[float(np.percentile(f['fill'], q)) for q in (10, 90)], short_fill_median=med(f['srr_fill']), unfilled=int(f['unfilled'].sum()))
    if design is None:
        row |= dict(stock_gdp_y10_y25_y50_y100=[med(100 * f['S'][y - 1] / gdp[y - 1]) for y in (10, 25, 50, 100)], A_gdp_pct_y10_y50=[med(100 * f['A'][y - 1] / gdp[y - 1]) for y in (10, 50)])
    else:
        row |= dict(cap_gdp_y10_y25_y50_y100=[med(100 * f['cap'][y - 1] / gdp[y - 1]) for y in (10, 25, 50, 100)], stock_gdp_y10_y25_y50_y100=[med(100 * f['stock'][y - 1] / gdp[y - 1]) for y in (10, 25, 50, 100)],
                    A_gdp_pct_y10_y50=[med(100 * f['A'][y - 1] / gdp[y - 1]) for y in (10, 50)], release_gdp_pct_mean_y1_100=med(100 * f['release'].mean(axis=0) / gdp.mean(axis=0)),
                    cap_violations=int(f['cap_violations'].sum()), breach_paths=int((f['breaches'] > 0).sum()), min_release=float(f['release'].min()))
    out[label] = row
sweep = {}
for sv in (0.5, 1.0, 3.0, 6.0):                                                                  # the short multiple against breaches (a refund S cannot pay), A2, w = 5
    rv.revenue = lambda run, *a, _s=sv, **k: orig({**run, 'ledger': None} if run.get('ledger') is not None else run, *a, **k, design=dict(s=_s))
    try:
        f = R.core_run(ctx, th, SPEC, gr, gd, full=True).r['fund']
    finally:
        rv.revenue = orig
    sweep[f's={sv:g}'] = dict(breach_paths=int((f['breaches'] > 0).sum()), breach_path_share=float((f['breaches'] > 0).mean()), first_breach_year_median=float(np.median(f['breach_year'][f['breach_year'] > 0])) if (f['breach_year'] > 0).any() else None,
                              cap_gdp_y10_y50=[float(np.median(100 * f['cap'][y - 1] / r['gdp'][y - 1])) for y in (10, 50)])
print(json.dumps(dict(arm=arm, paths=n, schedule=SPEC, results=out, s_sweep=sweep), indent=1))
