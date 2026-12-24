"""266c: does the order of retirement matter for growth and for the boundary? ANALYSIS ONLY: nothing under `model/` changes.
Imports the 256c driver (`results/256c-council-stall/stall.py`) and, through it, the 253c driver (the council hook, `core`, `measures`, `extra`) and the 254c wrapper (`results/255c-headline-corrected/corr.py`). Corrected reinvestment (255c: s 68.64% for 1.1% a year, 98.17% for 2.1%),
household arm, `median_mid`, 217c schedule, n 3, p 0.75, o 20 bp, E0, seed 20261118, scenario none, 200 paths (1,000 for the extreme orders at the x nearest each boundary).
What the model does today (read from `core/replacement.py`, not from the lever label): each eligible tax steps by m_k x of its own original receipts every year, all at once, the six first (m 1) and phase two (m 0.1 each) once the six are done. `levers.json` `retirement_order: ascending_by_receipts` is not read
by any code: the 'smallest first, one tax at a time' rule is the M1e comparator and is not built in the replacement rule. So the variants here are:
  par        the model's rule (equal percentage, parallel);
  S-<order>  ONE tax at a time in the order, a fixed step x of that tax's original receipts a year (the reading of the lever 'ascending_by_receipts' and of the swf-redesign 'smallest first' row); phase two as in par (parallel, m 0.1);
  M-<order>  the same pounds as par every year, given to the taxes in the order (a tax is completed before the next is touched): the D path must be the one of par, a check that the model cannot tell orders apart at equal pace;
  M2-<name>  as M-asc for the six and, in phase two, the pound pace of par given in the order VAT, NICs, income tax (M2-vat) or income tax, NICs, VAT (M2-it);
  S2-<name>  the six as in par, phase two one tax at a time at the spec's m 0.1 step in the same two orders.
Orders of the six (receipts in % of GDP: iht 0.27, stamp duties 0.66, cgt 0.77, business rates 1.29, council tax 1.75, corporation tax 3.37): asc (smallest receipts first, today's lever), desc, prop (council tax, business rates, stamp duties, iht, cgt, corporation tax),
bus (corporation tax, business rates, cgt, stamp duties, iht, council tax), trans (stamp duties, cgt, iht, corporation tax, business rates, council tax).
Growth: the extra all-class real gain of the 237c kind, gamma pp a year times the receipts-weighted share of the six retired at the end of the previous year (phi6), solved by two passes (the first pass gives phi6 per path without it). It is a driver patch of `HouseholdHook._gn`, off at gamma 0.
Run from the repo root:  NPY_DISABLE_CPU_FEATURES=X86_V4 python -I results/266c-retirement-order/ro.py [--workers 4] [--out DIR] [--paths 200] [--big 1000] [--quick]"""
import sys, json, time, argparse, importlib.util, subprocess, os, pickle, multiprocessing as mp
sys.path.insert(0, 'model')
ap = argparse.ArgumentParser()
ap.add_argument('--workers', type=int, default=1)
ap.add_argument('--out', default='results/266c-retirement-order')
ap.add_argument('--paths', type=int, default=200)
ap.add_argument('--big', type=int, default=1000)
ap.add_argument('--codes', default='1,2')
ap.add_argument('--xs-par', default='2,3,4,5,6,8')
ap.add_argument('--xs-seq', default='5,10,15,20,25,30,40,60,100')
ap.add_argument('--gammas', default='0.1,0.25,0.5,1.0')
ap.add_argument('--no-big', action='store_true')
ap.add_argument('--no-gain', action='store_true')
ap.add_argument('--only-six', action='store_true', help='run only the six-only variants (stage 1; no checks, no 1,000-path or growth runs)')
ap.add_argument('--quick', action='store_true', help='timing probe of a few jobs, then exit')
ARGS = ap.parse_args()
_argv, sys.argv = sys.argv, ['x']


def _load(name, path):
    s = importlib.util.spec_from_file_location(name, path)
    m = importlib.util.module_from_spec(s)
    sys.modules[name] = m
    s.loader.exec_module(m)
    return m


sys.argv = ['x']
st = _load('st', 'results/256c-council-stall/stall.py')                                   # loads its own copy of the 253c driver and patches it for A3 and A4: use that copy
ct = st.ct
sys.argv = _argv
import numpy as np
C, sw = st.C, ct.sw
s4 = ct.s4
TOL, T = ct.TOL, ct.T
CTX = st.CTX
ASC = ['iht', 'stamp_duties', 'cgt', 'business_rates', 'council_tax', 'corporation_tax']
ORDERS = {'asc': ASC, 'desc': ASC[::-1], 'prop': ['council_tax', 'business_rates', 'stamp_duties', 'iht', 'cgt', 'corporation_tax'],
          'bus': ['corporation_tax', 'business_rates', 'cgt', 'stamp_duties', 'iht', 'council_tax'], 'trans': ['stamp_duties', 'cgt', 'iht', 'corporation_tax', 'business_rates', 'council_tax']}
VAT_FIRST, IT_FIRST = ['vat', 'nics', 'income_tax'], ['income_tax', 'nics', 'vat']
VARIANTS = {'par': {}}
for k, o in ORDERS.items():
    VARIANTS['S-' + k] = dict(ord=dict(mode='seq', o6=o))
    VARIANTS['M-' + k] = dict(ord=dict(mode='matched', o6=o))
VARIANTS['M2-vat'] = dict(ord=dict(mode='matched', o6=ASC, o2=VAT_FIRST))
VARIANTS['M2-it'] = dict(ord=dict(mode='matched', o6=ASC, o2=IT_FIRST))
VARIANTS['S2-vat'] = dict(ord=dict(mode='seq', o2=VAT_FIRST))                           # the six as in par; phase two one tax at a time at the spec's m 0.1 step
VARIANTS['S2-it'] = dict(ord=dict(mode='seq', o2=IT_FIRST))
for k, o in [('par', None)] + list(ORDERS.items()):                                  # the six only (phase two off): the like-for-like check of one at a time against the model's parallel rule, which the phase-two pace (m 0.1 x, so 5 times faster at x 15 than at x 3) confounds
    VARIANTS['six-par' if o is None else 'six-S-' + k] = dict(ord=dict(mode='par' if o is None else 'seq', six_only=True, **({} if o is None else dict(o6=o))))
GAIN = dict(gamma=0.0, phi=None)


# ---- the extra all-class gain (driver patch; off at gamma 0) ---------------------------------------------------------------------------------------------------------------------------------------
from model_v3.runner import arm as ARM
_gn0 = ARM.HouseholdHook._gn


def _gn_gain(hk, g):
    gn = _gn0(hk, g)
    t = ct.YEAR[0]
    if GAIN['gamma'] == 0.0 or GAIN['phi'] is None or t < 2:
        return gn
    extra = np.repeat(GAIN['gamma'] / 100.0 * GAIN['phi'][t - 2], len(hk.st['income']))       # phi6 at the end of year t-1, per path, repeated over the lines (a unit is path * lines + line)
    return {k: np.asarray(v, float) + extra for k, v in gn.items()}


ARM.HouseholdHook._gn = _gn_gain


# ---- the ordered council ---------------------------------------------------------------------------------------------------------------------------------------------------------------------------
class Ordered(ct.Council):
    def _groups(self):
        n1 = self.spec['n_one']
        return list(range(n1)), list(range(n1, len(self.names)))

    def _open(self, phi):
        op = super()._open(phi)
        o = self.cfg.get('ord')
        if o and o.get('six_only'):                                                # phase two switched off (246c case b): the six are the whole plan
            op = op.copy()
            op[self._groups()[1]] = False
        if not o or o['mode'] != 'seq':
            return op
        out = op.copy()
        for grp, names in (('o6', o.get('o6')), ('o2', o.get('o2'))):
            if not names:
                continue
            taken = np.zeros(op.shape[1], bool)
            for n in names:
                i = self.names.index(n)
                out[i] = op[i] & ~taken
                taken |= op[i]
        return out

    def demand(self, t):
        o = self.cfg.get('ord')
        if not o or o['mode'] != 'matched':
            return super().demand(t)
        base = self._base(t)
        m, x = self.spec['m'][:, None], self.spec['x']
        op = self._open(self.phi)
        step = np.zeros_like(op, dtype=float)
        six, two = self._groups()
        for G, names in ((six, o.get('o6')), (two, o.get('o2'))):
            if not names:                                                          # a group with no order given: the model's own parallel step
                step[G] = (np.minimum(1.0 - self.phi, m * x) * op)[G]
                continue
            anyopen = op[G].any(axis=0)
            budget = np.minimum(x * (m[G] * base[G]).sum(axis=0) * anyopen, ((1.0 - self.phi[G]) * base[G] * op[G]).sum(axis=0))
            for n in names:                                                       # pounds, in the order: a tax is finished before the next one is touched
                i = self.names.index(n)
                rem = (1.0 - self.phi[i]) * base[i] * op[i]
                take = np.minimum(rem, budget)
                step[i] = np.where(base[i] > TOL, take / np.where(base[i] > TOL, base[i], 1.0), 0.0)
                budget = budget - take
        self.seen = (base, step)
        self.d, self.delta = (self.phi * base).sum(axis=0), (step * base).sum(axis=0)
        self.full = self.delta.copy()
        self.FULL[t] = self.full
        return self.d, self.delta


st.Stall = Ordered                                                                    # patched2 puts `Stall` in the model's place for the run; here the ordered council
PARAM = st.PARAM
st.CASES.update(VARIANTS)


def stats(v):
    v = np.asarray(v, float)
    return [float(z) for z in (np.percentile(v, 10), np.median(v), v.mean(), np.percentile(v, 90))] if len(v) else [None] * 4


YR = (10, 20, 30, 40, 50, 75, 100)


def ro_extra(raw, hk, fail):
    """p10, median, mean and p90 over paths (author, 2026-12-04) of D, of the six replaced and of the years to complete, with the share of paths never reaching it."""
    six = hk.names[:6]
    phi6 = hk.phi_group(six)
    allp = hk.phi_group(None)
    stt = hk.start_year
    full6 = phi6 >= 1.0 - 1e-9
    has = full6.any(axis=0)
    tfull = np.where(has, full6.argmax(axis=0) + 1, 0)
    yc = (tfull - stt + 1)[has & (stt > 0)]
    D = np.asarray(raw.r['M1d'], float)                                              # % of GDP
    return dict(success_paths=[int(v) for v in (~np.asarray(fail, bool)).astype(int)],
                D_pct_gdp={str(t): stats(D[t - 1]) for t in YR}, phi6={str(t): stats(phi6[t - 1]) for t in YR}, phi9={str(t): stats(allp[t - 1]) for t in (50, 100)},
                years_to_complete_six_pmmp=stats(yc), six_never_share=float(1.0 - (has & (stt > 0)).mean()), started_share=float((stt > 0).mean()),
                fill_year_median=float(np.median(stt[stt > 0])) if (stt > 0).any() else None, phi6_mean_path=[float(v) for v in phi6.mean(axis=1)], D_mean_path=[float(v) for v in D.mean(axis=1)])


def once(name, code, x, ctx, th, gr, gd, gamma=0.0, phi=None):
    GAIN['gamma'], GAIN['phi'] = gamma, phi
    try:
        raw = ct.core(ctx, th, gr, gd, x, council=dict(st.CASES[name]), adv=None)
    finally:
        GAIN['gamma'], GAIN['phi'] = 0.0, None
    return raw, ct.HOOK[0]


def one(job):
    name, code, x, gamma, tag = job
    ctx, th, gr, gd = CTX[tag]
    st.set_code(code, ctx)
    t0 = time.time()
    raw, hk = once(name, code, x, ctx, th, gr, gd)
    if gamma > 0.0:                                                                  # two passes of the fixed point phi6 -> gain -> phi6
        for _ in range(2):
            phi = hk.phi_group(hk.names[:6]).copy()
            raw, hk = once(name, code, x, ctx, th, gr, gd, gamma, phi)
    m, ser = ct.measures(raw, None)
    e, es = ct.extra(raw, hk, None)
    m.update(e)
    ns, fail, nocommit, p3 = s4.size4(raw)
    m['ro'] = ro_extra(raw, hk, fail)
    m['graceful'] = st.graceful(raw)
    m['growth_pct_a_year'] = 100 * C.growth(raw)
    m['seconds'] = round(time.time() - t0, 1)
    return job, m, {}


def neutral_checks(tag):
    """The ordered rule given in matched form equals par: the largest difference in D (% of GDP, every year, every path) and the paths whose success differs, at x 5, both growths; and par's explicit empty rule equals P0."""
    ctx, th, gr, gd = CTX[tag]
    out = {}
    for code in (1, 2):
        st.set_code(code, ctx)
        a, ha = once('par', code, 5, ctx, th, gr, gd)
        Da, fa = np.asarray(a.r['M1d'], float), s4.size4(a)[1]
        P0 = sw.per_path(ct.core(ctx, th, gr, gd, 5, council={}).r)
        pp = sw.per_path(a.r)
        out[f'code{code}_par_vs_P0_fields_differing'] = int(sum(int(not np.array_equal(P0[k], pp[k], equal_nan=True)) for k in P0))
        for nme in ('M-asc', 'M-desc', 'M-prop', 'M-bus', 'M-trans', 'M2-vat', 'M2-it'):
            b, hb = once(nme, code, 5, ctx, th, gr, gd)
            out[f'code{code}_{nme}_max_abs_D_diff_pct_gdp'] = float(np.abs(Da - np.asarray(b.r['M1d'], float)).max())
            out[f'code{code}_{nme}_success_paths_differing'] = int((fa != s4.size4(b)[1]).sum())
    return out


def gain_check(tag):
    """The patch does what it says: growth with gamma 0.5 at par x 3, against gamma 0 (237c measure, pp a year), and the mean phi6 over years 1 to 100."""
    ctx, th, gr, gd = CTX[tag]
    out = {}
    for code in (1, 2):
        st.set_code(code, ctx)
        raw, hk = once('par', code, 3, ctx, th, gr, gd)
        g0 = 100 * C.growth(raw)
        phi = hk.phi_group(hk.names[:6]).copy()
        raw1, hk1 = once('par', code, 3, ctx, th, gr, gd, 0.5, phi)
        out[f'code{code}'] = dict(growth_gamma0=g0, growth_gamma0p5_one_pass=100 * C.growth(raw1), difference_pp=100 * C.growth(raw1) - g0, mean_phi6_years_91_100=float(phi[90:].mean()), mean_phi6_years_1_10=float(phi[:10].mean()))
    return out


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
    RUN['pf'] = lambda j: f'{out}/partial/{j[0]}_c{j[1]}_x{j[2]}_g{j[3]}_{j[4]}.pkl'
    todo = [j for j in jobs if not os.path.exists(RUN['pf'](j))]
    if ARGS.workers > 1 and todo:
        with mp.get_context('fork').Pool(ARGS.workers) as pool:
            list(pool.imap_unordered(run_job, todo, chunksize=1))
    else:
        [run_job(j) for j in todo]
    return [pickle.load(open(RUN['pf'](j), 'rb')) for j in jobs]


def xs_for(name):
    return [int(v) for v in (ARGS.xs_seq if name.startswith(('S-', 'six-S-')) else ARGS.xs_par).split(',')]


def boundary(xs, sc, level=0.75):
    for i in range(1, len(xs)):
        if sc[i] < level <= sc[i - 1]:
            return xs[i - 1] + (sc[i - 1] - level) / (sc[i - 1] - sc[i]) * (xs[i] - xs[i - 1])
    return None if sc[0] < level else float('inf')


def nearest(xs, b, k=3, wide=False):
    """The grid points nearest the boundary b (k of them); `wide` takes the five points around the bracket (two below, three above: a gain moves the boundary up)."""
    if b is None:
        b = xs[0]
    elif b == float('inf'):
        b = xs[-1]
    if wide:
        i = next((j for j, x in enumerate(xs) if x >= b), len(xs) - 1)
        return xs[max(0, i - 2):i + 3]
    return sorted(sorted(xs, key=lambda x: (abs(x - b), x))[:k])


def main():
    t0 = time.time()
    os.makedirs(ARGS.out, exist_ok=True)
    codes = [int(v) for v in ARGS.codes.split(',')]
    gammas = [float(v) for v in ARGS.gammas.split(',')]
    CTX['small'] = sw.setup('household', ARGS.paths)
    C.MODE['y'] = float(CTX['small'][0].arm['inputs']['yreg']['mid'])
    if ARGS.quick:
        for j in [('par', 1, 3, 0.0, 'small'), ('S-asc', 1, 20, 0.0, 'small'), ('S-desc', 1, 20, 0.0, 'small'), ('M-desc', 1, 3, 0.0, 'small'), ('par', 1, 3, 0.5, 'small')]:
            _, m, _ = one(j)
            r = m['ro']
            print(j, f"{m['seconds']} s", 'success', m['political_success'], 'six', r['years_to_complete_six_pmmp'], 'phi6@50', r['phi6']['50'], 'D@50', r['D_pct_gdp']['50'], 'growth', round(m['growth_pct_a_year'], 4), flush=True)
        return
    if ARGS.only_six:
        ARGS.no_big = ARGS.no_gain = True
        chk, gchk, names = {}, {}, [n for n in VARIANTS if n.startswith('six-')]
    else:
        chk = neutral_checks('small')
        print('checks', json.dumps(chk), f'{time.time() - t0:.0f} s', flush=True)
        gchk = gain_check('small')
        print('gain check', json.dumps(gchk), flush=True)
        names = [n for n in VARIANTS if not n.startswith('six-')]
    res1 = run_jobs([(n, c, x, 0.0, 'small') for c in codes for n in names for x in xs_for(n)], ARGS.out)
    succ = {(n, c, x): m['political_success'] for (n, c, x, g, tag), m, _ in res1}
    bnd, near = {}, {}
    for c in codes:
        for n in names:
            xs = xs_for(n)
            bnd[(n, c)] = boundary(xs, [succ[(n, c, x)] for x in xs])
            near[(n, c)] = nearest(xs, bnd[(n, c)], wide=True)
    print('stage 1 boundary x at 75% (200 paths):', {f'{n}/c{c}': (round(v, 2) if v not in (None, float('inf')) else v) for (n, c), v in bnd.items()}, f'{time.time() - t0:.0f} s', flush=True)
    res2, res3 = [], []
    if not ARGS.no_big:
        CTX['big'] = sw.setup('household', ARGS.big)
        C.MODE['y'] = float(CTX['big'][0].arm['inputs']['yreg']['mid'])
        ext = ['par', 'S-asc', 'S-desc', 'M-desc']
        res2 = run_jobs([(n, c, x, 0.0, 'big') for c in codes for n in ext for x in nearest(xs_for(n), bnd[(n, c)])], ARGS.out)
    if not ARGS.no_gain:
        C.MODE['y'] = float(CTX['small'][0].arm['inputs']['yreg']['mid'])
        gn = ['par'] + ['S-' + k for k in ORDERS]
        res3 = run_jobs([(n, c, x, g, 'small') for c in codes for n in gn for x in near[(n, c)] for g in gammas], ARGS.out)
    ps = lambda tag: ARGS.paths if tag == 'small' else ARGS.big
    allr = res1 + res2 + res3
    res = {f'{n}/c{c}/x{x}/g{g}/n{ps(tag)}': dict(case=n, code=c, x=x, gamma=g, paths=ps(tag), settings=st.CASES[n], measures=m) for (n, c, x, g, tag), m, _ in allr}
    json.dump(dict(commit=subprocess.run(['git', 'rev-parse', '--short', 'HEAD'], capture_output=True, text=True).stdout.strip(), paths_small=ARGS.paths, paths_big=ARGS.big, seed=sw.SEED, schedule=sw.SPEC, codes=codes, variants=names, gammas=gammas,
                   xs_par=xs_for('par'), xs_seq=xs_for('S-x'), orders=ORDERS, reinvestment=dict(labels=st.LABEL, s_pct={c: PARAM[c] for c in codes}), checks=chk, gain_check=gchk,
                   boundary_x_at_75_stage1={f'{n}/c{c}': v for (n, c), v in bnd.items()}, nearest_x={f'{n}/c{c}': v for (n, c), v in near.items()}, seconds=round(time.time() - t0, 1), results=res), open(f'{ARGS.out}/results.json', 'w'), indent=None, default=float)
    print(f'done: {len(res)} runs, {time.time() - t0:.0f} s', flush=True)


if __name__ == '__main__':
    main()
