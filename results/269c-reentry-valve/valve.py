"""269c: a re-entry valve, the temporary partial restoration of a retired tax in a long stall, at the corrected reinvestment shares of 255c. ANALYSIS ONLY: nothing under `model/` changes.
Imports the 256c driver (`results/256c-council-stall/stall.py`: the Stall council hook, the scenarios none and A1 to A4, the 254c wrapper stepping aside in them, `one2`-style measures, via the 253c driver `council_two.py`). The valve is a subclass of the Stall hook put in the
model's place for the run (the 249c pattern); with the valve off it is the Stall hook, so `NEUTRAL` (a valve that never fires) must equal the passive rule P0 (count of differing fields, expected 0).
The valve (author's design, brief 269c; the readings of its ambiguities are in `results/269c-reentry-valve/report.md`):
  trigger  L over L* below `lo` (0.5) for `run` (2) years running, after the fill (L* is the passive target n (D + the full next step), as in every council study); read from the year's L and L* only (no later value).
  action   a share r (0.25 or 0.5) of the ORIGINAL base of one tax is restored: phi_k falls by min(r, phi_k) at the end of the year (D falls from the next year, as a cut is replaced from the next year); that tax is held out of the schedule for `term` (5) years, then the ordinary
           schedule (pace x, the FILL and PAUSE rules) may cut it again. Each use counts as a reversal. No new use while a term runs; the run of low years starts again after a use.
  V1  the most recently retired tax (the first year phi_k = 1 latest; the six are cut in parallel and retire in the same year, so the tie goes to the last of the six in the model's order, corporation tax). No retired tax: the valve cannot fire (counted).
  V2  the tax with the smallest efficiency cost among those with phi_k > 0, in the order of `results/261c-efficiency/per_tax.csv` (261c): council tax, business rates (recurrent property: least harmful, OECD ordinal, no number), VAT 0.24, NICs 0.30, income tax 0.34, then CGT and IHT
      (not sourced: placed after the sourced numbers by assumption), stamp duties 0.71, corporation tax 0.83.
  V3  phase two only: VAT, then NICs, then income tax, the first with phi_k > 0 (what the sequential rule has replaced of them is small at m 0.1, so a use restores at most that).
Cases: P0 (no valve), V1, V2, V3 at r 0.25 and 0.5 on the passive rule, and G1 (the pace governor) alone and with V1 at r 0.5 (the valve on the better council).
Reinvestment: net financial and pension at the 255c solved shares (s 68.64% for 1.1% a year, 98.17% for 2.1%), household arm, `median_mid`, the 217c schedule, n 3, p 0.75, o 20 bp, E0, seed 20261118.
Stage 1: 200 paths, x 3 and 4 (1.1%) and 5 and 6 (2.1%) (the two x either side of each P0 boundary of 255c), scenarios none, A1 (growth 0 in years 30 to 49), A2 (30% fall in year 40), A3 (growth 0.5% in years 20 to 59), A4 (20% falls in years 30 and 60).
Stage 2: 1,000 paths at the stressed x (4 and 6), the same cases and scenarios (fund failure at 200 paths is 1 to 5 paths).
Run from the repo root:  NPY_DISABLE_CPU_FEATURES=X86_V4 python -I results/269c-reentry-valve/valve.py [--workers 4] [--out DIR] [--paths 200] [--big 1000] [--no-big]"""
import sys, json, time, argparse, importlib.util, subprocess, os, pickle, multiprocessing as mp
sys.path.insert(0, 'model')
ap = argparse.ArgumentParser()
ap.add_argument('--workers', type=int, default=1)
ap.add_argument('--out', default='results/269c-reentry-valve')
ap.add_argument('--paths', type=int, default=200)
ap.add_argument('--big', type=int, default=1000)
ap.add_argument('--xs1', default='3,4')
ap.add_argument('--xs2', default='5,6')
ap.add_argument('--big-x', default='4,6')
ap.add_argument('--advs', default='none,A1,A2,A3,A4')
ap.add_argument('--cases', default='')
ap.add_argument('--no-big', action='store_true')
ARGS = ap.parse_args()
_argv, sys.argv = sys.argv, ['x']


def _load(name, path):
    s = importlib.util.spec_from_file_location(name, path)
    m = importlib.util.module_from_spec(s)
    sys.modules[name] = m
    s.loader.exec_module(m)
    return m


st = _load('stall', 'results/256c-council-stall/stall.py')
sys.argv = _argv
import numpy as np
from model_v3.core import revenue as rv
ct, C, sw = st.ct, st.C, st.sw
s4 = ct.s4
TOL, T = ct.TOL, ct.T
PARAM, LABEL = st.PARAM, st.LABEL
CTX = {}
EFF_ORDER = ('council_tax', 'business_rates', 'vat', 'nics', 'income_tax', 'cgt', 'iht', 'stamp_duties', 'corporation_tax')
P2_ORDER = ('vat', 'nics', 'income_tax')
V = dict(lo=0.5, run=2, term=5)


class Valve(st.Stall):
    def __init__(self, b, gdp, spec=None):
        loc = sys._getframe(1).f_locals                                             # Stall.__init__ reads `run` and `wdt` from its caller's frame; this frame must hold them
        run, wdt = loc['run'], loc['wdt']                                           # noqa: F841
        super().__init__(b, gdp, spec)
        K, (Tn, P) = len(self.names), self.gdp.shape
        self.vrun, self.vleft, self.held = np.zeros(P, int), np.zeros(P, int), np.zeros((K, P), bool)
        self.retyear = np.zeros((K, P), int)
        self.USES, self.NOFIRE, self.SHARE = np.zeros((Tn, P), bool), np.zeros((Tn, P), bool), np.zeros((Tn, P))
        self.RESTORED = np.zeros((Tn, P))                                            # the pound value (billions) of the base restored at the use
        self.idx = {n: i for i, n in enumerate(self.names)}

    def _open(self, phi):
        return super()._open(phi) & ~self.held

    def _pick(self, rule):
        """(K, P) one-hot of the tax a use restores, and the (P,) mask of paths with a candidate."""
        K, P = self.phi.shape
        if rule == 'V1':
            ry = np.where(self.retyear > 0, self.retyear, 0)
            top = ry.max(axis=0)
            cand = (ry == top[None, :]) & (top[None, :] > 0)
            last = K - 1 - np.argmax(cand[::-1], axis=0)                              # the last of the tied taxes in the model's order
            ok = top > 0
            one = np.zeros((K, P), bool)
            one[last[ok], np.nonzero(ok)[0]] = True
            return one, ok
        order = [self.idx[n] for n in (EFF_ORDER if rule == 'V2' else P2_ORDER)]
        avail = self.phi[order] > TOL
        first = np.argmax(avail, axis=0)
        ok = avail.any(axis=0)
        one = np.zeros((K, P), bool)
        one[np.array(order)[first][ok], np.nonzero(ok)[0]] = True
        return one, ok

    def after(self, t, residual, S, L, surplus, St, Lt):
        planned, spent = super().after(t, residual, S, L, surplus, St, Lt)
        c = self.cfg.get('valve')
        if c is None:
            return planned, spent
        self.retyear = np.where((self.phi >= 1.0 - TOL) & (self.retyear == 0), t + 1, self.retyear)
        ratio = np.where(Lt > TOL, L / np.where(Lt > TOL, Lt, 1.0), np.inf)
        low = (ratio < c['lo']) & self.started
        self.vrun = np.where(low, self.vrun + 1, 0)
        self.vleft = np.maximum(self.vleft - 1, 0)
        self.held &= (self.vleft > 0)[None, :]
        want = (self.vrun >= c['run']) & (self.vleft == 0)
        if want.any():
            one, ok = self._pick(c['rule'])
            fire = want & ok
            self.NOFIRE[t] = want & ~ok
            if fire.any():
                d0 = (self.phi * self._base(t)).sum(axis=0)
                rest = np.minimum(c['r'], self.phi) * one * fire[None, :]
                self.phi = self.phi - rest
                base = self._base(t)
                self.USES[t], self.RESTORED[t] = fire, (rest * base).sum(axis=0)
                self.SHARE[t] = np.where(d0 > TOL, (rest * base).sum(axis=0) / np.where(d0 > TOL, d0, 1.0), 0.0)
                self.held |= one & fire[None, :]
                self.vleft = np.where(fire, c['term'], self.vleft)
                self.vrun = np.where(fire, 0, self.vrun)
                self.PHI[t] = self.phi
        return planned, spent


class patched3(st.patched2):
    def __enter__(self):
        super().__enter__()
        rv.rp.Replacement = Valve                                                    # patched2 put Stall there; its __exit__ restores the original through the 253c context
        return self


ct.patched = patched3


def vc(rule, r):
    return dict(valve=dict(V, rule=rule, r=r))


CASES = {'P0': {}, 'V1r25': vc('V1', 0.25), 'V1r50': vc('V1', 0.5), 'V2r25': vc('V2', 0.25), 'V2r50': vc('V2', 0.5), 'V3r25': vc('V3', 0.25), 'V3r50': vc('V3', 0.5),
         'G1': dict(g1=ct.G1C), 'G1V1r50': dict(g1=ct.G1C, **vc('V1', 0.5))}
NEUTRAL = {'P0': dict(valve=dict(V, rule='V1', r=0.5, lo=-1.0)), 'G1': dict(g1=ct.G1C, valve=dict(V, rule='V2', r=0.5, lo=-1.0))}
Q4 = lambda v: [float(z) for z in (np.percentile(v, 10), np.percentile(v, 50), np.mean(v), np.percentile(v, 90))] if len(v) else [None] * 4


def one3(job):
    name, code, x, adv, tag = job
    ctx, th, gr, gd = CTX[tag]
    st.set_code(code, ctx)
    cfg = dict(CASES[name])
    t0 = time.time()
    a = None if adv == 'none' else adv
    raw = ct.core(ctx, th, gr, gd, x, council=cfg, adv=a)
    hk = ct.HOOK[0]
    m, ser = ct.measures(raw, None)
    e, es = ct.extra(raw, hk, None)
    m.update(e)
    m['graceful'] = st.graceful(raw)
    m['rule_state'] = st.rule_state(hk, adv)
    m['growth_pct_a_year'] = 100 * C.growth(raw)
    ns, fail, nocommit, p3 = s4.size4(raw)
    uses = hk.USES.sum(axis=0) if hasattr(hk, 'USES') else np.zeros(fail.shape[0], int)
    P = fail.shape[0]
    phi6 = hk.phi_group(hk.names[:6])
    full6 = phi6 >= 1.0 - 1e-9
    last_bad = np.where((~full6).any(axis=0), T - 1 - np.argmax((~full6)[::-1], axis=0), -1)
    tfinal = np.where(full6[-1], last_bad + 2, 0)                                        # the year from which the six stay replaced (1 if never reopened); 0 never complete by year 100
    first = np.where(full6.any(axis=0), full6.argmax(axis=0) + 1, 0)
    phi_all = hk.phi_group(None)
    fired = uses > 0
    first_use = np.where(fired, hk.USES.argmax(axis=0) + 1, 0) if hasattr(hk, 'USES') else np.zeros(P, int)
    m['valve'] = dict(uses_p10_p50_mean_p90=Q4(uses), fired_share=float(fired.mean()), first_use_year_p10_p50_mean_p90=Q4(first_use[fired]),
                      cannot_fire_share=float(hk.NOFIRE.any(axis=0).mean()) if hasattr(hk, 'NOFIRE') else 0.0,
                      restored_share_of_D_per_use_p10_p50_mean_p90=Q4(hk.SHARE[hk.USES]) if hasattr(hk, 'USES') and hk.USES.any() else [None] * 4,
                      restored_pct_gdp_per_path_p10_p50_mean_p90=Q4(100.0 * (hk.RESTORED / np.asarray(raw.r['gdp'])).sum(axis=0)) if hasattr(hk, 'RESTORED') else [None] * 4,
                      success_failure_convention=float(1 - fail.mean()), success_uses_count_as_failure=float((~fail & ~fired).mean()),
                      reversals_model_per_path=m['reversals_per_path_mean'], reversals_incl_valve_per_path=float(m['reversals_per_path_mean'] + uses.mean()),
                      six_first_complete_year_p10_p50_mean_p90=Q4(first[first > 0]), six_first_never_share=float((first == 0).mean()),
                      six_final_complete_year_p10_p50_mean_p90=Q4(tfinal[tfinal > 0]), six_final_never_share=float((tfinal == 0).mean()),
                      phi6_year50_100_mean=[float(phi6[49].mean()), float(phi6[-1].mean())], phi_all_year50_100_mean=[float(phi_all[49].mean()), float(phi_all[-1].mean())],
                      unmet_years_p10_p50_mean_p90_all=Q4(ns['unmet_years']), unmet_share_p10_p50_mean_p90_failing=Q4(ns['unmet_share'][fail]), unmet_pct_gdp_years_p10_p50_mean_p90_failing=Q4(ns['unmet_pct_gdp_years'][fail]))
    m['seconds'] = round(time.time() - t0, 1)
    pp = dict(pp_fail=fail.astype(np.int8), pp_uses=uses.astype(np.int16), pp_ff=np.asarray(sw.per_path(raw.r)['fund_fail']).astype(np.int8), pp_tfinal=tfinal.astype(np.int16), pp_unmet_years=np.asarray(ns['unmet_years']).astype(np.int16))
    return job, m, {**ser, **es, **pp}


def neutral_checks(tag):
    """A valve that never fires equals P0 (count of per-path fields that differ), at x 5%, codes 1 and 2."""
    ctx, th, gr, gd = CTX[tag]
    eq = lambda a, b: int(not np.array_equal(a, b, equal_nan=True))
    nd = {}
    for code in (1, 2):
        st.set_code(code, ctx)
        for nm, c in NEUTRAL.items():
            ref = dict(st.CASES[nm])
            base = sw.per_path(ct.core(ctx, th, gr, gd, 5, council=ref).r)
            rec = sw.per_path(ct.core(ctx, th, gr, gd, 5, council=c).r)
            nd[f'code{code}_{nm}'] = sum(eq(base[k], rec[k]) for k in base)
    return dict(neutral_valve_differences_vs_no_valve_at_x5=nd)


RUN = {}


def run_job(j):
    r = one3(j)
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


def main():
    t0 = time.time()
    os.makedirs(ARGS.out, exist_ok=True)
    names = ARGS.cases.split(',') if ARGS.cases else list(CASES)
    advs = ARGS.advs.split(',')
    X1 = {1: [int(v) for v in ARGS.xs1.split(',')], 2: [int(v) for v in ARGS.xs2.split(',')]}
    XB = dict(zip((1, 2), [int(v) for v in ARGS.big_x.split(',')]))
    CTX['small'] = sw.setup('household', ARGS.paths)
    C.MODE['y'] = float(CTX['small'][0].arm['inputs']['yreg']['mid'])
    chk = neutral_checks('small')
    print('checks', chk, f'{time.time() - t0:.0f} s', flush=True)
    jobs1 = [(n, c, x, adv, 'small') for c in (1, 2) for n in names for x in X1[c] for adv in advs]
    res1 = run_jobs(jobs1, ARGS.out)
    print(f'stage 1: {len(jobs1)} jobs, {time.time() - t0:.0f} s', flush=True)
    res2 = []
    if not ARGS.no_big:
        CTX['big'] = sw.setup('household', ARGS.big)
        C.MODE['y'] = float(CTX['big'][0].arm['inputs']['yreg']['mid'])
        jobs2 = [(n, c, XB[c], adv, 'big') for c in (1, 2) for n in names for adv in advs]
        res2 = run_jobs(jobs2, ARGS.out)
        print(f'stage 2: {len(jobs2)} jobs, {time.time() - t0:.0f} s', flush=True)
    ps = lambda tag: ARGS.paths if tag == 'small' else ARGS.big
    res = {f'{n}/c{c}/x{x}/{adv}/n{ps(tag)}': dict(case=n, code=c, x=x, adv=adv, paths=ps(tag), settings=CASES[n], measures=m) for (n, c, x, adv, tag), m, _ in res1 + res2}
    np.savez_compressed(f'{ARGS.out}/series.npz', **{f'{n}/c{c}/x{x}/{adv}/n{ps(tag)}/{k}': v for (n, c, x, adv, tag), _, ser in res1 + res2 for k, v in ser.items() if k.startswith('pp_')})
    json.dump(dict(commit=subprocess.run(['git', 'rev-parse', '--short', 'HEAD'], capture_output=True, text=True).stdout.strip(), paths_small=ARGS.paths, paths_big=ARGS.big, seed=sw.SEED, schedule=sw.SPEC, cases=names, advs=advs, x_stage1=X1, x_stage2=XB,
                   valve=V, eff_order=EFF_ORDER, reinvestment=dict(labels=LABEL, s_pct={c: PARAM[c] for c in (1, 2)}), checks=chk, seconds=round(time.time() - t0, 1), results=res), open(f'{ARGS.out}/results.json', 'w'), indent=1, default=float)
    print(f'done: {len(res)} runs, {time.time() - t0:.0f} s', flush=True)


if __name__ == '__main__':
    main()
