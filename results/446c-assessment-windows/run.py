"""446c S3: assessment windows, the refund-liquidity and reserve study (model-specs/assessment-windows.md). A study run, not a check; the model is the lever `assessment_window` of S2.
Normal paths first (the stresses are the second stage, not built here): situations a and b, never pooled; paces x 10, 34, 70; the proactive council (364c's base control at lag 1); the lien at its default; the fund's mean return 4.74 %
(3.5 beside it); three seeds, 1,000 paths, 300 years. Arms: A0 (n1: a window of one is the run without the lever, a test), A1 (one length n2, n3, n5, n7, synchronised), A2 (the mixes even, short, long, synchronised and staggered), A3 (the
volatile election on the even mix), each on both bases (overlay, delta); the premium is a labelled switch with no default (the deferral at the safe return 0, 1, 2 % and the levy phi1 0, 0.25, 0.5 %).
Per cell: `summarize` of the proactive-council driver, D, T and L at the years 100, 200, 300 (435c), the gross cash refunds and receipts (% of GDP: the years 1 to 30 and 31 to 100 means, the peak of the 95th percentile over paths),
the accrued unpaid refund liability and the receipts delayed (the memo lines, % of GDP at years 10, 30, 100), the premium paid, the reserve S and L, and THE SEPARATING DIAGNOSTIC: the present value, at the safe rate 0, 1, 2 %, of the
cash receipts less refunds to the years 100 and 300 (billions of pounds, mean over paths) and the open balance at the year (receipts delayed less refunds owed), so the table reads the PV against A0's.
EQUIVALENCE UNIT (the unreactive rule, so the fund cannot feed back into the schedule): an overlay arm with no premium has PV (s = 0) plus the open balance equal to A0's, to 1e-9. The run writes its outputs first, then exits non-zero if it fails.
Actions only (--dry: the smallest cell per arm at 20 paths and 130 years, the equivalence unit, and A0 and the slowest arm at full size for the timing): NPY_DISABLE_CPU_FEATURES=X86_V4 python -I results/446c-assessment-windows/run.py --workers N --out out [--dry]
(by hand: PYTHONPATH=model, no -I)."""
import sys, os, json, time, resource, argparse, importlib.util, multiprocessing as mp
from dataclasses import replace
from pathlib import Path

ap = argparse.ArgumentParser()
ap.add_argument('--workers', type=int, default=1)
ap.add_argument('--out', default='out')
ap.add_argument('--dry', action='store_true', help='the smallest cell per arm, the equivalence unit, and two full-size timing cells')
ap.add_argument('--stage', choices=('arms', 'premium', 'diag', 'phases', 'stress', 'stress10'), default='arms', help='stress: ruling 6 and 9, the crashes A1 to A4 (and none) on A0, n3 sync, n5 sync, even stagger, even sync, long stagger, plain and with the labelled premium (d 2, phi1 0.5), at `--phases` 15, pace x 34, fund 4.74 and 3.5, a and b; stress10: the 10-phase comparison, A0, n3 sync and n3 stagger with the crash shifted 0, 1, 2 years; `--seeds` the seeds to run (the first one first); phases: the death-calendar test of the guru\'s ruling 4 (A0, n1, n3 sync, n3 stagger, n5 sync at `--phases` 10, 15 or 30 death phases, both situations, fund 4.74 and 3.5, pace x 34, three seeds; `--sit` a or b splits a job; a diagnostic of the model\'s calendar, no lever); diag: the n3 trace of the guru\'s ruling 1 (one seed, situation b and a, the breach years, the lumps, the closing lines, the heirs, the phase shifted; a diagnostic, no lever); arms: the arms of the normal paths (a, b; 10, 34, 70; the volatile election; the fund at 3.5 beside 4.74); premium: the deferral and levy sweep at pace 34')
ap.add_argument('--phases', type=int, default=10, help='the death phases of the walk (`switches.N_PHASE`; 10 is the model, 15 and 30 use 6 and 7.5 GB a run: 2 and 1 workers); stage phases only')
ap.add_argument('--sit', choices=('a', 'b', 'ab'), default='ab', help='stage phases only: one situation per job')
ap.add_argument('--seeds', type=int, default=0, help='stages stress and stress10: how many of the seeds (0: all three)')
ap.add_argument('--limit', type=int, default=0, help='a driver check by hand: only the first N cells')
ARGS = ap.parse_args()
if ARGS.workers < 0:
    ARGS.workers = max(1, (os.cpu_count() or 2) + ARGS.workers)
sys.path.insert(0, 'model')
_argv = sys.argv
sys.argv = ['x', '--stage', 'grid', '--out', '/tmp/_pc_unused']
_s = importlib.util.spec_from_file_location('pc364', 'results/364c-proactive-council/run.py')
pc = importlib.util.module_from_spec(_s)
sys.modules['pc364'] = pc
_s.loader.exec_module(pc)
sys.argv = _argv
import numpy as np
from model_v3.core import waterfall as wf, window as wn
from model_v3.runner import switches as sw

BASE_PHASES = sw.N_PHASE

hr = pc.hr
DRY, HFULL = ARGS.dry, hr.H
OUT = Path(ARGS.out)
OUT.mkdir(parents=True, exist_ok=True)
G_GDP, MEAN = 0.015704, 4.74
SITS, XS, SAFE, YEARS = ('a', 'b'), (10.0, 34.0, 70.0), (0.0, 1.0, 2.0, 3.5, 4.74), (100, 300)       # SAFE: the discount rates of the diagnostic: the safe return 0, 1, 2 and the fund's return 3.5, 4.74
ARM_ROWS = [('n1', 'sync', 'overlay'), *[(m, 'sync', b) for m in ('n2', 'n3', 'n5', 'n7') for b in wn.BASES], *[(m, s, b) for m in ('even', 'short', 'long') for s in wn.STAGGERS for b in wn.BASES]]
SHIFT, WIN, CTLS = [0.0], [None], dict(pc.BASE_CTL, lag=1)
ct, CRASH_K = hr.cs.ct, [None]                                                              # the crash shifted k years later: None leaves the scenario code as it is (the shift 0 test compares the two)
GN = {'A1': [(30, 49, 0.0)], 'A2': [(40, 40, -0.30)], 'A3': [(20, 59, 0.005)], 'A4': [(30, 30, -0.20), (60, 60, -0.20)]}                          # the scenarios of 253c and 256c: every class's gain in the years (council_two.py `_gn`, stall.py `_gn`)
FUND = {'A1': [(30, 49, 'set', 0.0)], 'A2': [(40, 40, 'scale', 0.7)], 'A3': [(20, 59, 'set', 0.005)], 'A4': [(30, 30, 'scale', 0.8), (60, 60, 'scale', 0.8)]}   # and the fund's asset return in the same years (`mix`): the crash moves the fund's return in all four
SKIP = {'A3': [(20, 59)], 'A4': [(30, 30), (60, 60)]}                                       # the years in which stall.py `year` takes away the reinvestment credit


def _layered(base):
    class Layer(base):
        def __enter__(self):
            super().__enter__()
            self._saved = None
            if CRASH_K[0] is None:
                return self
            k, H = CRASH_K[0], ct.ARM.HouseholdHook
            gn0, mix0, yr0 = H._gn, ct.fd.mix_return, H._year
            self._saved = (gn0, mix0, yr0)

            def quiet(fn, *a, **kw):                                                          # the base scenario switched off: the year as the model has it
                adv = ct.ADV[0]
                ct.ADV[0] = None
                try:
                    return fn(*a, **kw)
                finally:
                    ct.ADV[0] = adv

            def _gn(hk, g):
                gn, a, y = quiet(gn0, hk, g), ct.ADV[0], ct.YEAR[0]
                for lo, hi, v in GN.get(a, ()):
                    if lo + k <= y <= hi + k:
                        return {key: np.full_like(np.asarray(val, float), v) for key, val in gn.items()}
                return gn

            def mix(r, safe=None, safe_share=0.0):
                b = np.array(quiet(mix0, r, safe, safe_share), float)
                for lo, hi, op, v in FUND.get(ct.ADV[0], ()):
                    for y in range(lo + k, hi + k + 1):
                        if y - 1 < len(b):
                            b[y - 1] = v if op == 'set' else (1.0 + b[y - 1]) * v - 1.0
                return b

            def year(self_, q, inc, sav, acc, gn):
                a, y = ct.ADV[0], ct.YEAR[0]
                if any(lo + k <= y <= hi + k for lo, hi in SKIP.get(a, ())):
                    return hr.cs.st.C._orig(self_, q, inc, sav, acc, gn)
                return quiet(yr0, self_, q, inc, sav, acc, gn)
            H._gn, ct.fd.mix_return, H._year = _gn, mix, year
            return self

        def __exit__(self, *a):
            if self._saved:
                ct.ARM.HouseholdHook._gn, ct.fd.mix_return, ct.ARM.HouseholdHook._year = self._saved
            return super().__exit__(*a)
    return Layer


ct.patched = _layered(ct.patched)
_fund = wf.waterfall_fund
wf.waterfall_fund = lambda rec, ref, r, *a, **k: _fund(rec, ref, r + SHIFT[0], *a, **k)                   # the fund's mean only; 0 changes nothing
_context = hr.cs.context
hr.cs.context = lambda *a, **k: (lambda r: (replace(r[0], window=WIN[0]),) + tuple(r[1:]))(_context(*a, **k))   # the lever reaches the context here and nowhere else


TRACE, PHASE, TR, NAME = [False], [0], {}, ['']                                                                  # --stage diag only: a trace of the window's year and a phase shift of the first windows (a diagnostic here, not a lever)
_year, _init = wn.Window.year, wn.Window.__init__


def _traced(self, t, pt, dl, rl, ll, w0, flush=False):
    """The lines closing a window in year t, split into the original holders and the heirs, and the deaths (sums over the walk's lines; the fractions are the ratios)."""
    if TRACE[0]:
        fl = np.broadcast_to(np.asarray(flush, bool), self.nl.shape)
        cl, heir = (((t + self.off) % self.nl) == 0) | fl, getattr(self, 'heir', np.zeros(self.N, bool))
        TR.setdefault(t, np.zeros(4)).__iadd__([self.N, (cl & ~heir).sum(), (cl & heir).sum(), fl.sum()])
        self.heir = heir | fl
    return _year(self, t, pt, dl, rl, ll, w0, flush)


SEEN = []                                                                                   # (N, L) of every Window built: the check that the death phases reached the walk


def _shifted(self, spec, L, N):
    _init(self, spec, L, N)
    SEEN.append((N, L))
    if PHASE[0]:
        self.off = (self.off + PHASE[0]) % self.nl                              # the first windows of every original line end PHASE years earlier; heirs are untouched (their clock starts at the death)


wn.Window.year, wn.Window.__init__ = _traced, _shifted


def trace_text(raw, name):
    """One cell's trace as markdown: the breaches (paths, first year and size, the fund and the lumps in that year, the residue of the year mod 3), then years 1 to 60 (the closing lines, deaths, refund and receipt lumps, the fund L, the breach path-years)."""
    f, gdp = raw.r['fund'], np.asarray(raw.r['gdp'], float)
    T, P = gdp.shape
    pc_ = lambda X: 100.0 * np.asarray(X, float) / gdp
    un, Lp, ref, tax = pc_(f['unmet']), pc_(f['L']), pc_(raw.r['win_refund']), pc_(raw.r['win_tax'])
    br = un > pc.BREACH
    fb = np.where(br.any(axis=0), br.argmax(axis=0) + 1, 0)
    ids = np.nonzero(fb)[0]
    yy = np.nonzero(br)[0] + 1
    o = [f'### {name}', '', f'breach: {len(ids)} of {P} paths in some year, {int(br.sum())} path-years; path-years by year mod 3 (0, 1, 2): {[int((yy % 3 == k).sum()) for k in range(3)]}; by years 1-30, 31-60, 61-100, 101-300: '
         + str([int(((yy >= a) & (yy <= b)).sum()) for a, b in ((1, 30), (31, 60), (61, 100), (101, 300))]), '']
    if len(ids):
        o += ['first breach per path (the 30 earliest): year, unmet (% GDP), fund L (% GDP) that year, the path\'s refund and receipts (% GDP) that year, year mod 3', '', '| path | year | unmet | L | refund | receipts | mod 3 |', '|---|---|---|---|---|---|---|']
        for i in ids[np.argsort(fb[ids], kind='stable')][:30]:
            y = fb[i]
            o.append(f'| {i} | {y} | {un[y - 1, i]:.3f} | {Lp[y - 1, i]:.1f} | {ref[y - 1, i]:.3f} | {tax[y - 1, i]:.3f} | {y % 3} |')
        o.append('')
    o += ['| year | orig close | heir close | deaths | refund mean | refund p95 | receipts mean | receipts p95 | L mean | breach paths |', '|---|---|---|---|---|---|---|---|---|---|']
    for t in range(1, min(60, T) + 1):
        c = TR.get(t)
        cf = ('', '', '') if c is None else tuple(f'{x / c[0]:.3f}' for x in c[1:])
        o.append(f'| {t} | {cf[0]} | {cf[1]} | {cf[2]} | {ref[t - 1].mean():.4f} | {np.percentile(ref[t - 1], 95):.3f} | {tax[t - 1].mean():.4f} | {np.percentile(tax[t - 1], 95):.3f} | {Lp[t - 1].mean():.1f} | {int(br[t - 1].sum())} |')
    return '\n'.join(o) + '\n'


def arm(mix, stagger, base, d=0.0, f=0.0, select='even'):
    return wn.setting(dict(assessment_window=mix, window_stagger=stagger, window_base=base, window_deferral=d, window_levy=f, window_select=select))


def horizon(raw, ret, row):
    """D, T, L (% of GDP, mean over paths) at the years 100, 200, 300 as 435c; the cash and the diagnostic of this study."""
    r, gdp = raw.r, np.asarray(raw.r['gdp'], float)
    T0, f = gdp.shape[0], raw.r['fund']
    for y in (100, 200, 300):
        if y <= T0:
            D, L, T = (100.0 * np.asarray(a, float)[y - 1] / gdp[y - 1] for a in (f['D'], f['L'], r['wdt_bn']))
            row[f'D_y{y}'], row[f'T_y{y}'], row[f'L_y{y}'] = float(D.mean()), float(T.mean()), float(L.mean())
    if 'win_tax' not in r:
        return
    tax, ref, due, owed = (np.asarray(r[k], float) for k in ('win_tax', 'win_refund', 'win_due', 'win_owed'))
    pct = lambda X: 100.0 * X / gdp
    row['ref_pct_y1_30'], row['ref_pct_y31_100'] = float(pct(ref)[:30].mean()), float(pct(ref)[30:100].mean())
    row['tax_pct_y1_30'], row['tax_pct_y31_100'] = float(pct(tax)[:30].mean()), float(pct(tax)[30:100].mean())
    row['ref_peak_p95'] = float(np.percentile(pct(ref)[:100], 95, axis=1).max())
    for y in (10, 30, 100):
        row[f'owed_pct_y{y}'], row[f'due_pct_y{y}'] = float(pct(owed)[y - 1].mean()), float(pct(due)[y - 1].mean())
    row['prem_in_100'], row['prem_out_100'] = float(pct(np.asarray(r['win_prem_in'], float))[:100].mean(axis=1).sum()), float(pct(np.asarray(r['win_prem_out'], float))[:100].mean(axis=1).sum())
    row['S_y30'], row['S_y100'] = float(np.asarray(r['S_gdp'], float)[29].mean()), float(np.asarray(r['S_gdp'], float)[99].mean())
    t = np.arange(1, T0 + 1)[:, None]
    for y in YEARS:
        if y <= T0:
            row[f'open_y{y}'] = float((due[y - 1] - owed[y - 1]).mean())
            for s in SAFE:
                row[f'pv{y}_s{s:g}'] = float((((tax - ref) / (1.0 + s / 100.0) ** t)[:y]).sum(axis=0).mean())
                row[f'pvo{y}_s{s:g}'] = row[f'pv{y}_s{s:g}'] + row[f'open_y{y}'] / (1.0 + s / 100.0) ** y          # with the open balance at the year, discounted


def one(sit, x, si, n, win, ret=MEAN, council=True, nph=None, adv='none', crash_k=None):
    CRASH_K[0] = crash_k
    sw.N_PHASE = nph or BASE_PHASES                                                      # the walk reads it on every run; restored below
    WIN[0], SHIFT[0], hr.H = win, (ret - MEAN) / 100.0, (130 if DRY and n <= 20 else HFULL)      # the dry run's small cells run 130 years, its full-size cells and the study 300
    pc.CTL[0] = dict(CTLS) if council else None
    hr.cs.CTX.clear()
    try:
        raw, hk, *_ = hr.run_cell(hr.cell(sit, x=x, levy='N1', adv=adv), hr.SEEDS[si], 0, n)
        row = pc.summarize(raw, hk, hr.H) if council else {}
        if council and type(hk).__name__ != 'ProCouncil':
            raise RuntimeError(f'the run built {type(hk).__mro__[:4]}, not the study hook with the control')
        horizon(raw, ret, row)
        if win is not None:
            if ARGS.stage == 'phases' and SEEN[-1][0] != SEEN[-1][1] * min(sw.N_PHASE * n, 1000):      # the walk's block holds 1,000 lines a type: 20 paths are phases x 20, 1,000 paths are walked in chunks
                raise RuntimeError(f'the death phases did not reach the window: {SEEN[-1]} lines for {sw.N_PHASE} phases and {n} paths')
        if TRACE[0]:
            row['_diag'] = trace_text(raw, NAME[0])
        return row
    finally:
        WIN[0], SHIFT[0], pc.CTL[0], sw.N_PHASE, CRASH_K[0] = None, 0.0, None, BASE_PHASES, None


def job(item):
    name, sit, x, si, n, spec, council, ret, *ph = item
    nph = ph[1] if len(ph) > 1 else None                 # ph: [window phase shift (diag), death phases, crash scenario, crash shift in years (None: the scenario code as it is)]
    adv, crash_k = (ph[2], ph[3]) if len(ph) > 3 else ('none', None)
    t0 = time.time()
    TRACE[0], PHASE[0], NAME[0] = ARGS.stage == 'diag', (ph[0] if ph else 0), f'{name} (situation {sit}, fund return {ret}, pace x {x:g})'
    TR.clear()
    SEEN.clear()
    try:
        row = one(sit, x, si, n, None if spec is None else arm(*spec), ret=ret, council=council, nph=nph, adv=adv, crash_k=crash_k)
    except Exception as e:
        import traceback
        print('FAILED', item[:5], repr(e)[:300], flush=True)
        traceback.print_exc()
        return item, None, repr(e)[:300]
    row.update(adv=adv, crash_shift='' if crash_k is None else crash_k, rss_mb=resource.getrusage(resource.RUSAGE_SELF).ru_maxrss // 1024, phases=nph or BASE_PHASES, arm=name, sit=sit, x=x, seed=hr.SEEDS[si], paths=n, years=hr.H, council='pro' if council else 'none', ret=ret, seconds=round(time.time() - t0, 1))
    print('done', item[:5], f'{time.time() - t0:.0f} s', flush=True)
    return item, row, None


def label(m, s, b, d=0.0, f=0.0, sel='even'):
    return f'{m}-{s}-{b}' + (f'-d{d:g}' if d else '') + (f'-f{f:g}' if f else '') + ('' if sel == 'even' else f'-{sel}')


def jobs():
    """The cells of the stage (an item: label, situation, pace, seed index, paths, arm spec, council, fund return). A0 is `n1-sync-overlay` (a window of one is the run without the lever, tested)."""
    N = 20 if DRY else 1_000
    S = range(1 if DRY else len(hr.SEEDS))
    plain = lambda m, st, b: (m, st, b, 0.0, 0.0, 'even')
    arms = [plain(*a) for a in ARM_ROWS] + [(m, st, b, 0.0, 0.0, 'volatile') for m in ('even',) for st in wn.STAGGERS for b in wn.BASES]
    cut = [plain(m, st, 'overlay') for m, st in (('n1', 'sync'), ('n2', 'sync'), ('n3', 'sync'), ('n5', 'sync'), ('n7', 'sync'), ('even', 'sync'), ('even', 'stagger'))]   # the fund at 3.5 beside 4.74
    sweep = [(m, st, 'overlay', d, f, 'even') for m, st in (('n3', 'sync'), ('n5', 'sync'), ('n7', 'sync'), ('even', 'stagger')) for d in (1.0, 2.0, 3.5, MEAN) for f in (0.0, 0.5)]
    sweep += [(m, st, 'overlay', 0.0, f, 'even') for m, st in (('n3', 'sync'), ('n5', 'sync'), ('n7', 'sync'), ('even', 'stagger')) for f in (0.25, 0.5)]
    if ARGS.stage == 'diag':                                                    # the guru's ruling 1 on n3 sync in situation b: one seed, pace x 34, both fund returns; the phase of the originals' first windows shifted 0, 1, 2 (heirs untouched)
        n3 = plain('n3', 'sync', 'overlay')
        tr = [('b', n3, k, r) for r in (MEAN, 3.5) for k in (0, 1, 2)] + [('b', plain(*a, 'overlay'), 0, r) for r in (MEAN, 3.5) for a in (('n3', 'stagger'), ('n2', 'sync'), ('n5', 'sync'), ('n1', 'sync'))] + [('a', n3, k, MEAN) for k in (0, 1, 2)] + [('a', n3, 0, 3.5)]
        return [(label(*a) + (f'#ph{k}' if k else ''), sit, 34.0, 0, N, a, True, r, k) for sit, a, k, r in tr]
    if ARGS.stage in ('stress', 'stress10'):                                    # rulings 6 and 9 of 2026-12-20: the crashes on the calendar the test supports (15 phases); the 10-phase comparison shifts the crash 0, 1, 2 years
        nS = ARGS.seeds or len(hr.SEEDS)
        ten = ARGS.stage == 'stress10'
        base = [plain('n1', 'sync', 'overlay'), plain('n3', 'sync', 'overlay'), plain('n3', 'stagger', 'overlay')] if ten else [plain('n1', 'sync', 'overlay'), plain('n3', 'sync', 'overlay'), plain('n5', 'sync', 'overlay'), plain('even', 'stagger', 'overlay'), plain('even', 'sync', 'overlay'), plain('long', 'stagger', 'overlay')]
        variants = base + ([] if ten else [(m, s, b, 2.0, 0.5, 'even') for m, s, b, *_ in base[1:]])     # the labelled premium d 2, phi1 0.5 on the window arms
        advs = ('A1', 'A2', 'A3', 'A4') if ten else ('none', 'A1', 'A2', 'A3', 'A4')
        ks = (0, 1, 2) if ten else (None,)
        if DRY:                                                                 # the smallest cell per arm, a stress each, the shift-0 pairs, and one full-size cell per calendar
            cells = [(label(*a) + f'@{adv}', 'a', 34.0, 0, 20, a, True, MEAN, 0, ARGS.phases, adv, None) for a, adv in zip(variants, ('A1', 'A2', 'A3', 'A4') * 4)]
            for adv in ('A1', 'A2', 'A3', 'A4'):                                # shift 0 against the scenario code as it is, at 20 paths, 130 years, window and no window
                for a in (base[0], base[1]):
                    cells += [(label(*a) + f'@{adv}@k0', 'a', 34.0, 0, 20, a, True, MEAN, 0, ARGS.phases, adv, 0), (label(*a) + f'@{adv}@kN', 'a', 34.0, 0, 20, a, True, MEAN, 0, ARGS.phases, adv, None)]
            return cells + [(label(*base[1]) + '@full-A4', 'a', 34.0, 0, 1_000, base[1], True, MEAN, 0, ARGS.phases, 'A4', None)]
        sits = SITS if ARGS.sit == 'ab' else (ARGS.sit,)
        return [(label(*a) + ('' if k is None else f'#k{k}'), sit, 34.0, i, 1_000, a, True, r, 0, ARGS.phases, adv, k) for sit in sits for i in range(nS) for r in (MEAN, 3.5) for adv in advs for k in ks for a in variants]
    if ARGS.stage == 'phases':                                                  # ruling 4 of 2026-12-20: is the n3 sync result the three-year death calendar? the arms at 10 (the model, to the digit), 15 and 30 phases
        arms5 = [('A0', None), *[(label(*a), a) for a in (plain('n1', 'sync', 'overlay'), plain('n3', 'sync', 'overlay'), plain('n3', 'stagger', 'overlay'), plain('n5', 'sync', 'overlay'))]]
        if DRY:                                                                 # the smallest cell per arm at the job's phases, and one full-size cell at 10, 15 and 30 (the timing and the memory)
            cells = [(f'{nm}@p{ARGS.phases}', 'a', 34.0, 0, 20, a, True, MEAN, 0, ARGS.phases) for nm, a in arms5]
            return cells + [(f'n3-sync-overlay@full-p{k}', 'a', 34.0, 0, 1_000, plain('n3', 'sync', 'overlay'), True, MEAN, 0, k) for k in (10, 15, 30)]
        sits = SITS if ARGS.sit == 'ab' else (ARGS.sit,)
        return [(nm, sit, 34.0, i, 1_000, a, True, r, 0, ARGS.phases) for sit in sits for i in range(len(hr.SEEDS)) for r in (MEAN, 3.5) for nm, a in arms5]
    if DRY:
        a0 = plain('n1', 'sync', 'overlay')
        small = arms + [('n5', 'sync', 'overlay', 1.0, 0.0, 'even'), ('even', 'stagger', 'delta', 1.0, 0.25, 'even'), ('n5', 'sync', 'overlay', MEAN, 0.0, 'even')]
        cells = [(label(*a), 'a', 34.0, 0, N, a, True, MEAN) for a in small]
        cells += [(label(*a) + '@equiv', 'a', 34.0, 0, N, a, False, MEAN) for a in (a0, plain('n5', 'sync', 'overlay'), plain('even', 'stagger', 'overlay'), plain('n3', 'sync', 'overlay'))]
        cells += [(label(*a) + '@full', 'a', 34.0, 0, 1_000, a, True, MEAN) for a in (a0, ('even', 'stagger', 'delta', 1.0, 0.25, 'even'))]
        return cells
    if ARGS.stage == 'premium':
        return [(label(*a), sit, 34.0, i, N, a, True, MEAN) for sit in SITS for i in S for a in sweep]
    cells = [(label(*a), sit, x, i, N, a, True, MEAN) for sit in SITS for x in XS for i in S for a in arms]
    return cells + [(label(*a) + '@r3.5', sit, 34.0, i, N, a, True, 3.5) for sit in SITS for i in S for a in cut]


def fmt(v):
    if isinstance(v, str) or v is None:
        return v or ''
    v = float(v)
    return '' if v != v else (str(int(v)) if v == int(v) and abs(v) < 1e9 else f'{v:.6g}')


def main():
    t0 = time.time()
    js = jobs()[:ARGS.limit or None]
    print(f'446c: {len(js)} cells, workers {ARGS.workers}, dry {DRY}', flush=True)
    res = list(mp.get_context('fork').Pool(ARGS.workers, maxtasksperchild=1).imap_unordered(job, js, chunksize=1)) if ARGS.workers > 1 else [job(j) for j in js]
    ok = [r for _, r, e in res if r is not None]
    failed = [dict(job=list(map(str, i[:5])), why=e) for i, r, e in res if r is None]
    head = ['arm', 'sit', 'x', 'seed', 'paths', 'years', 'council', 'ret']
    dg = sorted((r['sit'], r['ret'], r['arm'], r.pop('_diag')) for r in ok if '_diag' in r)
    ok.sort(key=lambda r: tuple(str(r[k]) for k in head))
    if dg:
        (OUT / 'diag.md').write_text('# 446c ruling 1: the n3 trace (one seed, 1,000 paths, pace x 34, proactive council)\n\nphase: `#phK` shifts the first windows of the original lines by K years (the heirs keep their clock); a diagnostic in this driver, no lever. orig close and heir close are the shares of the walk\'s lines closing a window that year; deaths the share flushed.\n\n' + '\n'.join(t for *_, t in dg), encoding='utf-8')
    cols = head + sorted({k for r in ok for k in r} - set(head))
    with open(OUT / 'cells.csv', 'w', newline='\n') as fh:
        fh.write(','.join(cols) + '\n')
        for r in ok:
            fh.write(','.join(fmt(r.get(c)) for c in cols) + '\n')
    bad = {}
    by = {r['arm']: r for r in ok}
    if DRY:
        ref = by.get('n1-sync-overlay@equiv')
        for k, r in by.items():
            if k.endswith('@equiv') and ref is not None and r is not ref:
                for y in YEARS:
                    a, b = ref.get(f'pv{y}_s0'), r.get(f'pv{y}_s0', 0.0) + r.get(f'open_y{y}', 0.0)
                    if a is not None and abs(a - b) > 1e-9 * max(1.0, abs(a)):
                        bad[f'{k} y{y}'] = (a, b)
    if DRY and ARGS.stage in ('stress', 'stress10'):                          # shift 0 equals the scenario code as it is, to the digit, in every number the cell holds
        for k0, r in by.items():
            if k0.endswith('@k0') and k0[:-3] + '@kN' in by:
                q = by[k0[:-3] + '@kN']
                for c in sorted((set(r) | set(q)) - {'seconds', 'rss_mb', 'arm', 'crash_shift'}):
                    u, v = r.get(c), q.get(c)
                    if u != v and not (u != u and v != v):
                        bad[f'shift0 {k0} {c}'] = (r.get(c), q.get(c))
    full = {r['arm']: [r['seconds'], r['rss_mb']] for r in ok if '@full' in r['arm']}
    meta = dict(stage=ARGS.stage, dry=DRY, cells=len(js), failed=failed, equivalence_bad=bad, equivalence_ok=None if not DRY else not bad and not failed, full_size_seconds=full, wall_s=round(time.time() - t0, 1), horizon=HFULL)
    (OUT / 'meta.json').write_text(json.dumps(meta, indent=1, sort_keys=True), encoding='utf-8')
    print(json.dumps(meta, indent=1, sort_keys=True), flush=True)
    if failed:
        sys.exit(1)
    if bad:
        sys.exit(f'EQUIVALENCE UNIT FAILED (an overlay arm with no premium must carry the annual PV, s = 0; shift 0 must equal the unshifted crash): {bad}')


if __name__ == '__main__':
    main()
