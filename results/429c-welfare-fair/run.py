"""429c: the taxpayer welfare comparison (WFR) under equal robustness. Imports results/259c-welfare-check/wfr.py (259c), results/271c-welfare-risk/risk.py (271c) and results/281c-welfare-extension/ext.py (281c) unchanged.

TWO RISKS, each charged to every system by one rule.
  theta  the price of market risk (271c's convention, ONE measure for all systems): receipts are valued on the paths with mean (1 + m) - theta (m - rf), so a system whose receipts move more with the market loses more value. theta 0 charges
         nothing to anyone. (281c's per-system price multiplies theta by the system's beta again and is not used here: results/429c-welfare-fair/checks.md, adding up.)
  h      a regime hazard: each year the rules in force end with probability h. The tax is then gone for the rest of the 30 years and nothing replaces it: the taxpayer stops paying and the state stops receiving. Rates are re-solved so that the
         expected value of receipts (over paths and over the year the rules end) meets the same target. The end year is integrated exactly (31 outcomes), not drawn. A system that collects late needs the rules to last and so needs a higher rate.
         h may differ between the WDT and the rivals: each system's result depends only on its own h, so the table of (system, h) covers every pair.
CASES  run 10's two situations (a: growth 1.1% net of the WDT, b: 2.1%) at two revenue levels: the model's own (0.476% of wealth a year, 259c) and the council scenario's median (0.764% and 1.194%, 268c). As in each source, the return mean includes the
  tax drag: the model level for the first, the council level for the second (results/268c-council-scenario/merge.py). Fund-return cases: the state's receipts valued at the fund's return (3.5%, 4.74%, 5.5%) instead of the safe 1%, at theta 0, h 0.
EARLY CHECK (stops the run): at h 0 the cells must equal the stored 259c, 271c, 281c and council figures within 0.01 bp, and the flat WDT's one-price flips at g11 1x must equal 281c's.
Run from the repo root:  NPY_DISABLE_CPU_FEATURES=X86_V4 python -I results/429c-welfare-fair/run.py [--out DIR] [--workers N] [--smoke]"""
import sys, os, json, time, argparse, importlib.util, subprocess
from multiprocessing import Pool
import numpy as np

ap = argparse.ArgumentParser()
ap.add_argument('--out', default='results/429c-welfare-fair')
ap.add_argument('--workers', type=int, default=1)
ap.add_argument('--smoke', action='store_true')
ARG = ap.parse_args() if __name__ == '__main__' else ap.parse_args([])

_argv, sys.argv = sys.argv, ['ext.py']                              # ext.py parses the command line at import
_spec = importlib.util.spec_from_file_location('ext', 'results/281c-welfare-extension/ext.py')
ext = importlib.util.module_from_spec(_spec)
sys.modules['ext'] = ext
_spec.loader.exec_module(ext)
sys.argv = _argv
risk, wfr = ext.risk, ext.wfr

N, RF, SIGMA = wfr.N, wfr.RF, wfr.SIGMA
WFR10 = list(wfr.SYSTEMS)
SYS = WFR10 + ['up3', 'up10']                                       # up0 raises nothing at any rate (281c)
UKSET = ['flat', 'flat_env', 'prog', 'inc0', 'incCF', 'up3', 'up10', 'stock', 'cons']
WDT = ('flat', 'flat_env', 'prog')
THETAS = [round(0.1 * i, 1) for i in range(11)]
HS = [0.0, 0.005, 0.01, 0.02, 0.035, 0.05]
FUND = [0.035, 0.0474, 0.055]
BOOT_AT = ((0.0, 0.0), (0.5, 0.0), (0.0, 0.02))                     # (theta, h) with paired bootstrap intervals
PATHS, BOOT = 20000, 200
TOL_BP = 0.01


def load(p):
    return json.load(open(p))


def cells():
    """(key, growth case, level name, revenue level, return mean, seed)."""
    rho_model = wfr.m2_proxy()[1] / 100.0
    council = load('results/268c-council-scenario/welfare.json')
    out = []
    for sit, cn, seed in (('a', 'g11', 101), ('b', 'g21', 102)):
        out.append((f'{sit}-model', cn, 'model', rho_model, wfr.cases(rho_model)[cn], seed))
        rho = council[sit]['council']['revenue_share_of_wealth']
        out.append((f'{sit}-council', cn, 'council', rho, wfr.cases(rho)[cn], seed))
    return out


def survival(h):
    return (1.0 - h) ** np.arange(1, N + 1)


class Case:
    def __init__(self, m, rho, seed, P):
        self.m, self.rho = m, rho
        self.R = wfr.draw('ln', m, SIGMA, P, np.random.default_rng(seed))
        self.priced = {0.0: self.R}
        self.means = {}                                             # (system, theta, rate) -> mean receipts by year

    def paths(self, theta):
        if theta not in self.priced:
            self.priced[theta] = risk.rescale(self.R, self.m, theta)
        return self.priced[theta]

    def solve(self, s, theta, h, rf=RF):
        """The rate at which the expected value of receipts, to the year the rules end, meets the target (wfr.solve's bracket and tolerance). nan: out of reach below 99%."""
        kind = ext.KIND[s][0]
        hi = wfr.HI['cgt' if kind.startswith('cgt') else kind]
        w = survival(h) * (1.0 + rf) ** -np.arange(1, N + 1)
        tgt = wfr.theta(self.R, self.rho, 1.0, rf)

        def f(x):
            key = (s, theta, x)
            if key not in self.means:
                self.means[key] = ext.run(self.paths(theta), s, x)[0].mean(axis=0)
            return float(self.means[key] @ w) - tgt
        if f(hi) < 0:
            return np.nan
        lo, up = 0.0, hi
        for _ in range(60):
            mid = 0.5 * (lo + up)
            lo, up = (mid, up) if f(mid) < 0 else (lo, mid)
            if up - lo < 1e-10:
                break
        return 0.5 * (lo + up)

    def utility(self, T, h, g):
        """Per path: the expected W_N^(1-g) (log W_N at g = 1) over the year the rules end. T (P, N) receipts while in force."""
        u = (lambda w: np.log(w)) if g == 1.0 else (lambda w: w ** (1.0 - g))
        R = self.R
        rest = np.concatenate([np.cumprod(R[:, ::-1], axis=1)[:, ::-1], np.ones((len(R), 1))], axis=1)   # rest[:, k] = prod of R from year k + 1 on
        W, v = np.ones(len(R)), 0.0
        for k in range(N):                                          # the rules end before year k + 1's tax with probability (1 - h)^k h
            if h > 0:
                v = v + (1.0 - h) ** k * h * u(W * rest[:, k])
            W = W * R[:, k] - T[:, k]
        return v + (1.0 - h) ** N * u(W)


def ce_of(v, g):
    return float(np.exp(v.mean()) if g == 1.0 else v.mean() ** (1.0 / (1.0 - g)))


def one(case, s, theta, h, rf=RF, gammas=(2.0, 1.0, 4.0)):
    x = case.solve(s, theta, h, rf)
    if not np.isfinite(x):
        return dict(rate=None), None
    T = ext.run(case.R, s, x)[0]
    out, v2 = dict(rate=float(x)), None
    for g in gammas:
        v = case.utility(T, h, g)
        base = case.utility(np.zeros_like(T), 0.0, g)
        out['cew_bp' if g == 2.0 else f'cew_g{int(g)}_bp'] = 1e4 * (ce_of(v, g) / ce_of(base, g) - 1.0)
        if g == 2.0:
            v2 = v
    return out, v2


def run_cell(spec):
    key, cn, level, rho, m, seed, smoke = spec
    t0 = time.time()
    P = 1500 if smoke else PATHS
    case = Case(m, rho, seed, P)
    thetas, hs = ([0.0, 0.5], [0.0, 0.02]) if smoke else (THETAS, HS)
    rng = np.random.default_rng(1)
    idx = [rng.integers(0, P, P) for _ in range(20 if smoke else BOOT)]
    base = case.utility(np.zeros((P, N)), 0.0, 2.0)
    bn = np.array([ce_of(base[i], 2.0) for i in idx])
    grid = []
    for th in thetas:
        for h in hs:
            boots = {}
            rows = {}
            for s in SYS:
                e, v = one(case, s, th, h)
                if v is not None and (th, h) in BOOT_AT:
                    boots[s] = 1e4 * (np.array([ce_of(v[i], 2.0) for i in idx]) / bn - 1.0)
                    e['ci'] = ext.pctl(boots[s])
                rows[s] = e
            for s, b in boots.items():
                if 'flat' in boots:
                    rows[s]['gap_flat'] = [rows[s]['cew_bp'] - rows['flat']['cew_bp']] + ext.pctl(b - boots['flat'])
            grid.append(dict(theta=th, h=h, systems=rows))
        case.means.clear()
        case.priced = {0.0: case.R}
        print(f'{key}: theta {th} done, {time.time() - t0:.0f} s', flush=True)
    fund = [] if smoke else [dict(rf=rf, systems={s: one(case, s, 0.0, 0.0, rf=rf, gammas=(2.0,))[0] for s in SYS}) for rf in FUND]
    return dict(key=key, case=cn, level=level, rho=rho, m=m, paths=P, grid=grid, fund=fund)


def cew_at(cell, s, theta, h):
    for g in cell['grid']:
        if g['theta'] == theta and g['h'] == h:
            return g['systems'][s].get('cew_bp')
    raise KeyError((theta, h))


def flip_theta(cell, s):
    """281c's flip: the flat WDT against s over theta at h 0."""
    prev = lead = last = None
    for t in THETAS:
        a, b = cew_at(cell, 'flat', t, 0.0), cew_at(cell, s, t, 0.0)
        if a is None or b is None:
            break
        last, d = t, a - b
        if prev is None:
            lead = d > 0
        elif (prev[1] > 0) != (d > 0):
            return dict(leads_at_0=lead, flip=round(float(prev[0] + (t - prev[0]) * prev[1] / (prev[1] - d)), 3), last=t)
        prev = (t, d)
    return dict(leads_at_0=lead, flip=None, last=last)


def early_check(specs):
    """Theta 0 and the head prices at h 0 against the stored figures, at full paths, for every cell. Returns the list of comparisons."""
    j259, j271, j281 = load('results/259c-welfare-check/results.json'), load('results/271c-welfare-risk/results.json'), load('results/281c-welfare-extension/results.json')
    council = load('results/268c-council-scenario/welfare.json')
    out = []
    for key, cn, level, rho, m, seed, _ in specs:
        case = Case(m, rho, seed, PATHS)
        for th in (0.0, 0.5):
            if level == 'model':
                r271 = next(r for r in j271['runs'] if r['case'] == cn and r['mult'] == 1 and r['theta'] == th)['systems']
                c281 = next(c for c in j281['cells'] if c['case'] == cn and c['mult'] == 1)['one_price']['systems']
                stored = {s: (1e4 * r271[s]['cew'] if r271[s].get('rate') is not None else None) for s in WFR10}
                stored |= {s: c281[s][str(th)].get('cew_bp') for s in ('up3', 'up10')}
                source = '271c and 281c'
            else:
                stored = council[key[0]]['council']['cew_bp'][str(th)]
                source = 'council welfare.json (268c)'
            for s, v in stored.items():
                got = one(case, s, th, 0.0, gammas=(2.0,))[0].get('cew_bp')
                diff = None if v is None or got is None else got - v
                out.append(dict(cell=key, theta=th, system=s, source=source, stored=v, got=got, diff=diff, ok=(v is None and got is None) or (diff is not None and abs(diff) <= TOL_BP)))
    r259 = 1e4 * j259['headline']['ln/g11/model/rf1']['gamma']['2.0']['flat']['cew']
    got = next(c for c in out if c['cell'] == 'a-model' and c['theta'] == 0.0 and c['system'] == 'flat')['got']
    out.append(dict(cell='a-model', theta=0.0, system='flat', source='259c', stored=r259, got=got, diff=got - r259, ok=abs(got - r259) <= TOL_BP))
    return out


def flips_check(cell):
    c281 = next(c for c in load('results/281c-welfare-extension/results.json')['cells'] if c['case'] == 'g11' and c['mult'] == 1)['one_price']['flips']
    out = []
    for s in SYS:
        if s == 'flat':
            continue
        a, b = c281[s], flip_theta(cell, s)
        ok = bool(a['leads_at_0']) == bool(b['leads_at_0']) and (a['flip'] is None) == (b['flip'] is None) and (a['flip'] is None or abs(a['flip'] - b['flip']) <= 0.001)
        out.append(dict(system=s, stored=a['flip'], got=b['flip'], ok=ok))
    return out


def main():
    t0 = time.time()
    os.makedirs(ARG.out, exist_ok=True)
    specs = [c + (ARG.smoke,) for c in cells()]
    early = early_check(specs[:1] if ARG.smoke else specs)
    bad = [c for c in early if not c['ok']]
    print(f'early check: {len(early)} cells, {len(bad)} differ, {time.time() - t0:.0f} s', flush=True)
    if bad:
        sys.exit('EARLY CHECK FAILED: ' + json.dumps(bad[:10]))
    if ARG.smoke:
        specs = specs[:1]
    with Pool(max(1, min(ARG.workers, len(specs)))) as pool:
        done = pool.map(run_cell, specs)
    flips = None
    if not ARG.smoke:
        flips = flips_check(done[0])
        if not all(f['ok'] for f in flips):
            sys.exit('EARLY CHECK FAILED (281c flips): ' + json.dumps([f for f in flips if not f['ok']]))
    checks = subprocess.run([sys.executable, '-I', 'results/429c-welfare-fair/check.py', '--out', ARG.out])
    if checks.returncode:
        sys.exit('check.py failed')
    commit = subprocess.run(['git', 'rev-parse', '--short', 'HEAD'], capture_output=True, text=True).stdout.strip()
    J = dict(commit=commit, run_id=os.environ.get('GITHUB_RUN_ID', 'by hand'), smoke=ARG.smoke, thetas=sorted({g['theta'] for g in done[0]['grid']}), hs=sorted({g['h'] for g in done[0]['grid']}), early_check=early, flips_281c=flips,
             seconds=round(time.time() - t0, 1), cells=done)
    json.dump(J, open(os.path.join(ARG.out, 'results.json'), 'w'), separators=(',', ':'))
    print('done', f'{time.time() - t0:.0f} s', flush=True)


if __name__ == '__main__':
    main()
