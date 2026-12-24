"""307c: the jump in the pace rule between x 16.6 and 16.94, and two 298c anomalies. ANALYSIS ONLY: nothing under `model/` changes.
Stages (--stage), each a job of the caller:
  jump     K 0 (the tranche levy at no net receipt), situation a, the 268c council, x on a fine grid around 16.6 to 16.94 and the other reciprocals (14.29 = 100/7, 20 = 100/5), 1,000 paths by three seeds.
           Per x and seed: political and fund failures, the paths that fail (indices), the year the six are fully replaced, the year the first cut is made, the first failing year against both, the L against L* at the
           start of the failing year, the paused years. Hypothesis tested: the step in x is where the six need one cut-year fewer (x = 100/6 = 16.667), so the nine open a year earlier.
  trace    seed 20261118, the first 1,000 paths: the paths that fail at 16.94 and not at 16.6 (and the reverse); the first of them traced year by year at both x, every (T, P) array of the fund result and the
           replacement hook.
  payers   fixed threshold, 298c's case (situation a, council, x as solved): per base line, the wealth against the threshold (W0 / (w_min idx)) by year, the year each line first passes it, and the growth of line
           wealth against the growth of the index.
  n60      298c's `fixed` and the descending paths (w_start 67, N 60 and N 20, log_linear): per year the payers, the wealth taxed (`wbase`), the mean marginal rate (`wtau / wbase`), the tax; N 60 against fixed from year 60.
Run (Actions only): NPY_DISABLE_CPU_FEATURES=X86_V4 python -I results/307c-pace-rule-anomalies/run.py --stage jump --workers N --out DIR   (--smoke: 40 paths, two x)"""
import sys, os, json, time, argparse, importlib.util, multiprocessing as mp, subprocess

sys.path.insert(0, 'model')
ap = argparse.ArgumentParser()
ap.add_argument('--stage', default='jump', choices=('jump', 'trace', 'payers', 'n60'))
ap.add_argument('--workers', type=int, default=1)
ap.add_argument('--out', default='out')
ap.add_argument('--smoke', action='store_true')
ARGS = ap.parse_args()
_argv = sys.argv
sys.argv = ['x', '--workers', '1']                                  # 293c's driver parses its own arguments at import; its stages sit under __main__ and do not run
_spec = importlib.util.spec_from_file_location('run293', 'results/293c-corporate-levy-tranche/run.py')
T = importlib.util.module_from_spec(_spec)
sys.modules['run293'] = T
_spec.loader.exec_module(T)
sys.argv = _argv
import numpy as np

m = T.m
SEEDS = T.SEEDS[:3]
N = 40 if ARGS.smoke else 1000
XS = (16.6, 16.94) if ARGS.smoke else (14.2, 14.3, 16.0, 16.5, 16.6, 16.64, 16.66, 16.67, 16.7, 16.8, 16.9, 16.94, 17.5, 19.9, 20.0, 20.1)
EPS = 1e-9
SIT = 'a'
THRESH = {'fixed': None, **{f'w67_n{n}': dict(path='descending', w_start=67.0, years=n, shape='log_linear') for n in (20, 60)}}


def commit():
    try:
        return subprocess.check_output(['git', 'rev-parse', '--short=8', 'HEAD'], text=True).strip()
    except Exception:
        return 'unknown'


def k0(x, seed, n):
    """One K 0 run on the first n of the seed's paths: (raw, hook)."""
    return T.run_spec(T.CASES['K0.00'], SIT, float(x), seed, 0, n)


def facts(raw, hk):
    """Per path: the first fund failure year, the six's full-replacement year, the first cut year, the L start and L*, the pause count."""
    f, rec = raw.r['fund'], m.sw.per_path(raw.r)
    yr = np.asarray(rec['insolvent_year']).astype(int)
    six = hk.names[:hk.spec['n_one']]
    cut = (hk.PLANNED > 0) | (hk.EXTRA > 0)
    first_cut = np.where(cut.any(axis=0), cut.argmax(axis=0) + 1, 0)
    return dict(yr=yr, six=np.asarray(hk.time(1.0, six)).astype(int), nine=np.asarray(hk.time(1.0)).astype(int), start=np.asarray(hk.start_year).astype(int), first_cut=first_cut,
                pol=np.asarray(rec['political_n']) > 0, pol_year=np.asarray(f['political_year']).astype(int), paused=np.asarray(hk.pauses()[0]).astype(int),
                L=np.asarray(f['L']), Lt=np.asarray(f['L_target']))


def jump_one(job):
    x, seed = job
    t0 = time.time()
    raw, hk = k0(x, seed, N)
    d = facts(raw, hk)
    yr, P = d['yr'], len(d['yr'])
    ff = np.where(yr > 0)[0]
    off = np.array([yr[p] - d['six'][p] if d['six'][p] > 0 else 999 for p in ff], int)
    offc = np.array([yr[p] - d['first_cut'][p] if d['first_cut'][p] > 0 else 999 for p in ff], int)
    L, Lt = d['L'], d['Lt']
    Ls = np.array([L[yy - 2, p] if yy >= 2 else 0.0 for p, yy in zip(ff, yr[ff])])
    Lts = np.array([Lt[yy - 2, p] if yy >= 2 else Lt[0, p] for p, yy in zip(ff, yr[ff])])
    cuts = np.array([(hk.PLANNED[:, p] > 0).sum() for p in range(P)])
    six_years = d['six'][d['six'] > 0]
    row = dict(stage='jump', x=float(x), seed=seed, n=int(P), political_failures=int(d['pol'].sum()), fund_failures=int(len(ff)), fail_idx=ff.tolist(), first_year=yr[ff].tolist(),
               off_six=off.tolist(), off_cut=offc.tolist(), six_year=d['six'].tolist(), nine_year=d['nine'].tolist(), start_year=d['start'].tolist(), first_cut=d['first_cut'].tolist(),
               paused_years=d['paused'].tolist(), planned_years=cuts.tolist(), pol_year=d['pol_year'].tolist(),
               L_empty=int((Ls <= EPS).sum()), L_below=int(((Ls > EPS) & (Ls < Lts - EPS)).sum()), L_at_or_above=int((Ls >= Lts - EPS).sum()),
               six_median=float(np.median(six_years)) if len(six_years) else None, six_never=int((d['six'] == 0).sum()), brief='307c', commit=commit(), wall_s=round(time.time() - t0, 1))
    print('jump', f'x {x:g}', seed, 'political', row['political_failures'], 'fund', row['fund_failures'], f"six median {row['six_median']}", f"{row['wall_s']} s", flush=True)
    return row


def trace_stage():
    seed = SEEDS[0]
    got = {}
    for x in (16.6, 16.94):
        raw, hk = k0(x, seed, N)
        got[x] = (raw, hk, facts(raw, hk))
    a, b = got[16.6][2]['yr'] > 0, got[16.94][2]['yr'] > 0
    flip_up, flip_down = np.where(~a & b)[0], np.where(a & ~b)[0]
    rows = []
    out = dict(stage='trace', seed=seed, n=N, only_at_16_94=flip_up.tolist(), only_at_16_6=flip_down.tolist(), fail_16_6=int(a.sum()), fail_16_94=int(b.sum()), both=int((a & b).sum()),
               brief='307c', commit=commit())
    for kind, idxs in (('only_at_16_94', flip_up), ('only_at_16_6', flip_down)):
        for p in idxs[:2]:
            for x in (16.6, 16.94):
                raw, hk, d = got[x]
                f = raw.r['fund']
                Tn = d['L'].shape[0]
                last = int(min(Tn, max(d['yr'][p], got[16.6 if x == 16.94 else 16.94][2]['yr'][p], d['six'][p], 10) + 3))
                for t in range(last):
                    r = dict(kind=kind, path=int(p), x=x, year=t + 1)
                    for k, v in f.items():
                        v = np.asarray(v)
                        if v.shape == (Tn, len(d['yr'])):
                            r[k] = float(v[t, p])
                    r.update(phi_six=float(hk.phi_group(hk.names[:hk.spec['n_one']])[t, p]), phi_all=float(hk.phi_group()[t, p]), paused=bool(hk.PAUSED[t, p]), started=bool(hk.STARTED[t, p]),
                             planned=float(hk.PLANNED[t, p]), extra=float(hk.EXTRA[t, p]), surplus=float(hk.SURPLUS[t, p]), gdp=float(hk.gdp[t, p]))
                    rows.append(r)
    os.makedirs(ARGS.out, exist_ok=True)
    json.dump(out, open(f'{ARGS.out}/trace_meta.json', 'w'))
    with open(f'{ARGS.out}/trace.jsonl', 'w') as fh:
        for r in rows:
            fh.write(json.dumps(r) + '\n')
    print('trace', 'only at 16.94', len(flip_up), 'only at 16.6', len(flip_down), 'both', int((a & b).sum()), flush=True)


def lines_run(thr, n, x, seed):
    """298c's case: situation a, council, no crash, the fixed threshold (or `thr`), the paths 0 to n - 1."""
    cs = m
    ctx = cs.context(seed, n)[0]
    object.__setattr__(ctx, 'thr', thr)
    try:
        return cs.core(SIT, 0, n, cs.COUNCIL, x, 'none', seed=seed, n_draw=n)
    finally:
        object.__setattr__(ctx, 'thr', None)


def x_used():
    return json.load(open(f'results/268c-council-scenario/solve_{SIT}_20261118.json'))['x_used']


def payers_stage():
    seed, n = 20261118, 40 if ARGS.smoke else 200
    raw, _ = lines_run(None, n, x_used(), seed)
    b, fl = raw.base, raw.fl
    L = len(b.labels)
    w0 = np.asarray(fl['w0'])                                          # (T, phases x L, P)
    idx = np.asarray(fl['idx'])                                        # (T, P)
    k = w0.shape[1] // L
    ratio = w0.reshape(w0.shape[0], k, L, -1) / (b.w_min * idx)[:, None, None, :]
    med = np.median(ratio.reshape(w0.shape[0], k * 1, L, -1), axis=(1, 3))                      # (T, L): median over phases and paths
    yrs = (1, 10, 20, 30, 50, 70, 100)
    first = []
    for i in range(L):
        r = ratio[:, :, i, :]
        hit = (r >= 1.0).any(axis=0) if False else None
        f = np.where((r >= 1.0).any(axis=0), (r >= 1.0).argmax(axis=0) + 1, 0)
        first.append(dict(label=b.labels[i], never=float((f == 0).mean()), median=float(np.median(f[f > 0])) if (f > 0).any() else None))
    gi = float((idx[-1] / idx[0]).mean() ** (1 / (len(idx) - 1)) - 1)
    out = dict(stage='payers', brief='307c', commit=commit(), seed=seed, n=n, x=x_used(), w_min=float(b.w_min), labels=list(b.labels), base_ratio=(np.asarray(b.wealth) / b.w_min).tolist(),
               households_k=np.asarray(b.households_k).tolist(), adults_k=np.asarray(b.adults_k).tolist(), years=list(yrs), ratio_median={str(y): med[y - 1].tolist() for y in yrs}, first_year=first,
               index_growth=gi, line_growth=[float((med[-1, i] / med[0, i]) ** (1 / (len(med) - 1)) * (1 + gi) - 1) for i in range(L)], phases=int(k))
    os.makedirs(ARGS.out, exist_ok=True)
    json.dump(out, open(f'{ARGS.out}/payers.json', 'w'))
    print('payers', 'lines', L, 'index growth', gi, flush=True)


def n60_one(name):
    seed, n = 20261118, 40 if ARGS.smoke else 200
    raw, _ = lines_run(THRESH[name], n, x_used(), seed)
    r = raw.run
    net = sum(np.asarray(r[k], float) for k in ('tax', 'refund', 'death_tax', 'heir', 'death_B', 'death_D'))
    wb, wt, pay = np.asarray(r['wbase'], float), np.asarray(r['wtau'], float), np.asarray(r['payers'], float)
    q = lambda a: np.median(a, axis=1)
    eps = q(wt / np.where(wb > 0, wb, np.nan)) if (wb > 0).any() else np.zeros(len(wb))
    row = dict(stage='n60', case=name, seed=seed, n=n, brief='307c', commit=commit(), net=q(net).tolist(), tax=q(np.asarray(r['tax'], float)).tolist(), payers=q(pay).tolist(),
               adults_k=float(r['adults_k']), wbase=q(wb).tolist(), eps=np.nan_to_num(eps).tolist(), entries=q(np.asarray(r['entries'], float)).tolist(),
               death=q(sum(np.asarray(r[k], float) for k in ('death_tax', 'heir', 'death_B', 'death_D'))).tolist(), refund=q(np.asarray(r['refund'], float)).tolist(), gdp=q(np.asarray(r.get('gdp_index', np.ones_like(net)), float)).tolist())
    print('n60', name, flush=True)
    return row


def main():
    os.makedirs(ARGS.out, exist_ok=True)
    t0 = time.time()
    if ARGS.stage == 'jump':
        jobs = [(x, sd) for x in XS for sd in SEEDS]
        with open(f'{ARGS.out}/jump.jsonl', 'w') as fh:
            if ARGS.workers > 1:
                with mp.get_context('fork').Pool(ARGS.workers, maxtasksperchild=2) as pool:
                    for r in pool.imap_unordered(jump_one, jobs, chunksize=1):
                        fh.write(json.dumps(r) + '\n')
                        fh.flush()
            else:
                for j in jobs:
                    fh.write(json.dumps(jump_one(j)) + '\n')
    elif ARGS.stage == 'trace':
        trace_stage()
    elif ARGS.stage == 'payers':
        payers_stage()
    else:
        with open(f'{ARGS.out}/n60.jsonl', 'w') as fh:
            for nm in THRESH:
                fh.write(json.dumps(n60_one(nm)) + '\n')
    json.dump(dict(brief='307c', stage=ARGS.stage, commit=commit(), seeds=list(SEEDS), paths=N, x=list(XS), council='268c', situation=SIT, wall_s=round(time.time() - t0)), open(f'{ARGS.out}/meta_{ARGS.stage}.json', 'w'), indent=1)


if __name__ == '__main__':
    main()
