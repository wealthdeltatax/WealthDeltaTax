"""246c: does phase two (income tax, NICs, VAT) drive the L drain? A study driver; NO change under `model/`.
The 217c base point (household arm, `median_mid`, the 207c schedule, seed 20261118, 200 paths, n 3, p 0.75, o 20 bp, case E0) at x of 1, 2, 3, 5, 10%, under five phase-two cases:
  a  now      the unmodified rule (phase two opens when the six are 100% replaced, council multiplier m 0.1: the register's central I-D8p)
  b  six      phase two never opens (a `Replacement` subclass whose `_open` keeps the three phase-two taxes shut)
  c  half     m 0.05 (row I-D8p; the hook is unmodified)
  d  gated    phase two opens (a latch, tested at the end of each year, effective the next) once Phi_six >= 0.9 and L >= its target L* for 5 years running; m 0.1 after that
  e  double   m 0.2 (row I-D8p; the hook is unmodified), a bracket
(b) and (d) put the subclass in place of `revenue.rp.Replacement` for the run and restore it (the commitment-brake pattern, 238c); (a), (c) and (e) change nothing but a register row.
Per run: 217c measures and per-path records, the 217c series, the 233c series and the 240c size measures (P14a to P14d, `sweep_series4.size4`), plus first year net M1 < 0, the year phase two first replaces anything, and L at zero by decade.
Writes under --out: phase_two_points.json (measures, equality counts), phase_two_paths.npz, phase_two_series.npz (`q/<case>/<point>/<name>` (3, 100): p10, median, p90; `full/...` (100, 200) at x 5%).
Run from the repo root:  NPY_DISABLE_CPU_FEATURES=X86_V4 python -I results/246c-phase-two/run.py [--paths 200] [--out results/246c-phase-two]"""
import sys, json, argparse, importlib.util, time, subprocess
sys.path.insert(0, 'model')
ap = argparse.ArgumentParser()
ap.add_argument('--paths', type=int, default=200)
ap.add_argument('--out', default='results/246c-phase-two')
ARGS = ap.parse_args()                                              # before the screening modules load: they rewrite sys.argv
from model_v3 import numerics  # noqa: F401  (before numpy: the numerics path, 169c)
from dataclasses import replace
import numpy as np


def _load(name, path):
    s = importlib.util.spec_from_file_location(name, path)
    m = importlib.util.module_from_spec(s)
    s.loader.exec_module(m)
    return m


s4 = _load('s4', 'results/217c-screening/sweep_series4.py')
sw, s3, s2 = s4.sw, s4.s3, s4.s2
from model_v3.core import replacement as rp, kernel as K, revenue as rv
from model_v3.runner import runner as R, fund_switches as fs

XS = (1, 2, 3, 5, 10)
TOL = 1e-9
MODE = ['now']                                                       # the case of the run in hand (read by `Gate`)
GATE_SIX, GATE_YEARS = 0.9, 5
CASES = dict(a=dict(label='as now', mode='now', m=None), b=dict(label='six only', mode='six', m=None), c=dict(label='half pace (m 0.05)', mode='now', m=0.05),
             d=dict(label='gated (six 90% replaced, L at target 5 years)', mode='gate', m=None), e=dict(label='double pace (m 0.2)', mode='now', m=0.2))


class Gate(rp.Replacement):
    """The 208c hook with the phase-two opening rule of the case: `six` keeps phase two shut; `gate` opens it once Phi_six >= 0.9 and L >= L* for 5 years running (a latch)."""

    def __init__(self, b, gdp, spec=None):
        super().__init__(b, gdp, spec)
        P = self.gdp.shape[1]
        self.mode = MODE[0]
        self.latch, self.run, self.open_year = np.zeros(P, bool), np.zeros(P, int), np.zeros(P, int)

    def _open(self, phi):
        n1, P = self.spec['n_one'], phi.shape[1]
        op = np.zeros(P, bool) if self.mode == 'six' else self.latch
        return (phi < 1.0 - rp.TOL) & np.vstack([np.ones((n1, P), bool), np.tile(op, (len(self.names) - n1, 1))])

    def after(self, t, residual, S, L, surplus, St, Lt):
        out = super().after(t, residual, S, L, surplus, St, Lt)
        if self.mode == 'gate':
            n1 = self.spec['n_one']
            phi6 = (self.phi[:n1] * self.pct[:n1, None]).sum(axis=0) / self.pct[:n1].sum()
            ok = (phi6 >= GATE_SIX - rp.TOL) & (L >= Lt - rp.TOL) & (Lt > 0)
            self.run = np.where(ok, self.run + 1, 0)
            new = ~self.latch & (self.run >= GATE_YEARS)
            self.latch, self.open_year = self.latch | new, np.where(new, t + 2, self.open_year)        # opens from the next year (1-based year t + 2)
        return out


def run_point(ctx, th, gr, gd, case, x):
    c = CASES[case]
    rows = {'I-D8o': x / 100.0, 'I-D8l': 3.0, 'I-D8s': 0, 'I-D8q': 0.75, 'I-D8m': 20.0}
    if c['m'] is not None:
        rows['I-D8p'] = c['m']
    MODE[0] = c['mode']
    orig = rv.rp.Replacement
    if c['mode'] != 'now':
        rv.rp.Replacement = Gate
    try:
        raw = R.core_run(replace(ctx, fund=fs.setting('waterfall', sw.TAXES, rows)), th, sw.SPEC, gr, gd, full=True)
    finally:
        rv.rp.Replacement = orig
    return raw


def first_year(mask):
    """(P,) first 1-based year of a (T, P) boolean, 0 never."""
    return np.where(mask.any(axis=0), mask.argmax(axis=0) + 1, 0)


def measure(raw, gr, case, x):
    ctx_names = list(sw.TAXES)
    rec, ser = sw.per_path(raw.r), sw.series(raw, gr)
    ns3, sc3, _ = s3.series3(raw, gr)
    ns4, fail, nocommit, p3 = s4.size4(raw)
    r = raw.r
    phi = np.asarray(r['repl']['phi'])                                              # (T, K, P): the six first, then the phase-two taxes
    n1 = 6
    p2 = (phi[:, n1:, :] > TOL).any(axis=1)
    L, M1, S = ser['L_pct_gdp'], ser['M1'], ser['S_pct_gdp']
    pos = np.cumsum(L > 1e-6, axis=0) > 0
    lz = (L < 1e-6)
    extra = dict(p2_first_year=first_year(p2), m1_first_neg_year=first_year(K.neg(M1)), L_zero_after_fill_ever=(lz & pos).any(axis=0).astype(float),
                 phi_p2_end=phi[-1, n1:, :].mean(axis=0), L_zero_by_decade=np.array([lz[d * 10 + 9] for d in range(10)], float).T)
    dec = lambda a: [float(np.median(a[d * 10:(d + 1) * 10])) for d in range(10)]
    m = sw.agg(rec)
    m['P14'] = dict(binary_failure_share=float(fail.mean()), no_commitment_share=nocommit, **{n: [float(v) for v in s4.summ4(a, fail, n != 'first_unmet_year')] for n, a in ns4.items()}, max_abs_P3_diff=p3)
    m['extra'] = dict(L_zero_after_fill_ever_share=float(extra['L_zero_after_fill_ever'].mean()), L_zero_share_by_decade_end=[float(v) for v in extra['L_zero_by_decade'].mean(axis=0)],
                      L_zero_path_year_share_after_first_positive=float((lz & pos).sum() / pos.sum()), m1_first_neg_year=dict(never_share=float((extra['m1_first_neg_year'] == 0).mean()),
                      p10_p50_p90=[float(v) for v in np.percentile(extra['m1_first_neg_year'][extra['m1_first_neg_year'] > 0], (10, 50, 90))] if (extra['m1_first_neg_year'] > 0).any() else None),
                      p2_first_year=dict(never_share=float((extra['p2_first_year'] == 0).mean()), p10_p50_p90=[float(v) for v in np.percentile(extra['p2_first_year'][extra['p2_first_year'] > 0], (10, 50, 90))] if (extra['p2_first_year'] > 0).any() else None),
                      phi_all_end_mean=float(rec['phi_all_end'].mean()), phi_p2_end_mean=float(extra['phi_p2_end'].mean()), phi_six_end_mean=float(rec['phi_six_end'].mean()),
                      median_by_decade={n: dec(ser[n]) for n in ('D_pct_gdp', 'M1a', 'M1b', 'M1c', 'M1', 'L_pct_gdp', 'S_pct_gdp')})
    return rec, ser, ns3, sc3, ns4, extra, m


def main():
    t0 = time.time()
    ctx, th, gr, gd = sw.setup('household', ARGS.paths)
    res, paths, series = {}, {}, {}
    eq = dict(measures=0, paths=0, series_217=0, series_233=0, size_240=0, compared=dict(measures=0, paths=0, series_217=0, series_233=0, size_240=0))
    old = dict(points=json.load(open('results/217c-screening/household_2_X_points.json'))['points'], paths=np.load('results/217c-screening/household_2_X_paths.npz'), series=np.load('results/217c-screening/household_2_X_series.npz'),
               series3=np.load('results/217c-screening/household_2_X_series3.npz'), series4=np.load('results/217c-screening/household_2_X_series4.npz'))
    same = lambda a, b: bool(np.array_equal(a, b, equal_nan=True))
    for case in CASES:
        for x in XS:
            raw = run_point(ctx, th, gr, gd, case, x)
            rec, ser, ns3, sc3, ns4, extra, m = measure(raw, gr, case, x)
            k = sw.key(dict(x=x, n=3, case=0, p=0.75, o=20.0))
            kk = f'{case}/{k}'
            res[kk] = dict(case=case, x=x, measures=m)
            paths |= {f'{kk}/{n}': v for n, v in rec.items()} | {f'{kk}/size4_{n}': v for n, v in ns4.items()} | {f'{kk}/extra_{n}': v for n, v in extra.items()}
            q = {n: np.percentile(v, (10, 50, 90), axis=1).astype(np.float32) for n, v in ser.items()}
            q3 = {n: (v.mean(axis=1).astype(np.float32) if n.endswith('_flag') else s3.quant(v)) for n, v in ns3.items()}
            q['L_zero_share'] = (np.asarray(ser['L_pct_gdp']) < 1e-6).mean(axis=1).astype(np.float32)
            series |= {f'q/{kk}/{n}': v for n, v in {**q, **q3}.items()}
            if x == 5:
                series |= {f'full/{kk}/{n}': v.astype(np.float32) for n, v in {**ser, **ns3}.items()}
            if case == 'a':                                                              # case (a) against the stored 217c, 233c and 240c results (counts of differences, expected 0)
                o = old['points'][k]['measures']
                eq['measures'] += int(json.dumps(sw.agg(rec)) != json.dumps(o)); eq['compared']['measures'] += 1
                for n, v in rec.items():
                    eq['paths'] += int(not same(v, old['paths'][f'{k}/{n}'])); eq['compared']['paths'] += 1
                for n, v in q.items():
                    if f'q/{k}/{n}' in old['series'].files:
                        eq['series_217'] += int(not same(v, old['series'][f'q/{k}/{n}'])); eq['compared']['series_217'] += 1
                for n, v in q3.items():
                    eq['series_233'] += int(not same(v, old['series3'][f'q/{k}/{n}'])); eq['compared']['series_233'] += 1
                for n, v in ns4.items():
                    eq['size_240'] += int(not same(v, old['series4'][f'path/{k}/{n}'])); eq['compared']['size_240'] += 1
                if x in (1, 5, 10):
                    for n, v in ser.items():
                        eq['series_217'] += int(not same(v, old['series'][f'full/{k}/{n}'])); eq['compared']['series_217'] += 1
            print(case, x, f"failure {100 * m['political_failure_share']:.1f}%", f'{time.time() - t0:.0f} s', flush=True)
    np.savez_compressed(f'{ARGS.out}/phase_two_paths.npz', **paths)
    np.savez_compressed(f'{ARGS.out}/phase_two_series.npz', **series)
    json.dump(dict(commit=subprocess.run(['git', 'rev-parse', '--short', 'HEAD'], capture_output=True, text=True).stdout.strip(), paths=ARGS.paths, seed=sw.SEED, point=sw.POINT, schedule=sw.SPEC, xs=XS,
                   cases={c: {k: v for k, v in d.items()} for c, d in CASES.items()}, gate=dict(six=GATE_SIX, years=GATE_YEARS), equality_case_a_vs_217c=eq, seconds=round(time.time() - t0, 1), results=res),
              open(f'{ARGS.out}/phase_two_points.json', 'w'), indent=1, default=float)
    print('equality of case (a) with the stored 217c / 233c / 240c results (differences):', {k: v for k, v in eq.items() if k != 'compared'}, 'of', eq['compared'])


main()
