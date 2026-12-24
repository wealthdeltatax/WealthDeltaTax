"""281c: the WFR extension (follow-up to 259c and 271c). Nothing under `model/`; `results/259c-welfare-check/wfr.py` and `results/271c-welfare-risk/risk.py` are imported and used unchanged.

STAGE 0 (neutral check). With both options off (the new kind installed but not asked for) the imported 259c and 271c main programmes are run again, their table scripts applied, and every table file compared byte for byte with
  the committed one (the commit hash in the table headers is the only text masked). Each is run in a child process on the numerics path that made its committed files: 259c with the CPU's own path (its files came from an AVX-512
  machine, before the repo pinned the path), 271c with NPY_DISABLE_CPU_FEATURES=X86_V4. Any difference stops the run (exit 1) and names the file and lines. One exception, written into the output: on a machine without AVX-512
  259c's own path does not exist; there the 259c files may differ in rounding only (same text, every number within 1e-12) and the run goes on, marked "rounding only", not "identical".
A. CGT WITH A DEATH UPLIFT (`cgt_uplift`). A share phi of the holding is realised each year, pro rata, losses lost, exactly as 259c's `cgt`, in all N years; the gain still unrealised at the horizon is forgiven (no tax), the one-life
  frame's version of death. 259c's `cgt` realises all of it in year N instead. phi 0, 0.03, 0.10; phi 0 raises nothing.
B. RISK PRICED PER SYSTEM. x = PV of a system's net receipts on a path / its mean over paths; y = PV of the market return, M = sum_t d^t (R_t - 1) (a constant unit holding, independent of any tax) / its mean; d = 1 / 1.01.
  beta = cov(x, y) / var(y), at the system's revenue-equivalent rate at theta 0; 95% interval by the paired path bootstrap. The system's price of risk is theta x beta / beta(flat WDT), so the flat WDT is priced as in 271c.
  Its rate is then solved on the paths rescaled at that price to the same pound target (271c's convention). Sensitivity: y from the untaxed holding's gains, sum_t d^t W_{t-1} (R_t - 1).
Prices, cases, levels, seeds and paths are 271c's (g0, g11, g21; 1x, 2x, 3x the model level; theta 0 to 1; seed 100 + case; 20,000 paths; 200 bootstrap draws).
Run from the repo root:  NPY_DISABLE_CPU_FEATURES=X86_V4 python -I results/281c-welfare-extension/ext.py [--out DIR] [--smoke] [--no-stage0]"""
import sys, os, re, json, csv, time, argparse, difflib, importlib.util, subprocess
import numpy as np

ap = argparse.ArgumentParser()
ap.add_argument('--out', default='results/281c-welfare-extension')
ap.add_argument('--smoke', action='store_true')
ap.add_argument('--no-stage0', action='store_true')
ap.add_argument('--stage0-child', choices=('259c', '271c'), help=argparse.SUPPRESS)
ARG = ap.parse_args()

sys.argv = ['risk.py']                                            # risk.py parses the command line at import: it gets its own defaults (20,000 paths, 200 draws)
spec = importlib.util.spec_from_file_location('risk', 'results/271c-welfare-risk/risk.py')
risk = importlib.util.module_from_spec(spec)
sys.modules['risk'] = risk
spec.loader.exec_module(risk)
wfr = risk.wfr
N, RF, SIGMA, THETAS, HEAD, SYS = wfr.N, wfr.RF, wfr.SIGMA, risk.THETAS, risk.HEAD, wfr.SYSTEMS
D = (1.0 / (1.0 + RF)) ** np.arange(1, N + 1)


# ---- A: the new kind --------------------------------------------------------------------------------------------------------------------------------------------------------------------------------
def uplift(R, par, phi, W0=1.0):
    """Net receipts (P, N) and terminal wealth of a CGT realising a share phi a year, the unrealised gain forgiven at the horizon."""
    W = np.broadcast_to(np.asarray(W0, float), (R.shape[0],)).copy()
    basis, T_all = W.copy(), np.zeros(R.shape)
    for t in range(R.shape[1]):
        Wg = W * R[:, t]
        T = par * phi * np.maximum(Wg - basis, 0.0)
        basis = (1.0 - phi) * basis + phi * (Wg - T)
        T_all[:, t] = T
        W = Wg - T
    return T_all, W


_simulate = wfr.simulate


def simulate(R, system, par, W0=1.0, wmin=None, iota=None, envelope=False, phi=1.0, rf=RF):
    """wfr.simulate with the one new kind; every other system goes to the original."""
    if system != 'cgt_uplift':
        return _simulate(R, system, par, W0, wmin=wmin, iota=iota, envelope=envelope, phi=phi, rf=rf)
    T, W = uplift(R, par, phi, W0)
    return W, (T * (1.0 / (1.0 + rf)) ** np.arange(1, R.shape[1] + 1)).sum(axis=1)


wfr.simulate = simulate                                           # wfr.solve looks the name up at call time
UP = {'up0': 0.0, 'up3': 0.03, 'up10': 0.10}
KIND = dict(risk.KIND) | {s: ('cgt_uplift', dict(phi=p)) for s, p in UP.items()}
ALL = list(SYS) + list(UP)
LABEL = dict(wfr.LABEL) | dict(up0='CGT with death uplift, nothing realised (phi 0)', up3='CGT with death uplift, 3% realised a year', up10='CGT with death uplift, 10% realised a year')
SET259 = list(SYS)                                                # the ten of 259c
SETUK = [dict(cgt0='up0', cgt3='up3', cgt10='up10').get(s, s) for s in SYS]  # the ten with the uplift in place of the realise-all-at-the-horizon CGT
RIVALS = [s for s in ALL if s != 'flat']


def solve(R, m, s, tgt, t):
    """The rate of system s at the price of risk t (paths rescaled as in 271c, target fixed); nan: out of reach below 99%."""
    kind, kw = KIND[s]
    if kw.get('phi') == 0.0 and kind == 'cgt_uplift':
        return np.nan                                             # raises nothing at any rate
    Rv = risk.rescale(R, m, t) if t > 0 else R
    hi = wfr.HI['cgt' if kind.startswith('cgt') else kind]
    return wfr.solve(Rv, kind, tgt, hi, 1.0, **(dict(rf=RF) | kw))


def run(R, s, x):
    """(receipts (P, N), terminal wealth) on the real paths."""
    kind, kw = KIND[s]
    return uplift(R, x, kw['phi']) if kind == 'cgt_uplift' else risk.receipts(R, kind, x, **kw)


def pctl(v):
    return [float(np.percentile(v, 2.5)), float(np.percentile(v, 97.5))]


class Cell:
    """One case and revenue level: paths, target, no-tax certainty equivalent, bootstrap indices, and a cache of solved systems."""
    def __init__(self, R, m, rho, B):
        self.R, self.m, self.tgt = R, m, wfr.theta(R, rho, 1.0, RF)
        self.Wn = _simulate(R, 'none', 0.0)[0]
        self.cen = wfr.ce(self.Wn, 2.0)
        rng = np.random.default_rng(1)                            # the indices of risk.py
        self.idx = [rng.integers(0, len(R), len(R)) for _ in range(B)]
        self.bn = np.array([wfr.ce(self.Wn[i], 2.0) for i in self.idx])
        self.cache = {}

    def at(self, s, t, boot=False):
        t = round(float(t), 10)
        o = self.cache.get((s, t))
        if o is None:
            x = solve(self.R, self.m, s, self.tgt, t)
            o = dict(rate=None, price=t)
            if np.isfinite(x):
                T, W = run(self.R, s, x)
                o = dict(rate=float(x), price=t, cew_bp=float(1e4 * (wfr.ce(W, 2.0) / self.cen - 1.0)), _W=W)
                if t == 0.0:
                    o['_T'] = T                          # receipts kept only where beta needs them (memory)
            self.cache[(s, t)] = o
        if boot and o['rate'] is not None and '_bt' not in o:
            o['_bt'] = 1e4 * (np.array([wfr.ce(o['_W'][i], 2.0) for i in self.idx]) / self.bn - 1.0)
            o['cew_ci'] = pctl(o['_bt'])
        return o

    def gap(self, a, b):
        """CEW(a) - CEW(b), bp, with its paired interval; None when either is out of reach."""
        if a['rate'] is None or b['rate'] is None:
            return None
        return [a['cew_bp'] - b['cew_bp']] + pctl(a['_bt'] - b['_bt'])


def flip(cell, s, price):
    """Flat WDT against system s over theta 0 to 1, as 271c's tables: (flat leads at theta 0, the theta where the lead changes or None, the last theta both are reachable)."""
    prev, lead, last = None, None, None
    for t in THETAS:
        a, b = cell.at('flat', t), cell.at(s, price(s, t))
        if a['rate'] is None or b['rate'] is None:
            break
        last, diff = t, a['cew_bp'] - b['cew_bp']
        if prev is None:
            lead = diff > 0
        elif (prev[1] > 0) != (diff > 0):
            return dict(leads_at_0=bool(lead), flip=round(float(prev[0] + (t - prev[0]) * prev[1] / (prev[1] - diff)), 3), last=t)
        prev = (t, diff)
    return dict(leads_at_0=None if lead is None else bool(lead), flip=None, last=last)


def order(cell, systems, t, price):
    xs = [(cell.at(s, price(s, t))['cew_bp'], s) for s in systems if cell.at(s, price(s, t))['rate'] is not None]
    return [s for _, s in sorted(xs, reverse=True)]


def spans(cell, systems, price):
    out = []
    for t in THETAS:
        o = order(cell, systems, t, price)
        n = o[0] if o else None
        if out and out[-1][0] == n:
            out[-1][2] = t
        else:
            out.append([n, t, t])
    return out


def betas(cell, B):
    """beta of every reachable system at its theta 0 rate, for both market measures, with the bootstrap of beta and of beta / beta(flat)."""
    R = cell.R
    wealth = np.cumprod(np.concatenate([np.ones((len(R), 1)), R[:, :-1]], axis=1), axis=1)
    market = dict(ret=((R - 1.0) * D).sum(axis=1), gain=(wealth * (R - 1.0) * D).sum(axis=1))
    pv = {s: (cell.at(s, 0.0)['_T'] * D).sum(axis=1) for s in ALL if cell.at(s, 0.0)['rate'] is not None}
    def beta(x, y):
        x, y = x / x.mean(), y / y.mean()
        yc = y - y.mean()
        return float(np.dot(x - x.mean(), yc) / np.dot(yc, yc))
    out = {}
    for mk, y in market.items():
        flat = beta(pv['flat'], y)
        fb = np.array([beta(pv['flat'][i], y[i]) for i in cell.idx[:B]])
        for s, x in pv.items():
            b = beta(x, y)
            bb = np.array([beta(x[i], y[i]) for i in cell.idx[:B]])
            out.setdefault(s, {})[mk] = dict(beta=b, ci=pctl(bb), ratio=b / flat, ratio_ci=pctl(bb / fb))
    return out


def strip(o):
    return {k: v for k, v in o.items() if not k.startswith('_')}


# ---- stage 0 ----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------
NUMBER = re.compile(r'[-+]?\d+(?:\.\d+)?(?:[eE][-+]?\d+)?')


def rounding_only(old, new):
    """Same lines and same text between the numbers, and every pair of numbers within 1e-12; returns (bool, largest difference)."""
    if len(old) != len(new):
        return False, None
    worst = 0.0
    for a, b in zip(old, new):
        if a != b:
            if NUMBER.sub('#', a) != NUMBER.sub('#', b):
                return False, None
            worst = max([worst] + [abs(float(x) - float(y)) for x, y in zip(NUMBER.findall(a), NUMBER.findall(b))])
    return worst <= 1e-12, worst


def stage0_child(brief, out):
    if brief == '259c':
        sys.argv = ['wfr.py', '--out', out]
        wfr.main()
    else:
        risk.A.out = out
        risk.main()


def stage0(out):
    res, bad = {}, []
    for brief, folder, files in (('259c', 'results/259c-welfare-check', ('tables.md', 'headline.csv', 'sweep.csv')), ('271c', 'results/271c-welfare-risk', ('tables.md', 'sweep.csv', 'flips.csv'))):
        d = os.path.join(out, 'stage0', brief)
        os.makedirs(d, exist_ok=True)
        t0 = time.time()
        env = {k: v for k, v in os.environ.items() if k != 'NPY_DISABLE_CPU_FEATURES'}
        if brief == '271c':
            env['NPY_DISABLE_CPU_FEATURES'] = 'X86_V4'
        own_path = True
        if brief == '259c':                                       # asked of a process with the child's environment: the parent has X86_V4 switched off
            own_path = subprocess.run([sys.executable, '-I', '-c', "from numpy._core._multiarray_umath import __cpu_features__ as c; print(int(c.get('X86_V4', c.get('AVX512F', False))))"], env=env, capture_output=True, text=True, check=True).stdout.strip() == '1'
        subprocess.run([sys.executable, '-I', os.path.abspath(__file__), '--stage0-child', brief, '--out', d], env=env, check=True)
        subprocess.run([sys.executable, '-I', f'{folder}/tables.py', d], env=env, check=True)
        for f in files:
            old, new = (open(os.path.join(p, f), encoding='utf-8').read() for p in (folder, d))
            old, new = (re.sub(r'commit [0-9a-f]{7,40}', 'commit -', s).splitlines() for s in (old, new))
            diff = [l for l in difflib.unified_diff(old, new, lineterm='', n=0)]
            r = dict(lines=len(old), differing=sum(l[:1] in '+-' and l[:3] not in ('+++', '---') for l in diff) // 2, result='identical')
            if diff:
                ok, worst = rounding_only(old, new)
                r.update(result='rounding only' if ok else 'DIFFERS', largest_difference=worst)
                print('\n'.join(diff[:20]), flush=True)
                if own_path or not ok:
                    bad.append(f'{brief}/{f}')
            res[f'{brief}/{f}'] = r | dict(own_numerics_path=own_path)
        print(f'stage 0 {brief} (own numerics path: {own_path}): {time.time() - t0:.0f} s', {k: v for k, v in res.items() if k.startswith(brief)}, flush=True)
    return res, bad


# ---- checks of the new kind --------------------------------------------------------------------------------------------------------------------------------------------------------------------------
def checks():
    R = wfr.draw('ln', 0.04, SIGMA, 2000, np.random.default_rng(5))
    T, W = uplift(R, 0.3, 1.0)
    inc = risk.receipts(R, 'inc0', 0.3)
    out = dict(phi1_equals_income_tax=float(max(np.abs(T - inc[0]).max(), np.abs(W - inc[1]).max())),
               phi0_raises_nothing=float(np.abs(uplift(R, 0.99, 0.0)[0]).max()),
               first_29_years_equal_259c_cgt=float(np.abs(uplift(R, 0.3, 0.1)[0][:, :-1] - risk.receipts(R, 'cgt', 0.3, phi=0.1)[0][:, :-1]).max()),
               simulate_equals_receipts=float(np.abs(simulate(R, 'cgt_uplift', 0.3, phi=0.1)[0] - uplift(R, 0.3, 0.1)[1]).max()))
    return out


def main():
    t00 = time.time()
    os.makedirs(ARG.out, exist_ok=True)
    ck = checks()
    print('checks of cgt_uplift', ck, flush=True)
    if max(ck.values()) > 1e-12:
        sys.exit('a limit check of cgt_uplift fails')
    s0 = None
    if not (ARG.smoke or ARG.no_stage0):
        s0, bad = stage0(ARG.out)
        if bad:
            sys.exit('STAGE 0 FAILED: ' + ', '.join(bad))
        print('stage 0:', ', '.join(f'{k} {v["result"]}' for k, v in s0.items()), flush=True)
    wfr.HIST = wfr.jst_capital_tr()
    rho_model = wfr.m2_proxy()[1] / 100.0
    cs = wfr.cases(rho_model)
    P, B = (1500, 20) if ARG.smoke else (20000, 200)
    cells, monotone, same = [], 0.0, 0.0
    for ci, (cn, m) in enumerate(cs.items()):
        R = wfr.draw('ln', m, SIGMA, P, np.random.default_rng(100 + ci))
        for k in risk.RHOMULT:
            t1 = time.time()
            c = Cell(R, m, k * rho_model, B)
            row = dict(case=cn, m=m, mult=k, rho=k * rho_model, target=c.tgt)
            # the rates here equal risk.one's (271c) at a common price
            if k == 1:
                ref, tgt = risk.one(R, m, k * rho_model, 0.5)
                same = max([same, abs(tgt - c.tgt)] + [abs(ref[s]['rate'] - c.at(s, 0.5)['rate']) for s in SYS if c.at(s, 0.5)['rate'] is not None])
            # an "out of reach" for the new kind is real: no rate on a grid below 99% raises more than the 99% rate
            for s in ('up3', 'up10'):
                for t in (1.0, 0.0):                             # priced paths, then real paths
                    pvs = [simulate(risk.rescale(R, m, t) if t > 0 else R, 'cgt_uplift', x, phi=UP[s])[1].mean() for x in np.linspace(0.05, 0.99, 20)]
                    monotone = max(monotone, float(max(pvs) - pvs[-1]))
                row.setdefault('max_revenue_over_target', {})[s] = float(max(pvs) / c.tgt)
            same_price = lambda s, t: t
            # A and 271c's prices, one price for all
            A = {}
            for t in HEAD:
                flat = c.at('flat', t, boot=True)
                for s in ALL:
                    o = c.at(s, t, boot=True)
                    e = strip(o) | dict(gap_flat=c.gap(o, flat))
                    if s in UP:
                        e['gap_no_step_up'] = c.gap(o, c.at(s.replace('up', 'cgt'), t, boot=True))
                    A.setdefault(s, {})[str(t)] = e
            row['one_price'] = dict(systems=A, order={str(t): order(c, ALL, t, same_price) for t in HEAD}, flips={s: flip(c, s, same_price) for s in RIVALS},
                                    spans259=spans(c, SET259, same_price), spansuk=spans(c, SETUK, same_price))
            # B
            bt = betas(c, B)
            row['beta'] = bt
            for mk in ('ret', 'gain'):
                price = lambda s, t, mk=mk: t * bt[s][mk]['ratio'] if s in bt else t          # no beta: out of reach at theta 0, and so at any price
                S = {}
                for t in HEAD:
                    flat = c.at('flat', t, boot=True)
                    for s in ALL:
                        o = c.at(s, price(s, t), boot=True)
                        S.setdefault(s, {})[str(t)] = strip(o) | dict(gap_flat=c.gap(o, flat))
                row[f'per_system_{mk}'] = dict(systems=S, order={str(t): order(c, ALL, t, price) for t in HEAD}, flips={s: flip(c, s, price) for s in RIVALS},
                                               spans259=spans(c, SET259, price), spansuk=spans(c, SETUK, price))
            cells.append(row)
            print(f'{cn} x{k}: {time.time() - t1:.0f} s; beta ' + ', '.join(f'{s} {v["ret"]["beta"]:.3f}' for s, v in bt.items()), flush=True)
        if ARG.smoke:
            break
    print('rates against risk.one (271c) at theta 0.5: max abs diff', same, '; revenue above the 99% rate for the new kind:', monotone, flush=True)
    commit = subprocess.run(['git', 'rev-parse', '--short', 'HEAD'], capture_output=True, text=True).stdout.strip()
    J = dict(commit=commit, paths=P, boot=B, rho_model=rho_model, return_levels=cs, checks=ck, stage0=s0, rates_vs_271c=same, uplift_revenue_above_top_rate=monotone, seconds=round(time.time() - t00, 1), cells=cells)
    json.dump(J, open(os.path.join(ARG.out, 'results.json'), 'w'), separators=(',', ':'))
    tables(J, ARG.out)
    print('done', f'{time.time() - t00:.0f} s', flush=True)


# ---- tables ----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------
def tables(J, out):
    cells = {(c['case'], c['mult']): c for c in J['cells']}
    rate = lambda s, e: 'out of reach' if e['rate'] is None else (f"x{e['rate']:.2f}" if s == 'prog' else f"{100 * e['rate']:.2f}%")
    cew = lambda e: 'out of reach' if e['rate'] is None else f"{e['cew_bp']:.0f} [{e['cew_ci'][0]:.0f}, {e['cew_ci'][1]:.0f}]"
    gap = lambda g: '-' if g is None else f'{g[0]:+.0f} [{g[1]:+.0f}, {g[2]:+.0f}]'

    def fl(f):
        if f['leads_at_0'] is None:
            return 'out of reach'
        tail = f"{f['flip']:.3f}" if f['flip'] is not None else ('none' if f['last'] == 1.0 else f"none to {f['last']:g}")
        return ('flat leads; ' if f['leads_at_0'] else 'flat behind; ') + tail

    def table(head, rows):
        return '\n'.join(['| ' + ' | '.join(head) + ' |', '|' + '---|' * len(head)] + ['| ' + ' | '.join(str(x) for x in r) + ' |' for r in rows]) + '\n'
    th = [f'theta {t:g}' for t in HEAD]
    name = lambda s: 'none reachable' if s is None else LABEL[s]
    sp = lambda x: '; '.join(f'{name(n)} {a:g} to {b:g}' for n, a, b in x)
    md = [f"# 281c tables ({J['paths']} paths, B = {J['boot']}, commit {J['commit']}; gamma 2; certainty-equivalent wealth over 30 years against no tax, bp; negative = worse for the taxpayer; model revenue level {100 * J['rho_model']:.3f}% of wealth a year)\n"]
    md.append('## Stage 0 and checks\n\n' + (table(['file', 'lines', 'differing lines', 'result', 'largest numeric difference', "run on the file's own numerics path"],
                                                   [[k, v['lines'], v['differing'], v['result'], f"{v.get('largest_difference') or 0:.1e}", v['own_numerics_path']] for k, v in J['stage0'].items()]) if J['stage0'] else 'stage 0 not run\n') +
              '\n' + table(['check (max abs difference)', 'value'], [[k, f'{v:.1e}'] for k, v in J['checks'].items()] + [['rates here against risk.one (271c) at theta 0.5', f"{J['rates_vs_271c']:.1e}"], ['uplift revenue on a rate grid above that at 99%', f"{J['uplift_revenue_above_top_rate']:.1e}"]]))
    md.append('## A. One price for all systems (271c convention): rate and CEW [95%]\n')
    for (cn, k), c in cells.items():
        S = c['one_price']['systems']
        md.append(f'### {cn}, {k}x\n\n' + table(['system'] + [x for t in th for x in (f'{t} rate', f'{t} CEW')], [[LABEL[s]] + [x for t in HEAD for x in (rate(s, S[s][str(t)]), cew(S[s][str(t)]))] for s in ALL]))
    md.append('## A. CGT with the death uplift beside 259c\'s CGT: rate, CEW, rank among all reachable systems (1 = cheapest), gaps [95%]\n')
    for (cn, k), c in cells.items():
        S, O = c['one_price']['systems'], c['one_price']['order']
        rows = []
        for p, (u, o) in zip((0, 3, 10), (('up0', 'cgt0'), ('up3', 'cgt3'), ('up10', 'cgt10'))):
            for s, lab in ((o, f'phi {p}%, all realised at the horizon (259c)'), (u, f'phi {p}%, death uplift')):
                for t in HEAD:
                    e = S[s][str(t)]
                    if s == 'up0':
                        r = ['no revenue at any rate', '-', '-', '-', '-']
                    else:
                        r = [rate(s, e), cew(e), '-' if e['rate'] is None else f"{O[str(t)].index(s) + 1} of {len(O[str(t)])}", gap(e['gap_flat']), gap(e.get('gap_no_step_up')) if s == u else '']
                    rows.append([lab, f'{t:g}'] + r)
        md.append(f"### {cn}, {k}x (largest revenue of the uplift tax over rates to 99%, as a multiple of the target at theta 0: 3% {c['max_revenue_over_target']['up3']:.2f}, 10% {c['max_revenue_over_target']['up10']:.2f})\n\n" +
                  table(['CGT', 'theta', 'rate', 'CEW', 'rank', 'gap to flat WDT (+ = cheaper than flat)', 'gap to the same phi without uplift'], rows))
    md.append('## B. Beta of each system\'s discounted receipts (x) on the market (y), per unit of expected value, at the theta 0 rate [95%]; ratio = beta / beta of the flat WDT\n')
    for (cn, k), c in cells.items():
        rows = []
        for s in ALL:
            b = c['beta'].get(s)
            if b is None:
                rows.append([LABEL[s], 'no revenue' if s == 'up0' else 'out of reach', '', '', ''])
                continue
            f = lambda e, key: f"{e[key]:.3f} [{e[key + '_ci' if key == 'ratio' else 'ci'][0]:.3f}, {e[key + '_ci' if key == 'ratio' else 'ci'][1]:.3f}]"
            rows.append([LABEL[s], f(b['ret'], 'beta'), f(b['ret'], 'ratio'), f(b['gain'], 'beta'), f(b['gain'], 'ratio')])
        md.append(f'### {cn}, {k}x\n\n' + table(['system', 'beta (market return)', 'ratio', 'beta (untaxed gains; sensitivity)', 'ratio'], rows))
    for mk, title in (('ret', 'B. Per-system price: each system charged theta x its beta ratio (market return)'), ('gain', 'B. Sensitivity: the same with beta on the untaxed holding\'s gains')):
        md.append(f'## {title}: price charged, rate, CEW [95%], gap to the flat WDT\n')
        for (cn, k), c in cells.items():
            S = c[f'per_system_{mk}']['systems']
            rows = []
            for s in ALL:
                r = [LABEL[s]]
                for t in HEAD:
                    e = S[s][str(t)]
                    r.append('out of reach' if e['rate'] is None else f"price {e['price']:.2f}: {rate(s, e)}, {cew(e)}, gap {gap(e['gap_flat'])}")
                rows.append(r)
            md.append(f'### {cn}, {k}x\n\n' + table(['system'] + th, rows))
    for key, title in (('one_price', 'one price for all'), ('per_system_ret', 'per-system price (market return)'), ('per_system_gain', 'per-system price (untaxed gains)')):
        md.append(f'## Ranking, {title}: cheapest first\n\n' + table(['case', 'x', 'theta', 'order'], [[cn, k, f'{t:g}', ' > '.join(LABEL[s] for s in c[key]['order'][str(t)])] for (cn, k), c in cells.items() for t in HEAD]))
        md.append(f'## Cheapest system over theta 0 to 1, {title}\n\n' + table(['case', 'x', "259c's ten", 'the ten with the death uplift in place of its CGT'], [[cn, k, sp(c[key]['spans259']), sp(c[key]['spansuk'])] for (cn, k), c in cells.items()]))
    md.append("## Flip price of the flat WDT against each system (theta where the lead changes, linear interpolation; 'none to x' = no change while both can raise the revenue, up to x)\n\n" +
              table(['case', 'x', 'versus', 'one price (271c)', 'per-system (market return)', 'per-system (untaxed gains)'], [[cn, k, LABEL[s]] + [fl(c[key]['flips'][s]) for key in ('one_price', 'per_system_ret', 'per_system_gain')] for (cn, k), c in cells.items() for s in RIVALS if s != 'up0']))
    open(os.path.join(out, 'tables.md'), 'w').write('\n'.join(md))
    with open(os.path.join(out, 'sweep.csv'), 'w', newline='') as f:
        w = csv.writer(f)
        w.writerow(['case', 'revenue_multiple', 'pricing', 'theta', 'system', 'price_charged', 'rate', 'cew_bp', 'cew_lo', 'cew_hi', 'gap_flat_bp', 'gap_lo', 'gap_hi'])
        for (cn, k), c in cells.items():
            for key in ('one_price', 'per_system_ret', 'per_system_gain'):
                for s, v in c[key]['systems'].items():
                    for t, e in v.items():
                        w.writerow([cn, k, key, t, s, round(e['price'], 4)] + ([''] * 7 if e['rate'] is None else [round(e['rate'], 5), round(e['cew_bp'], 1)] + [round(x, 1) for x in e['cew_ci']] + ([''] * 3 if e['gap_flat'] is None else [round(x, 1) for x in e['gap_flat']])))
    with open(os.path.join(out, 'betas.csv'), 'w', newline='') as f:
        w = csv.writer(f)
        w.writerow(['case', 'revenue_multiple', 'system', 'market', 'beta', 'lo', 'hi', 'ratio_to_flat', 'ratio_lo', 'ratio_hi'])
        for (cn, k), c in cells.items():
            for s, v in c['beta'].items():
                for mk, e in v.items():
                    w.writerow([cn, k, s, mk] + [round(x, 4) for x in (e['beta'], *e['ci'], e['ratio'], *e['ratio_ci'])])
    with open(os.path.join(out, 'flips.csv'), 'w', newline='') as f:
        w = csv.writer(f)
        w.writerow(['case', 'revenue_multiple', 'pricing', 'versus', 'flat_leads_at_theta0', 'flip_theta', 'last_theta_both_reachable'])
        for (cn, k), c in cells.items():
            for key in ('one_price', 'per_system_ret', 'per_system_gain'):
                for s, v in c[key]['flips'].items():
                    w.writerow([cn, k, key, s, v['leads_at_0'], v['flip'], v['last']])


if __name__ == '__main__':
    stage0_child(ARG.stage0_child, ARG.out) if ARG.stage0_child else main()
