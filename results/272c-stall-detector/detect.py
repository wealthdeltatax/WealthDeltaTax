"""272c: a stall detector that tells a real stall from noise (the 256c follow-up). ANALYSIS ONLY: nothing under `model/` changes.
Imports the 256c driver (`results/256c-council-stall/stall.py`: the S1G1 council, scenarios A1 to A4, `one2`-style measures) and replaces only the detector. Same inputs as 256c: corrected shares of 255c (s = 68.64% for 1.1% growth, 98.17% for 2.1%),
household arm, E0, n 3, p 0.75, o 20 bp, seed 20261118. The rule is 256c's S1G1: the pace governor G1 plus, while the detector says 'stall', new steps held and the target n raised from 3 to 4. Only the flag changes between detectors.
Every detector reads payer wealth over GDP (R) or receipts over GDP for rows up to the year (no later value). Growth over a window w is ln(Rm(t) / Rm(t - w)) / w with Rm a three-year mean ending at the year (as 256c's S1).
  D1  longer window on trend: window w of 10 or 15 years, enter below lo, leave after 3 years above lo + 0.5 pp.
  D2  level against trend: the three-year mean of ln R against the line fitted to ln R over the 20 years ending three years earlier and extrapolated to now; deficit in residual sd above k enters, below k/2 leaves.
  D3  hysteresis on the 5-year growth: enter below a, leave when above b (b > a).
  D4  two signals: the 5-year growth below lo AND receipts over GDP lower than five years earlier (three-year means); leave after 3 years of growth above lo + 0.5 pp.
  D5  persistence: m of the last n yearly 5-year growth values below lo (no latch).
Run from the repo root:  NPY_DISABLE_CPU_FEATURES=X86_V4 python -I results/272c-stall-detector/detect.py [--workers 4] [--out DIR] [--paths 200] [--big 1000]"""
import sys, json, time, argparse, importlib.util, subprocess, os, pickle, multiprocessing as mp
sys.path.insert(0, 'model')
ap = argparse.ArgumentParser()
ap.add_argument('--workers', type=int, default=1)
ap.add_argument('--out', default='results/272c-stall-detector')
ap.add_argument('--paths', type=int, default=200)
ap.add_argument('--big', type=int, default=1000)
ap.add_argument('--advs', default='none,A1,A2,A3,A4')
ap.add_argument('--combos', default='1:3,1:4,2:4,2:5')
ap.add_argument('--no-big', action='store_true')
ARGS = ap.parse_args()
_argv, sys.argv = sys.argv, ['x']


def _load(name, path):
    s = importlib.util.spec_from_file_location(name, path)
    m = importlib.util.module_from_spec(s)
    sys.modules[name] = m
    s.loader.exec_module(m)
    return m


ST = _load('st', 'results/256c-council-stall/stall.py')
sys.argv = _argv
import numpy as np
ct, C, sw = ST.ct, ST.C, ST.sw
TOL, T = ct.TOL, ct.T
S1X = dict(lo=0.0, hi=0.0, run=3, nraise=1.0)                                      # the S1 hold and n raise; the flag comes from the detector


def det(fam, **kw):
    return dict(g1=ct.G1C, s1=S1X, det=dict(fam=fam, **kw))


DETS = {}
for w in (10, 15):
    for lo in (0.0, 0.0025, 0.005):
        DETS[f'D1_w{w}_lo{int(lo * 10000)}'] = det('D1', w=w, lo=lo, hi=lo + 0.005)
for k in (1.0, 1.5, 2.0, 3.0):
    DETS[f'D2_k{k}'] = det('D2', k=k)
for a in (0.0, 0.0025, 0.005):
    for b in (0.01, 0.015):
        DETS[f'D3_a{int(a * 10000)}_b{int(b * 10000)}'] = det('D3', a=a, b=b)
for lo in (0.0025, 0.005, 0.0075):
    DETS[f'D4_lo{int(lo * 10000)}'] = det('D4', lo=lo, hi=lo + 0.005)
for n, m in ((5, 3), (5, 4), (10, 6), (10, 8)):
    DETS[f'D5_n{n}_m{m}'] = det('D5', n=n, m=m, lo=0.005)
for w in (10, 15):
    for lo in (-0.005, -0.01):
        DETS[f'D1_w{w}_lo{int(lo * 10000)}'] = det('D1', w=w, lo=lo, hi=lo + 0.005)
for k in (4.0, 5.0):
    DETS[f'D2_k{k}'] = det('D2', k=k)
for a_ in (-0.005, -0.01):
    DETS[f'D3_a{int(a_ * 10000)}_b50'] = det('D3', a=a_, b=0.005)
DETS['D4_lo-50'] = det('D4', lo=-0.005, hi=0.0)
for n, m in ((10, 8), (10, 6)):
    DETS[f'D5_n{n}_m{m}_lo-50'] = det('D5', n=n, m=m, lo=-0.005)
REFS = {'P0': {}, 'G1': dict(g1=ct.G1C), 'D0_S1G1': ST.CASES['S1G1']}              # no detector, the pace governor alone, 256c's detector
CASES = {**REFS, **DETS}
NEUTRAL = {'D1': det('D1', w=10, lo=-1e9, hi=-1e9), 'D2': det('D2', k=1e9), 'D3': det('D3', a=-1e9, b=-1e9), 'D4': det('D4', lo=-1e9, hi=-1e9), 'D5': det('D5', n=5, m=3, lo=-1e9)}
WIN = {'A1': (30, 59), 'A2': (40, 50), 'A3': (20, 69), 'A4': (30, 40)}              # years in which a detection counts (the stall years plus up to 10 after; A4: its first fall)
_Stall = ST.Stall


class Detect(_Stall):
    def _gser(self, w):
        """Growth over w years for every year (pure function of rows up to each year), (T, P)."""
        c = self.__dict__.setdefault('_gc', {})
        if w not in c:
            g = np.full(self.R.shape, np.nan)
            for t in range(w + 2, self.R.shape[0]):
                a, b = self.R[t - 2:t + 1].mean(axis=0), self.R[t - w - 2:t - w + 1].mean(axis=0)
                ok = (a > 0) & (b > 0)
                g[t] = np.where(ok, np.log(np.where(ok, a, 1.0) / np.where(ok, b, 1.0)) / w, np.nan)
            c[w] = g
        return c[w]

    def _detect(self, t):
        d = self.cfg.get('det')
        if d is None:
            return super()._detect(t)
        P = self.R.shape[1]
        st = getattr(self, '_st', None)
        if st is None:
            st, self._good = np.zeros(P, bool), np.zeros(P, int)
        fam = d['fam']
        nn = lambda a: np.where(np.isnan(a), False, a)
        if fam in ('D1', 'D4'):
            g = self._gser(d['w'] if fam == 'D1' else 5)[t]
            sig = nn(g < d['lo'])
            if fam == 'D4':
                if t >= 7:
                    Nm = lambda s: self.NET[s - 2:s + 1].mean(axis=0)
                    sig = sig & (Nm(t) < Nm(t - 5))
                else:
                    sig = np.zeros(P, bool)
            self._good = np.where(nn(g > d['hi']), self._good + 1, 0)
            st = np.where(st, ~(self._good >= 3), sig)
        elif fam == 'D3':
            g = self._gser(5)[t]
            st = np.where(st, ~nn(g > d['b']), nn(g < d['a']))
        elif fam == 'D5':
            gs = self._gser(5)
            lo = max(0, t - d['n'] + 1)
            cnt = nn(gs[lo:t + 1] < d['lo']).sum(axis=0)
            st = (cnt >= d['m']) & (t + 1 >= d['n'])
        elif fam == 'D2':
            st = self._d2(t, st, d['k'])
        self._st = self.stall1 = st
        self.sig5 = st

    def _d2(self, t, st, k):
        if t < 25:
            return np.zeros_like(st)
        lnR = np.log(np.where(self.R > 0, self.R, np.nan))
        yrs = np.arange(t - 22, t - 2)                                              # 20 years ending three years before t
        y = lnR[yrs]
        x = (yrs - yrs.mean())[:, None]
        slope = (x * (y - y.mean(axis=0))).sum(axis=0) / (x * x).sum()
        fit = y.mean(axis=0) + slope * x
        sd = np.sqrt(((y - fit) ** 2).sum(axis=0) / (len(yrs) - 2))
        pred = y.mean(axis=0) + slope * (np.arange(t - 2, t + 1).mean() - yrs.mean())
        now = lnR[t - 2:t + 1].mean(axis=0)
        z = (pred - now) / np.where(sd > 1e-9, sd, np.nan)
        return np.where(st, ~(np.where(np.isnan(z), True, z < k / 2)), np.where(np.isnan(z), False, z > k))


ST.Stall = Detect                                                                   # stall.py's patched2 installs the class by its module name
CTX = ST.CTX


def detection(ACT, adv):
    """False alarms are read in the none scenario (share of paths ever active; share of path-years). In a stall scenario: active at the window's start (already on), detected inside the window (first year on, minus the start), missed."""
    out = dict(fired_share=float(ACT.any(axis=0).mean()), active_path_year_share=float(ACT.mean()), active_year100_share=float(ACT[-1].mean()))
    if adv in WIN:
        a, b = WIN[adv]
        on0 = ACT[a - 1]
        inw = ACT[a - 1:b].any(axis=0)
        first = np.where(inw, ACT[a - 1:b].argmax(axis=0), -1)
        fresh = inw & ~on0
        q = lambda v: [float(z) for z in np.percentile(v, (10, 50, 90))] if len(v) else [None] * 3
        out.update(already_on_at_start_share=float(on0.mean()), missed_share=float((~inw).mean()), missed_share_of_not_already_on=float((~inw).sum() / max((~on0).sum(), 1)), delay_years_of_fresh=q(first[fresh]), detected_share=float(inw.mean()))
    return out


def one(job):
    name, code, x, adv, tag = job
    ctx, th, gr, gd = CTX[tag]
    ST.set_code(code, ctx)
    t0 = time.time()
    raw = ct.core(ctx, th, gr, gd, x, council=dict(CASES[name]), adv=None if adv == 'none' else adv)
    hk = ct.HOOK[0]
    m, ser = ct.measures(raw, None)
    e, es = ct.extra(raw, hk, None)
    m.update(e)
    m['graceful'] = ST.graceful(raw)
    m['rule_state'] = ST.rule_state(hk, adv)
    m['detection'] = detection(hk.ACT if hasattr(hk, 'ACT') else np.zeros((T, 1), bool), adv)
    m['growth_pct_a_year'] = 100 * C.growth(raw)
    m['seconds'] = round(time.time() - t0, 1)
    return job, m, {}


def neutral_checks(tag):
    """Each family with a detector that never fires equals the pace governor alone (G1): per-path fields differing, x 5 at both growths."""
    ctx, th, gr, gd = CTX[tag]
    eq = lambda a, b: int(not np.array_equal(a, b, equal_nan=True))
    nd = {}
    for code in (1, 2):
        ST.set_code(code, ctx)
        base = sw.per_path(ct.core(ctx, th, gr, gd, 5, council=dict(g1=ct.G1C)).r)
        for nm, c in NEUTRAL.items():
            rec = sw.per_path(ct.core(ctx, th, gr, gd, 5, council=c).r)
            nd[f'code{code}_{nm}'] = sum(eq(base[k], rec[k]) for k in base)
    return dict(neutral_detector_differences_vs_G1_at_x5=nd)


RUN = {}


def run_job(j):
    r = one(j)
    pickle.dump(r, open(RUN['pf'](j) + '.tmp', 'wb'))
    os.replace(RUN['pf'](j) + '.tmp', RUN['pf'](j))
    print('done', *j, f'{time.time() - RUN["t0"]:.0f} s', flush=True)
    return r


def run_jobs(jobs, out):
    os.makedirs(f'{out}/partial', exist_ok=True)
    RUN['t0'] = time.time()
    RUN['pf'] = lambda j: f'{out}/partial/{j[0]}_c{j[1]}_x{j[2]}_{j[3]}_{j[4]}.pkl'
    todo = [j for j in jobs if not os.path.exists(RUN['pf'](j))]
    if ARGS.workers > 1 and todo:
        with mp.get_context('fork').Pool(ARGS.workers) as pool:
            list(pool.imap_unordered(run_job, todo, chunksize=1))
    else:
        [run_job(j) for j in todo]
    return [pickle.load(open(RUN['pf'](j), 'rb')) for j in jobs]


def select(res, combos, advs):
    """The two detectors for the 1,000-path stage: fund failure under 0.5% (mean over the stall cells) first, then the lower false-alarm share, read as the share of path-years the detector is on in the none scenario (mean over the none cells; 'ever fired in 100 years' is near 100% for most detectors and does not separate them); if fewer than two qualify, the lowest false alarm plus 0.2 per percentage point of fund failure."""
    fa, ff = {}, {}
    for (n, c, x, adv, tag), m, _ in res:
        if n not in DETS:
            continue
        if adv == 'none':
            fa.setdefault(n, []).append(m['detection']['active_path_year_share'])
        else:
            ff.setdefault(n, []).append(100 * m['fund_failure_share'])
    sc = {n: (np.mean(ff[n]), np.mean(fa[n])) for n in DETS if n in ff and n in fa}
    ok = sorted([n for n in sc if sc[n][0] <= 0.5], key=lambda n: sc[n][1])
    rest = sorted([n for n in sc if n not in ok], key=lambda n: sc[n][1] + 0.2 * sc[n][0])
    return (ok + rest)[:2], {n: dict(fund_failure_pct_mean_stall=sc[n][0], false_alarm_share=sc[n][1]) for n in sc}


def main():
    t0 = time.time()
    os.makedirs(ARGS.out, exist_ok=True)
    advs, combos = ARGS.advs.split(','), [tuple(int(v) for v in c.split(':')) for c in ARGS.combos.split(',')]
    CTX['small'] = sw.setup('household', ARGS.paths)
    C.MODE['y'] = float(CTX['small'][0].arm['inputs']['yreg']['mid'])
    chk = neutral_checks('small')
    print('checks', chk, f'{time.time() - t0:.0f} s', flush=True)
    jobs1 = [(n, c, x, a, 'small') for n in CASES for (c, x) in combos for a in advs]
    res1 = run_jobs(jobs1, ARGS.out)
    best, scores = select(res1, combos, advs)
    print('best two:', best, json.dumps({n: scores[n] for n in best}), f'{time.time() - t0:.0f} s', flush=True)
    res2 = []
    if not ARGS.no_big:
        CTX['big'] = sw.setup('household', ARGS.big)
        C.MODE['y'] = float(CTX['big'][0].arm['inputs']['yreg']['mid'])
        res2 = run_jobs([(n, c, x, a, 'big') for n in list(REFS) + best for (c, x) in combos for a in advs], ARGS.out)
    ps = lambda tag: ARGS.paths if tag == 'small' else ARGS.big
    R = {f'{n}/c{c}/x{x}/{a}/n{ps(tag)}': dict(case=n, code=c, x=x, adv=a, paths=ps(tag), settings=CASES[n], measures=m) for (n, c, x, a, tag), m, _ in res1 + res2}
    json.dump(dict(commit=subprocess.run(['git', 'rev-parse', '--short', 'HEAD'], capture_output=True, text=True).stdout.strip(), paths_small=ARGS.paths, paths_big=ARGS.big, seed=sw.SEED, combos=combos, advs=advs, detectors=list(DETS), refs=list(REFS), win=WIN,
                   reinvestment=dict(labels=ST.LABEL, s_pct={c: ST.PARAM[c] for c in (1, 2)}), checks=chk, best_two=best, selection_scores=scores, seconds=round(time.time() - t0, 1), results=R), open(f'{ARGS.out}/results.json', 'w'), indent=1, default=float)
    print(f'done: {len(R)} runs, {time.time() - t0:.0f} s', flush=True)


if __name__ == '__main__':
    main()
