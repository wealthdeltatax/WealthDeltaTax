"""277c: one-at-a-time retirement with phase two at the parallel pace. ANALYSIS ONLY: nothing under `model/` changes; the 268c driver (`results/268c-council-scenario/run.py`) is loaded as is.
The 268c council (G1, the 256c hold on the 272c D5_n10_m8 detector, levy 2.82% of GDP), situations a and b as in 268c, the first 1,000 of the 10,000 paths drawn at seed 20261118 (268c's probe paths),
scenarios none and A1 to A4. The pace is indexed by n, the whole years per phase-one tax. Three cases at each n, same paths:
  asc-fast     one at a time (smallest receipts first), x = 100 / n %, phase two at m x with m the register's I-D8p (0.1): 268c's rule;
  asc-matched  the same, but phase two at m x_par, x_par = 100 / (6 n) %: I-D8p is passed to the fund rows divided by the number of phase-one taxes, so phase two moves as under the parallel rule;
  par          the parallel rule (no order) at x_par, same council: 268c's side case `parallel_order`. The six have the same scheduled time (6 n years) in all three.
asc-fast against asc-matched isolates phase-two pace; asc-matched against par isolates the order.
Stages (from the repo root, NPY_DISABLE_CPU_FEATURES=X86_V4 python -I results/277c-phase-two-pace/run.py STAGE ...):
  early   asc-fast at n 4 (a) and n 2 (b): must reproduce 268c's probe rows (step-probe.txt: 0.633 and 0.677); writes early.json and stops the run on a miss
  grid    every case, n in N_GRID, every scenario, both situations: one npz per (situation, case, n) and grid.json (the run record)
  all     early, then grid (the study run)
--smoke cuts the paths to 40 and the grid, to test the code."""
import sys, json, time, argparse, importlib.util, os, subprocess, multiprocessing as mp

sys.path.insert(0, 'model')
ap = argparse.ArgumentParser()
ap.add_argument('stage', choices=('early', 'grid', 'all'))
ap.add_argument('--workers', type=int, default=1)
ap.add_argument('--out', default='out')
ap.add_argument('--smoke', action='store_true')
ap.add_argument('--expect-reproduction', action=argparse.BooleanOptionalAction, default=True, help='370c (gates inventory G22): on (the default), a mismatch with a stored number of an earlier brief stops the run, as before; off (--no-expect-reproduction), the difference is printed and the run goes on. In-run identities (a lever at 0 equals the default, and similar) always stop.')
ARGS = ap.parse_args()


def repro_stop(msg):
    """370c: a stored number of an earlier brief that this run does not reproduce. Stops the run only while --expect-reproduction is on (the default); otherwise prints the difference and returns. Identity checks never call this."""
    if ARGS.expect_reproduction:
        sys.exit(msg)
    print('REPRODUCTION DIFFERENCE (--no-expect-reproduction: the run goes on):', msg, flush=True)


if __name__ == '__main__':                                                         # not when another study loads this file
    print('370c: reproduction of stored numbers is', 'EXPECTED (a difference stops the run)' if ARGS.expect_reproduction else 'NOT EXPECTED (--no-expect-reproduction: a difference is printed and the run goes on)', flush=True)
_argv, sys.argv = sys.argv, ['x', 'checks'] + (['--smoke'] if ARGS.smoke else [])


def _load(name, path):
    s = importlib.util.spec_from_file_location(name, path)
    m = importlib.util.module_from_spec(s)
    sys.modules[name] = m
    s.loader.exec_module(m)
    return m


cs = _load('run268', 'results/268c-council-scenario/run.py')
sys.argv = _argv
import numpy as np

ct = cs.ct
N_PATHS = 40 if ARGS.smoke else 1_000                                   # the first N of the 10,000 drawn at the seed (cs.N_ALL), as 268c's probe
N_GRID = (2, 4) if ARGS.smoke else tuple(range(1, 11))
ADVS = cs.ADVS
N_ONE = len(cs.ASC)                                                     # the six phase-one taxes
PAR = dict(g1=cs.G1, s1=cs.HOLD, det=cs.DET)                            # 268c SIDE['parallel_order']
CASES = {'asc-fast': (cs.COUNCIL, False), 'asc-matched': (cs.COUNCIL, True), 'par': (PAR, None)}
KEEP = ('political_failure', 'fund_failure', 'started', 'years_six', 'years_nine', 'replaced_six', 'replaced_nine', 'D_pct_gdp', 'L_over_Lstar', 'L_pct_gdp', 'receipts_pct_gdp', 'hold_share')
EARLY = {'a': (4, 0.633), 'b': (2, 0.677)}                              # 268c step-probe.txt: x 25.0 (a) and x 50.0 (b)


class _Rows:
    """Stands in for `fund_switches` inside council_two.core only: adds EXTRA to the fund rows (I-D8p, the phase-two council multiplier). Every other attribute is the module's."""
    EXTRA = {}

    def __init__(self, mod):
        self._m = mod

    def __getattr__(self, k):
        return getattr(self._m, k)

    def setting(self, mode='off', replacement=(), rows=None):
        return self._m.setting(mode, replacement, {**(rows or {}), **self.EXTRA})


ct.fs = _Rows(ct.fs)


def xs(case, n):
    """(the x passed to the run, percent a year; the I-D8p override or None)."""
    cfg, matched = CASES[case]
    if case == 'par':
        return 100.0 / (N_ONE * n), None
    if not matched:
        return 100.0 / n, None
    ctx = cs.context(20261118, cs.N_ALL)[0]
    return 100.0 / n, float(ctx.reg['I-D8p'].central) / N_ONE


def run(sit, case, n, adv):
    x, mp2 = xs(case, n)
    _Rows.EXTRA = {} if mp2 is None else {'I-D8p': mp2}
    try:
        raw, hk = cs.core(sit, 0, N_PATHS, CASES[case][0], x, adv=adv)
    finally:
        _Rows.EXTRA = {}
    return raw, hk


def _job(job):
    sit, case, n = job
    t0, out = time.time(), {}
    for adv in ADVS:
        raw, hk = run(sit, case, n, adv)
        c = cs.collect(raw, hk, None)
        for k in KEEP:
            out[f'{adv}|{k}'] = c[k]
        if adv == 'none':                                               # the planned phase-two step actually used: a check that the override reached the rule
            out['none|m_phase_two'] = np.float32(hk.spec['m'][N_ONE:].mean())
            out['none|x'] = np.float32(hk.spec['x'])
        print('done', sit, case, f'n {n}', adv, 'success', round(float(1 - c['political_failure'].mean()), 4), flush=True)
    np.savez_compressed(f'{ARGS.out}/{sit}_{case}_n{n:02d}.npz', **out)
    print('saved', sit, case, n, f'{time.time() - t0:.0f} s', flush=True)
    return job


def pool(fn, jobs):
    if ARGS.workers > 1 and len(jobs) > 1:
        with mp.get_context('fork').Pool(ARGS.workers) as p:
            return p.map(fn, jobs, chunksize=1)
    return [fn(j) for j in jobs]


def commit():
    return subprocess.run(['git', 'rev-parse', '--short', 'HEAD'], capture_output=True, text=True).stdout.strip()


def early():
    res = {}
    for sit, (n, want) in EARLY.items():
        raw, hk = run(sit, 'asc-fast', n, 'none')
        got = float((np.asarray(raw.r['fund']['political_n']) == 0).mean())
        res[sit] = dict(n=n, x=100.0 / n, success=got, stored=want, ok=bool(abs(got - want) < 5e-4))
        print('early', sit, res[sit], flush=True)
    res['commit'], res['paths'] = commit(), N_PATHS
    json.dump(res, open(f'{ARGS.out}/early.json', 'w'), indent=1)
    if not ARGS.smoke and not all(res[s]['ok'] for s in EARLY):
        repro_stop('277c early check: asc-fast does not reproduce 268c step-probe.txt (see early.json)')


def grid():
    cs.context(20261118, cs.N_ALL)                                      # build the draw once, before the fork
    jobs = [(sit, case, n) for sit in cs.SIT for case in CASES for n in N_GRID]
    t0 = time.time()
    pool(_job, jobs)
    json.dump(dict(brief='277c', commit=commit(), seed=20261118, paths=[0, N_PATHS], draw=cs.N_ALL, n_grid=list(N_GRID), cases=list(CASES), scenarios=list(ADVS), situations=list(cs.SIT),
                   phase_two_m_register=float(cs.context(20261118, cs.N_ALL)[0].reg['I-D8p'].central), n_one=N_ONE, wall_s=round(time.time() - t0)), open(f'{ARGS.out}/grid.json', 'w'), indent=1)


if __name__ == '__main__':
    os.makedirs(ARGS.out, exist_ok=True)
    if ARGS.stage in ('early', 'all'):
        early()
    if ARGS.stage in ('grid', 'all'):
        grid()
