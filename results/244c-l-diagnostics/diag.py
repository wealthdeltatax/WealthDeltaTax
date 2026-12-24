"""244c: why L drains, five diagnostics on the 217c household screen. Analysis only; NO change under `model/`.
Base point: household arm, `median_mid`, the 217c schedule, x 5% (and 1%), E0, n 3, p 0.75, o 20 bp, 200 paths, seed 20261118 (`sweep.setup`, imported unchanged). Same taxpayer paths in every run: only the assumption under test changes.
How a run is changed without touching `model/`: `revenue.wf.waterfall_fund` is wrapped for the run (and restored) so the driver can (i) override the fund's return `r` or its safe share, (ii) shift the receipts one year
(`lag`), (iii) net the year's receipts against its refunds before S and L are touched (`net`: refunds are paid from the year's receipts first), always keeping the reserve unit A of the unchanged receipts and refunds, and
(iv) keep the arrays the waterfall was given (`CAP`). `revenue.rp.Replacement` is replaced by `Rec`, which also keeps Delta (the cost of the next planned step) each year. With no option the run is the 217c run (equality check).
Items:  1 L in pounds and share of GDP, its yearly bridge, the fund return less GDP growth at -1/0/+1  2 the fund return against the taxpayers' (safe, independent, shared, lagged)  3 L against L*  4 timing  5 running costs.
Run from the repo root:  NPY_DISABLE_CPU_FEATURES=X86_V4 python -I results/244c-l-diagnostics/diag.py [--items 0,1,3] [--paths 200]"""
import sys, json, time, argparse, importlib.util, subprocess, csv
sys.path.insert(0, 'model'); _argv = sys.argv; sys.argv = ['x', '--arm', 'household']
def _load(name, path):
    s = importlib.util.spec_from_file_location(name, path); m = importlib.util.module_from_spec(s); s.loader.exec_module(m); return m
sw = _load('sw', 'results/217c-screening/sweep.py'); s2 = _load('s2', 'results/217c-screening/sweep_series2.py'); s3 = _load('s3', 'results/217c-screening/sweep_series3.py'); s4 = _load('s4', 'results/217c-screening/sweep_series4.py')
sys.argv = _argv
from dataclasses import replace
import numpy as np
from model_v3.core import replacement as rp, waterfall as wf, fund_design as fd, revenue as rv, returns as rt
from model_v3.runner import runner as R, fund_switches as fs

TOL = 1e-9
OUT = 'results/244c-l-diagnostics'
OPT = dict(r=None, lag=False, net=False)               # the assumption of the run in hand; `run()` sets it
CAP, HOOK = {}, [None]
ORIG = wf.waterfall_fund


class Rec(rp.Replacement):
    """The 208c hook, with Delta (the cost of the next planned step, which L* reads through n) kept for every year."""
    def __init__(self, *a, **k):
        super().__init__(*a, **k)
        self.DELTA = np.zeros_like(self.gdp)
        HOOK[0] = self

    def demand(self, t):
        d, delta = super().demand(t)
        self.DELTA[t] = delta
        return d, delta


def shift(a, fill=0.0):
    out = np.empty_like(a); out[0] = fill; out[1:] = a[:-1]; return out


def wrapped(rec, ref, r, gdp=None, cfg=None, hook=None, safe=None, safe_share=0.0, *rest):
    rec, ref, r = np.asarray(rec, float), np.asarray(ref, float), np.asarray(r, float)
    d = wf.check(cfg)[0]
    refp = np.maximum(ref, 0.0)
    A = fd.reserve_unit(rec - refp, d, refp)                                       # the reserve unit of the unchanged receipts and refunds (what the base run uses)
    rec_e, ref_e = rec, ref
    if OPT['lag']:
        rec_e = shift(rec)                                                         # receipts arrive a year late; year 1 has none
    if OPT['net']:                                                                 # refunds paid from the year's receipts first, then S, then L
        rec_e, ref_e = np.maximum(rec_e - refp, 0.0), np.maximum(refp - rec_e, 0.0)
    r_e, ss = (r, safe_share) if OPT['r'] is None else OPT['r'](r, safe, safe_share)
    CAP.clear(); CAP.update(rec=rec, ref=refp, rec_e=rec_e, ref_e=ref_e, g=r, r_used=fd.mix_return(r_e, safe, ss), safe=safe, safe_share=ss, A=A, design=d)
    return ORIG(rec_e, ref_e, r_e, gdp, cfg, hook, safe, ss, *rest, A=A)


def run(ctx, th, gr, gd, x, n=3, p=0.75, o=20.0, case=0, **opt):
    """One run; returns (raw, CAP copy, hook). `opt`: r (override function), lag, net."""
    OPT.update(dict(r=None, lag=False, net=False) | opt)
    rp0, wf0 = rv.rp.Replacement, rv.wf.waterfall_fund
    rv.rp.Replacement, rv.wf.waterfall_fund = Rec, wrapped
    try:
        rows = {'I-D8o': x / 100.0, 'I-D8l': float(n), 'I-D8s': case, 'I-D8q': p, 'I-D8m': o}
        raw = R.core_run(replace(ctx, fund=fs.setting('waterfall', sw.TAXES, rows)), th, sw.SPEC, gr, gd, full=True)
    finally:
        rv.rp.Replacement, rv.wf.waterfall_fund = rp0, wf0
        OPT.update(r=None, lag=False, net=False)
    return raw, dict(CAP), HOOK[0]


def bridge(raw, cap):
    """The yearly change of L by its parts, rebuilt from the recorded flows and the year's cash (E0: no release, no extra cut; the surplus is held in L). Returns {name: (T, P)} and the max |sum of parts - change of L|.
    Order of the year (waterfall.py): return on the opening balances; refunds (S, then L); receipts and carried refund; running cost (cash, then L); S restored (cash, then L); replacement (cash, then L); refill of L; planned cut (cash, then L); the rest of the cash to L."""
    f, rpl = raw.r['fund'], raw.r['repl']
    L, S = np.asarray(f['L']), np.asarray(f['S_short'])
    T, P = L.shape
    r, o = cap['r_used'], float(f['o'])
    L0, S0 = shift(L), shift(S)
    Lr, Sr = L0 * (1 + r), S0 * (1 + r)
    pL, pS, pU = np.asarray(f['paidL']), np.asarray(f['paidS']), np.asarray(f['carried_paid'])
    c1 = cap['rec_e'] - pU
    dueo = o / 10000.0 * (Sr + Lr) + shift(np.asarray(f['cost_unpaid']))
    po = np.minimum(c1, dueo)
    qL = np.asarray(f['cost_paid']) - po
    tS = np.asarray(f['dL_S'])
    cashS = S - (Sr - pS) - tS                                                       # dS - ex: what the restoration took from cash (negative: S above target released to cash)
    c4 = c1 - po - cashS - (np.asarray(f['repl_paid']) - np.asarray(f['dL_repl']))
    rL = np.asarray(f['dL_repl'])
    La5 = Lr - pL - qL - tS - rL
    refill = np.minimum(c4, np.maximum(np.asarray(f['Lt']) - La5, 0.0))
    c5 = c4 - refill
    planned = np.asarray(rpl['planned'])
    pp, pl = np.minimum(c5, planned), np.asarray(f['dL_plan'])
    hold = c5 - pp
    assert np.abs(np.asarray(f['release'])).max() < TOL and np.abs(np.asarray(f['extra_used'])).max() < TOL, 'the bridge is built for E0'
    parts = dict(fund_return=L0 * r, refunds=-pL, running_cost=-qL, S_restoration=-tS, replacement=-rL, refill=refill, planned_cut=-pl, held_above_target=hold)
    err = float(np.abs(sum(parts.values()) - (L - L0)).max())
    chk = float(np.abs(pl - np.minimum(La5 + refill, planned - pp)).max())               # the recorded planned draw from L equals the rebuilt one
    return parts, err, chk, L0


def window_sums(a, wins):
    return {f'{w[0]}-{w[1]}': a[w[0] - 1:w[1]].sum(axis=0) for w in wins}


def equality(ctx, th, gr, gd):
    """The base points (x 5 and x 1, n 3, E0, p 0.75, o 20) through the driver against the saved household_series*.npz (fields and per-path measures; exact equality)."""
    stored = {k: np.load(f'results/217c-screening/household_series{s}.npz') for k, s in (('', ''), ('2', '2'), ('3', '3'), ('4', '4'))}
    res = {}
    for x in (5, 1):
        raw, cap, hook = run(ctx, th, gr, gd, x)
        key = f'x{x}_n3_E0_p0.75_o20'
        fields = {**{f'full/{key}/{k}': v for k, v in sw.series(raw, gr).items()}, **{f'full/{key}/{k}': v for k, v in s2.new_series(raw, ctx)[0].items()},
                  **{f'full/{key}/{k}': v for k, v in s3.series3(raw, gr)[0].items()}}
        sizes = s4.size4(raw)[0]
        pairs = [(stored[k], fk, v) for fk, v in fields.items() for k in ('', '2', '3') if fk in stored[k].files] + [(stored['4'], f'path/{key}/{k}', v) for k, v in sizes.items()]
        bad = [fk for z, fk, v in pairs if not np.array_equal(z[fk], v, equal_nan=True)]
        res[f'x{x}'] = dict(fields_compared=len(pairs), differences=len(bad), differing=bad[:5])
    return res


def pct(a, q=(10, 50, 90)):
    return [float(np.percentile(a, p)) for p in q]


def item1(ctx, th, gr, gd, log):
    """L in pounds and share of GDP, the yearly bridge, and the fund return less GDP growth at -1, 0, +1 points."""
    out, T = {}, gr.shape[0]
    wins = [(1, 20), (21, 40), (41, 60), (61, 80), (81, 100)]
    yrs = (10, 20, 30, 40, 50, 60, 70, 80, 90, 100)
    g_gdp = float(np.mean(gd))
    for x in (5, 1):
        for name, fn in (('base', None), ('spread-1', -0.01), ('spread0', 0.0), ('spread+1', 0.01)):
            opt = {} if fn is None else dict(r=(lambda s: lambda g, safe, ss: (np.full(g.shape, g_gdp + s), 0.0))(fn))
            raw, cap, hook = run(ctx, th, gr, gd, x, **opt)
            f, gdp = raw.r['fund'], np.asarray(raw.r['gdp'])
            L = np.asarray(f['L']); parts, err, chk, L0 = bridge(raw, cap)
            G0 = shift(gdp, gdp[0] / (1 + g_gdp))
            parts_pct = {k: 100 * v / gdp for k, v in parts.items()} | {'gdp_growth_denominator': 100 * L0 * (1 / gdp - 1 / G0)}
            err_pct = float(np.abs(sum(parts_pct.values()) - 100 * (L / gdp - L0 / G0)).max())
            sz = s4.size4(raw)[0]
            rr = cap['r_used']
            pk = L.argmax(axis=0)                                                # peak year (0-based) and the first year at zero after it, per path
            zero = np.array([next((t for t in range(pk[j] + 1, T) if L[t, j] < TOL), -1) for j in range(L.shape[1])])
            dr = zero >= 0
            wsum = lambda a: float(np.mean([a[pk[j] + 1:zero[j] + 1, j].sum() for j in np.where(dr)[0]])) if dr.any() else None
            p2z = dict(paths=int(dr.sum()), peak_bn_mean=float(L.max(axis=0)[dr].mean()) if dr.any() else None, years_peak_to_zero_mean=float((zero[dr] - pk[dr]).mean()) if dr.any() else None,
                       bn={k: wsum(a) for k, a in parts.items()}, pct_gdp={k: wsum(a) for k, a in parts_pct.items()}, peak_pct_gdp_mean=float((100 * L[pk, np.arange(L.shape[1])] / gdp[pk, np.arange(L.shape[1])])[dr].mean()) if dr.any() else None)
            rec = dict(x=x, case=name, fund_return_mean=float(rr.mean()), fund_return_minus_gdp_growth_mean_pp=100 * (float(rr.mean()) - g_gdp), bridge_max_abs_err=err, bridge_pct_max_abs_err=err_pct, planned_draw_rebuild_err=chk,
                       L_bn={y: dict(median=float(np.median(L[y - 1])), mean=float(L[y - 1].mean())) for y in yrs},
                       L_pct_gdp={y: dict(median=float(np.median(100 * L[y - 1] / gdp[y - 1])), mean=float(np.mean(100 * L[y - 1] / gdp[y - 1]))) for y in yrs},
                       L_zero_at_100_share=float((L[-1] < TOL).mean()), L_ever_zero_after_peak_share=float(((L < TOL) & (np.arange(1, T + 1)[:, None] > L.argmax(axis=0)[None, :] + 1)).any(axis=0).mean()),
                       peak_year_median=float(np.median(L.argmax(axis=0) + 1)), peak_bn_median=float(np.median(L.max(axis=0))),
                       political_failure=float((sz['unmet_years'] > 0).mean()), unmet_share_mean=float(sz['unmet_share'].mean()), unmet_pct_gdp_years_mean=float(sz['unmet_pct_gdp_years'].mean()),
                       peak_to_zero=p2z, bridge_bn_mean={k: {w: float(v.mean()) for w, v in window_sums(a, wins).items()} for k, a in parts.items()},
                       bridge_pct_gdp_mean={k: {w: float(v.mean()) for w, v in window_sums(a, wins).items()} for k, a in parts_pct.items()})
            rec['series'] = dict(L_bn_median=[float(v) for v in np.median(L, axis=1)], L_bn_mean=[float(v) for v in L.mean(axis=1)], L_pct_gdp_median=[float(v) for v in np.median(100 * L / gdp, axis=1)], L_pct_gdp_mean=[float(v) for v in (100 * L / gdp).mean(axis=1)], gdp_bn_mean=[float(v) for v in gdp.mean(axis=1)])
            out[f'x{x}/{name}'] = rec
            log(f"item1 x{x} {name}: bridge err {err:.1e} (pct {err_pct:.1e}), planned rebuild err {chk:.1e}, political {rec['political_failure']:.2f}, L median y40 {rec['L_bn'][40]['median']:.0f}")
    return out


def item3(ctx, th, gr, gd, log):
    """L against L*: the parts 3A and n (D + Delta), the ratio, and what the pauses are due to (target growth or asset loss)."""
    out = {}
    for x in (5, 1):
        for n in (0, 1, 3):
            raw, cap, hook = run(ctx, th, gr, gd, x, n=n)
            f, rpl = raw.r['fund'], raw.r['repl']
            L, Lt, A, D = (np.asarray(f[k]) for k in ('L', 'Lt', 'A', 'D'))
            lA = cap['design']['l'] * A
            nDD = float(n) * (D + hook.DELTA)
            assert np.abs(Lt - np.maximum(lA, nDD)).max() < 1e-9, 'L* is not max(l A, n (D + Delta))'
            started, paused = np.asarray(rpl['started']), np.asarray(rpl['paused']) & np.asarray(rpl['started'])
            T, P = L.shape
            p = float(ctx_p(raw))
            cat = dict(target_only=0, assets_only=0, either_alone=0, together_only=0, no_reference=0)
            onset_dlnL, onset_dlnLt = [], []
            for j in range(P):
                t = 0
                while t < T:
                    if paused[t, j]:
                        s = t
                        while t < T and paused[t, j]:
                            t += 1
                        ref = s - 1                                              # the last year before the spell
                        if ref < 0 or not started[ref, j]:
                            cat['no_reference'] += t - s; continue
                        u = s                                                    # the onset year: what started the pause
                        a_alone = L[u, j] < p * Lt[ref, j] - TOL                 # the target frozen at its pre-spell value: still paused? (assets alone)
                        t_alone = L[ref, j] < p * Lt[u, j] - TOL                 # the assets frozen at their pre-spell value: paused? (target alone)
                        cat['either_alone' if a_alone and t_alone else 'assets_only' if a_alone else 'target_only' if t_alone else 'together_only'] += 1
                        if L[s, j] > TOL and L[ref, j] > TOL:
                            onset_dlnL.append(np.log(L[s, j] / L[ref, j])); onset_dlnLt.append(np.log(Lt[s, j] / Lt[ref, j]))
                    else:
                        t += 1
            tot = sum(cat.values())
            depth = np.where(paused & (Lt > TOL), L / np.where(Lt > TOL, Lt, 1.0), np.nan)
            after = started & (Lt > TOL)
            ratio = np.where(after & (L > TOL), L / np.where(Lt > TOL, Lt, 1.0), np.nan)
            n_binds = ((nDD > lA * (1 + 1e-9)) & after).sum() / max(after.sum(), 1)
            sz = s4.size4(raw)[0]
            out[f'x{x}/n{n}'] = dict(x=x, n=n, paused_years_mean=float(paused.sum(axis=0).mean()), paused_path_share=float((paused.sum(axis=0) > 0).mean()), onset_years=tot, paused_L_under_1pct_of_Lt_share=float((depth[np.isfinite(depth)] < 0.01).mean()), paused_L_over_Lt_median=float(np.nanmedian(depth)), paused_L_over_Lt_p90=float(np.nanpercentile(depth, 90)), **{f'share_{k}': (v / tot if tot else None) for k, v in cat.items()},
                                     onset_dlnL_mean=float(np.mean(onset_dlnL)) if onset_dlnL else None, onset_dlnLt_mean=float(np.mean(onset_dlnLt)) if onset_dlnLt else None, onsets=len(onset_dlnL),
                                     n_term_binds_share=float(n_binds), L_over_Lt_median_by_year={y: float(np.nanmedian(ratio[y - 1])) if np.isfinite(ratio[y - 1]).any() else None for y in (10, 20, 30, 40, 50, 60, 80, 100)},
                                     Lt_bn_median={y: float(np.median(Lt[y - 1])) for y in (10, 20, 40, 60, 80, 100)}, lA_bn_median={y: float(np.median(lA[y - 1])) for y in (10, 20, 40, 60, 80, 100)}, nDD_bn_median={y: float(np.median(nDD[y - 1])) for y in (10, 20, 40, 60, 80, 100)},
                                     L_bn_median={y: float(np.median(L[y - 1])) for y in (10, 20, 40, 60, 80, 100)}, political_failure=float((sz['unmet_years'] > 0).mean()), unmet_pct_gdp_years_mean=float(sz['unmet_pct_gdp_years'].mean()))
            log(f"item3 x{x} n{n}: paused years {out[f'x{x}/n{n}']['paused_years_mean']:.1f}, shares target-only {out[f'x{x}/n{n}']['share_target_only']}, assets-only {out[f'x{x}/n{n}']['share_assets_only']}")
    return out


def common(raw, cap, x, name, mask=None):
    """The measures every variant reports (all paths, or the paths in `mask`): shortfall (the 240c measures), fund and refund events, L in pounds and share of GDP, L draws by use."""
    f, r = raw.r['fund'], raw.r
    L, gdp = np.asarray(f['L']), np.asarray(r['gdp'])
    sz = s4.size4(raw)[0]
    parts, err, chk, L0 = bridge(raw, cap)
    m = np.ones(L.shape[1], bool) if mask is None else mask
    mean = lambda a: float(np.asarray(a, float)[m].mean())
    draws = {k: float(-v.sum(axis=0)[m].mean()) for k, v in parts.items() if k in ('refunds', 'running_cost', 'S_restoration', 'replacement', 'planned_cut')}
    out = dict(x=x, case=name, paths=int(m.sum()), political_failure=mean(sz['unmet_years'] > 0), unmet_share_mean=mean(sz['unmet_share']), unmet_pct_gdp_years_mean=mean(sz['unmet_pct_gdp_years']), unmet_years_mean=mean(sz['unmet_years']),
               first_unmet_median=float(np.median(sz['first_unmet_year'][m & (sz['first_unmet_year'] > 0)])) if (m & (sz['first_unmet_year'] > 0)).any() else None,
               unpaid_refund_share=mean(np.asarray(f['refund_unpaid_n']) > 0), unpaid_refund_first_year_median=float(np.median(np.asarray(f['refund_unpaid_year'])[m & (np.asarray(f['refund_unpaid_year']) > 0)])) if (m & (np.asarray(f['refund_unpaid_year']) > 0)).any() else None,
               unpaid_refund_year1_share=mean(np.asarray(f['refund_unpaid_year']) == 1), unpaid_refund_bn_mean=mean(np.asarray(f['unpaid']).sum(axis=0)), cost_unpaid_share=mean(np.asarray(f['cost_unpaid_n']) > 0),
               L_backstop_share=mean(np.asarray(f['l_backstop_n']) > 0), L_backstop_draw_bn_mean=mean(np.asarray(f['dL_refund']).sum(axis=0)), s_empty_share=mean(np.asarray(f['s_zero_after_refunds_n']) > 0),
               M1a_pct_gdp_years_mean=mean(np.asarray(r['M1a']).sum(axis=0)), refunds_due_bn_mean=mean(np.asarray(f['due']).sum(axis=0)),
               L_bn_median={y: float(np.median(L[y - 1][m])) for y in (10, 20, 30, 40, 60, 80, 100)}, L_pct_gdp_median={y: float(np.median((100 * L[y - 1] / gdp[y - 1])[m])) for y in (10, 20, 30, 40, 60, 80, 100)},
               L_pct_gdp_mean={y: float((100 * L[y - 1] / gdp[y - 1])[m].mean()) for y in (30, 60, 100)}, L_draws_bn_mean=draws, L_draws_total_bn_mean=float(sum(draws.values())), bridge_err=err,
               fund_return_geo_30=float((np.prod(1 + cap['r_used'][:30], axis=0) ** (1 / 30) - 1)[m].mean()), fund_return_geo_100=float((np.prod(1 + cap['r_used'], axis=0) ** (1 / 100) - 1)[m].mean()))
    return out


def item2(ctx, th, gr, gd, log):
    """The fund's return against the taxpayers': the base already shares it (rr == gr, I-D14f = 0); the new cases are safe, independent market, and lagged one year."""
    T, P = gr.shape
    indep = rt.ar1_paths(rt.streams(sw.SEED)['level2_draws'], th[R.RET['mean']], th[R.RET['sd']], th[R.RET['phi']], T, P)
    lagged = shift(gr, th[R.RET['mean']] / 100)
    cases = {'shared (the base)': None, 'safe': lambda g, safe, ss: (g, 1.0), 'independent': lambda g, safe, ss: (indep, 0.0), 'lagged 1 year': lambda g, safe, ss: (lagged, 0.0)}
    out = {}
    tp = np.prod(1 + gr[:30], axis=0) - 1                                                  # the taxpayers' compounded market return, years 1 to 30
    worst = tp <= np.percentile(tp, 10)
    for x in (5, 1):
        for name, fn in cases.items():
            raw, cap, hook = run(ctx, th, gr, gd, x, **({} if fn is None else dict(r=fn)))
            ru = cap['r_used']
            m1a30 = np.asarray(raw.r['M1a'])[:30].sum(axis=0)
            rec = common(raw, cap, x, name)
            rec |= dict(corr_fund_taxpayer_return_yearly_mean=float(np.mean([np.corrcoef(ru[t], gr[t])[0, 1] for t in range(T) if ru[t].std() > 0])) if ru.std() > 0 else None,
                        corr_paths_fund30_vs_M1a30=float(np.corrcoef(np.prod(1 + ru[:30], axis=0), m1a30)[0, 1]) if ru.std() > 0 else None, fund_return_sd=float(ru.std()),
                        worst_decile_taxpayer_return=common(raw, cap, x, name, worst), worst_decile_cut=float(np.percentile(tp, 10)), L_pct_gdp_p10_y30=float(np.percentile(100 * np.asarray(raw.r['fund']['L'])[29] / np.asarray(raw.r['gdp'])[29], 10)))
            out[f'x{x}/{name}'] = rec
            log(f"item2 x{x} {name}: failure {rec['political_failure']:.2f}, unmet pct-gdp-years {rec['unmet_pct_gdp_years_mean']:.0f}, worst decile failure {rec['worst_decile_taxpayer_return']['political_failure']:.2f}, corr {rec['corr_fund_taxpayer_return_yearly_mean']}")
    return out


def item4(ctx, th, gr, gd, log):
    """Timing: the base order (refunds from S and L, then receipts), receipts first (refunds from the year's receipts first), and receipts a year late. The receipts are the year's own assessments (no lag is built in)."""
    out = {}
    for x in (5, 1):
        for name, opt in (('base order', {}), ('receipts before refunds', dict(net=True)), ('receipts one year late', dict(lag=True))):
            raw, cap, hook = run(ctx, th, gr, gd, x, **opt)
            f = raw.r['fund']
            parts, err, chk, L0 = bridge(raw, cap)
            rec = common(raw, cap, x, name)
            rec['receipts_total_bn_mean'] = float(cap['rec_e'].sum(axis=0).mean()); rec['refunds_total_bn_mean'] = float(cap['ref_e'].sum(axis=0).mean())
            rec['L_draws_by_year_bn_mean'] = {k: [float(v) for v in (-a).mean(axis=1)] for k, a in parts.items() if k in ('refunds', 'S_restoration', 'replacement', 'planned_cut', 'running_cost')}
            out[f'x{x}/{name}'] = rec
            log(f"item4 x{x} {name}: failure {rec['political_failure']:.2f}, unmet {rec['unmet_pct_gdp_years_mean']:.0f}, L backstop draw {rec['L_backstop_draw_bn_mean']:.1f}, S empty {rec['s_empty_share']:.2f}, unpaid share {rec['unpaid_refund_share']:.3f}")
    return out


def item5(ctx, th, gr, gd, log):
    """Running costs: o of 0, 5, 20 (base) and 55 basis points of the fund's assets a year."""
    out = {}
    for x in (5, 1):
        for o in (0.0, 5.0, 20.0, 55.0):
            raw, cap, hook = run(ctx, th, gr, gd, x, o=o)
            f = raw.r['fund']
            L, S = np.asarray(f['L']), np.asarray(f['S_short'])
            open_assets = (shift(L) + shift(S)) * (1 + cap['r_used'])                       # the opening balances, revalued: the base of the cost
            cost = np.asarray(f['cost_paid'])
            rec = common(raw, cap, x, f'o {o:g} bp')
            tot = rec['L_draws_total_bn_mean']
            rec |= dict(o_bp=o, cost_paid_bn_mean=float(cost.sum(axis=0).mean()), cost_over_opening_assets_bp=float(1e4 * np.nanmean(cost.sum(axis=0) / np.where(open_assets.sum(axis=0) > 0, open_assets.sum(axis=0), np.nan))),
                        cost_over_receipts_pct=float(100 * np.mean(cost.sum(axis=0) / cap['rec_e'].sum(axis=0))), cost_share_of_L_drawdown_pct=float(100 * rec['L_draws_bn_mean']['running_cost'] / tot) if tot > 0 else None,
                        cost_unpaid_bn_mean=float(np.asarray(f['cost_unpaid']).max(axis=0).mean()))
            out[f'x{x}/o{o:g}'] = rec
            log(f"item5 x{x} o{o:g}: failure {rec['political_failure']:.2f}, unmet {rec['unmet_pct_gdp_years_mean']:.1f}, cost {rec['cost_paid_bn_mean']:.1f} bn, {rec['cost_over_opening_assets_bp']:.1f} bp of assets")
    return out


def ctx_p(raw):
    return 0.75                                                                      # the pause level of every run here (I-D8q)


ITEMS = {1: item1, 2: item2, 3: item3, 4: item4, 5: item5}

if __name__ == '__main__':
    ap = argparse.ArgumentParser(); ap.add_argument('--items', default='0,1,3'); ap.add_argument('--paths', type=int, default=200)
    a = ap.parse_args(_argv[1:])
    t0 = time.time()
    log = lambda s: print(f'[{time.time() - t0:5.0f} s] {s}', flush=True)
    ctx, th, gr, gd = sw.setup('household', a.paths)
    res = {}
    try:
        res = json.load(open(f'{OUT}/results.json'))
    except FileNotFoundError:
        pass
    res['meta'] = dict(commit=subprocess.run(['git', 'rev-parse', '--short', 'HEAD'], capture_output=True, text=True).stdout.strip(), paths=a.paths, seed=sw.SEED, schedule=sw.SPEC, gdp_growth=float(np.mean(gd)), fund_return_mean_base=float(gr.mean()), fund_return_sd_base=float(gr.std()))
    for i in (int(v) for v in a.items.split(',')):
        if i == 0:
            res['equality'] = equality(ctx, th, gr, gd); log(f"equality: {res['equality']}")
        else:
            res[f'item{i}'] = ITEMS[i](ctx, th, gr, gd, log)
        json.dump(res, open(f'{OUT}/results.json', 'w'), indent=1)
    log('done')
