"""399c S3: the multi-instrument proactive council (pace, threshold, rate multiplier) beside the unreactive, pace-only (364c) and threshold (386c) cells, on 385c's reference cells. READ-ONLY on the model: 288c's cell code (results/292c-headline/run.py) and 385c's feature and row code
(results/385c-threshold-grid/run.py) are imported, not changed; the levers are `threshold_path` path `controlled` (core/threshold.py) and `council_control` (364c) through the study hook with the pace control (the same `with_control` as results/364c-proactive-council/run.py).
Design: results/399c-multi-instrument-council/design.md. NO setting is chosen: every cell is a scenario. The rate multiplier's range is a parameter: the default is the 249c cap (m_hi 'cap', m_lo 0.75, six steps); the variants run the ranges 397c's report bounds.

Run on Actions only: NPY_DISABLE_CPU_FEATURES=X86_V4 python -I results/399c-multi-instrument-council/run.py --stage core|variants --workers N --out out [--smoke]
  core      situations a and b x x = 10, 20, 30 (levy N1, end threshold GBP 150,000, the first 1,000 paths of seed 20261118): the unreactive, pace-only, threshold-only and both cells (386c's, the identity), the rate alone, the rate with the pace, with the threshold,
            all three together and in the three staggered orders (council.staggered, 10 years of runway between instruments), and the identity cell (both plus the rate at multiplier 1 on every level: equals `both`).
  variants  situations a and b x x = 10, 20: all three together one change at a time (rate range, steps, lag, dwell, the pace with 3 and 9 levels).
Output: cells.csv (385c's columns, the three failure axes, the control's, and the rate's), meta.json."""
import sys, os, json, time, argparse, importlib.util, multiprocessing as mp
from pathlib import Path

ap = argparse.ArgumentParser()
ap.add_argument('--stage', required=True, choices=('core', 'variants', 'ruled'))
ap.add_argument('--workers', type=int, default=1)
ap.add_argument('--out', default='out')
ap.add_argument('--smoke', action='store_true', help='50 paths, 30 years, two cells: a check of the driver, not the study')
ARGS = ap.parse_args()
if ARGS.workers < 0:
    ARGS.workers = max(1, (os.cpu_count() or 2) + ARGS.workers)
sys.path.insert(0, 'model')
_argv = sys.argv
sys.argv = ['x', '--workers', '1']
_s = importlib.util.spec_from_file_location('tg', 'results/385c-threshold-grid/run.py')
tg = importlib.util.module_from_spec(_s)
sys.modules['tg'] = tg
_s.loader.exec_module(tg)                                         # 385c's driver loads 288c's as `hr`; its main() sits under __main__
sys.argv = _argv
import numpy as np
from model_v3.core import threshold as ths, council as cn
from model_v3.runner import fund_switches as FS

hr, SMOKE = tg.hr, ARGS.smoke
if SMOKE:
    hr.H = 30
SEED = hr.SEEDS[0]
tg.SEEDS3 = (SEED,)                                               # one seed: cell_row reads it
N = 50 if SMOKE else (500 if ARGS.stage == 'ruled' else 1_000)
END = 150_000.0
PACE = dict(levels=5, r_low=10.0, r_high=30.0, k=3, lag=1, ewma=1, dead=0.0, step=None, dwell=0)          # 364c's base control at lag 1
WATCH = dict(watch=True)                                          # the pace as the unreactive rule; the runway is read
THR = dict(path='controlled', w_start=4.0, w_low=0.5, steps=6, start=1.0, r_low=20.0, r_high=40.0, lag=0, ewma=1, dwell=0, up=True, max_passes=40)
RATE = dict(m_lo=0.75, m_hi='cap', steps=6, r_low=20.0, r_high=40.0, lag=0, ewma=1, dwell=0, up=True, max_passes=60)          # 399c's defaults AS BUILT, the old range 0.75 to the cap: the study ran this; the ruled default is m_lo 1.0 (the `range_1_cap` variant; run `--stage ruled`)
IDENT = dict(RATE, m_lo=1.0, m_hi=1.0, steps=2)                  # the multiplier at 1 on every level: the identity cell
RT = [None]
CTL = [None]
_orig_set_sit = hr.cs.set_sit
hr.cs.set_sit = lambda sit, ctx: (_orig_set_sit(sit, ctx), object.__setattr__(ctx, 'rate', RT[0]))[0]     # the rate setting rides the context copy (dataclass replace keeps it)
_orig_repl = FS.repl
FS.repl = lambda ctx: {**_orig_repl(ctx), **({'council': dict(CTL[0])} if CTL[0] is not None else {})}


def with_control(base):
    """The study council hook with the pace control (as results/364c-proactive-council/run.py): a negative level reinstates before D is read, a positive level scales the cap x; a watching control (f = 1) changes nothing."""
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
    v = v[np.isfinite(v)]
    return float(np.percentile(v, p)) if v.size else float('nan')


def times(T, H):
    return np.where(np.asarray(T) > 0, T, H + 1).astype(float)


RULED = dict(RATE, m_lo=1.0)                                    # the guru's ruling of 2026-12-14: the rate only rises (1.0 to the cap); the default of core/threshold.py RATE


def scenarios():
    """The ruled stage's labelled sensitivities, on the reference cells: the 256c stall scenarios A1 to A4 (`adv`) and the 342c selected-effects bracket (results/292c-headline/selected_up.json and selected_adverse.json)."""
    out = [('none', {})] + [(a, dict(adv=a)) for a in ('A1', 'A2', 'A3', 'A4')]
    for k in ('up', 'adverse'):
        out.append((f'selected_{k}', dict(eff=dict(json.load(open(f'results/292c-headline/selected_{k}.json', encoding='utf-8'))['effects']))))
    return out


def three(order='together', pace=PACE, thr=THR, rate=RATE):
    """(thr, pace, rate) with the bands staggered as the order says (council.staggered)."""
    o = cn.staggered(order, pace, thr, rate)
    return o['threshold'], o['pace'], o['rate']


def settings(stage):
    """[(label, thr or None, pace control or None, rate or None)]."""
    if stage == 'ruled':
        t, p, r = three('together', rate=RULED)
        return [('unreactive', None, None, None), ('pace', None, PACE, None), ('all_ruled', t, p, r)]
    if stage == 'core':
        v = [('unreactive', None, None, None), ('pace', None, PACE, None), ('threshold', THR, WATCH, None), ('both', THR, PACE, None), ('rate', None, WATCH, RATE), ('pace_rate', None, PACE, RATE), ('thr_rate', THR, WATCH, RATE),
             ('both_rate1', THR, PACE, IDENT)]
        for o in ('together', 'rate_first', 'threshold_first', 'pace_first'):
            t, p, r = three(o)
            v.append((f'all_{o}', t, p, r))
        return v
    t, p, r = three('together')
    v = [('all_range_075_1', t, p, dict(r, m_hi=1.0)), ('all_range_1_cap', t, p, dict(r, m_lo=1.0)), ('all_range_wide', t, p, dict(r, m_lo=0.5)), ('all_rate_steps2', t, p, dict(r, steps=2)), ('all_rate_steps12', t, p, dict(r, steps=12)),
         ('all_rate_lag3', t, p, dict(r, lag=3)), ('all_rate_dwell5', t, p, dict(r, dwell=5)), ('all_rate_oneway', t, p, dict(r, up=False))]
    for lv in (3, 9):
        v.append((f'all_pace_levels{lv}', t, dict(p, levels=lv), r))
    return v


def control_row(raw, hk, ex, H, thr_on=False):
    """The control's results of one cell: the passes, the threshold's levels and steps, the split of effort, stable and settled (the pace at rest and the threshold at rest) with the retired share, the threshold and the payer share at it."""
    r, w = {}, 10
    T, P = hk.STARTED.shape
    started = hk.STARTED
    names = list(hk.names)
    six, nine = hk.phi_group(names[:6]), hk.phi_group(None)
    thr = raw.thr
    res = hk.council_result(w) if hk.ctl is not None else None
    watch = hk.ctl is not None and hk.ctl.c['watch']
    pace_on = hk.ctl is not None and not watch
    if not thr_on:
        k, pend = np.zeros((T, P), int), np.zeros((T, P), int)
    else:
        k, pend = thr['k'], thr['pending']
        r.update(passes_mean=float(np.mean(thr['passes'])), passes=int(thr['passes']), unsettled_pct=100.0 * float(thr['unsettled'].mean()))
    lad = ths.ladder_c(ths.control(THR))
    kk = np.asarray(k)
    mult = lad[np.minimum(kk, len(lad) - 1)] if thr_on else np.ones((T, P))
    dk = np.diff(kk, axis=0)
    st1 = started[1:]
    down, up = ((dk > 0) & st1), ((dk < 0) & st1)
    r.update(thr_steps_down_mean=float(down.sum(axis=0).mean()), thr_steps_up_mean=float(up.sum(axis=0).mean()), thr_steps_mean=float((down | up).sum(axis=0).mean()), thr_steps_p90=q((down | up).sum(axis=0), 90))
    sg = np.where(dk > 0, 1, np.where(dk < 0, -1, 0))
    flips, last = np.zeros(P, int), np.zeros(P, int)
    for t in range(sg.shape[0]):
        flips += (sg[t] != 0) & (last != 0) & (sg[t] != last)
        last = np.where(sg[t] != 0, sg[t], last)
    r['thr_direction_changes_mean'] = float(flips.mean())
    rev_years = res['years_reversing'] if pace_on else np.zeros(P)
    r.update(years_reversing_mean=float(np.mean(rev_years)), years_threshold_stepping_mean=float((down | up).sum(axis=0).mean()), years_stepping_down_mean=float(down.sum(axis=0).mean()), years_stepping_up_mean=float(up.sum(axis=0).mean()))
    tot = np.maximum(rev_years + (down | up).sum(axis=0), 1)
    r['effort_threshold_share_pct'] = 100.0 * float(((down | up).sum(axis=0) / tot).mean()) if (pace_on or thr_on) else float('nan')
    for lab, y in (('y50', 50), ('y100', 100), ('end', T)):
        r[f'thr_gbp_{lab}_median'] = q(END * mult[min(y, T) - 1], 50) if thr_on else END
    r['thr_end_lowest_pct'] = 100.0 * float((kk[-1] == len(lad) - 1).mean()) if thr_on else float('nan')
    r['thr_end_highest_pct'] = 100.0 * float((kk[-1] == 0).mean()) if thr_on else float('nan')
    rk = thr.get('rate_k') if thr is not None and RT[0] else None
    if rk is not None:
        rl = ths.rate_ladder(ths.rate_control(RT[0], 0.9))
        rk = np.asarray(rk)
        rd = np.diff(rk, axis=0)
        rs = started[1:]
        up, dn = (rd > 0) & rs, (rd < 0) & rs
        r.update(rate_steps_up_mean=float(up.sum(axis=0).mean()), rate_steps_down_mean=float(dn.sum(axis=0).mean()), rate_steps_mean=float((up | dn).sum(axis=0).mean()), rate_passes=int(thr['passes']),
                 rate_unsettled_pct=100.0 * float(thr['rate_unsettled'].mean()), rate_end_highest_pct=100.0 * float((rk[-1] == len(rl) - 1).mean()), rate_end_lowest_pct=100.0 * float((rk[-1] == 0).mean()),
                 rate_years_above1_mean=float(((rl[np.minimum(rk, len(rl) - 1)] > 1.0) & started).sum(axis=0).mean()), rate_years_below1_mean=float(((rl[np.minimum(rk, len(rl) - 1)] < 1.0) & started).sum(axis=0).mean()))
        for lab, y in (('y50', 50), ('y100', 100), ('end', T)):
            r[f'rate_mult_{lab}_median'] = q(rl[np.minimum(rk[min(y, T) - 1], len(rl) - 1)], 50)
    if hk.ctl is None:
        return r
    lvl_pace = res['level'] if pace_on else np.zeros((T, P), int)
    ok = started & ((res['level'] == res['band']) if pace_on else True) & (pend == 0)
    lvl = lvl_pace * 1000 + kk
    payer = np.asarray(ex['series']['payer_share'], float)
    for w in (10, 20):
        st, se = ths.stable_years(ok, lvl, w)
        r.update({f'stable_w{w}_by300_pct': 100.0 * float((st > 0).mean()), f'stable_w{w}_med': q(times(st, H), 50), f'settled_w{w}_by300_pct': 100.0 * float((se > 0).mean()), f'settled_w{w}_med': q(times(se, H), 50)})
        if w == 10:
            for lab, yr in (('stable', st), ('settled', se)):
                idx = np.where(yr > 0)[0]
                if idx.size:
                    y = yr[idx] - 1
                    r.update({f'{lab}_phi_six_p50': q(six[y, idx], 50), f'{lab}_phi_nine_p50': q(nine[y, idx], 50), f'{lab}_thr_gbp_p50': q(END * mult[y, idx], 50), f'{lab}_payer_share_pct_p50': 100.0 * q(payer[y, idx], 50),
                              f'{lab}_from_start_p50': q(yr[idx] - np.asarray(hk.start_year)[idx] + 1, 50)})
    return r


def job(item):
    sit, x, label, thr, pace, rate, sc = item
    t0 = time.time()
    try:
        CTL[0], RT[0] = pace, rate
        c = hr.cell(sit, x=x, levy='N1', end=END, thr=thr, rate=rate, **sc[1])                # main's headline run_cell sets ctx.rate from the cell (392c); the set_sit wrapper below is kept for the old driver code path
        raw, hk, ctx0, th2, xs = hr.run_cell(c, SEED, 0, N)
        if CTL[0] is not None and (hk.ctl is None or type(hk).__name__ != 'ProCouncil'):
            raise RuntimeError(f'the run built {type(hk).__mro__[:4]}, not the study hook with the control: the control would not act')
        if (thr is not None or rate is not None) and raw.thr is None:
            raise RuntimeError('the controlled threshold or rate did not run (raw.thr is empty)')
        if rate is not None and raw.thr.get('rate_k') is None:
            raise RuntimeError('the rate control did not run (no rate levels)')
        held = raw.thr
        if thr is None:
            object.__setattr__(raw, 'thr', None)                     # headline's `extract` reads raw.thr as the threshold's levels: with the threshold fixed it must not see the rate's record
        try:
            ex = hr.extract(c, raw, hk, ctx0, th2, full=False)
        finally:
            object.__setattr__(raw, 'thr', held)
        if thr is None:
            object.__setattr__(raw, 'thr', None)
        try:
            cat = tg.path_features(raw, hk, ex)
        finally:
            object.__setattr__(raw, 'thr', held)
        u = dict(block='S', sit=sit, x=x, levy='N1', end=int(END), start=None, n=None, shape='log_linear', kind='grid', path=label)
        row = tg.cell_row(u, c, cat, xs, time.time() - t0)
        row.update(control_row(raw, hk, ex, hr.H, thr is not None))
        row.update(scenario=sc[0], setting=label, pace_control='on' if pace and not pace.get('watch') else 'off', threshold_control='on' if thr else 'off', rate_control='on' if rate else 'off')
    except Exception as e:
        import traceback
        print('FAILED', item[:3], repr(e)[:300], flush=True)
        traceback.print_exc()
        return item, None, repr(e)[:300]
    finally:
        CTL[0], RT[0] = None, None
    print('done', sit, x, label, f"{time.time() - t0:.0f} s, passes {row.get('passes', '')}", flush=True)
    return item, row, None


def fmt(v):
    if isinstance(v, str) or v is None:
        return v or ''
    v = float(v)
    return '' if v != v else (str(int(v)) if v == int(v) and abs(v) < 1e9 else f'{v:.5g}')


def main():
    t0 = time.time()
    xs = (10.0, 20.0, 30.0) if ARGS.stage == 'core' else ((10.0,) if ARGS.stage == 'ruled' else (10.0, 20.0))
    cells = [(s, x) for s in hr.SITS for x in xs]
    if SMOKE:
        cells = cells[:1]
    scs = scenarios() if ARGS.stage == 'ruled' else [('none', {})]
    jobs = [(s, x, lab, thr, pace, rate, sc) for s, x in cells for lab, thr, pace, rate in settings(ARGS.stage) for sc in (scs[:2] if SMOKE else scs)]
    print(f'399c {ARGS.stage}: {len(jobs)} jobs, {N} paths, horizon {hr.H}, workers {ARGS.workers}', flush=True)
    res = list(mp.get_context('fork').Pool(ARGS.workers, maxtasksperchild=1).imap_unordered(job, jobs, chunksize=1)) if ARGS.workers > 1 else [job(j) for j in jobs]
    ok = [r for _, r, e in res if r is not None]
    failed = [dict(job=list(i[:3]), why=e) for i, r, e in res if r is None]
    head = ['situation', 'x', 'scenario', 'setting', 'pace_control', 'threshold_control', 'rate_control']
    cols = head + [k for k in (ok[0] if ok else {}) if k not in head] + sorted({k for r in ok for k in r} - set(head) - set(ok[0] if ok else {}))
    ok.sort(key=lambda r: (r['situation'], r['x'], r.get('scenario', ''), r['setting']))
    os.makedirs(ARGS.out, exist_ok=True)
    with open(Path(ARGS.out) / 'cells.csv', 'w', newline='\n') as fh:
        fh.write(','.join(cols) + '\n')
        for r in ok:
            fh.write(','.join(fmt(r.get(c)) for c in cols) + '\n')
    meta = dict(stage=ARGS.stage, smoke=SMOKE, horizon=hr.H, seed=SEED, paths=N, jobs=len(jobs), failed=failed, breach_pct_gdp=tg.BREACH, ladder=THR, rate=RULED if ARGS.stage == 'ruled' else RATE, pace=PACE, wall_s=round(time.time() - t0, 1))
    (Path(ARGS.out) / 'meta.json').write_text(json.dumps(meta, indent=1, sort_keys=True), encoding='utf-8')
    print(json.dumps(meta, indent=1, sort_keys=True), flush=True)
    if failed:
        sys.exit(1)


if __name__ == '__main__':
    main()
