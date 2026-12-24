"""396c S3: a flow ceiling on the long reserve's draw toward the replaced taxes (model-specs/pace.md section 396c; design results/396c-flow-limited-fund/design.md with the author's rulings, section 9). READ-ONLY on the model files:
288c's own cell code (results/292c-headline/run.py, imported, not changed) runs each cell once per setting on the same 1,000 paths of seed 20261118 (so every row is on the same paths), as results/391c-fund-cap-council/run.py does.
Settings per cell: control in {unreactive, proactive R0 (364c base control at lag 1), proactive R1 (the same with `flow_aware`: the runway scaled by the share of the gap the ceiling funds; only with a flow rule on)}
x stock cap in {none, 5 x GDP (391c, release `replace`)} x flow in {off; share 2, 4, 6 %; gdp g1, g2, g3 % of GDP (--gdp-levels, from the --probe read); smooth k5 2, 4, 6 %; smooth k3 4 %}.
`--probe`: only the two uncapped controls with the rule off, to read the draw toward the replaced taxes as a share of GDP (the `draw_*` columns) that sets the gdp levels (author's ruling 1).
Read: the three failure axes of 382c (results/292c-headline/run.py `axes`), the retired shares, L, how often the ceiling bound (`flow_year_share_pct`), the unmet and carried amounts.
Run on Actions only: NPY_DISABLE_CPU_FEATURES=X86_V4 python -I results/396c-flow-limited-fund/run.py --sit a --x 10 --gdp-levels 1,2,4 --workers N --out out [--smoke | --probe]"""
import sys, os, json, time, argparse, importlib.util, multiprocessing as mp
from pathlib import Path

ap = argparse.ArgumentParser()
ap.add_argument('--sit', required=True, choices=('a', 'b'))
ap.add_argument('--x', type=float, default=10.0)
ap.add_argument('--levy', default='N1')
ap.add_argument('--workers', type=int, default=1)
ap.add_argument('--out', default='out')
ap.add_argument('--gdp-levels', default='', help='three percents of GDP for the gdp form, from the probe read')
ap.add_argument('--probe', action='store_true', help='the uncapped controls only: the draw as a share of GDP')
ap.add_argument('--smoke', action='store_true', help='50 paths, 30 years: a check of the driver, not the study')
ARGS = ap.parse_args()
if ARGS.workers < 0:
    ARGS.workers = max(1, (os.cpu_count() or 2) + ARGS.workers)
sys.path.insert(0, 'model')
_argv = sys.argv
sys.argv = ['x', '--mode', 'full', '--confirm-full', '288c', '--workers', '1', '--chunk', '1000', '--out', '/tmp/_hr_unused']
_s = importlib.util.spec_from_file_location('hr', 'results/292c-headline/run.py')
hr = importlib.util.module_from_spec(_s)
sys.modules['hr'] = hr
_s.loader.exec_module(hr)
sys.argv = _argv
import numpy as np
from model_v3.core import waterfall as wf
from model_v3.runner import fund_switches as FS
from model_v3.core import flow_rule as FR

OUT = Path(ARGS.out)
OUT.mkdir(parents=True, exist_ok=True)
if ARGS.smoke:
    hr.H = 30
N = 50 if ARGS.smoke else 1_000
BASE_CTL = dict(levels=5, r_low=10.0, r_high=30.0, k=3, lag=1, ewma=1, dead=0.0, step=None, dwell=0)          # 364c's base control at lag 1
CAPS = (None, 5.0)                                                                                              # the stock cap (391c): none or 5 x GDP
CONTROLS = (('unreactive', None), ('proactive_R0', BASE_CTL), ('proactive_R1', dict(BASE_CTL, flow_aware=True)))
GDPL = [float(v) for v in ARGS.gdp_levels.split(',') if v] if ARGS.gdp_levels else []
if not ARGS.probe and len(GDPL) != 3:
    sys.exit('--gdp-levels a,b,c (percent of GDP) is needed outside --probe')
FLOWS = [('off', None)] + [(f'share{p}', dict(flow_cap='share', flow_cap_level=p)) for p in (2, 4, 6)] + [(f'gdp{p:g}', dict(flow_cap='gdp', flow_cap_level=p)) for p in GDPL] + \
        [(f'smooth5_{p}', dict(flow_cap='smooth', flow_cap_level=p, flow_cap_k=5)) for p in (2, 4, 6)] + [('smooth3_4', dict(flow_cap='smooth', flow_cap_level=4, flow_cap_k=3))]
CTL, FLOW = [None], [None]
_orig_repl, _orig_kw = FS.repl, FS.kw
FS.repl = lambda ctx: {**_orig_repl(ctx), **({'council': dict(CTL[0])} if CTL[0] is not None else {})}


def _kw(ctx):
    out = _orig_kw(ctx)
    if FLOW[0] is not None:
        out['waterfall'] = {**out['waterfall'], 'flow_cap': FR.setting(FLOW[0])}
    return out


FS.kw = _kw


def with_control(base):
    """As results/364c-proactive-council/run.py: a negative level reinstates before D is read, a positive level scales the cap x of the planned step."""
    class ProCouncil(base):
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
q = lambda v, p: float(np.percentile(np.asarray(v, float), p)) if np.size(v) else float('nan')


def summarize(c, raw, hk, ctx0, th2):
    f, gdp = raw.r['fund'], np.asarray(raw.r['gdp'], float)
    T, P = gdp.shape
    ex = hr.extract(c, raw, hk, ctx0, th2, full=False)
    ax = hr.axes(ex['series'], ex['times'])
    names = list(hk.names)
    Lp = 100.0 * np.asarray(f['L'], float) / gdp
    six, nine = hk.phi_group(names[:6]), hk.phi_group(None)
    r = {'paths': P, 'horizon': T, 'ever_breach_pct': 100.0 * ax['paths_with_breach']}
    for fam in ('severity', 'persistence', 'runway'):
        for k, v in ax[fam].items():
            r[f'{fam[:3]}_{k.replace(" ", "_")}_pct'] = 100.0 * v
    for y in (100, 200, 300):
        i = min(y - 1, T - 1)
        r.update({f'six_y{y}_mean_pct': 100.0 * float(six[i].mean()), f'six_y{y}_p50_pct': 100.0 * q(six[i], 50), f'nine_y{y}_mean_pct': 100.0 * float(nine[i].mean()), f'nine_y{y}_p50_pct': 100.0 * q(nine[i], 50)})
    r.update(L_y100_p50=q(Lp[min(99, T - 1)], 50), L_y200_p50=q(Lp[min(199, T - 1)], 50), L_y300_p50=q(Lp[-1], 50), L_max_p50=q(Lp.max(axis=0), 50), L_max_p90=q(Lp.max(axis=0), 90))
    started = np.asarray(hk.STARTED, bool)
    draw = (np.asarray(f['dL_repl'], float) + np.asarray(f['dL_plan'], float)) / gdp                         # the draw toward the replaced taxes, a share of GDP
    dm = np.where(started, draw, 0.0).max(axis=0)
    r.update(draw_max_p50_pct=100.0 * q(dm, 50), draw_max_p90_pct=100.0 * q(dm, 90), draw_max_p99_pct=100.0 * q(dm, 99), draw_started_mean_pct=100.0 * float(draw[started].mean()) if started.any() else float('nan'),
             draw_started_p90_pct=100.0 * q(draw[started], 90) if started.any() else float('nan'), unmet_started_year_share_pct=100.0 * float(((np.asarray(f['unmet'], float) / gdp > 1e-9) & started).sum() / max(started.sum(), 1)))
    if started.any():                                                                                                 # the draw's spread (the probe's reason): pooled started-year quantiles, per-path medians, and the mean by year band
        r.update({f'draw_started_p{k}_pct': 100.0 * q(draw[started], k) for k in (10, 25, 50, 75)})
        pm = np.array([np.median(draw[started[:, j], j]) if started[:, j].any() else np.nan for j in range(P)])
        r.update({f'draw_pathmed_p{k}_pct': 100.0 * float(np.nanpercentile(pm, k)) for k in (10, 50, 90)})
        for a0, b0 in ((1, 10), (11, 30), (31, 60), (61, 100), (101, 200), (201, 300)):
            m = started[a0 - 1:b0]
            r[f'draw_y{a0}_{b0}_mean_pct'] = 100.0 * float(draw[a0 - 1:b0][m].mean()) if m.any() else float('nan')
    if 'flow_unmet' in f:
        fu, fc = np.asarray(f['flow_unmet'], float) / gdp, np.asarray(f['flow_carry'], float) / gdp
        r.update(flow_paths_pct=100.0 * float((fu > 1e-9).any(axis=0).mean()), flow_year_share_pct=100.0 * float(((fu > 1e-9) & started).sum() / max(started.sum(), 1)), flow_first_year_p50=q((fu > 1e-9).argmax(axis=0)[(fu > 1e-9).any(axis=0)] + 1, 50),
                 flow_unmet_pct_gdp_years_mean=100.0 * float(fu.sum(axis=0).mean()), flow_carry_max_p90_pct=100.0 * q(fc.max(axis=0), 90), flow_room_mean_pct_gdp=100.0 * float((np.asarray(f['flow_room'], float) / gdp)[started].mean()) if started.any() else float('nan'))
    if 'cap_cut' in f:
        rel = (np.asarray(f['cap_cut'], float) + np.asarray(f['rebate'], float)) / gdp
        bind = rel > 1e-9
        skip = np.asarray(f['cap_skipped'], float) > 1e-9 * gdp if 'cap_skipped' in f else np.zeros_like(bind)
        r.update(bind_paths_pct=100.0 * float(bind.any(axis=0).mean()), bind_year_share_pct=100.0 * float(bind.sum() / max(started.sum(), 1)), bind_first_year_p50=q((bind.argmax(axis=0) + 1)[bind.any(axis=0)], 50),
                 skip_paths_pct=100.0 * float(skip.any(axis=0).mean()), skip_year_share_pct=100.0 * float(skip.sum() / max(started.sum(), 1)), released_pct_gdp_years_mean=100.0 * float(rel.sum(axis=0).mean()),
                 rebate_pct_gdp_years_mean=100.0 * float((np.asarray(f['rebate'], float) / gdp).sum(axis=0).mean()))
    return r


def job(item):
    sit, x, lev, clabel, ctl, g, flabel, flow = item
    t0 = time.time()
    try:
        CTL[0], FLOW[0] = ctl, flow
        c = hr.cell(sit, x=x, levy=lev)
        if g is not None:
            c = dict(c, fcap=wf.cap_setting(dict(fund_cap_gdp=g, cap_release='replace')))
        raw, hk, ctx0, th2, _x = hr.run_cell(c, hr.SEEDS[0], 0, N)
        if ctl is not None and (hk.ctl is None or type(hk).__name__ != 'ProCouncil'):
            raise RuntimeError(f'the run built {type(hk).__mro__[:4]}, not the study hook with the control')
        row = summarize(c, raw, hk, ctx0, th2)
    except Exception as e:
        import traceback
        print('FAILED', item[:3], clabel, g, flabel, repr(e)[:300], flush=True)
        traceback.print_exc()
        return item, None, repr(e)[:300]
    finally:
        CTL[0], FLOW[0] = None, None
    row.update(sit=sit, x=x, levy=lev, control=clabel, cap_x_gdp='none' if g is None else g, flow=flabel)
    print('done', sit, x, lev, clabel, g, flabel, f'{time.time() - t0:.0f} s', hr.peak_mem(), flush=True)
    return item, row, None


def fmt(v):
    if isinstance(v, str) or v is None:
        return v or ''
    v = float(v)
    return '' if v != v else (str(int(v)) if v == int(v) and abs(v) < 1e9 else f'{v:.5g}')


def main():
    t0 = time.time()
    caps = (None, 5.0) if ARGS.smoke else CAPS
    fl = FLOWS[:1] if ARGS.probe else (FLOWS[:1] + FLOWS[1:2] + FLOWS[4:5] + FLOWS[7:8]) if ARGS.smoke else FLOWS
    cts = CONTROLS[:2] if ARGS.probe else CONTROLS
    jobs = [(ARGS.sit, ARGS.x, ARGS.levy, cl, ctl, g, fn, fv) for cl, ctl in cts for g in ((None,) if ARGS.probe else caps) for fn, fv in fl if not (cl == 'proactive_R1' and fv is None)]
    print(f'396c: {len(jobs)} jobs, {N} paths, horizon {hr.H}, workers {ARGS.workers}', flush=True)
    res = list(mp.get_context('fork').Pool(ARGS.workers, maxtasksperchild=1).imap_unordered(job, jobs, chunksize=1)) if ARGS.workers > 1 else [job(j) for j in jobs]
    ok = [r for _, r, e in res if r is not None]
    failed = [dict(job=[str(v) for v in i[:3]] + [i[3], str(i[5]), i[6]], why=e) for i, r, e in res if r is None]
    key = ('sit', 'x', 'levy', 'control', 'cap_x_gdp', 'flow')
    cols = list(key) + sorted({k for r in ok for k in r} - set(key))
    ok.sort(key=lambda r: (r['sit'], r['x'], r['levy'], r['control'], -1 if r['cap_x_gdp'] == 'none' else r['cap_x_gdp'], [n for n, _ in FLOWS].index(r['flow'])))
    tag = f'{ARGS.sit}_x{ARGS.x:g}' + ('_probe' if ARGS.probe else '')
    with open(OUT / f'cells_{tag}.csv', 'w', newline='\n') as fh:
        fh.write(','.join(cols) + '\n')
        for r in ok:
            fh.write(','.join(fmt(r.get(c)) for c in cols) + '\n')
    meta = dict(brief='396c', sit=ARGS.sit, x=ARGS.x, smoke=ARGS.smoke, probe=ARGS.probe, gdp_levels=GDPL, flows=[n for n, _ in FLOWS], horizon=hr.H, seed=hr.SEEDS[0], paths=N, jobs=len(jobs), failed=failed, release='replace', control=BASE_CTL, caps=list(CAPS), wall_s=round(time.time() - t0, 1))
    (OUT / f'meta_{tag}.json').write_text(json.dumps(meta, indent=1, sort_keys=True), encoding='utf-8')
    print(json.dumps(meta, indent=1, sort_keys=True), flush=True)
    if failed:
        sys.exit(1)


if __name__ == '__main__':
    main()
