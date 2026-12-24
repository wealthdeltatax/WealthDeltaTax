"""217c screening sweep of the new fund (waterfall, 213c) and the replacement rule (208c). EXPLORATORY: a 200-path directional screen, not tail probabilities, not the first official run, no central x.
One schedule (the 207c one: tau_0 0.04, tau_m 0.9, k_ln 1, ratio 0.5, a point of the lever grid); `median_mid`; seed 20261118; running cost o held at I-D8m central (20 bp of fund assets) through stage 1.
A grid of settings: x (I-D8o), n (I-D8l), extra-cut case E0 to E3 (I-D8s), p (I-D8q), o (I-D8m). Each point calls `core_run` with `ctx.fund` = fund_switches.setting('waterfall', replacement=<the three phase-two taxes>, rows=...),
exactly the runner's wiring (216c); no model code changes. Writes under --out: `<arm>_points.json` (the settings and the aggregate measures of every point) and `<arm>_paths.npz` (the per-path event
records of every point, so a new measure is computed offline without a rerun).
Run from the repo root:  NPY_DISABLE_CPU_FEATURES=X86_V4 python -I results/217c-screening/sweep.py --arm legacy|household [--paths 200] [--stage 1|smoke] [--workers N] [--out results/217c-screening]"""
import sys, types, json, time, argparse, itertools, subprocess, multiprocessing as mp
sys.path.insert(0, 'model')
from model_v3 import numerics  # noqa: F401
from dataclasses import replace
import numpy as np
from model_v3 import run as RUN
from model_v3.core import returns as rt
from model_v3.runner import runner as R, fund_switches as fs

SPEC = dict(k_ln=1.0, tau_0=0.04, tau_m=0.9, ratio=0.5)
TAXES = ('income_tax', 'nics', 'vat')                    # the phase-two taxes, as the 208c driver and 216c's --replacement name them
SEED, POINT = 20261118, 'median_mid'
QS, GROUPS = (0.5, 0.9, 1.0), ('six', 'all')
ap = argparse.ArgumentParser()
ap.add_argument('--arm', choices=('legacy', 'household'), required=True); ap.add_argument('--paths', type=int, default=200)
ap.add_argument('--stage', default='1'); ap.add_argument('--family', default='', help='stage 2: X (x 1 to 10), P (p), N (n), O (o); one family changed at a time against the stage 1 settings'); ap.add_argument('--workers', type=int, default=1); ap.add_argument('--out', default='results/217c-screening')


def points(stage):
    """Stage 1 (brief 217c): x in {1, 2, 5, 10}, n in {0, 1, 3}, case E0 to E3, p 0.75, o 20 bp: 48 points. `smoke`: 4 of them."""
    g = [dict(x=x, n=n, case=c, p=0.75, o=20.0) for x, n, c in itertools.product((1, 2, 5, 10), (0, 1, 3), (0, 1, 2, 3))]
    if stage == '2':
        base, fam = dict(n=3, p=0.75, o=20.0), FAMILY
        var = dict(X=[{}], P=[dict(p=v) for v in (0.5, 0.9, 1.0)], N=[dict(n=v) for v in (0, 1, 2, 5)], O=[dict(o=v) for v in (5.0, 55.0)])[fam]   # the stage 1 settings are n 3, p 0.75, o 20; X is the base
        return [dict(x=x, case=c, **{**base, **v}) for v in var for x in range(1, 11) for c in (0, 1, 2, 3)]
    return g if stage == '1' else [g[0], g[-1], dict(x=5, n=3, case=3, p=0.75, o=20.0), dict(x=5, n=3, case=1, p=0.75, o=0.0)]


def key(pt):
    return f"x{pt['x']}_n{pt['n']}_E{pt['case']}_p{pt['p']:g}_o{pt['o']:g}"


def setup(arm, n):
    a = types.SimpleNamespace(size='rough', arm=arm, point=[POINT] if arm == 'household' else None, paths=n, o1e_draws=0, fund='waterfall', replacement=','.join(TAXES))
    g = RUN.setup(a)
    ctx = RUN.arm_ctx(g, g.pts[0])
    th = ctx.centre
    gr = rt.ar1_paths(rt.streams(SEED)['tornado_crn'], th[R.RET['mean']], th[R.RET['sd']], th[R.RET['phi']], R.T, n)
    return ctx, th, gr, np.full(gr.shape, ctx.gdp_g)


def per_path(r):
    """The per-path event record of one run: (P,) arrays only."""
    f, rp = r['fund'], r['repl']
    rec = {k: np.asarray(f[k]) for k in ('fill', 's_fill', 'l_fill', 'refund_unpaid_year', 'refund_unpaid_n', 'cost_unpaid_year', 'cost_unpaid_n', 's_zero_after_refunds_year', 's_zero_after_refunds_n', 'l_backstop_year', 'l_backstop_n',
                                         'l_below_year', 'l_below_n', 's_below_n', 'political_year', 'political_n', 'cap_violations', 'insolvent_year')}
    rec |= {k: np.asarray(f[k]).sum(axis=0) for k in ('unmet', 'unpaid', 'dL_refund', 'dL_S', 'dL_plan', 'dL_repl', 'cost_paid', 'release', 'extra_used')}
    rec |= {f'T_{g}_{q:g}': np.asarray(rp['T'][(g, q)]) for g in GROUPS for q in QS}
    rec |= {k: np.asarray(rp[k]) for k in ('start_year', 'paused_years', 'longest_pause')}
    rec['phi_six_end'], rec['phi_all_end'] = np.asarray(rp['phi_six'])[-1], np.asarray(rp['phi_all'])[-1]
    rec['n_binds_share'] = (np.asarray(f['L_target']) > 3.0 * np.asarray(f['A']) * (1 + 1e-9) + 1e-12).mean(axis=0)            # share of years the n term sets L* (l = 3, I-D8h central)
    rec['D_over_3A_max'] = np.where(np.asarray(f['A']) > 0, np.asarray(f['D']) / np.where(np.asarray(f['A']) > 0, 3.0 * np.asarray(f['A']), 1.0), 0.0).max(axis=0)
    rec['fund_fail'] = (rec['refund_unpaid_year'] > 0) | (rec['cost_unpaid_year'] > 0)
    return {k: np.asarray(v, float) if np.asarray(v).dtype == bool else np.asarray(v) for k, v in rec.items()}


def agg(rec):
    """The aggregate measures of one point (section 9 of the specification); the 75% line is stated beside both failure shares."""
    q = lambda a: [float(np.percentile(a, p)) for p in (10, 50, 90)] if len(a) else None
    out = {}
    for g in GROUPS:
        for qq in QS:
            t = rec[f'T_{g}_{qq:g}']
            out[f'T_{g}_{qq:g}'] = dict(p10_p50_p90=q(t[t > 0]), never_share=float((t == 0).mean()))
    for k in ('fill', 's_fill', 'l_fill'):
        out[k] = dict(p10_p50_p90=q(rec[k][rec[k] > 0]), never_share=float((rec[k] == 0).mean()))
    ff, pol = rec['fund_fail'] > 0, rec['political_n'] > 0
    out |= dict(fund_failure_share=float(ff.mean()), fund_closed_share=float(1 - ff.mean()), closure_75_met=bool(1 - ff.mean() >= 0.75),
                refund_unpaid_share=float((rec['refund_unpaid_year'] > 0).mean()), cost_unpaid_share=float((rec['cost_unpaid_year'] > 0).mean()),
                s_empty_share=float((rec['s_zero_after_refunds_year'] > 0).mean()), l_backstop_share=float((rec['l_backstop_n'] > 0).mean()), l_backstop_years_mean=float(rec['l_backstop_n'].mean()),
                l_backstop_draw_mean=float(rec['dL_refund'].mean()), unpaid_gbp_bn_sum_mean=float(rec['unpaid'].mean()),
                political_failure_share=float(pol.mean()), political_75_line_met=bool(1 - pol.mean() >= 0.75), political_years_mean=float(rec['political_n'].mean()), political_gbp_bn_sum_mean=float(rec['unmet'].mean()),
                paused_paths_share=float((rec['paused_years'] > 0).mean()), paused_years_mean=float(rec['paused_years'].mean()), longest_pause_median=float(np.median(rec['longest_pause'])),
                l_below_share=float((rec['l_below_year'] > 0).mean()), s_below_years_mean=float(rec['s_below_n'].mean()), start_never_share=float((rec['start_year'] == 0).mean()),
                paused_year_share_mean=float(rec['paused_years'].mean() / R.T), n_binds_share_mean=float(rec['n_binds_share'].mean()), D_over_3A_max_median=float(np.median(rec['D_over_3A_max'])),
                cap_violations=int(rec['cap_violations'].sum()), phi_six_end_mean=float(rec['phi_six_end'].mean()))
    return out


CTX, FAMILY = None, ''
FULL = {(5, 0), (5, 1), (5, 3), (1, 0), (10, 0)}          # (x, case) of the five points whose full per-path series are saved (n 3, p 0.75, o 20): the base (x 5, E0), one E1, one E3, x 1 and x 10 at E0


def series(raw, gr):
    """The yearly series of one run, (T, P) each (author, 2026-12-02, for the dashboard): S and L as percent of GDP; the replaced revenue D as percent of GDP (M1d) and the relief (percent of GDP);
    refunds due, paid (S and L) and newly unpaid (pounds billions, real); the net fiscal effect M1 and its parts M1a to M1c (percent of GDP: total tax over GDP is the baseline plus M1, the baseline is not
    in the run record); GDP (pounds billions) and its index; the market return."""
    r, f = raw.r, raw.r['fund']
    gdp = np.asarray(r['gdp'])
    pc = lambda a: 100.0 * np.asarray(a) / gdp
    out = dict(S_pct_gdp=pc(f['S']), L_pct_gdp=pc(f['L']), D_pct_gdp=np.asarray(r['M1d']), relief_pct_gdp=np.asarray(r['relief']), refunds_due=np.asarray(f['due']), refunds_paid=np.asarray(f['paidS']) + np.asarray(f['paidL']),
               unpaid_new=np.asarray(f['unpaid']), M1=np.asarray(r['M1']), M1a=np.asarray(r['M1a']), M1b=np.asarray(r['M1b']), M1c=np.asarray(r['M1c']), gdp_bn=gdp, gdp_index=np.asarray(raw.run['gdp_index']), market_return=np.asarray(gr))
    return {k: np.asarray(v, np.float32) for k, v in out.items()}


def one(pt):
    ctx, th, gr, gd = CTX
    rows = {'I-D8o': pt['x'] / 100.0, 'I-D8l': float(pt['n']), 'I-D8s': pt['case'], 'I-D8q': pt['p'], 'I-D8m': pt['o']}
    c = replace(ctx, fund=fs.setting('waterfall', TAXES, rows))
    t0 = time.time()
    raw = R.core_run(c, th, SPEC, gr, gd, full=True)
    rec = per_path(raw.r)
    ser = series(raw, gr)
    q = {k: np.percentile(v, (10, 50, 90), axis=1).astype(np.float32) for k, v in ser.items()}      # (3, T): p10, median, p90 by year
    full = ser if (pt['x'], pt['case']) in FULL and (pt['n'], pt['p'], pt['o']) == (3, 0.75, 20.0) else None
    return key(pt), pt, rec, agg(rec), time.time() - t0, q, full


if __name__ == '__main__':
    a = ap.parse_args()
    FAMILY = a.family
    t0 = time.time()
    CTX = setup(a.arm, a.paths)
    pts = points(a.stage)
    if a.workers > 1:
        with mp.get_context('fork').Pool(a.workers) as pool:
            res = pool.map(one, pts, chunksize=1)
    else:
        res = [one(p) for p in pts]
    tag = a.arm + ('' if a.stage == '1' else '_' + a.stage + (('_' + a.family) if a.family else ''))
    np.savez_compressed(f'{a.out}/{tag}_paths.npz', **{f'{k}/{f}': v for k, _, rec, _, _, _, _ in res for f, v in rec.items()})
    np.savez_compressed(f'{a.out}/{tag}_series.npz', **{f'q/{k}/{n}': v for k, _, _, _, _, q, _ in res for n, v in q.items()}, **{f'full/{k}/{n}': v for k, _, _, _, _, _, fu in res if fu for n, v in fu.items()})
    json.dump(dict(arm=a.arm, commit=subprocess.run(['git', 'rev-parse', '--short', 'HEAD'], capture_output=True, text=True).stdout.strip(), family=a.family, paths=a.paths, seed=SEED, point=POINT if a.arm == 'household' else None, schedule=SPEC, stage=a.stage, taxes=TAXES, seconds=round(time.time() - t0, 1),
                   seconds_per_point={k: round(sec, 1) for k, _, _, _, sec, _, _ in res}, points={k: dict(settings=pt, measures=m) for k, pt, _, m, _, _, _ in res}), open(f'{a.out}/{tag}_points.json', 'w'), indent=1)
    print(f'{a.arm}: {len(res)} points, {time.time() - t0:.0f} s')
