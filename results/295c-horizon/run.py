"""295c: what the 268c council gives over 100 and over 300 years, and what a 300-year run costs. ANALYSIS ONLY: nothing under `model/` changes beyond the option `horizon_years` of this brief.
Reuses 268c's machinery (`results/268c-council-scenario/run.py --horizon H`: council = G1 plus the 256c stall hold with the 272c D5 detector, ascending one-at-a-time order, phase two as in 268c; situations a and b;
household arm, 217c schedule, n 3, p 0.75, o 20 bp, E0, the constant levy of 2.82% of GDP) at 268c's own pace x_used (23.7 and 49.4: the pace is NOT re-solved for 300 years).
The paths are the first N of the 10,000 drawn at seed 20261118; with --horizon 300 the same stream is drawn to 300 rows, whose first 100 are the 100-year paths.
Units (each in a forked child process, run one after the other, so that time and peak memory belong to the unit):
  neutral   1,000 paths, horizon 100, scenario none, both situations: political and fund failure counts against 268c's stored 236 and 2 (a), 193 and 0 (b); any difference stops the study.
  study     200 paths, horizons 100 and 300, both situations, scenarios none, A1 to A4: `collect`'s arrays and the state at years 100, 150, 200, 250, 300.
  scale     horizon 300 and 100, situation a, scenario none, 50 to 1,000 paths: seconds and peak memory against paths (the cost of a 10,000-path study is read from this).
A unit that raises is recorded with its traceback in units.json and the next one runs; tables.py says so. Run: NPY_DISABLE_CPU_FEATURES=X86_V4 python -I results/295c-horizon/run.py --out DIR (on Actions only)."""
import sys, os, json, time, argparse, importlib.util, csv, resource, traceback, multiprocessing as mp

sys.path.insert(0, 'model')
ap = argparse.ArgumentParser()
ap.add_argument('--out', default='out')
ap.add_argument('--workers', type=int, default=1)                  # accepted for the study caller; units run one at a time
ap.add_argument('--expect-reproduction', action=argparse.BooleanOptionalAction, default=True, help='370c (gates inventory G22): on (the default), a mismatch with a stored number of an earlier brief stops the run, as before; off (--no-expect-reproduction), the difference is printed and the run goes on. In-run identities (a lever at 0 equals the default, and similar) always stop.')
ARGS = ap.parse_args()


def repro_stop(msg):
    """370c: a stored number of an earlier brief that this run does not reproduce. Stops the run only while --expect-reproduction is on (the default); otherwise prints the difference and returns. Identity checks never call this."""
    if ARGS.expect_reproduction:
        sys.exit(msg)
    print('REPRODUCTION DIFFERENCE (--no-expect-reproduction: the run goes on):', msg, flush=True)


if __name__ == '__main__':                                                         # not when another study loads this file
    print('370c: reproduction of stored numbers is', 'EXPECTED (a difference stops the run)' if ARGS.expect_reproduction else 'NOT EXPECTED (--no-expect-reproduction: a difference is printed and the run goes on)', flush=True)
_spec = importlib.util.spec_from_file_location('run268', 'results/268c-council-scenario/run.py')
sys.argv = ['x', 'checks']
m = importlib.util.module_from_spec(_spec)
sys.modules['run268'] = m
_spec.loader.exec_module(m)
import numpy as np
from model_v3.runner import arm as AR

# Diagnosis of the 300-year failure (the first read: every 300-year unit stopped at the household arm's I1 check): the year, the line and which half of the check failed are recorded in the unit.
DIAG, LAST_T = {}, [0]
_PRE, _CHK = AR.HouseholdHook.pre, AR.HouseholdHook._check


def _pre(self, book, t, g):
    LAST_T[0] = t
    return _PRE(self, book, t, g)


def _chk(self, book):
    try:
        return _CHK(self, book)
    except ValueError:
        N = self._n(self.q) - (0.0 if self.c is not None else self.PL - self.PK)
        fam = book.family_true()
        tol = np.maximum(1e-7, 1e-9 * np.abs(N))
        d = np.abs(fam - N)
        pk = np.broadcast_to(self.PK, N.shape)
        dp = np.abs(book.pen - (self.q['pension'] - pk))
        i = int(np.argmax(d - tol)) if np.any(d > tol) else int(np.argmax(dp))
        DIAG.update(year=LAST_T[0], lines=int(N.size), family_fail_lines=int((d > tol).sum()), pension_fail_lines=int((dp > 1e-12).sum()), line=i, fam=float(fam[i]), N=float(N[i]),
                    abs_diff=float(d[i]), tol=float(tol[i]), pen_book=float(book.pen[i]), pen_class=float(self.q['pension'][i]), PK=float(pk[i]), pen_abs_diff=float(dp[i]), max_pension=float(np.max(self.q['pension'])))
        raise


AR.HouseholdHook.pre, AR.HouseholdHook._check = _pre, _chk

SITS = ('a', 'b')
YEARS = (100, 150, 200, 250, 300)
STORED = {'a': (236, 2), 'b': (193, 0)}                            # 268c's first 1,000 paths at x_used, scenario none (285c's neutral check read the same)
KEEP = ('political_failure', 'fund_failure', 'started', 'years_six', 'years_nine', 'calendar_year_six', 'calendar_year_nine', 'L_pct_gdp', 'L_over_Lstar', 'replaced_six', 'replaced_nine', 'D_pct_gdp', 'receipts_pct_gdp', 'hold_share')


def x_used(sit):
    return json.load(open(f'results/268c-council-scenario/solve_{sit}_20261118.json'))['x_used']


def unit(job):
    """One council run in this (forked) process: job = dict(name, sit, horizon, n, adv). Returns the record; the arrays are saved to OUT/<name>.npz."""
    name, sit, H, n, adv = job['name'], job['sit'], job['horizon'], job['n'], job['adv']
    rec = dict(job)
    t0 = time.time()
    try:
        m.ARGS.horizon = H
        m.CTX.clear()
        x = x_used(sit)
        raw, hk = m.core(sit, 0, n, m.COUNCIL, x, adv=adv)
        t1 = time.time()
        ctx = m.context(20261118, m.N_ALL)[0]
        out = m.collect(raw, hk, ctx)
        r, f = raw.r, raw.r['fund']
        L, gdp = np.asarray(f['L']), np.asarray(r['gdp'])
        six = hk.names[:6]
        phi6, phi9 = hk.phi_group(six), hk.phi_group(None)
        ex = {f'at{Y}_{k}': np.asarray(v[Y - 1], np.float32) for Y in YEARS if Y <= H for k, v in (('L_pct_gdp', 100.0 * L / gdp), ('replaced_six', phi6), ('replaced_nine', phi9), ('M1a', np.asarray(r['M1a'])), ('M1d', np.asarray(r['M1d'])))}
        okp = np.asarray(f['political_n']) == 0
        rec.update(rows=int(L.shape[0]), paths=int(L.shape[1]), political_ok=int(okp.sum()), fund_failures=int((np.asarray(m.sw.per_path(r)['fund_fail']) > 0).sum()),
                   seconds_run=round(t1 - t0, 2), seconds_collect=round(time.time() - t1, 2), x=x)
        np.savez_compressed(f"{ARGS.out}/{name}.npz", **{k: out[k] for k in KEEP}, **ex)
        rec['status'] = 'ok'
    except Exception:
        rec.update(status='error', traceback=traceback.format_exc(), diag=dict(DIAG))
    rec['seconds'] = round(time.time() - t0, 2)
    rec['maxrss_mb'] = round(resource.getrusage(resource.RUSAGE_SELF).ru_maxrss / 1024.0, 1)          # this process: the fork starts from the small parent
    print('unit', name, rec['status'], rec['seconds'], 's', rec['maxrss_mb'], 'MB', flush=True)
    return rec


def run_unit(job):
    with mp.get_context('fork').Pool(1, maxtasksperchild=1) as p:
        return p.apply(unit, (job,))


def main():
    os.makedirs(ARGS.out, exist_ok=True)
    recs = []
    t0 = time.time()
    for sit in SITS:                                                # neutral check first: stop on any difference
        r = run_unit(dict(name=f'neutral_{sit}', sit=sit, horizon=100, n=1000, adv='none', kind='neutral'))
        r['expected'] = dict(political_failures=STORED[sit][0], fund_failures=STORED[sit][1])
        if r['status'] == 'ok':
            r['differences'] = int(1000 - r['political_ok'] != STORED[sit][0]) + int(r['fund_failures'] != STORED[sit][1])
        recs.append(r)
    json.dump(recs, open(f'{ARGS.out}/units.json', 'w'), indent=1)
    if any(r['status'] != 'ok' for r in recs):                                         # a unit that did not run stops the study whatever the flag says
        print('STOP: a neutral unit did not run (units.json); nothing else is run', flush=True)
        return
    if any(r['differences'] for r in recs):                                            # 268c's stored counts
        if ARGS.expect_reproduction:
            print('STOP: the neutral check failed (units.json); nothing else is run', flush=True)
            return
        print('REPRODUCTION DIFFERENCE (--no-expect-reproduction: the run goes on): the neutral check differs from 268c (units.json)', flush=True)
    jobs = [dict(name=f'study_{sit}_{H}_{adv}', sit=sit, horizon=H, n=200, adv=adv, kind='study') for sit in SITS for H in (100, 300) for adv in m.ADVS]
    jobs = [dict(name=f'ladder_{H}', sit='a', horizon=H, n=50, adv='none', kind='ladder') for H in (101, 110, 130, 160, 200, 250)] + jobs
    jobs += [dict(name=f'scale_{H}_{n}', sit='a', horizon=H, n=n, adv='none', kind='scale') for H, ns in ((300, (50, 100, 400, 1000)), (100, (200, 1000))) for n in ns]
    for j in jobs:
        recs.append(run_unit(j))
        json.dump(recs, open(f'{ARGS.out}/units.json', 'w'), indent=1)
    print('done', round(time.time() - t0), 's', flush=True)


if __name__ == '__main__':
    main()
