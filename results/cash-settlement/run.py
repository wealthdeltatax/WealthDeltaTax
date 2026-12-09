"""318c: what "worse off" looks like in cash: a bill, a sale or a deferral. ANALYSIS ONLY: nothing under `model/` changes.
Run from the repo root (Actions only):  NPY_DISABLE_CPU_FEATURES=X86_V4 python -I results/cash-settlement/run.py --workers N --out DIR     (--smoke: 20 paths, 40 years, one cell)

The five households of 305c (results/stylised-households/run.py: income decile, wealth, the model line nearest their wealth) on the council runs of 305c, both situations, the fixed threshold and
the central descent (299c's `MIDDLE`), end threshold GBP 150,000 an adult, incidence `etb` (315c merged). Every cell is run in the three Route B modes of the kernel: `sale` (the central, I-D13e),
`lien` (the tax is added to a deferred balance at r_def = 2% real, I-D1m, settled at death or sale) and `income` (paid from external income up to a cap, the shortfall by sale; the cap is an
ASSUMPTION of this study, 10% of the line's income a year, v2's `income_cap` is null).
How the WDT is split. The kernel assesses one tax on a line's whole declared wealth and allocates it across the routes by the change in each route's declared value (`kernel.assess`), then
settles each route (`_route_tax`): A and B by units sold at the true price (A: the holdings of the line's financial wealth, read as cash from savings; B: the asset, read as the sale of the house or business; in
`lien` mode B is deferred; in `income` mode B is paid from income first), C in kind (shares transferred, at the declared price), D deferred (an accrued liability settled at a reset, at death or at the horizon).
This driver records, for the target lines only, each route's share of the year's assessment, the income paid, and the lien balance LB, the Route D liability A_D and the pension-secured lien PL after the year
(a wrapper on `kernel.assess` and `kernel._route_tax`, and on the household hook's `lien`; no model code changes). Amounts are base-year pounds a household a year (1e6 x the line's adults a household / the
threshold index, as 305c). The in-life WDT paid is the model's own `net` less the death flows (305c's reading); a deferral is not in it until it is settled. The mean over the ten death phases of a line is taken.
Writes cell_<name>_<mode>.npz (arrays by year and path for each household), meta.json."""
import sys, os, json, time, argparse, importlib.util, subprocess, multiprocessing as mp

sys.path.insert(0, 'model')
ap = argparse.ArgumentParser()
ap.add_argument('--workers', type=int, default=1)
ap.add_argument('--paths', type=int, default=100)
ap.add_argument('--horizon', type=int, default=120)
ap.add_argument('--seed', type=int, default=20261118)
ap.add_argument('--out', default='out')
ap.add_argument('--smoke', action='store_true')
A = ap.parse_args()
if A.smoke:
    A.paths, A.horizon = 20, 40
_argv = sys.argv
sys.argv = ['x', '--stage', 'today', '--paths', str(A.paths), '--horizon', str(A.horizon), '--seed', str(A.seed)]      # 305c's parser runs at import; its stages sit under __main__
_s = importlib.util.spec_from_file_location('sh305', 'results/stylised-households/run.py')
SH = importlib.util.module_from_spec(_s)
sys.modules['sh305'] = SH
_s.loader.exec_module(SH)
sys.argv = _argv
import numpy as np
from model_v3.core import base as bs, burden as bd, kernel as K, support as su
from model_v3.runner import runner as R, arm as AB, switches as sw

cs, pd = SH.cs, SH.pd
MODES = ('sale', 'lien', 'income')
INCOME_CAP = 0.10                                                  # share of a line's income a year the `income` mode may use: an assumption of 318c
END = 150_000.0                                                    # GBP an adult, the 305c households' reading
YEARS = tuple(y for y in (30, 60, 100) if y <= A.horizon)
HH = ('i', 'ii', 'iii', 'iv', 'v')
STATE = dict(mode='sale', rec=None)
NAMES = ('A', 'B', 'C', 'D', 'LB', 'AD', 'INC', 'PL', 'PK')


class Rec:
    """What the target lines settle, by year, from the walk (batched: line l of path p in phase v sits at v * P * L + p * L + l)."""
    def __init__(self, T, P, L, V, lines):
        self.T, self.P, self.L, self.V, self.N, self.t, self.on = T, P, L, V, V * P * L, 0, False
        self.ix = {k: np.arange(V)[:, None] * P * L + np.arange(P)[None, :] * L + l for k, l in lines.items()}
        self.d = {k: {n: np.zeros((T, V, P)) for n in NAMES} for k in lines}

    def route(self, r, Lr):
        if r in ('A', 'B', 'C', 'D') and self.t <= self.T:
            for k, ix in self.ix.items():
                self.d[k][r][self.t - 1] = np.asarray(Lr)[ix]

    def post(self, book):
        if self.t <= self.T:
            for k, ix in self.ix.items():
                for n, a in (('LB', book.LB), ('AD', book.A_D), ('INC', book.inc_total)):
                    self.d[k][n][self.t - 1] = np.asarray(a)[ix]


_assess, _route_tax, _lien, _run_lines = K.assess, K._route_tax, AB.HouseholdHook.lien, R.rv.run_lines


def assess_w(book, *a, **kw):
    rec = STATE['rec']
    on = rec is not None and book.n == rec.N
    if on:
        rec.t += 1
        rec.on = True
    try:
        out = _assess(book, *a, **kw)
        if on:
            rec.post(book)
        return out
    finally:
        if rec is not None:
            rec.on = False


def route_w(book, fl, r, Lr):
    rec = STATE['rec']
    if rec is not None and rec.on and book.n == rec.N:
        rec.route(r, Lr)
    return _route_tax(book, fl, r, Lr)


def lien_w(self):
    rec = STATE['rec']
    if rec is not None and rec.t > 0 and np.shape(self.PL) == (rec.N,) and rec.t <= rec.T:
        for k, ix in rec.ix.items():
            rec.d[k]['PL'][rec.t - 1], rec.d[k]['PK'][rec.t - 1] = np.asarray(self.PL)[ix], np.asarray(self.PK)[ix]
    return _lien(self)


def run_lines_w(base, rate, g, gdp_g, c, *a, **kw):
    """The run's Route B mode: the kernel's `b_mode` and, in income mode, the external income available to the WDT a year (the cap x the line's income, as `Book` reads inc_allow)."""
    kw['b_mode'] = STATE['mode']
    if STATE['mode'] == 'income':
        kw['inc_allow'] = np.tile(INCOME_CAP * np.nan_to_num(np.asarray(base.income, float)), np.shape(g)[1] * kw.get('n_phase', 6))
    return _run_lines(base, rate, g, gdp_g, c, *a, **kw)


K.assess, K._route_tax, AB.HouseholdHook.lien, R.rv.run_lines = assess_w, route_w, lien_w, run_lines_w


def cells():
    out = {}
    for sit in SH.SITS:
        for path in SH.PATHS:
            c = pd.cell(sit, path, end=END)
            out[pd.name(c)] = c
    return dict(list(out.items())[:1]) if A.smoke else out


def households(today):
    """The five households: income decile, the target line and the line's liquid share of wealth (None where the pack has no source)."""
    ctx = cs.context(A.seed, 20)[0]
    cs.set_sit('a', ctx)
    base = bs.build_base(ctx.pack, ctx.reg, 0.5)
    liq = np.asarray(base.liquid, float) / np.asarray(base.wealth, float)
    out = {}
    for k in HH:
        h = today['households'][k]
        out[k] = dict(label=h['label'], dec=h['dec'], wealth=h['wealth'], line=h['line'], line_label=h['line_label'], liq_share=None if not np.isfinite(liq[h['line']]) else float(liq[h['line']]))
    return out


def record(c, raw, hk, rec, hh):
    """Per household, by year and path (T, P): the assessed WDT by route, the income paid, the balances, the in-life WDT paid, the start-of-year wealth, the saving of the six (all in base-year pounds a household)."""
    ctx, th_ = cs.context(A.seed, A.paths)[:2]
    cs.set_sit(c['sit'], ctx)
    fl, base = raw.fl, raw.base
    L, k = len(base.labels), len(fl['wt']) // len(base.labels)
    apph = base.adults_k / base.households_k
    f = lambda x, l: 1e6 * x * apph[l] / fl['idx']                              # the pounds of one line, (T, P)
    wdt = 1e6 * bd._net(fl, True) * np.tile(apph, k)[None, :, None] / fl['idx'][:, None, :]
    wdt = np.where(su._flag(fl['payer0'], wdt), wdt, 0.0)
    inc = bd.incidence(R.patched(ctx, th_), list(hk.names), ctx.mp['parts'], ctx.mp['payer_taxes'], method='etb')
    out = {}
    for key, h in hh.items():
        l, q, d = h['line'], [h['line'] + L * i for i in range(k)], h['dec'] - 1
        r = rec.d[key]
        for n in ('A', 'B', 'C', 'D', 'LB', 'AD', 'PL', 'PK'):
            out[f'{key}|{n}'] = f(r[n].mean(1), l)[:rec.T]
        out[f'{key}|INC'] = f(np.diff(np.concatenate([np.zeros((1, r['INC'].shape[2])), r['INC'].mean(1)]), axis=0), l)[:rec.T]       # the year's income paid: the cumulative total's step
        out[f'{key}|paid'] = wdt[:, q, :].mean(1)
        out[f'{key}|w0'] = (1e6 * fl['w0'][:, q, :] * apph[l] / fl['idx'][:, None, :]).mean(1)
        out[f'{key}|saving'] = np.einsum('tkp,k->tp', hk.PHI[:, :6], inc[:6, d])
    return {n: np.asarray(v, np.float32 if np.ndim(v) else np.float64) for n, v in out.items()}


def job(item):
    name, c, mode, hh = item
    t0 = time.time()
    STATE['mode'] = mode
    try:
        STATE['rec'] = Rec(A.horizon, A.paths, STATE['L'], sw.N_PHASE, {k: h['line'] for k, h in hh.items()})
        raw, hk = SH.run_cell(c, A.paths)
        res = record(c, raw, hk, STATE['rec'], hh)
    except Exception as e:
        print('FAILED', name, mode, repr(e), flush=True)
        return name, mode, None, repr(e)
    finally:
        STATE['rec'] = None
    print('done', name, mode, f'{time.time() - t0:.0f} s', flush=True)
    return name, mode, res, None


def main():
    os.makedirs(A.out, exist_ok=True)
    commit = subprocess.run(['git', 'rev-parse', '--short', 'HEAD'], capture_output=True, text=True).stdout.strip()
    today = SH.today()
    hh = households(today)
    STATE['L'] = len(today['lines']['labels'])
    cl = cells()
    meta = dict(brief='318c', commit=commit, seed=A.seed, paths=A.paths, horizon=A.horizon, years=list(YEARS), modes=list(MODES), income_cap=INCOME_CAP, end=END, households=hh, cells=cl,
                income_by_decile=today['income'], r_def_note='lien deferral rate I-D1m, central 2% real (the arm reads it from the run)', incidence='etb')
    cs.context(A.seed, A.paths)
    jobs = [(n, c, m, hh) for n, c in cl.items() for m in (MODES[:1] if A.smoke else MODES)]
    failed, t0 = {}, time.time()
    with mp.get_context('fork').Pool(max(1, min(A.workers, len(jobs))), maxtasksperchild=1) as pool:
        for name, mode, res, err in pool.imap_unordered(job, jobs, chunksize=1):
            if err:
                failed[f'{name}|{mode}'] = err
            else:
                np.savez_compressed(f'{A.out}/cell_{name}_{mode}.npz', **res)
    meta.update(failed=failed, wall_s=round(time.time() - t0))
    json.dump(meta, open(f'{A.out}/meta.json', 'w'), indent=1)
    print(json.dumps(dict(failed=failed, wall_s=meta['wall_s'])), flush=True)


if __name__ == '__main__':
    main()
