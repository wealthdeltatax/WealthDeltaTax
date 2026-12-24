"""433c S1: why the assessed gain tax falls when the pension-gain lien is on (brief 433c; follows 425c, results/425c-pension-lien/). ANALYSIS ONLY: nothing under `model/` changes.
The 425c cells: situation a, levy coupled to retirement (411c), holder settings central, x 10, end threshold GBP 150k, productivity none, 1,000 paths, seed 20261118, 300 years; the payment threshold index gdp_pc (the cell 425c names: assessed 699.1 off, 625.1 on)
and none (held in pounds: 1,278.2 off, 1,012.7 on) = 4 cells, the switch `pension_gain_lien` off and on. 425c's driver is loaded for its patches (the switch, the threshold index, the route and lien counters, themselves 421c's tap patches), not copied; this one adds a recorder on
`kernel.assess` that keeps, per year and per wealth line (the 14 lines of the base), mean over paths, in billions of pounds, for all lines and for the lines with no units on any route ("unit-free", the 425c group): the gain tax assessed (rate x delta, positive part), the refund assessed
(the negative part), the line's wealth W_new that assess reads (units on the routes plus the pension, before the lien is netted), the pension, the positive delta, and the tax carried to the lien (the pension before less after: the callback's `book.pen - ex`).
EARLY CHECK (433c): switch off, index gdp_pc: assessed 699.1, charged to no route 294.0, breach 22.7% (425c). The run writes its outputs first and then exits non-zero if the check fails.
Actions only (but --smoke: 20 paths, 150 years): NPY_DISABLE_CPU_FEATURES=X86_V4 python -I results/433c-pension-lien-default/run.py --workers N --out out [--smoke]   (by hand: PYTHONPATH=model, no -I)"""
import sys, os, csv, json, time, argparse, importlib.util
from multiprocessing import Pool
ap = argparse.ArgumentParser()
ap.add_argument('--workers', type=int, default=1)
ap.add_argument('--out', default='out')
ap.add_argument('--smoke', action='store_true', help='20 paths, 150 years: a check of the driver, not the study')
ARGS = ap.parse_args()
sys.path.insert(0, 'model')
sys.path.insert(0, 'results/421c-receipts-trace')
_argv = sys.argv
sys.argv = ['x', '--workers', '1', '--out', '/tmp/_pl_unused'] + (['--smoke'] if ARGS.smoke else [])                       # 425c's driver parses its own arguments at import; its main() does not run
_s = importlib.util.spec_from_file_location('pl425', 'results/425c-pension-lien/run.py')
pl = importlib.util.module_from_spec(_s)
sys.modules['pl425'] = pl
_s.loader.exec_module(pl)
sys.argv = _argv
import numpy as np

rc, K = pl.rc, pl.K
TR, PEND2 = {}, {}
METRICS = ('ASSESSED', 'REFUND', 'WNEW', 'PEN', 'DELTAUP', 'CARRIED')


def byline(x, tap):
    """(L,) billions of pounds, mean over the paths: a per-line array of one call (the lines, over the phases the call holds), weighted by the lines' adults as rc._agg is, not summed over the lines."""
    k, L = tap.k, len(tap.base.labels)
    x = np.asarray(x, float) + np.zeros(tap.P * L * (1 if np.shape(x)[0] == tap.P * L else k))
    kk = x.shape[0] // (tap.P * L)
    w = np.tile(tap.base.weights / k, kk) * tap.base.adults_k.sum()
    m = w[:, None] * x.reshape(kk, tap.P, L).transpose(0, 2, 1).reshape(kk * L, tap.P)
    return m.reshape(kk, L, tap.P).sum(axis=0).mean(axis=1)


_assess_prev = K.assess


def _assess(book, *a, **k):
    nou = sum(np.asarray(book.R[r]['f'], float) for r in book.routes) == 0.0                                               # no units on any route (the 425c group), as 421c's spy defines it
    pen0 = np.asarray(book.pen, float) * np.ones(book.n)
    w0 = sum(np.asarray(book.R[r]['f'], float) * np.asarray(book.R[r]['dd'], float) for r in book.routes) + pen0           # the line's wealth that assess reads (before the lien is netted)
    fl = _assess_prev(book, *a, **k)
    tap, pre = rc.SPY[-1], 'd_' if rc.DEATH[0] else ''
    L, dl = np.asarray(fl.L, float) * np.ones(book.n), np.asarray(fl.delta, float) * np.ones(book.n)
    pen1 = np.asarray(book.pen, float) * np.ones(book.n)
    vals = dict(ASSESSED=np.maximum(L, 0.0), REFUND=np.maximum(-L, 0.0), WNEW=np.maximum(w0, 0.0), PEN=pen0, DELTAUP=np.maximum(dl, 0.0), CARRIED=np.maximum(pen0 - pen1, 0.0))
    for g, m in (('all', np.ones(book.n, bool)), ('nou', nou)):
        for name, v in vals.items():
            PEND2[f'{pre}{name}|{g}'] = PEND2.get(f'{pre}{name}|{g}', 0.0) + byline(np.where(m, v, 0.0), tap)
    return fl


_year_prev = rc.Spy.year


def _year(self, i, t, w0, tax):
    _year_prev(self, i, t, w0, tax)
    for key, v in PEND2.items():
        TR.setdefault(key, np.zeros((self.w0.shape[0], len(v))))[t - 1] += v
    PEND2.clear()


CUR = [0]
_year2 = _year


def _yearT(self, i, t, w0, tax):
    CUR[0] = t                                                                                                             # the ledger is read right after the tap's year call, for the same year
    _year2(self, i, t, w0, tax)


_HH = importlib.import_module('model_v3.runner.arm').HouseholdHook
_lien_prev = _HH.lien


def _lien(self):
    d = _lien_prev(self)
    tap = rc.SPY[-1]
    for k, v in dict(d, PK=self.PK, setp=self.set_p, setc=self.set_c).items():                                                                              # the public ledger by line (132c) and the kernel's part PK: balance, new, accrued, settled, written off
        b = byline(np.zeros_like(np.asarray(self.PL, float)) + v, tap)
        TR.setdefault('LED_' + k, np.zeros((tap.w0.shape[0], len(b))))[CUR[0] - 1] += b
    return d


K.assess, rc.Spy.year, _HH.lien = _assess, _yearT, _lien
CELLS = [c for c in pl.CELLS if c['eff'] == {} and c['ix'] in ('gdp_pc', 'none')]                                       # productivity none; the two threshold indexes; off and on


def run(c):
    TR.clear(), PEND2.clear()
    row = pl.run(c)
    keep = {k: np.round(v, 6).tolist() for k, v in TR.items()}
    return row, dict(cell=c['name'], labels=list(rc.SPY[-1].base.labels), years=int(next(iter(TR.values())).shape[0]) if TR else 0, series=keep)


def main():
    os.makedirs(ARGS.out, exist_ok=True)
    t0 = time.time()
    if ARGS.workers > 1:
        with Pool(min(ARGS.workers, len(CELLS))) as pool:
            res = pool.map(run, CELLS, chunksize=1)
    else:
        res = [run(c) for c in CELLS]
    rows = [r for r, _ in res]
    keys = list(rows[0])
    with open(f'{ARGS.out}/cells.csv', 'w', newline='') as fh:
        w = csv.DictWriter(fh, fieldnames=keys)
        w.writeheader()
        for r in rows:
            w.writerow({k: (f'{v:.10g}' if isinstance(v, (float, np.floating)) else v) for k, v in r.items()})
    json.dump({t['cell']: t for _, t in res}, open(f'{ARGS.out}/traces.json', 'w'))
    by = {r['cell']: r for r in rows}
    off = by['none_gdp_pc_off']
    meta = dict(cells=len(rows), paths=pl.N, seed=pl.SEED, smoke=ARGS.smoke, wall_s=round(time.time() - t0), lo=pl.LO, hi=pl.HI,
                early=dict(assessed=round(off['assessed_bn'], 1), uncharged=round(off['charged_to_nothing_bn'], 1), breach=round(off['breach_pct'], 1)))
    json.dump(meta, open(f'{ARGS.out}/meta.json', 'w'), indent=1)
    if not ARGS.smoke:
        bad = {}
        if abs(round(off['assessed_bn'], 1) - 699.1) > 0.15 or abs(round(off['charged_to_nothing_bn'], 1) - 294.0) > 0.15:
            bad['425c'] = (off['assessed_bn'], off['charged_to_nothing_bn'])
        if abs(round(off['breach_pct'], 1) - 22.7) > 0.05:
            bad['breach'] = off['breach_pct']
        if bad:
            sys.exit(f'EARLY CHECK FAILED: {bad} against 425c (699.1 assessed, 294.0 to nothing, breach 22.7)')


if __name__ == '__main__':
    main()
