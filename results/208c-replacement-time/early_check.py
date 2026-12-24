"""208c early check (brief 208c, Inputs and early check): the Proposed defaults (p 0.75, n 3, extra cut E1) at `median_mid`, legacy arm (the waterfall refuses the household arm until 214c):
the year both reserves fill, the year Phi_six reaches 0.5 and the share of paths that do not; stop if no step is made in 100 years. x has no Proposed value: 1, 2, 3, 5 and 10% are run for E1 and for E0 (x alone), and
E2 and E3 at x = 5%. A study driver, not a run: it calls `core_run` for the 207c schedule on `n` paths and patches `waterfall=` and `repl=` into `revenue()` (the runner passes neither, 216c).
The earlier early check, under the cash-bound rule (`brief/208-percentage-cut-replacement` block 1), does not carry over.
Run from the repo root:  NPY_DISABLE_CPU_FEATURES=X86_V4 python -I results/208c-replacement-time/early_check.py [paths]"""
import sys, types, json
sys.path.insert(0, 'model')
from model_v3 import numerics  # noqa: F401
import numpy as np
from model_v3 import run as RUN
from model_v3.core import pack as pk, returns as rt, revenue as rv
from model_v3.runner import runner as R

n = int(sys.argv[1]) if len(sys.argv) > 1 else 200
SPEC = dict(k_ln=1.0, tau_0=0.04, tau_m=0.9, ratio=0.5)      # the 207c schedule
g = RUN.setup(types.SimpleNamespace(size='rough', arm='legacy', point=None, paths=n, o1e_draws=0))
ctx = RUN.arm_ctx(g, None)
th = ctx.centre
gr = rt.ar1_paths(rt.streams(20261118)['tornado_crn'], th[R.RET['mean']], th[R.RET['sd']], th[R.RET['phi']], R.T, n)
gd = np.full(gr.shape, ctx.gdp_g)
bases = {k: pk.lookup(ctx.pack, 'receipts', line=k)[0]['pct_gdp'] for k in ('income_tax', 'nics', 'vat')}
orig = rv.revenue
q = lambda a: [float(np.percentile(a, p)) for p in (10, 50, 90)] if len(a) else None


def go(spec):
    rv.revenue = lambda run, *a, **k: orig(run, *a, **k, waterfall=dict(n=3.0), repl=dict(spec, bases=bases))
    try:
        return R.core_run(ctx, th, SPEC, gr, gd, full=True).r
    finally:
        rv.revenue = orig


CASES = {f'x={x}% E1': dict(x=x / 100, extra='E1') for x in (10, 5, 3, 2, 1)}
CASES |= {f'x={x}% E0': dict(x=x / 100, extra='E0') for x in (10, 5, 3, 2, 1)}
CASES |= {f'x=5% {e}': dict(x=0.05, extra=e) for e in ('E2', 'E3')}
CASES['x=5% E1, income tax m=0.1, NI and VAT m=0.1 (author example, guesses)'] = dict(x=0.05, extra='E1', m=dict(income_tax=0.1, nics=0.1, vat=0.1))
out = {}
for label, spec in CASES.items():
    r = go(spec)
    f, rp_ = r['fund'], r['repl']
    t6, t1 = rp_['T'][('six', 0.5)], rp_['T'][('six', 1.0)]
    first_pause = np.array([np.argmax(rp_['paused'][:, i] & rp_['started'][:, i]) + 1 if (rp_['paused'][:, i] & rp_['started'][:, i]).any() else 0 for i in range(n)])
    out[label] = dict(both_fill=dict(median=float(np.median(f['fill'][f['fill'] > 0])), never=int((f['fill'] == 0).sum())),
                      start_year_median=float(np.median(rp_['start_year'][rp_['start_year'] > 0])), start_never=int((rp_['start_year'] == 0).sum()),
                      T_six_0p5=dict(p10_p50_p90=q(t6[t6 > 0]), never_share=float((t6 == 0).mean())), T_six_1p0_never_share=float((t1 == 0).mean()), T_all_1p0_never_share=float((rp_['T'][('all', 1.0)] == 0).mean()),
                      phi_in_0_1=bool(((rp_['phi'] >= -1e-12) & (rp_['phi'] <= 1 + 1e-12)).all()), phi_nondecreasing=bool((np.diff(rp_['phi'], axis=0) >= -1e-12).all()),
                      pause_paths_share=float((rp_['paused_years'] > 0).mean()), paused_years_after_start_median=float(np.median(rp_['paused_years'])), longest_pause_median=float(np.median(rp_['longest_pause'])),
                      first_pause_year_median=float(np.median(first_pause[first_pause > 0])) if (first_pause > 0).any() else None,
                      political_paths_share=float((rp_['political_years'] > 0).mean()), political_years_mean=float(rp_['political_years'].mean()), political_first_year_median=float(np.median(rp_['political_year'][rp_['political_year'] > 0])) if (rp_['political_year'] > 0).any() else None,
                      refund_unpaid_paths=int((f['refund_unpaid_year'] > 0).sum()), cost_unpaid_paths=int((f['cost_unpaid_year'] > 0).sum()), cap_violations=int(f['cap_violations'].sum()),
                      all_nine_by_year10_paths=int(((rp_['T'][('all', 1.0)] > 0) & (rp_['T'][('all', 1.0)] <= 10)).sum()),
                      first20_all_nine_by_year10=int((rp_['T'][('all', 1.0)][:20] > 0).sum() - (rp_['T'][('all', 1.0)][:20] > 10).sum()),
                      L_below_share_of_paths_ever=float((f['l_below_year'] > 0).mean()),
                      M1d_y10_y50_y100=[float(np.median(r['M1d'][y - 1])) for y in (10, 50, 100)], P3_mean=float(r['P3'].mean()))
print(json.dumps(dict(arm='legacy', paths=n, schedule=SPEC, waterfall=dict(n=3.0), p=0.75, bases=bases, results=out), indent=1))
