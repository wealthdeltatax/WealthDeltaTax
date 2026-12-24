"""214c diagnostic: does the household arm net refunds inside its tax line? One fixed schedule (the 207c driver's), `n` paths, seed 20261118, `core_run(full=True)`.
For each grid point and setting it records the arm's `run['tax']` and `run['refund']`, checks them against the walk's own line-level assessments (a second walk, phase by phase, with a recorder
as `tap`), and asks the waterfall and the A3 reserve what they do with them. A study driver, not a run.
Run from the repo root:  NPY_DISABLE_CPU_FEATURES=X86_V4 python -I results/214c-household-refunds/diagnostic.py [paths]
Writes diagnostic.json (every setting) and refunds_by_year.csv (median_mid, market paths on) beside itself."""
import sys, types
sys.path.insert(0, 'model')
from model_v3 import numerics  # noqa: F401
import csv, json
from dataclasses import replace
from pathlib import Path
import numpy as np
from model_v3 import run as RUN
from model_v3.core import returns as rt, revenue as rv, fund_design as fd, waterfall as wf
from model_v3.runner import runner as R, switches as sw

HERE = Path(__file__).resolve().parent
n = int(sys.argv[1]) if len(sys.argv) > 1 else 200
SPEC = dict(k_ln=1.0, tau_0=0.04, tau_m=0.9, ratio=0.5)
SETTINGS = {'run default (fixed class gains)': {}, 'fund_return market': {'fund_return': 'market'}, 'gdp_paths indep': {'gdp_paths': 'indep'}, 'paths (market-return risk)': {'paths': True}}
LINES = ('tax', 'refund', 'death_tax', 'heir', 'death_B', 'death_D')


class Lines:
    """A `tap` that keeps each year's line-level assessment `pt` (before the sign split), weighted and summed the way run_lines does: net, positive part and negative part, billions (T, P)."""
    def __init__(self, base, T, P, n_phase):
        self.w, self.A, self.P, self.L = base.weights / n_phase, base.adults_k.sum(), P, len(base.labels)
        self.net, self.pos, self.neg = (np.zeros((T, P)) for _ in range(3))
    def add(self, kind, fl, s=None): pass
    def year(self, i, t, W0, pt):
        pt = np.where(np.abs(pt) < 1e-12, 0.0, pt)
        for k, x in (('net', pt), ('pos', np.maximum(pt, 0.0)), ('neg', np.minimum(pt, 0.0))):
            getattr(self, k)[t - 1] += (self.w[None, :] * x.reshape(self.P, self.L)).sum(axis=1) * self.A


def ask(fn):
    try:
        fn()
        return 'accepted'
    except ValueError as e:
        return f'refused: {e}'


g = RUN.setup(types.SimpleNamespace(size='rough', arm='household', point=list(RUN.POINTS), paths=n, o1e_draws=0))
out, years = {}, []
for point in RUN.POINTS:
    base = RUN.arm_ctx(g, point)
    th = base.centre
    gr = rt.ar1_paths(rt.streams(20261118)['tornado_crn'], th[R.RET['mean']], th[R.RET['sd']], th[R.RET['phi']], R.T, n)
    gdp_g = np.full(gr.shape, base.gdp_g)
    for name, extra in SETTINGS.items():
        ctx = replace(base, arm={**base.arm, **extra})
        raw = R.core_run(ctx, th, SPEC, gr, gdp_g, full=True)
        run = raw.run
        tax, ref = run['tax'], run['refund']
        # the second walk: the same hook and base, one phase at a time, the recorder as tap
        lam = {**R.env_of(ctx, th).lam, **sw.phase_kw(ctx.arm)}
        rec = Lines(raw.base, *gr.shape, lam.get('n_phase', 6))
        ar = R.ab.build(ctx.arm, ctx, th, raw.base, gr, raw.gdp_g)
        rv.run_lines(raw.base, raw.rate, gr, raw.gdp_g, ar.c, hook=ar.make(), tap=rec, batch=False, **lam)
        refunds = -ref
        row = dict(tax_bn=float(tax.sum()), refund_bn=float(ref.sum()), refund_cells=int((ref < 0).sum()), cells=int(ref.size),
                   paths_with_a_refund=int((ref < 0).any(axis=0).sum()), refund_share_of_gross_tax_pct=float(100 * refunds.sum() / tax.sum()),
                   tax_min=float(tax.min()), refund_max=float(ref.max()),
                   gap_net_bn=float(np.abs(tax + ref - rec.net).max()), gap_tax_bn=float(np.abs(tax - rec.pos).max()), gap_refund_bn=float(np.abs(ref - rec.neg).max()),
                   negative_death_flows={k: int((run[k] < 0).sum()) for k in LINES[2:]},
                   a3_reserve=ask(lambda: fd.reserve_unit(tax + ref, dict(a='A3', w=5), refunds)),
                   waterfall_with_ledger=ask(lambda: wf.waterfall_fund(tax, refunds, gr, run['gdp_index'] * ctx.gdp0, {}, led=run['ledger'])))
        out.setdefault(point, {})[name] = row
        if point == 'median_mid' and name.startswith('paths'):
            for t in range(len(tax)):
                gross, back = tax[t].sum(), refunds[t].sum()
                per = np.where(tax[t] > 0, 100 * refunds[t] / np.where(tax[t] > 0, tax[t], 1.0), np.nan)
                years.append(dict(year=t + 1, gross_tax_bn_mean=tax[t].mean(), refund_bn_mean=refunds[t].mean(), refund_share_of_gross_tax_pct=100 * back / gross if gross > 0 else np.nan,
                                  paths_with_a_refund_pct=100 * float((refunds[t] > 0).mean()), paths_refunds_above_gross_tax_pct=100 * float((refunds[t] > tax[t]).mean())))
(HERE / 'diagnostic.json').write_text(json.dumps(dict(paths=n, seed=20261118, schedule=SPEC, results=out), indent=1) + '\n', encoding='utf-8')
with open(HERE / 'refunds_by_year.csv', 'w', newline='', encoding='utf-8') as f:
    wr = csv.DictWriter(f, fieldnames=list(years[0]), lineterminator='\n')
    wr.writeheader()
    wr.writerows({k: (v if k == 'year' else round(float(v), 4)) for k, v in row.items()} for row in years)
for point, rows in out.items():
    for name, r in rows.items():
        print(f"{point:12} {name:32} refunds {r['refund_share_of_gross_tax_pct']:7.2f}% of gross tax, paths {r['paths_with_a_refund']:3}/{n}, gaps {max(r['gap_net_bn'], r['gap_tax_bn'], r['gap_refund_bn']):.1e}, "
              f"tax_min {r['tax_min']:.3g}, A3 {r['a3_reserve'][:8]}, waterfall {r['waterfall_with_ledger'][:7]}, neg death {sum(r['negative_death_flows'].values())}")
y = {r['year']: r for r in years}
for t in (1, 2, 3, 5, 10, 25, 50, 75, 100):
    print({k: (v if k == 'year' else round(float(v), 2)) for k, v in y[t].items()})
