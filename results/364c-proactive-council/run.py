"""364c S3: the proactive council beside the unreactive baseline, over 288c's grid. READ-ONLY on the model: 288c's own cell code (results/292c-headline/run.py, imported, not changed) runs each cell once with the control off (the unreactive cell,
the same paths) and with the control on; the only change is the lever `council_control`, put in the replacement spec through `fund_switches.repl` and a subclass of the study council hook (`ProCouncil`) that makes the level scale the cap and
reinstate retired taxes (core/replacement.py `_reinstate`; the model's own `Replacement.demand` is not the headline hook's). Design: results/364c-proactive-council/design.md.

Run on Actions only: NPY_DISABLE_CPU_FEATURES=X86_V4 python -I results/364c-proactive-council/run.py --stage grid|variants --workers N --out out [--smoke]
  grid      the 24 cells (x 5, 10, 20, 30 by levy N1, N2, N3, situations a, b): the unreactive cell and the base control at lag 0, 1 and 3 years.
  variants  the reference (x 10, N1) and x 20 N1, both situations, lag 1: one change at a time from the base control (levels, k, ewma, dead band, step limit, dwell, the runway bands).
Paths: the first 1,000 of seed 20261118 (a cell of run 8 has 3 seeds; here the unreactive and the reactive cell see the same paths, so the pair is exact). Output: cells.csv (one row a cell and setting), paths_<stage>.csv.gz is not written (aggregates only), meta.json."""
import sys, os, json, time, argparse, importlib.util, multiprocessing as mp
from pathlib import Path

ap = argparse.ArgumentParser()
ap.add_argument('--stage', required=True, choices=('grid', 'variants'))
ap.add_argument('--workers', type=int, default=1)
ap.add_argument('--out', default='out')
ap.add_argument('--smoke', action='store_true', help='50 paths, 30 years, two cells: a check of the driver, not the study')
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
from model_v3.runner import fund_switches as FS

OUT = Path(ARGS.out)
OUT.mkdir(parents=True, exist_ok=True)
SMOKE = ARGS.smoke
if SMOKE:
    hr.H = 30
N = 50 if SMOKE else 1_000
BREACH = 0.01                                            # % of GDP: 288c's materiality tier
BASE_CTL = dict(levels=5, r_low=10.0, r_high=30.0, k=3, lag=0, ewma=1, dead=0.0, step=None, dwell=0)
CTL = [None]                                             # the control's settings for the cell being run (None: off, the unreactive cell)
_orig_repl = FS.repl
FS.repl = lambda ctx: {**_orig_repl(ctx), **({'council': dict(CTL[0])} if CTL[0] is not None else {})}


def with_control(base):
    """The study council hook with the control: a negative level reinstates before D is read, a positive level scales the cap x of the planned step (the headline hook's own `demand` is parallel and has no level). The headline runs the
    council-scenario class (`Scenario` over `Stall` over `Council`), so the control is put on top of whichever of these the run builds, and `job` checks that the hook it got is one of ours."""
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


def q(v, p):
    v = np.asarray(v, float)
    return float(np.percentile(v, p)) if v.size else float('nan')


def times(T, H):
    """(P,) first-year values with 0 (never within the horizon) read as H + 1: right-censored, never dropped."""
    return np.where(np.asarray(T) > 0, T, H + 1).astype(float)


def summarize(raw, hk, H):
    f, gdp = raw.r['fund'], np.asarray(raw.r['gdp'], float)
    T, P = gdp.shape
    a = lambda k: np.asarray(f[k], float)
    un, Lp = 100.0 * a('unmet') / gdp, 100.0 * a('L') / gdp
    br = un > BREACH
    fb = np.where(br.any(axis=0), br.argmax(axis=0) + 1, 0)
    mg = un.max(axis=0)
    names = list(hk.names)
    six, nine = times(hk.time(1.0, names[:6]), H), times(hk.time(1.0, None), H)
    start = np.asarray(hk.start_year, float)
    r = {'paths': P, 'fail_pct': 100.0 * float((fb > 0).mean()), 'fail100_pct': 100.0 * float(((fb > 0) & (fb <= 100)).mean()), 'first_breach_med': q(fb[fb > 0], 50) if (fb > 0).any() else float('nan'),
         'maxgap_p50': q(mg, 50), 'maxgap_p90': q(mg, 90), 'maxgap_p95': q(mg, 95), 'es5': float(np.sort(mg)[-max(1, P // 20):].mean()), 'Lmax_p50': q(Lp.max(axis=0), 50), 'Lmax_p90': q(Lp.max(axis=0), 90),
         'L100_p50': q(Lp[min(99, T - 1)], 50), 'six_p50': q(six, 50), 'six_p10': q(six, 10), 'six_p90': q(six, 90), 'six_never_pct': 100.0 * float((six > H).mean()),
         'nine_p50': q(nine, 50), 'nine_p10': q(nine, 10), 'nine_p90': q(nine, 90), 'nine_never_pct': 100.0 * float((nine > H).mean()),
         'six_from_start_p50': q((six - start + 1)[six <= H], 50) if (six <= H).any() else float('nan'),
         'phi_six_end_p50': q(hk.phi_group(names[:6])[-1], 50), 'phi_nine_end_p50': q(hk.phi_group(None)[-1], 50), 'start_p50': q(start, 50)}
    if hk.ctl is None:
        return r
    for w in (5, 10, 20):
        res = hk.council_result(w)
        st, se = res['stable_year'], res['settled_year']
        ok = st > 0
        r.update({f'stable_w{w}_by100_pct': 100.0 * float(((st > 0) & (st <= 100)).mean()), f'stable_w{w}_by300_pct': 100.0 * float(ok.mean()), f'stable_w{w}_med': q(times(st, H), 50), f'stable_w{w}_p10': q(times(st, H), 10), f'stable_w{w}_p90': q(times(st, H), 90),
                  f'settled_w{w}_by100_pct': 100.0 * float(((se > 0) & (se <= 100)).mean()), f'settled_w{w}_by300_pct': 100.0 * float((se > 0).mean()), f'settled_w{w}_med': q(times(se, H), 50)})
        if w == 10:
            idx = np.where(ok)[0]
            if idx.size:
                y = st[idx] - 1
                r.update(phi_six_at_stable_p50=q(hk.phi_group(names[:6])[y, idx], 50), phi_nine_at_stable_p50=q(hk.phi_group(None)[y, idx], 50), stable_from_start_p50=q(st[idx] - start[idx] + 1, 50),
                         stable_level_top_pct=100.0 * float((res['level'][y, idx] == hk.ctl.h).mean()), stable_level_zero_pct=100.0 * float((res['level'][y, idx] == 0).mean()), stable_level_neg_pct=100.0 * float((res['level'][y, idx] < 0).mean()))
            ids = np.where(se > 0)[0]
            if ids.size:
                ys = se[ids] - 1
                r.update(phi_six_at_settled_p50=q(hk.phi_group(names[:6])[ys, ids], 50), phi_nine_at_settled_p50=q(hk.phi_group(None)[ys, ids], 50), settled_from_start_p50=q(se[ids] - start[ids] + 1, 50),
                         settled_level_top_pct=100.0 * float((res['level'][ys, ids] == hk.ctl.h).mean()), settled_level_zero_pct=100.0 * float((res['level'][ys, ids] == 0).mean()), settled_level_neg_pct=100.0 * float((res['level'][ys, ids] < 0).mean()))
            rev = res['years_reversing'] > 0                                     # the paths that gave back at least once: the others never leave the first level (stable and settled at the start, nothing was tested)
            neg = (hk.ctl.LEVEL < 0) & hk.STARTED
            first_rev = np.where(neg.any(axis=0), neg.argmax(axis=0) + 1, 0)
            r.update(rev_paths=int(rev.sum()), first_reversal_med=q(first_rev[rev], 50) if rev.any() else float('nan'), phi_six_mean_y100=float(hk.phi_group(names[:6])[min(99, T - 1)].mean()), phi_six_mean_y200=float(hk.phi_group(names[:6])[min(199, T - 1)].mean()),
                     phi_six_mean_end=float(hk.phi_group(names[:6])[-1].mean()), phi_nine_mean_y100=float(hk.phi_group(None)[min(99, T - 1)].mean()), phi_nine_mean_y200=float(hk.phi_group(None)[min(199, T - 1)].mean()), phi_nine_mean_end=float(hk.phi_group(None)[-1].mean()))
            sr = rev & (se > 0)
            r.update(rev_settled_by300_pct=100.0 * float(sr.sum() / max(rev.sum(), 1)), rev_settled_med=q(times(np.where(rev, se, 0), H)[rev], 50) if rev.any() else float('nan'),
                     rev_settled_after_first_med=q((se - first_rev + 1)[sr], 50) if sr.any() else float('nan'))
            if sr.any():
                i2 = np.where(sr)[0]
                y2 = se[i2] - 1
                r.update(rev_phi_six_at_settled_p50=q(hk.phi_group(names[:6])[y2, i2], 50), rev_phi_six_at_settled_p10=q(hk.phi_group(names[:6])[y2, i2], 10), rev_phi_six_at_settled_p90=q(hk.phi_group(names[:6])[y2, i2], 90),
                         rev_phi_nine_at_settled_p50=q(hk.phi_group(None)[y2, i2], 50), rev_level_top_pct=100.0 * float((res['level'][y2, i2] == hk.ctl.h).mean()), rev_level_zero_pct=100.0 * float((res['level'][y2, i2] == 0).mean()))
            ya, started = res['years_at'], np.maximum(res['years_at'].sum(axis=0), 1)
            r.update(top_share_pct=100.0 * float((ya[-1] / started).mean()), zero_share_pct=100.0 * float((ya[hk.ctl.h] / started).mean()), neg_share_pct=100.0 * float((res['years_reversing'] / started).mean()),
                     any_reversal_pct=100.0 * float((res['years_reversing'] > 0).mean()), reinstated_gdp_years_pct=float(np.mean((res['reinstated'] / gdp * 100.0).sum(axis=0))), changes_mean=float(res['changes'].mean()),
                     changes_p90=q(res['changes'], 90), dir_changes_mean=float(res['direction_changes'].mean()), dir_changes_p90=q(res['direction_changes'], 90), flip_rate_pct=100.0 * float((res['changes'] / started).mean()))
    return r


def settings():
    """[(label, control or None)] for the stage."""
    if ARGS.stage == 'grid':
        return [('off', None)] + [(f'base_lag{g}', dict(BASE_CTL, lag=g)) for g in (0, 1, 3)]
    b = dict(BASE_CTL, lag=1)
    v = [('base_lag1', b), ('levels3', dict(b, levels=3)), ('levels9', dict(b, levels=9)), ('k1', dict(b, k=1)), ('k5', dict(b, k=5)), ('ewma5', dict(b, ewma=5)), ('dead0.3', dict(b, dead=0.3)), ('step1', dict(b, step=1)),
         ('dwell5', dict(b, dwell=5)), ('bands5_15', dict(b, r_low=5.0, r_high=15.0)), ('bands15_45', dict(b, r_low=15.0, r_high=45.0)), ('all_anti', dict(b, ewma=5, dead=0.3, step=1, dwell=5))]
    return v


def job(item):
    sit, x, lev, label, ctl = item
    t0 = time.time()
    try:
        CTL[0] = ctl
        raw, hk, _c, _t, _x = hr.run_cell(hr.cell(sit, x=x, levy=lev), hr.SEEDS[0], 0, N)
        if CTL[0] is not None and (hk.ctl is None or type(hk).__name__ != 'ProCouncil'):
            raise RuntimeError(f'the run built {type(hk).__mro__[:4]}, not the study hook with the control: the level would not act')
        row = summarize(raw, hk, hr.H)
    except Exception as e:
        import traceback
        print('FAILED', item[:4], repr(e)[:300], flush=True)
        traceback.print_exc()
        return item, None, repr(e)[:300]
    finally:
        CTL[0] = None
    row.update(sit=sit, x=x, levy=lev, setting=label, lag=(ctl or {}).get('lag', ''), levels=(ctl or {}).get('levels', ''))
    print('done', sit, x, lev, label, f'{time.time() - t0:.0f} s', flush=True)
    return item, row, None


def fmt(v):
    if isinstance(v, str) or v is None:
        return v or ''
    v = float(v)
    return '' if v != v else (str(int(v)) if v == int(v) and abs(v) < 1e9 else f'{v:.5g}')


def main():
    t0 = time.time()
    cells = [(s, x, l) for s in hr.SITS for x in (5.0, 10.0, 20.0, 30.0) for l in ('N1', 'N2', 'N3')]
    if ARGS.stage == 'variants':
        cells = [(s, x, 'N1') for s in hr.SITS for x in (10.0, 20.0)]
    if SMOKE:
        cells = cells[:2]
    jobs = [(s, x, l, lab, ctl) for s, x, l in cells for lab, ctl in settings()]
    print(f'364c {ARGS.stage}: {len(jobs)} jobs, {N} paths, horizon {hr.H}, workers {ARGS.workers}', flush=True)
    res = list(mp.get_context('fork').Pool(ARGS.workers, maxtasksperchild=1).imap_unordered(job, jobs, chunksize=1)) if ARGS.workers > 1 else [job(j) for j in jobs]
    ok = [r for _, r, e in res if r is not None]
    failed = [dict(job=list(i[:4]), why=e) for i, r, e in res if r is None]
    cols = ['sit', 'x', 'levy', 'setting', 'lag', 'levels'] + sorted({k for r in ok for k in r} - {'sit', 'x', 'levy', 'setting', 'lag', 'levels'})
    ok.sort(key=lambda r: (r['sit'], r['x'], r['levy'], r['setting']))
    with open(OUT / 'cells.csv', 'w', newline='\n') as fh:
        fh.write(','.join(cols) + '\n')
        for r in ok:
            fh.write(','.join(fmt(r.get(c)) for c in cols) + '\n')
    meta = dict(stage=ARGS.stage, smoke=SMOKE, horizon=hr.H, seed=hr.SEEDS[0], paths=N, jobs=len(jobs), failed=failed, breach_pct_gdp=BREACH, wall_s=round(time.time() - t0, 1))
    (OUT / 'meta.json').write_text(json.dumps(meta, indent=1, sort_keys=True), encoding='utf-8')
    print(json.dumps(meta, indent=1, sort_keys=True), flush=True)
    if failed:
        sys.exit(1)


if __name__ == '__main__':
    main()
