"""433c S4: the base restated with the pension-gain lien on by default, and the netting arm. A study run, not a check; the model is read-only (nothing under `model/` changes).
The cells (author, 2026-12-17): the headline cell of 288c (results/292c-headline/run.py, imported, not changed; household arm, cohort lines, external anchor, backstop promise, A2 fund, levy N1, 300 years, 1,000 paths) in the situations a and b, the paces x 10 and x 34,
the three seeds of the headline (20261118, 20261125, 20261201), the council unreactive (`off`) and proactive (the base control of 364c at lag 1, `base_lag1`: results/364c-proactive-council/run.py is loaded for its study hook and `summarize`), at three lien settings:
  off    `pension_gain_lien` off: 421c's world (the gain tax of a unit-free line is charged to nothing);
  net    on, `lien_netting` net: the default since 433c (the lien is netted from the pension, so the assessment reads the net pension);
  gross  on, `lien_netting` gross: the lien is collected, accrued and settled as under net but the assessment reads the gross pension (an upper bound on receipts).
Per cell, beside `summarize`'s breach, fund and years to six and nine: the WDT receipts, the gain tax assessed, collected (positive payments) and refunded, and the lien ledger (stock at year 100, new, accrued, settled, written off), billions, mean over paths and years 91 to 100.
Two reproduction units at each setting: the 423c cell is the unreactive x 10 cell of seed 20261118 (15.1% in a and 0.5% in b at lien off); the horizon study's neutral unit (results/295c-horizon/run.py `unit`: 1,000 paths, horizon 100, scenario none, the 268c pace) gives 212 political and 2 fund failures (a), 184 and 0 (b) at lien off.
EARLY CHECK: lien off must reproduce 15.1 / 0.5 and 212 / 2, 184 / 0 (the run writes its outputs first, then exits non-zero if not). The setting reaches every context through `switches.pension_gain_lien` and `switches.lien_netting`, patched here per job (a forked process each).
Actions only (but --smoke: 20 paths, 30 years, a check that the driver runs): NPY_DISABLE_CPU_FEATURES=X86_V4 python -I results/433c-pension-lien-default/base.py --workers N --out out [--smoke]   (by hand: PYTHONPATH=model, no -I)"""
import sys, os, json, time, argparse, importlib.util, multiprocessing as mp
from pathlib import Path

ap = argparse.ArgumentParser()
ap.add_argument('--workers', type=int, default=1)
ap.add_argument('--out', default='out')
ap.add_argument('--smoke', action='store_true', help='20 paths, 30 years: a check of the driver, not the study')
ap.add_argument('--smoke-years', type=int, default=0, help='with --smoke: a longer horizon (a check that the lien setting reaches the run; the lien bites only after year 30)')
ARGS = ap.parse_args()
if ARGS.workers < 0:
    ARGS.workers = max(1, (os.cpu_count() or 2) + ARGS.workers)
sys.path.insert(0, 'model')
_argv = sys.argv
sys.argv = ['x', '--stage', 'grid', '--out', '/tmp/_pc_unused'] + (['--smoke'] if ARGS.smoke else [])                      # 364c's driver parses its own arguments at import; its main() does not run
_s = importlib.util.spec_from_file_location('pc364', 'results/364c-proactive-council/run.py')
pc = importlib.util.module_from_spec(_s)
sys.modules['pc364'] = pc
_s.loader.exec_module(pc)
sys.argv = _argv
import numpy as np
import model_v3.runner.switches as SW
import model_v3.core.revenue as RV

hr = pc.hr
if ARGS.smoke and ARGS.smoke_years:
    hr.H = ARGS.smoke_years
OUT = Path(ARGS.out)
OUT.mkdir(parents=True, exist_ok=True)
SMOKE = ARGS.smoke
N = 20 if SMOKE else 1_000
SETTINGS = {'off': (None, None), 'net': (True, None), 'gross': (True, 'gross')}                                           # lien setting -> (pension_gain_lien, lien_netting) as the switches return them
CUR = ['net']
SW.pension_gain_lien = lambda levers: SETTINGS[CUR[0]][0]
SW.lien_netting = lambda levers: SETTINGS[CUR[0]][1]
CAP = []
_run_lines = RV.run_lines
RV.run_lines = lambda *a, **k: (lambda out: (CAP.append(out), out)[1])(_run_lines(*a, **k))                                 # the lien ledger and the assessment of the cell's run
SITS, XS, SEEDI = ('a', 'b'), (10.0, 34.0), (0, 1, 2)
COUNCILS = {'off': None, 'base_lag1': dict(pc.BASE_CTL, lag=1)}


def band(a, T):
    """(P,) mean of years 91 to 100 (the last ten years when the horizon is shorter) of a (T, P) array."""
    a = np.asarray(a, float)
    hi = min(100, a.shape[0])
    return a[max(hi - 10, 0):hi].mean(axis=0)


def extras(raw):
    """Receipts, the assessment and the lien ledger of the cell (billions, mean over paths): from the run's own `run_lines` result."""
    r, T = raw.r, np.asarray(raw.r['gdp']).shape[0]
    e = dict(wdt_bn=float(band(r['wdt_bn'], T).mean()), ncalls=len(CAP))
    out = CAP[-1] if CAP else {}
    for k in ('assessed', 'tax', 'refund'):
        if k in out:
            e[{'assessed': 'assessed_bn', 'tax': 'collected_bn', 'refund': 'refunded_bn'}[k]] = float(band(out[k], T).mean())
    led = (out.get('ledger') or {}).get('rec')
    if led:
        gdp, y = np.asarray(r['gdp'], float), min(99, T - 1)
        for k in ('new', 'accr', 'settled', 'wo'):
            e[f'lien_{k}_bn'] = float(band(led[k], T).mean())
        bal = np.asarray(led['bal'], float)
        e['lien_bal_y100_bn'] = float(bal[y].mean())
        e['lien_bal_y100_pct_gdp'] = float(100.0 * (bal[y] / gdp[y]).mean())
    return e


def job(item):
    sit, x, cname, lien, si = item
    t0 = time.time()
    try:
        CUR[0] = lien
        pc.CTL[0] = COUNCILS[cname]
        hr.cs.CTX.clear()                                                                                                   # the context is cached by seed: the setting must reach a new one
        CAP.clear()
        raw, hk, _c, _t, _x = hr.run_cell(hr.cell(sit, x=x, levy='N1'), hr.SEEDS[si], 0, N)
        if pc.CTL[0] is not None and (hk.ctl is None or type(hk).__name__ != 'ProCouncil'):
            raise RuntimeError(f'the run built {type(hk).__mro__[:4]}, not the study hook with the control')
        row = pc.summarize(raw, hk, hr.H)
        row.update(extras(raw))
    except Exception as e:
        import traceback
        print('FAILED', item, repr(e)[:300], flush=True)
        traceback.print_exc()
        return item, None, repr(e)[:300]
    finally:
        pc.CTL[0] = None
    row.update(kind='cell', sit=sit, x=x, council=cname, lien=lien, seed=hr.SEEDS[si], seconds=round(time.time() - t0, 1))
    print('done', item, f'{time.time() - t0:.0f} s', flush=True)
    return item, row, None


def neutral(item):
    """The horizon study's neutral unit (results/295c-horizon/run.py `unit`) at one lien setting: 1,000 paths, horizon 100, scenario none, the 268c pace."""
    sit, lien = item
    t0 = time.time()
    try:
        CUR[0] = lien
        sys.argv = ['x', '--out', str(OUT / 'neutral'), '--no-expect-reproduction']
        (OUT / 'neutral').mkdir(parents=True, exist_ok=True)
        s = importlib.util.spec_from_file_location('hz295', 'results/295c-horizon/run.py')
        hz = importlib.util.module_from_spec(s)
        sys.modules['hz295'] = hz
        s.loader.exec_module(hz)
        rec = hz.unit(dict(name=f'neutral_{sit}_{lien}', sit=sit, horizon=100, n=N, adv='none', kind='neutral'))
        if rec['status'] != 'ok':
            raise RuntimeError(rec.get('traceback', 'unit failed')[-400:])
        row = dict(kind='neutral', sit=sit, lien=lien, paths=rec['paths'], political_failures=rec['paths'] - rec['political_ok'], fund_failures=rec['fund_failures'], x=rec['x'], seconds=round(time.time() - t0, 1))
    except Exception as e:
        import traceback
        print('FAILED neutral', item, repr(e)[:300], flush=True)
        traceback.print_exc()
        return item, None, repr(e)[:300]
    print('done neutral', item, f'{time.time() - t0:.0f} s', flush=True)
    return item, row, None


def run_item(item):
    return neutral(item[1:]) if item[0] == 'neutral' else job(item)


def fmt(v):
    if isinstance(v, str) or v is None:
        return v or ''
    v = float(v)
    return '' if v != v else (str(int(v)) if v == int(v) and abs(v) < 1e9 else f'{v:.6g}')


def main():
    t0 = time.time()
    lien = list(SETTINGS)
    cells = [(s, x, c, l, i) for s in SITS for x in XS for c in COUNCILS for l in lien for i in SEEDI]
    neut = [('neutral', s, l) for s in SITS for l in lien]
    if SMOKE:
        cells, neut = [c for c in cells if c[1] == 10.0 and c[4] == 0][:6], neut[:1]
    jobs = neut + cells
    print(f'433c S4: {len(cells)} cells and {len(neut)} neutral units, {N} paths, horizon {hr.H}, workers {ARGS.workers}', flush=True)
    res = list(mp.get_context('fork').Pool(ARGS.workers, maxtasksperchild=1).imap_unordered(run_item, jobs, chunksize=1)) if ARGS.workers > 1 else [run_item(j) for j in jobs]
    ok = [r for _, r, e in res if r is not None]
    failed = [dict(job=list(i), why=e) for i, r, e in res if r is None]
    key = lambda r: (r['kind'], r['sit'], r.get('x', 0), r.get('council', ''), r['lien'], r.get('seed', 0))
    ok.sort(key=key)
    cols = ['kind', 'sit', 'x', 'council', 'lien', 'seed'] + sorted({k for r in ok for k in r} - {'kind', 'sit', 'x', 'council', 'lien', 'seed'})
    with open(OUT / 'cells.csv', 'w', newline='\n') as fh:
        fh.write(','.join(cols) + '\n')
        for r in ok:
            fh.write(','.join(fmt(r.get(c)) for c in cols) + '\n')
    off_a = [r for r in ok if r['kind'] == 'cell' and r['lien'] == 'off' and r['council'] == 'off' and r['x'] == 10.0 and r['seed'] == hr.SEEDS[0]]
    early = {(r['sit'], 'breach'): round(r['fail_pct'], 1) for r in off_a}
    early.update({(r['sit'], 'neutral'): (r['political_failures'], r['fund_failures']) for r in ok if r['kind'] == 'neutral' and r['lien'] == 'off'})
    want = {('a', 'breach'): 15.1, ('b', 'breach'): 0.5, ('a', 'neutral'): (212, 2), ('b', 'neutral'): (184, 0)}
    bad = {f'{k[0]} {k[1]}': (early.get(k), v) for k, v in want.items() if early.get(k) != v} if not SMOKE else {}
    meta = dict(smoke=SMOKE, horizon=hr.H, paths=N, seeds=list(hr.SEEDS), cells=len(cells), neutral=len(neut), failed=failed, early={f'{k[0]} {k[1]}': v for k, v in early.items()}, early_wanted={f'{k[0]} {k[1]}': v for k, v in want.items()},
                early_ok=None if SMOKE else not bad, wall_s=round(time.time() - t0, 1))
    (OUT / 'meta.json').write_text(json.dumps(meta, indent=1, sort_keys=True), encoding='utf-8')
    print(json.dumps(meta, indent=1, sort_keys=True), flush=True)
    if failed:
        sys.exit(1)
    if bad:
        sys.exit(f'EARLY CHECK FAILED (lien off must reproduce 423c and the neutral counts): {bad}')


if __name__ == '__main__':
    main()
