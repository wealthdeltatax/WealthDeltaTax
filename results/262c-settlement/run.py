"""262c: settle the pension-secured lien in cash each year (the F4 fix): measure the lien, then the counterfactual, then (only if the boundary moves) the middle designs. ANALYSIS ONLY: nothing under `model/` changes.
The settlement is a driver-level override of `HouseholdHook.post` (as `results/255c-headline-corrected/corr.py` overrides `_year`): after the year's payment, a share f of the year's new lien (the tax the classes could not pay and the kernel's cap carried, `hook.new`) is
drawn from the pension at once and paid to the state, instead of being carried to the death or the horizon. The partial settlement is `HouseholdHook.settle`'s own arithmetic on a part of the balance (the draw d off PL, off PK first, the pension, the route units
rescaled when the unit part of the lien is paid, book.pen = book.penp = pension - PK, the receipt by class in the mix of `pl.settle`), so the family value and the I1 check hold. `SET['mode'] == 'off'` (and f = 0) calls the unmodified `post`: no difference by construction,
and stage B reproduces the 255c by_s_x.csv at f = 0 as an independent check.
Modes: share (f of the new lien), accrual (f = 1 but at most the year's own accrual of the pension: its closing balance before tax less its opening balance), cap (f = 1 but at most `cap` of the pension balance a year).
Cases (the 255c codes, the s of `results/255c-headline-corrected/solve.json` held fixed): 0 no extra gain, 1 net financial and pension 1.1%, 2 the same 2.1%.
Stages (--stage, default all):
  A  the lien measured: cases 1 and 2 at x 3 and 5, 200 paths, seed 1, baseline and the counterfactual f = 1: the ledger by year (cash, assessed, new, accrual, settled, balance, written off, receipts by class), and the draw statistics by line and decade.
  B  the boundary: cases 0 (f = 0 only), 1 and 2, f of 0 and 1, the 251c x grid, 1,000 paths, three seeds. Decides the gate: the hypothesis holds if the f = 1 boundary is above the f = 0 interval at a case.
  C  only if the gate opens (--force-c runs it anyway): f of 0.25, 0.5, 0.75 (share), accrual f = 1, cap f = 1 of 1%, 2%, 5%, cases 1 and 2, the x grid XS_C, 1,000 paths, three seeds; the draw statistics beside the success curve.
Writes under --out: `settle_points.json`, `settle_paths.npz` (stage B and C per-path political_n and fund_fail), `lien_by_decade.json` (stage A), `gate.json`.
Run from the repo root:  NPY_DISABLE_CPU_FEATURES=X86_V4 python -I results/262c-settlement/run.py [--paths 1000] [--lien-paths 200] [--workers 4] [--out DIR] [--stage all|A,B,C] [--seeds 0,1,2] [--force-c]"""
import sys, json, time, argparse, subprocess, os, importlib.util, multiprocessing as mp
sys.path.insert(0, 'model')
ap = argparse.ArgumentParser()
ap.add_argument('--paths', type=int, default=1000)
ap.add_argument('--lien-paths', type=int, default=200)
ap.add_argument('--workers', type=int, default=2)
ap.add_argument('--out', default='results/262c-settlement')
ap.add_argument('--stage', default='all')
ap.add_argument('--seeds', default='0,1,2')
ap.add_argument('--xs', default='1,2,2.5,3,3.5,4,4.5,5,5.5,6,7,8,10', help='the 251c grid (stage B)')
ap.add_argument('--xs-c', default='3,3.5,4,4.5,5,5.5,6,7,8')
ap.add_argument('--force-c', action='store_true')
ap.add_argument('--boot', type=int, default=1000)
A = ap.parse_args()
_argv, sys.argv = sys.argv, ['x']


def _load(name, path):
    s = importlib.util.spec_from_file_location(name, path)
    m = importlib.util.module_from_spec(s)
    sys.modules[name] = m
    s.loader.exec_module(m)
    return m


H = _load('hc', 'results/251c-headline-cases/run.py')                       # imports results/247c-reinvest/run.py as `rv`
sys.argv = _argv
import numpy as np
from model_v3.runner import arm as AB
C = _load('corr', 'results/255c-headline-corrected/corr.py')               # the 254c corrected reinvestment wraps HouseholdHook._year
RV, SW = H.RV, H.SW
SEEDS = H.SEEDS
CLS4 = ('property', 'net_financial', 'physical', 'pension')
SOLVE = json.load(open('results/255c-headline-corrected/solve.json'))
LABEL = {0: 'no extra gain', 1: 'net financial and pension, 1.1%', 2: 'net financial and pension, 2.1%'}
PARAM = {0: 0.0, 1: SOLVE['1']['param'], 2: SOLVE['2']['param']}       # s in percent of the yield (255c, held fixed)


def set_delta(code):
    RV.DELTA.clear()
    C.set_s(PARAM[code], RV.CTX[0])
    return float(RV.CTX[0].arm['inputs']['yreg']['mid']), PARAM[code]


H.set_delta = set_delta                                                  # H.one calls it by name

# ---- the settlement override -------------------------------------------------------------------------------------------------------------------------------
SET = dict(mode='off', f=0.0, cap=None)
LOG = {}
EDGE = np.array([0.0, 0.005, 0.01, 0.02, 0.05, 0.1, 0.2, 0.5, 1.0 + 1e-9])
_pre0, _post0 = AB.HouseholdHook.pre, AB.HouseholdHook.post


def _pre(self, book, t, g):
    self._t = t
    return _pre0(self, book, t, g)


def _wts():
    return np.asarray(RV.CTX[0].cache[SW.SPEC['ratio']].weights, float)


def _settle_part(self, book, d):
    """`HouseholdHook.settle`'s arithmetic on the part d of the lien (the pension pays it now): the kernel's already-netted part PK first, then the unit part."""
    PK = np.zeros(book.n) + self.PK
    dK = np.minimum(d, PK)
    dU = d - dK
    q3 = {k: self.q[k] for k in AB.CLASSES[:3]}
    pos = {k: np.maximum(v, 0.0) for k, v in q3.items()}
    tot = sum(pos.values())
    first = AB.CLASSES[0]
    mix = {k: np.where(tot > 0, pos[k] / np.where(tot > 0, tot, 1.0), 1.0 * (k == first)) for k in q3}
    self.q = {**self.q, 'pension': self.q['pension'] - d}
    self.PL, self.PK = self.PL - d, PK - dK
    self.set_p = self.set_p + d
    for k in q3:
        self.rcv[k] = self.rcv[k] + d * mix[k]
    if np.any(dU > 0):                                                  # the unit part of the lien is paid: the family value rises by it, the route units follow (as `settle`)
        fam, tot2 = book.family_true(), self._n(self.q) - (self.PL - self.PK)
        f = np.where(fam != 0, tot2 / np.where(fam != 0, fam, 1.0), 1.0)
        for x in book.R.values():
            x.update({k: x[k] * f for k in ('V', 'dd', 'Wp', 'ppu')})
    book.pen = book.penp = self.q['pension'] - self.PK
    self._check(book)


def _post(self, book, fl):
    if self.c is not None:
        return _post0(self, book, fl)
    if SET['mode'] == 'off':                                            # the unmodified post, then the log (it only reads)
        _post0(self, book, fl)
        return _log(self, book, np.zeros(book.n) + self.new, np.zeros(book.n), np.asarray(self.q['pension']), None)
    pen_open, pen_q1 = np.asarray(self.q['pension']).copy(), np.asarray(self.q1['pension']).copy()
    _post0(self, book, fl)
    n = book.n
    new = np.zeros(n) + self.new
    pen = np.asarray(self.q['pension'])
    d = np.zeros(n)
    if np.any(new > 0):
        keep = getattr(self, 'keep', 0.0)
        want = SET['f'] * new
        if SET['mode'] == 'accrual':
            want = np.minimum(want, np.maximum(pen_q1 - pen_open, 0.0))
        if SET['cap'] is not None:
            want = np.minimum(want, SET['cap'] * np.maximum(pen, 0.0))
        d = np.minimum(np.minimum(want, np.maximum(pen, 0.0) * (1.0 - keep)), self.PL)
        d = np.where(d > 1e-15, d, 0.0)
        if np.any(d > 0):
            _settle_part(self, book, d)
    _log(self, book, new, d, pen, pen_open)


def _log(self, book, new, d, pen, pen_open):
    dec = (getattr(self, '_t', 1) - 1) // 10
    L = len(self.st['income'])
    w = np.tile(_wts(), book.n // L)
    nonpen = sum(np.asarray(self.q[k]) for k in AB.CLASSES[:3])
    z = LOG.setdefault(dec, dict(W=0.0, Wnew=0.0, Wdraw=0.0, Wshort=0.0, new=np.zeros(L), d=np.zeros(L), pen=np.zeros(L), wealth=np.zeros(L), wl=np.zeros(L), rat=[], dd=[], ww=[]))
    z['W'] += w.sum()
    z['Wnew'] += w[new > 0].sum()
    z['Wdraw'] += w[d > 0].sum()
    z['Wshort'] += w[new - d > 1e-12].sum()
    z['new'] += (w * new).reshape(-1, L).sum(axis=0)
    z['d'] += (w * d).reshape(-1, L).sum(axis=0)
    z['pen'] += (w * pen).reshape(-1, L).sum(axis=0)
    z['wealth'] += (w * (nonpen + pen)).reshape(-1, L).sum(axis=0)
    z['wl'] += w.reshape(-1, L).sum(axis=0)
    m = d > 0
    if m.any():
        z['rat'].append((d[m] / np.maximum(pen[m] + d[m], 1e-30)).astype(np.float32))      # the draw over the pension before it
        z['dd'].append(d[m].astype(np.float32))
        z['ww'].append(w[m].astype(np.float32))


def wq(v, w, qs=(10, 50, 90)):
    o = np.argsort(v)
    v, w = v[o], w[o]
    c = np.cumsum(w) / w.sum()
    return [float(v[min(np.searchsorted(c, q / 100.0), len(v) - 1)]) for q in qs]


def stress(labels):
    """LOG summarised by decade: shares of lines with a new lien, a draw, a shortfall; the draw over the pension (p10, median, mean, p90, weighted over the drawing lines); the mean draw per adult (thousand pounds); by line the new lien over pension."""
    out = {}
    for dec, z in sorted(LOG.items()):
        r = np.concatenate(z['rat']) if z['rat'] else np.array([])
        dd = np.concatenate(z['dd']) if z['dd'] else np.array([])
        ww = np.concatenate(z['ww']) if z['ww'] else np.array([])
        row = dict(share_lien=z['Wnew'] / z['W'], share_draw=z['Wdraw'] / z['W'], share_unsettled=z['Wshort'] / z['W'])
        if len(r):
            a, b, c = wq(r, ww)
            row |= dict(draw_over_pension_p10=a, draw_over_pension_median=b, draw_over_pension_mean=float((r * ww).sum() / ww.sum()), draw_over_pension_p90=c, mean_draw_kpounds=float((dd * ww).sum() / ww.sum() * 1e3), n_draw_lines=int(len(r)))
        row['by_line'] = {lab: dict(new_over_pension=float(z['new'][i] / z['pen'][i]) if z['pen'][i] > 0 else None, draw_over_pension=float(z['d'][i] / z['pen'][i]) if z['pen'][i] > 0 else None, new_over_wealth=float(z['new'][i] / z['wealth'][i]) if z['wealth'][i] > 0 else None,
                                       share_of_new=float(z['new'][i] / z['new'].sum()) if z['new'].sum() > 0 else None) for i, lab in enumerate(labels)}
        out[int(dec) + 1] = row
    return out


AB.HouseholdHook.pre, AB.HouseholdHook.post = _pre, _post

# ---- one point ---------------------------------------------------------------------------------------------------------------------------------------------


def configure(mode, f, cap):
    SET.update(mode=mode, f=f, cap=cap)
    LOG.clear()


def one(task):
    seed, code, x, mode, f, cap = task
    configure(mode, f, cap)
    r = H.one((seed, code, x))
    r['mode'], r['f'], r['cap'], r['code'] = mode, f, cap, code
    r['stress'] = stress(RV.CTX[0].cache[SW.SPEC['ratio']].labels)
    return r


DEC = lambda v: [float(np.nanmean(v[i * 10:(i + 1) * 10])) for i in range(10)]


def lien(task):
    """Stage A: the ledger and the draw statistics of one run (200 paths): by decade, mean over paths of the yearly sums (billions of pounds)."""
    seed, code, x, mode, f, cap = task
    configure(mode, f, cap)
    set_delta(code)
    raw = RV.run_x(x)
    L = raw.run['ledger']
    gdp = np.asarray(raw.r['gdp'])
    rec = {k: np.asarray(v, float) for k, v in L['rec'].items()}                       # (T, P) billions
    rc = {k: np.asarray(v, float) for k, v in L['rc'].items()}
    cash = np.asarray(raw.r['wdt_bn'], float)
    assessed = cash + rec['new'] - rec['settled']                                       # cash = assessed - new + settled (revenue.py, 132c)
    m = lambda a: DEC(a.mean(axis=1))
    med = lambda a: DEC(np.median(a, axis=1))
    out = dict(seed=seed, code=code, x=x, mode=mode, f=f, cap=cap, paths=int(cash.shape[1]),
               pct_gdp=dict(cash=m(100 * cash / gdp), assessed=m(100 * assessed / gdp), new=m(100 * rec['new'] / gdp), accr=m(100 * rec['accr'] / gdp), settled=m(100 * rec['settled'] / gdp), balance=m(100 * rec['bal'] / gdp), written_off=m(100 * rec['wo'] / gdp),
                            cap_excess=m(100 * rec['xnew'] / gdp), **{f'receipts_{k}': m(100 * v / gdp) for k, v in rc.items()}),
               M1a=dict(mean=m(np.asarray(raw.r['M1a'], float)), median=med(np.asarray(raw.r['M1a'], float))),
               year100=dict(settled_pct_gdp_p10_med_mean_p90=[float(v) for v in np.percentile(100 * rec['settled'][-1] / gdp[-1], [10, 50, 90])] + [float(np.mean(100 * rec['settled'][-1] / gdp[-1]))]),
               totals_pct_of_cash=dict(new=float(rec['new'].sum() / cash.sum()), accr=float(rec['accr'].sum() / cash.sum()), settled=float(rec['settled'].sum() / cash.sum()), written_off=float(rec['wo'].sum() / cash.sum())),
               growth=RV.growth(raw)[0], stress=stress(RV.CTX[0].cache[SW.SPEC['ratio']].labels))
    return out


# ---- boundary ----------------------------------------------------------------------------------------------------------------------------------------------
LINE = 0.75


def cross(xs, v, level=LINE):
    for i in range(len(xs) - 1):
        if v[i] >= level > v[i + 1]:
            return xs[i] + (xs[i + 1] - xs[i]) * (v[i] - level) / (v[i] - v[i + 1])
    return float('nan') if v[0] >= level else float('-inf')


def boundary(S, xs, rng, B):
    """S: seed -> (x, paths) bool success. Pooled linear crossing of 75% and a path bootstrap (paths resampled within seed, jointly across x)."""
    xs = np.asarray(xs, float)
    pooled = np.mean([S[sd].mean(axis=1) for sd in S], axis=0)
    bx = cross(xs, pooled)
    boots = []
    for _ in range(B):
        boots.append(cross(xs, np.mean([S[sd][:, rng.integers(0, S[sd].shape[1], S[sd].shape[1])].mean(axis=1) for sd in S], axis=0)))
    boots = np.array(boots)
    ok = np.isfinite(boots)
    ci = np.nanpercentile(boots[ok], (2.5, 97.5)) if ok.any() else (float('nan'), float('nan'))
    return dict(boundary=float(bx), ci_lo=float(ci[0]), ci_hi=float(ci[1]), resamples_crossing=int(ok.sum()), of=B)


def main():
    T0 = time.time()
    st = A.stage.split(',') if A.stage != 'all' else ['A', 'B', 'C']
    seeds = [SEEDS[int(i)] for i in A.seeds.split(',')]
    xs = [float(v) if '.' in v else int(v) for v in A.xs.split(',')]
    xs_c = [float(v) if '.' in v else int(v) for v in A.xs_c.split(',')]
    commit = subprocess.run(['git', 'rev-parse', '--short', 'HEAD'], capture_output=True, text=True).stdout.strip()
    os.makedirs(A.out, exist_ok=True)
    RV.ARGS.out, RV.ARGS.fund_moves = A.out, False
    points, paths, lien_out, gate = {}, {}, [], {}

    def run_stage(tasks, paths_n, sd, fn=one):
        RV.ARGS.paths = paths_n
        SW.sw_seed = sd
        SW.SEED = RV.sw.SEED = sd
        RV.CTX = SW.setup('household', paths_n)
        with mp.get_context('fork').Pool(A.workers) as pool:
            return pool.map(fn, tasks, chunksize=1)

    def keep(res, sd, tag):
        for r in res:
            g = f'{tag}/c{r["code"]}/{r["mode"]}/f{r["f"]:g}/cap{r["cap"]}/s{sd}/x{r["x"]:g}'
            points[g] = dict(seed=sd, code=r['code'], mode=r['mode'], f=r['f'], cap=r['cap'], x=r['x'], measures=r['meas'], growth_median=r['growth'][0], growth_paths_used=r['growth'][1], p14=r['p14'], stress=r['stress'], seconds=r['seconds'])
            paths.update({f'{g}/{n}': r['paths'][n] for n in ('political_n', 'fund_fail', 'fill', 'p14_unmet_years')})

    if 'A' in st:
        t0 = time.time()
        tasks = [(SEEDS[1], c, x, mode, f, None) for c in (1, 2) for x in (3, 5) for mode, f in (('off', 0.0), ('share', 1.0))]
        res = run_stage(tasks, A.lien_paths, SEEDS[1], lien)
        lien_out = res
        json.dump(lien_out, open(f'{A.out}/lien_by_decade.json', 'w'), indent=1, default=float)
        print(f'A lien: {len(res)} runs, {time.time() - t0:.0f} s', flush=True)
    if 'B' in st or 'C' in st:
        rng = np.random.default_rng(262)
        if 'B' in st:
            for sd in seeds:
                t0 = time.time()
                tasks = [(sd, 0, x, 'off', 0.0, None) for x in xs] + [(sd, c, x, mode, f, None) for c in (1, 2) for x in xs for mode, f in (('off', 0.0), ('share', 1.0))]
                keep(run_stage(tasks, A.paths, sd), sd, 'B')
                print(f'B seed {sd}: {len(tasks)} points, {time.time() - t0:.0f} s', flush=True)
        NP = A.paths
        ok = {}

        def curves(tag, code, mode, f, cap, xgrid):
            S = {}
            for sd in seeds:
                S[sd] = np.array([paths[f'{tag}/c{code}/{mode}/f{f:g}/cap{cap}/s{sd}/x{x:g}/political_n'] == 0 for x in xgrid])
            return S
        if 'B' in st:
            for c in (1, 2):
                b0 = boundary(curves('B', c, 'off', 0.0, None, xs), xs, rng, A.boot)
                b1 = boundary(curves('B', c, 'share', 1.0, None, xs), xs, rng, A.boot)
                gate[c] = dict(label=LABEL[c], f0=b0, f1=b1, moved=bool((np.isnan(b1['boundary']) and np.isfinite(b0['boundary'])) or (np.isfinite(b1['boundary']) and b1['ci_lo'] > b0['ci_hi'])), shift=float(b1['boundary'] - b0['boundary']) if np.isfinite(b1['boundary']) else None)    # no crossing up to the last x counts as moved
                print(f'gate case {c}: f0 {b0["boundary"]:.3f} ({b0["ci_lo"]:.3f} to {b0["ci_hi"]:.3f}); f1 {b1["boundary"]:.3f} ({b1["ci_lo"]:.3f} to {b1["ci_hi"]:.3f}); moved {gate[c]["moved"]}', flush=True)
            gate['open'] = any(gate[c]['moved'] for c in (1, 2))
            json.dump(gate, open(f'{A.out}/gate.json', 'w'), indent=1, default=float)
        if 'C' in st and (gate.get('open') or A.force_c):
            designs = [('share', 0.25, None), ('share', 0.5, None), ('share', 0.75, None), ('accrual', 1.0, None), ('share', 1.0, 0.01), ('share', 1.0, 0.02), ('share', 1.0, 0.05)]
            for sd in seeds:
                t0 = time.time()
                tasks = [(sd, c, x, mode, f, cap) for c in (1, 2) for x in xs_c for mode, f, cap in designs]
                keep(run_stage(tasks, A.paths, sd), sd, 'C')
                print(f'C seed {sd}: {len(tasks)} points, {time.time() - t0:.0f} s', flush=True)
        elif 'C' in st:
            print('C skipped: the gate is closed (the f = 1 boundary does not clear the f = 0 interval at either case)', flush=True)
    meta = dict(commit=commit, stage=st, paths=A.paths, lien_paths=A.lien_paths, seeds=seeds, xs=xs, xs_c=xs_c, cases={c: dict(label=LABEL[c], s_percent=PARAM[c]) for c in LABEL}, schedule=SW.SPEC, workers=A.workers,
                seconds_total=round(time.time() - T0, 1), numpy=np.__version__, npy_disable_cpu_features=os.environ.get('NPY_DISABLE_CPU_FEATURES'), share_of_saving_that_is_yield=C.MODE['share'], gate=gate)
    json.dump(dict(meta=meta, points=points), open(f'{A.out}/settle_points.json', 'w'), indent=1, default=float)
    if paths:
        np.savez_compressed(f'{A.out}/settle_paths.npz', **paths)
    print(f'settlement: {len(points)} points, {time.time() - T0:.0f} s', flush=True)


if __name__ == '__main__':
    main()
