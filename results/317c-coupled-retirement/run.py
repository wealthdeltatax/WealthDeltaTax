"""317c: coupled retirement (model-specs/phased-threshold-plan.md, the triggered rule). ANALYSIS ONLY: the rule is the model's (`threshold_path` 'triggered', core/threshold.py and the fixed-point passes in runner.core_run).
Run from the repo root (Actions only):  NPY_DISABLE_CPU_FEATURES=X86_V4 python -I results/317c-coupled-retirement/run.py --stage a_history --workers 4 --out out    (--smoke: 20 paths, one seed, 100 years, three cells)
Stages: `<situation>_<gdp>`, situation a or b, gdp `constant` (the council's 1.57% on every path) or `history` (314c's driver switch: the 146r draw, `gdp_paths` hist). One job = (cell, seed): the council run of 299c's base cell (tranche levy,
x solved per situation) on 200 paths for each of three seeds, HORIZON years (300), the pace of the base study. Cells: the fixed threshold; two decoupled descents (298c: from 10m over 40 and 100 years, log-linear); the staircase calendar
(milestone 0, floor 0) at dwell 5 and 10; and the triggered rule on a ladder of 14 steps from 10m to 150,000: milestone {0.5, 1} x floor {0, 1} x dwell {1, 5, 10}. A dwell of 0 in the brief is dwell 1 here (one step a year at most).
Per run: by year in YEARS the threshold (multiple of the end threshold), payers, the six's and the nine's replaced share, net WDT and the fund (% of GDP); per path the failures, the refund promise (310c severity), the year the end threshold is reached,
the years a step waited and for which of (a), (b), (c), the passes of the fixed point and whether the path was unsettled; the bloc and burden (303c) for five cells."""
import sys, os, json, time, argparse, importlib.util, subprocess, multiprocessing as mp
from dataclasses import replace

sys.path.insert(0, 'model')
ap = argparse.ArgumentParser()
ap.add_argument('--stage', required=True)
ap.add_argument('--workers', type=int, default=1)
ap.add_argument('--out', default='out')
ap.add_argument('--smoke', action='store_true')
ap.add_argument('--horizon', type=int, default=300)
ap.add_argument('--max-passes', type=int, default=20)
ARGS = ap.parse_args()
SIT, GDP = ARGS.stage.split('_')
assert SIT in ('a', 'b') and GDP in ('constant', 'history'), ARGS.stage
_argv = sys.argv
sys.argv = ['x', '--workers', '1', '--stage', 'smoke', '--paths', '40']
_s = importlib.util.spec_from_file_location('pd', 'results/299c-phased-design/run.py')
pd = importlib.util.module_from_spec(_s)
sys.modules['pd'] = pd
_s.loader.exec_module(pd)
sys.argv = _argv
import numpy as np
from model_v3.core import burden as bd, support as su, threshold as th, returns as rt
from model_v3.runner import flow_switches as fsw, runner as R, out_revenue as ov

cs, lt = pd.cs, pd.lt
H = 100 if ARGS.smoke else ARGS.horizon
cs.ARGS.horizon = H                                                              # 295c: the council context draws H years (the first 100 rows are the 100-year paths)
SEEDS = (20261118,) if ARGS.smoke else (20261118, 20261119, 20261120)
N = 20 if ARGS.smoke else 200
YEARS = [y for y in (1, 5, 10, 20, 30, 40, 50, 60, 70, 80, 90, 100, 120, 150, 200, 250, 300) if y <= H]
STEPS, W_HI = 14, 10e6 / pd.END_GBP
ARM = {'arm': 'household', 'gdp_paths': 'hist'}
SUPPORT = ('fixed', 'dec_n100', 'cal_d5', 'm1_f1_d5')
_H = {}


def trig(m, f, d):
    return dict(path='triggered', w_start=W_HI, steps=STEPS, shape='log_linear', milestone=m, floor=f, dwell=d, max_passes=ARGS.max_passes)


CELLS = {'fixed': None, 'dec_n40': dict(path='descending', w_start=W_HI, years=40, shape='log_linear'), 'dec_n100': dict(path='descending', w_start=W_HI, years=100, shape='log_linear'),
         'cal_d5': trig(0.0, 0.0, 5), 'cal_d10': trig(0.0, 0.0, 10)}
CELLS |= {f'm{m:g}_f{f:g}_d{d}'.replace('0.5', '05'): trig(m, f, d) for m in (0.5, 1.0) for f in (0.0, 1.0) for d in (1, 5, 10)}
if ARGS.smoke:
    CELLS = {k: CELLS[k] for k in ('fixed', 'dec_n100', 'm1_f1_d5')}


def history_gd(seed, n):
    """The (H, n) GDP-per-head growth of the draw of this seed under `history` (314c): the 146r function on the council context's own market paths."""
    if (seed, n) not in _H:
        ctx0, t_, gr, gd = cs.context(seed, n)
        rng = R.env_of(ctx0, t_, rt.streams(seed)['level1_paths'].bit_generator.seed_seq, (0,)).rng
        _H[seed, n] = np.asarray(fsw.gdp(ARM, t_, gr, gd, rng), float)
    return _H[seed, n]


def run_cell(c, n, seed):
    ctx0, t_, gr, gd = cs.context(seed, n)
    cs.set_sit(c['sit'], ctx0)
    gd1 = history_gd(seed, n) if GDP == 'history' else gd
    spec = dict(levy='tranche', K=c['K'])
    object.__setattr__(ctx0, 'thr', c['thr'])
    try:
        ctx = replace(ctx0, levy=lt.levy_cfg(spec))
        raw = cs.ct.core(ctx, lt.theta_for(spec, t_), gr, gd1, c['x'], rows=H, council=dict(cs.COUNCIL), adv=None, spec=dict(cs.sw.SPEC, ratio=c['ratio']))
        return raw, cs.ct.HOOK[0], ctx0
    finally:
        object.__setattr__(ctx0, 'thr', None)


def phase_of(raw, thr, T, P):
    """(T, P) the threshold as a multiple of the end threshold in each year and path."""
    ph = th.ladder(thr)[raw.thr['k']] if raw.thr else th.phase(T, thr)
    return np.broadcast_to(np.asarray(ph, float).reshape(T, -1), (T, P))


def support_record(c, raw, hk, ctx, ph):
    """303c's bloc (M16) and burden (M17), the walk's lines with the payer flag of each year, in slices of paths; the series sampled at YEARS."""
    t_ = cs.context(pd.ARGS.seed, N)[1]
    cs.set_sit(c['sit'], ctx)
    fl, base = raw.fl, raw.base
    L = len(base.labels)
    k = len(fl['wt']) // L
    hw = np.tile(base.households_k, k)
    hw = hw / hw.sum()
    wdt = 1e6 * bd._net(fl, True) * np.tile(base.adults_k / base.households_k, k)[None, :, None] / fl['idx'][:, None, :]
    T, P = wdt.shape[0], wdt.shape[2]
    bill, income = base.income_deciles['total_tax'], base.income_deciles['gross_income']
    inc = bd.incidence(R.patched(ctx, t_), list(hk.names), ctx.mp['parts'], ctx.mp['payer_taxes'])
    flag = fl['w0'] >= base.w_min * fl['idx'][:, None, :] * ph[:, None, :]
    parts = []
    for a in range(0, P, pd.SLICE):
        parts.append((su.bloc(hk.PHI[:, :6, a:a + pd.SLICE], inc[:6], bill, income, wdt[:, :, a:a + pd.SLICE], hw, flag[:, :, a:a + pd.SLICE]), su.burden(hk.PHI[:, :6, a:a + pd.SLICE], inc[:6], income, wdt[:, :, a:a + pd.SLICE], hw, flag[:, :, a:a + pd.SLICE])))
    out = {f'bloc_{q}': np.concatenate([p[0][q] for p in parts], axis=1) for q in ('share', 'half', 'net_gbp', 'payer')}
    out['burden_share'] = np.concatenate([p[1]['share'] for p in parts], axis=1).mean(-1)
    for q in ('peak', 'year', 'never_pos'):
        out[f'burden_{q}'] = np.nanmean(np.concatenate([p[1][q] for p in parts], axis=0), axis=-1)
    iy = [y - 1 for y in YEARS]
    return {q: (np.asarray(v)[iy] if np.ndim(v) >= 2 and np.shape(v)[0] == T else np.asarray(v)).tolist() for q, v in out.items()}


def job(item):
    name, seed = item
    t0 = time.time()
    try:
        pd.ARGS.seed = seed
        thr = CELLS[name]
        c = pd.cell(SIT, None)
        c = dict(c, thr=thr)
        raw, hk, ctx = run_cell(c, N, seed)
        r, f, run = raw.r, raw.r['fund'], raw.run
        gdp = np.asarray(r['gdp'], float)
        T, P = gdp.shape
        iy = [y - 1 for y in YEARS]
        ph = phase_of(raw, thr, T, P)
        six, nine = hk.phi_group(hk.names[:6]), hk.phi_group(None)
        ry, cy, pn, ins = (np.asarray(f[k]) for k in ('refund_unpaid_year', 'cost_unpaid_year', 'political_n', 'insolvent_year'))
        close = np.vstack([np.zeros((1, P)), (f['unpaid'] - f['carried_paid'])[:-1]])
        cprev = np.vstack([np.zeros((1, P)), f['cost_unpaid'][:-1]])
        new = np.maximum(f['unpaid'] - close, 0.0) + np.maximum(f['cost_unpaid'] - cprev, 0.0)
        sev = ov._severity(f, gdp, new)
        end = ph <= 1.0 + 1e-9
        rec = dict(cell=name, seed=seed, n=P, x=c['x'], mins=round((time.time() - t0) / 60, 2), thr=ph[iy].tolist(), payers_pct=np.asarray(r['B1a'])[iy].tolist(), six=np.asarray(six)[iy].tolist(), nine=np.asarray(nine)[iy].tolist(),
                   net_pct=np.asarray(r['M1a'])[iy].tolist(), stock_pct=np.asarray(r['S_gdp'])[iy].tolist(), adults_k=float(run['adults_k']), end_year=np.where(end.any(axis=0), end.argmax(axis=0) + 1, 0).tolist(),
                   success=(pn == 0).tolist(), fund_fail=(ins > 0).tolist(), refund_unpaid=ry.tolist(), cost_unpaid=cy.tolist(), sev={k: np.asarray(v, float).tolist() for k, v in sev.items()})
        for key, grp in (('six_years', hk.names[:6]), ('nine_years', None)):
            full = hk.phi_group(grp) >= 1.0 - 1e-9
            rec[key] = np.where(full.any(axis=0) & (hk.start_year > 0), full.argmax(axis=0) + 1 - hk.start_year + 1, 0).tolist()
        if raw.thr:
            w, k = raw.thr['wait'], raw.thr['k']
            live = k < STEPS
            rec |= dict(passes=int(raw.thr['passes']), unsettled=raw.thr['unsettled'].tolist(), wait_a=((w & 1) > 0).sum(axis=0).tolist(), wait_b=((w & 2) > 0).sum(axis=0).tolist(), wait_c=((w & 4) > 0).sum(axis=0).tolist(),
                        wait_any=((w > 0) & live).sum(axis=0).tolist(), level_end=k[-1].tolist())
        if name in SUPPORT:
            rec['support'] = support_record(c, raw, hk, ctx, ph)
        print('done', SIT, GDP, name, seed, f'{time.time() - t0:.0f} s', 'passes', rec.get('passes', 1), flush=True)
        return rec, None
    except Exception as e:
        import traceback
        print('FAILED', name, seed, traceback.format_exc().splitlines()[-1], flush=True)
        return None, f'{name} {seed}: {e!r}'


def main():
    t0 = time.time()
    os.makedirs(ARGS.out, exist_ok=True)
    commit = subprocess.run(['git', 'rev-parse', 'HEAD'], capture_output=True, text=True).stdout.strip()[:8]
    print('317c coupled-retirement, commit', commit, 'stage', ARGS.stage, 'workers', ARGS.workers, 'horizon', H, 'smoke', ARGS.smoke, flush=True)
    for sd in SEEDS:
        cs.context(sd, N)
        if GDP == 'history':
            history_gd(sd, N)
    items = [(k, sd) for k in CELLS for sd in SEEDS]
    failed = []
    with mp.get_context('fork').Pool(max(1, ARGS.workers)) as p, open(f'{ARGS.out}/runs.jsonl', 'w') as fh:
        for rec, err in p.imap_unordered(job, items, chunksize=1):
            if err:
                failed.append(err)
            else:
                fh.write(json.dumps(rec) + '\n')
                fh.flush()
    json.dump(dict(brief='317c', commit=commit, stage=ARGS.stage, situation=SIT, gdp=GDP, horizon=H, paths=N, seeds=list(SEEDS), years=YEARS, cells=list(CELLS), steps=STEPS, w_hi_gbp=10e6, end_gbp=pd.END_GBP, max_passes=ARGS.max_passes,
                   failed=failed, minutes=round((time.time() - t0) / 60, 1), smoke=ARGS.smoke), open(f'{ARGS.out}/meta.json', 'w'), indent=1)
    print('done', round((time.time() - t0) / 60, 1), 'min', len(failed), 'failed', flush=True)


if __name__ == '__main__':
    main()
