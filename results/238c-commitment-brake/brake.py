"""238c: can any rule that limits or reverses committed replacement move political failure? A study driver; NO change under `model/`.
The three rules are a subclass of `core.replacement.Replacement` (the 208c hook) put in place of it for the run (`revenue.rp.Replacement`), plus a thin wrapper on `waterfall_fund` that hands the hook the
year's gross receipts and refunds, the return and the reserve unit A (the hook is not given them). One schedule (the 217c one), household arm, `median_mid`, 200 paths, seed 20261118, x in 1 to 10, n 3, p 0.75, o 20,
case E0 (the extra cut is zero and `cap` false, so the closing stock of the year is S + L + residual - planned paid; that is how the hook rebuilds the year's net effect M1 for rule 3, and the run's own M1 checks it).
Rules (the brief):  none | cap:K (the committed demand after the step may not exceed K times l A, K in 0.5 extra, 1, 2, 3) | rev:k:q (L under p L* for k years running -> every phi falls by the share q, the count restarts;
k 3 or 5, q 0.10 or 0.25) | gap:k (also a pause when M1 has been negative for k years running, counted after the fill, as the register's P4 does).
Run from the repo root:  NPY_DISABLE_CPU_FEATURES=X86_V4 python -I results/238c-commitment-brake/brake.py [--paths 200] [--xs 1,2,...,10]"""
import sys, json, time, argparse, importlib.util, subprocess
sys.path.insert(0, 'model'); sys.argv_saved = sys.argv; sys.argv = ['x', '--arm', 'household']
spec = importlib.util.spec_from_file_location('sw', 'results/217c-screening/sweep.py'); sw = importlib.util.module_from_spec(spec); spec.loader.exec_module(sw)
from dataclasses import replace
import numpy as np
from model_v3.core import replacement as rp, waterfall as wf, fund_design as fd, kernel as K, revenue as rv
from model_v3.runner import runner as R, fund_switches as fs

TOL = 1e-9
CFG = dict(rule='none')                      # the rule of the run in hand: set by `run()` before the model is called
ORIG = wf.waterfall_fund


class Brake(rp.Replacement):
    """The 208c hook with the three rules. E0 only (the closing stock and the cut below rely on no extra cut and no cap)."""

    def __init__(self, b, gdp, spec=None):
        super().__init__(b, gdp, spec)
        if self.spec['extra'] != 'E0':
            raise ValueError('the brake driver is built for E0 only')
        T, P = self.gdp.shape
        self.rule, self.k, self.q, self.mult = CFG['rule'], CFG.get('k', 0), CFG.get('q', 0.0), CFG.get('mult', 0.0)
        self.below_run, self.neg_run, self.reversals = np.zeros(P, int), np.zeros(P, int), np.zeros(P, int)
        self.M1, self.GAP, self.stock_prev = np.zeros((T, P)), np.zeros((T, P), bool), np.zeros(P)
        self.ctx = None

    def bind(self, rec, ref, r, gdp, cfg, safe, safe_share):
        """From the wrapper: gross receipts, gross refunds (T, P), the fund's return, and A (the waterfall's own formula)."""
        d = wf.check(cfg)[0]
        ref = np.maximum(np.asarray(ref, float), 0.0)
        self.rec, self.ref, self.r = np.asarray(rec, float), ref, fd.mix_return(r, safe, safe_share)
        self.A, self.lA = fd.reserve_unit(self.rec - ref, d, ref), d['l'] * fd.reserve_unit(self.rec - ref, d, ref)

    def demand(self, t):
        base = self._base(t)
        step = np.minimum(1.0 - self.phi, self.spec['m'][:, None] * self.spec['x']) * self._open(self.phi)
        d = (self.phi * base).sum(axis=0)
        if self.rule == 'cap':                                  # rule 1: the step is cut back so that D after it stays within `mult` times l A (Delta, which L* reads, is the capped step too)
            cost = (step * base).sum(axis=0)
            room = np.maximum(self.mult * self.lA[t] - d, 0.0)
            step = step * np.where(cost > TOL, np.minimum(1.0, room / np.where(cost > TOL, cost, 1.0)), 1.0)[None, :]
        self.seen = (base, step)
        self.d, self.delta = d, (step * base).sum(axis=0)
        return self.d, self.delta

    def after(self, t, residual, S, L, surplus, St, Lt):
        s, base, step = self.spec, *self.seen
        live = (St > 0) & (Lt > 0)
        new = ~self.started & live & (S >= St - TOL) & (L >= Lt - TOL)
        self.started, self.start_year = self.started | new, np.where(new, t + 1, self.start_year)
        paused = L < s['p'] * Lt - TOL
        gap = (self.neg_run >= self.k) if self.rule == 'gap' else np.zeros_like(paused)          # rule 3: M1 negative for k years running (up to last year)
        go = self.started & ~paused & ~gap
        self.phi = np.minimum(self.phi + step * go[None, :], 1.0)
        planned = (step * base).sum(axis=0) * go
        self.SURPLUS[t] = surplus
        if self.rule == 'rev':                                  # rule 2: L under the pause level k years running -> the taxes are reinstated in the share q of what was replaced; the count restarts
            self.below_run = np.where(paused & self.started, self.below_run + 1, 0)
            hit = self.below_run >= self.k
            self.phi = np.where(hit[None, :], self.phi * (1.0 - self.q), self.phi)
            self.below_run, self.reversals = np.where(hit, 0, self.below_run), self.reversals + hit
        self.PHI[t], self.PAUSED[t], self.STARTED[t], self.PLANNED[t] = self.phi, paused | gap, self.started, planned
        self.GAP[t] = gap
        # M1 of this year as revenue() will compute it (E0): closing stock S + L + residual - planned paid; M1 = 100 (rec - ref) / gdp + M1c - M1d
        stock = S + L + residual - np.minimum(planned, residual + L)
        m1c = 100.0 * (self.stock_prev * self.r[t] - (stock - self.stock_prev)) / self.gdp[t]
        m1 = 100.0 * (self.rec[t] - self.ref[t]) / self.gdp[t] + m1c - (self.phi * self.pct[:, None]).sum(axis=0)
        self.M1[t], self.stock_prev = m1, stock
        self.neg_run = np.where(K.neg(m1) & self.started, self.neg_run + 1, 0)
        return planned, np.zeros_like(planned)


def wrapped(rec, ref, r, gdp=None, cfg=None, hook=None, safe=None, safe_share=0.0, *rest):
    if isinstance(hook, Brake):
        hook.bind(rec, ref, r, gdp, cfg, safe, safe_share)
    return ORIG(rec, ref, r, gdp, cfg, hook, safe, safe_share, *rest)


def run(ctx, th, gr, gd, x, rule, n=3, p=0.75, o=20.0):
    """One run of one rule at one x; returns (per-path record of the 217c driver, extras, M1 check)."""
    global CFG
    CFG = dict(rule[1])
    rp_orig, wf_orig = rv.rp.Replacement, rv.wf.waterfall_fund
    rv.rp.Replacement, rv.wf.waterfall_fund = Brake, wrapped
    try:
        rows = {'I-D8o': x / 100.0, 'I-D8l': float(n), 'I-D8s': 0, 'I-D8q': p, 'I-D8m': o}
        raw = R.core_run(replace(ctx, fund=fs.setting('waterfall', sw.TAXES, rows)), th, sw.SPEC, gr, gd, full=True)
    finally:
        rv.rp.Replacement, rv.wf.waterfall_fund = rp_orig, wf_orig
    r = raw.r
    rec = sw.per_path(r)
    f, rpl = r['fund'], r['repl']
    h = HOOK[0]
    extra = dict(P3=np.asarray(r['P3']), unmet_bn=np.asarray(f['unmet']).sum(axis=0), reversals=h.reversals.copy(), gap_years=(h.GAP & h.STARTED).sum(axis=0), planned_bn=np.asarray(rpl['planned']).sum(axis=0),
                 m1_diff=float(np.abs(h.M1 - np.asarray(r['M1'])).max()))
    return rec, extra


HOOK = [None]
_init = Brake.__init__


def _init_keep(self, *a, **k):
    _init(self, *a, **k)
    HOOK[0] = self


Brake.__init__ = _init_keep

RULES = [('none', dict(rule='none'))] + [(f'cap{m:g}', dict(rule='cap', mult=m)) for m in (0.5, 1, 2, 3)] + [(f'rev_k{k}_q{int(q * 100)}', dict(rule='rev', k=k, q=q)) for k in (3, 5) for q in (0.10, 0.25)] + \
        [(f'gap_k{k}', dict(rule='gap', k=k)) for k in (3, 5)]


def measures(rec, ex):
    """One run's measures (percent where the name says)."""
    q = lambda a: [float(np.percentile(a, p)) for p in (10, 50, 90)] if len(a) else None
    pol = rec['political_n'] > 0
    out = dict(political_success=float(1 - pol.mean()), fund_failure=float(rec['fund_fail'].mean()), phi_six_end=float(rec['phi_six_end'].mean()), phi_all_end=float(rec['phi_all_end'].mean()),
               paused_years_mean=float(rec['paused_years'].mean()), shortfall_pct_gdp_years_mean=float(ex['P3'].mean()), unmet_bn_mean=float(ex['unmet_bn'].mean()), political_years_mean=float(rec['political_n'].mean()),
               reversals_mean=float(ex['reversals'].mean()), gap_years_mean=float(ex['gap_years'].mean()), planned_bn_mean=float(ex['planned_bn'].mean()), m1_rebuild_max_abs_diff=ex['m1_diff'])
    for g in ('six', 'all'):
        for qq in (0.5, 0.9):
            t = rec[f'T_{g}_{qq:g}']
            out[f'T_{g}_{qq:g}'] = dict(p10_p50_p90=q(t[t > 0]), never_share=float((t == 0).mean()))
    return out


def boundary(xs, succ, line=0.75):
    """The x at which political success crosses `line`, by linear interpolation between the grid points: the largest x with success >= line (None if x = min fails, '>max' if none fails)."""
    xs, succ = list(xs), list(succ)
    if succ[0] < line:
        return f'<{xs[0]}'
    for i in range(1, len(xs)):
        if succ[i] < line:
            return round(xs[i - 1] + (succ[i - 1] - line) / (succ[i - 1] - succ[i]) * (xs[i] - xs[i - 1]), 2)
    return f'>{xs[-1]}'


if __name__ == '__main__':
    ap = argparse.ArgumentParser(); ap.add_argument('--paths', type=int, default=200); ap.add_argument('--xs', default='1,2,3,4,5,6,7,8,9,10'); ap.add_argument('--out', default='results/238c-commitment-brake')
    a = ap.parse_args(sys.argv_saved[1:])
    xs = [int(v) for v in a.xs.split(',')]
    t0 = time.time()
    ctx, th, gr, gd = sw.setup('household', a.paths)
    res, store = {}, {}
    for name, cfg in RULES:
        for x in xs:
            rec, ex = run(ctx, th, gr, gd, x, (name, cfg))
            res[f'{name}/x{x}'] = dict(rule=name, x=x, measures=measures(rec, ex))
            store |= {f'{name}/x{x}/{k}': v for k, v in rec.items()} | {f'{name}/x{x}/ex_{k}': np.asarray(v) for k, v in ex.items()}
        print(name, f'{time.time() - t0:.0f} s', flush=True)
    # the equality check: the no-rule point against the 217c per-path records (household, n 3, E0, p 0.75, o 20)
    old, diff, cmp = np.load('results/217c-screening/household_paths.npz'), 0, 0
    eq = {}
    for x in (1, 2, 5, 10):
        if x not in xs:
            continue
        d = 0
        for k in old.files:
            if k.startswith(f'x{x}_n3_E0_p0.75_o20/'):
                f = k.split('/', 1)[1]
                same = np.array_equal(old[k], store[f'none/x{x}/{f}'], equal_nan=True) if old[k].dtype.kind == 'f' else np.array_equal(old[k], store[f'none/x{x}/{f}'])
                d += int(not same); cmp += 1
        eq[f'x{x}'] = d
    bnd = {name: boundary(xs, [res[f'{name}/x{x}']['measures']['political_success'] for x in xs]) for name, _ in RULES}
    np.savez_compressed(f'{a.out}/brake_paths.npz', **store)
    json.dump(dict(commit=subprocess.run(['git', 'rev-parse', '--short', 'HEAD'], capture_output=True, text=True).stdout.strip(), paths=a.paths, seed=sw.SEED, schedule=sw.SPEC, xs=xs, rules=dict(RULES), seconds=round(time.time() - t0, 1),
                   equality_differences_by_x=eq, equality_fields_compared=cmp, boundary_x_at_75=bnd, results=res), open(f'{a.out}/brake_results.json', 'w'), indent=1)
    print('equality (fields differing, per x):', eq, 'of', cmp, 'fields compared'); print('boundary x at 75%:', bnd)
