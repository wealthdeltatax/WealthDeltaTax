"""284c S3: how big the credited corporate levy is, on the model's own paths. Runs on Actions (.github/workflows/levy-size.yml):  python -I results/270c-corporate-levy/size_284c.py --out out
It calls core/levy.py (`lines`, the function `runner.core_run` passes to `revenue.revenue`) on the first N paths of the 10,000 the 268c council study uses (seed 20261118, the household arm's draw): the levy depends on the path's real return and GDP growth and on three register values (I-D7e, I-D7f, tau_0), not on the household walk, so no model run is needed beyond the draw. The wiring into M1b and the fund is tested in tests/model/model_v3/test_levy.py (L6).
Reports: net and gross levy by decade (p10, median, mean, p90 over paths of the decade mean, % of GDP); the 100-year mean as a share of corporation tax retired (I-D7b) and of the operating surplus (a study input, below); the gap to 2.82; `anchored` against `compound` market cap; the register points of s_in and market cap over GDP; the stop test of the brief (model gross against the guru's 0.34% at tau 4%: a factor of two is 0.17 to 0.68).
Not a model input: GOS_PCT, gross operating surplus of all corporations, 2025: 20.4% of GDP (283r, ONS), a denominator for one memo line."""
import sys, os, json, argparse, importlib.util
import numpy as np

ap = argparse.ArgumentParser(); ap.add_argument('--out', required=True); ap.add_argument('--paths', type=int, default=1000); A = ap.parse_args()
sys.path.insert(0, 'model')
sys.argv = ['x', 'checks']
s = importlib.util.spec_from_file_location('run268', 'results/268c-council-scenario/run.py'); m = importlib.util.module_from_spec(s); sys.modules['run268'] = m; s.loader.exec_module(m)
from model_v3.core import levy as lv

GOS_PCT, GURU_GROSS, SEED = 20.4, 0.34, 20261118
levers = json.load(open('model/model_v3/levers.json'))
tau = float(levers['axes']['tau_0'][0])
ctx, th, gr, gd = m.context(SEED, 10_000)
g, gg = np.asarray(gr)[:, :A.paths], np.asarray(gd)[:, :A.paths]
T, P = g.shape
need = ('I-D7a', 'I-D7b', 'I-D7e', 'I-D7f')
rows = {k: float(th[k]) if k in th else float(ctx.reg[k].central) for k in need}      # I-D7b is not in the run's theta: the register's central value
dec = [(a, a + 10) for a in range(0, T, 10)]
q = lambda x: [float(np.percentile(x, 10)), float(np.median(x)), float(np.mean(x)), float(np.percentile(x, 90))]


def run(mode, **over):
    t = {**th, **over}
    o = lv.lines(dict(tau=tau, mc=mode), t, g, gg)
    return {k: dict(decades=[q(v[a:b].mean(axis=0)) for a, b in dec], all=q(v.mean(axis=0))) for k, v in o.items()}, o


out = dict(commit=os.popen('git rev-parse --short HEAD').read().strip(), seed=SEED, paths=P, years=T, tau=tau, rows=rows, goss_pct=GOS_PCT)
base, o = run('anchored')
comp, oc = run('compound')
out['anchored'], out['compound'] = base, comp
net, gross = base['net']['all'][2], base['gross']['all'][2]
out['summary'] = dict(net_mean=net, gross_mean=gross, v2_gap_pct_of_2p82=100 * net / rows['I-D7a'], share_of_corporation_tax=100 * net / rows['I-D7b'], gross_share_of_operating_surplus=100 * gross / GOS_PCT,
                      guru_gross=GURU_GROSS, ratio_to_guru=gross / GURU_GROSS, within_factor_two=bool(GURU_GROSS / 2 <= gross <= GURU_GROSS * 2),
                      loss_years_zero=bool((o['gross'][g <= 0.0] == 0.0).all()), share_of_path_years_in_loss=float((g <= 0.0).mean()))
out['compound_vs_anchored_decade_mean_change'] = [float(c[2] / a[2] - 1) if a[2] > 0 else None for a, c in zip(base['net']['decades'], comp['net']['decades'])]
out['mc_drift_mean_ratio_year100'] = float(np.mean(np.cumprod((1 + g) / (1 + gg), axis=0)[-1]))
grid = []
for s_in in (11.6, 30.0, 41.2):
    for mc in (63.6, 84.1, 175.3):
        r, _ = run('anchored', **{'I-D7f': s_in, 'I-D7e': mc})
        grid.append(dict(s_in=s_in, mc_gdp=mc, net_mean=r['net']['all'][2], gross_mean=r['gross']['all'][2]))
out['grid'] = grid
os.makedirs(A.out, exist_ok=True); json.dump(out, open(f'{A.out}/size.json', 'w'), indent=1)
f = lambda x: f'{x:.3f}'
md = [f'# 284c S3 size of the credited levy (commit {out["commit"]}, seed {SEED}, {P} paths, {T} years, tau {tau}, % of GDP)', '',
      f'Register rows read: I-D7a {rows["I-D7a"]}, I-D7b {rows["I-D7b"]}, I-D7e {rows["I-D7e"]}, I-D7f {rows["I-D7f"]}.', '', '## Summary', '', '| figure | value |', '|---|---:|']
md += [f'| {k} | {f(v) if isinstance(v, float) else v} |' for k, v in out['summary'].items()]
for name, d in (('anchored', base), ('compound', comp)):
    for k in ('net', 'gross'):
        md += ['', f'## {k} levy by decade, market cap {name} (p10 / median / mean / p90 over paths of the decade mean)', '', '| years | p10 | median | mean | p90 |', '|---|---:|---:|---:|---:|']
        md += [f'| {a + 1} to {b} | ' + ' | '.join(f(x) for x in d[k]['decades'][i]) + ' |' for i, (a, b) in enumerate(dec)] + ['| 1 to 100 | ' + ' | '.join(f(x) for x in d[k]['all']) + ' |']
md += ['', '## compounding against anchored, net, change of the decade mean', '', ' | '.join(f'{x:+.1%}' if x is not None else 'n/a' for x in out['compound_vs_anchored_decade_mean_change']), '',
       f'Mean market-cap to GDP multiple at year 100 under compounding: {out["mc_drift_mean_ratio_year100"]:.2f}.', '', '## Register points (anchored; net mean / gross mean, 100 years)', '', '| s_in % | market cap % GDP | net | gross |', '|---:|---:|---:|---:|']
md += [f'| {x["s_in"]} | {x["mc_gdp"]} | {f(x["net_mean"])} | {f(x["gross_mean"])} |' for x in grid]
open(f'{A.out}/tables.md', 'w').write('\n'.join(md) + '\n'); print('\n'.join(md))
