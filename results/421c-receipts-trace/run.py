"""421c: why the WDT receipts barely follow the asset index (brief 421c; follows 419c, results/419c-productivity-trace/). READ-ONLY on the model: the 419c cells (288c's `cell()` and `run_cell()`, situation a, levy coupled to retirement, holder settings central, x 10, N1,
end threshold GBP 150k, 1,000 paths, seed 20261118): none, p10 (productivity 10%, capital share 0.4, asset pass 0.5), p10_full_pass (capital share 1, asset pass 1), and the payment threshold held in pounds (`none_flat`, `p10_flat`).
It keeps what revenue.run_lines returns (payers, wbase, wtau, wgain, tax, refund, the death lines) and the burden Tap's per-line record (start-of-year wealth, the delta assessed, the net), and writes, over years 91 to 100:
factors.csv (the receipts as nine factors, chain.py), bands.csv (by wealth band: payers, wealth, wealth above the threshold, the delta taxed, receipts), years.csv (the same totals year by year), lines.csv (the largest lines by receipts in none, in every cell), routes.csv (by route of the kernel: the tax assessed, paid, deferred, refunds assessed and made; in life and at a death).
Early check (419c): the receipts ratios must be 1.033 (p10), 1.029 (p10_full_pass) and 0.993 (p10_flat over none_flat), else the run stops after writing its files.
Actions only (but --smoke: 20 paths, 150 years): NPY_DISABLE_CPU_FEATURES=X86_V4 python -I results/421c-receipts-trace/run.py --workers N --out out [--smoke]   (by hand: PYTHONPATH=model, no -I)"""
import sys, os, csv, json, time, argparse, importlib.util
sys.path.insert(0, 'results/421c-receipts-trace')
ap = argparse.ArgumentParser()
ap.add_argument('--workers', type=int, default=1)
ap.add_argument('--out', default='out')
ap.add_argument('--smoke', action='store_true', help='20 paths, 150 years: a check of the driver, not the study')
ARGS = ap.parse_args()
sys.path.insert(0, 'model')
_argv = sys.argv
sys.argv = ['x', '--mode', 'full', '--confirm-full', '288c', '--workers', '1', '--out', '/tmp/_hr_unused']          # 288c's driver parses its own arguments at import; its main() does not run
_s = importlib.util.spec_from_file_location('hr', 'results/292c-headline/run.py')
hr = importlib.util.module_from_spec(_s)
sys.modules['hr'] = hr
_s.loader.exec_module(hr)
sys.argv = _argv
import numpy as np
import chain as ch

if ARGS.smoke:
    hr.H = 150
    hr.cs.ARGS.horizon = 150
N = 20 if ARGS.smoke else 1000
SEED = hr.SEEDS[0]
LO, HI = 91, 100
YEARS = (1, 5, 10, 15, 20, 25, 30, 40, 50, 60, 70, 80, 90, 100)
NLINES = 8
ROWS = (15.0, 2.0, 50.0, 41.2)                                                       # holder settings central: tau_f %, tau_h / tau_f, attributed %, native %
_theta, _cfg = hr.lt.theta_for, hr.lt.levy_cfg


def theta_for(spec, th):
    out = _theta(spec, th)
    out.update(zip(('I-D7g', 'I-D7h', 'I-D7i', 'I-D7j'), ROWS))
    return out


FLAT, CAP = dict(on=False), []
_rv = sys.modules['model_v3.core.revenue']
_run_lines = _rv.run_lines


def _tapped(*a, **k):
    out = _run_lines(*a, **({**k, 'index': 'flat'} if FLAT['on'] else k))            # the payment threshold held in pounds: run_lines scales it by the GDP index unless `index` is not 'gdp_pc' (419c's test)
    CAP.append((out, k.get('tap'), a[0]))
    return out


_rv.run_lines = _tapped
_bd, _K = sys.modules['model_v3.core.burden'], sys.modules['model_v3.core.kernel']
_Tap, _route_tax, _step_death, _assess = _bd.Tap, _K._route_tax, _K.step_death, _K.assess
DEATH, PEND, ACC = [False], {}, [0.0]


def _agg(x, tap):
    """(P,) billions: a per-line array of one call, weighted by the lines' share of adults over the phases the call holds."""
    k, L = tap.k, len(tap.base.labels)
    x = np.asarray(x, float) + np.zeros(tap.P * L * (1 if x.shape[0] == tap.P * L else k))
    kk = x.shape[0] // (tap.P * L)
    w = np.tile(tap.base.weights / k, kk) * tap.base.adults_k.sum()
    return (w[None, :] * x.reshape(kk, tap.P, L).transpose(0, 2, 1).reshape(kk * L, tap.P).T).sum(axis=1) if kk == 1 or True else None


def _spy_route(book, fl, r, Lr):
    c0, i0 = np.asarray(fl.credited.get(r, 0.0), float) * np.ones(book.n), fl.income.copy()
    _route_tax(book, fl, r, Lr)
    d = np.asarray(fl.credited.get(r, 0.0), float) * np.ones(book.n) - c0 + (fl.income - i0)     # credited pounds paid (+) or refunded (-) by route r this call; income mode adds the income paid
    tap = SPY[-1]
    pre = 'd_' if DEATH[0] else ''
    ACC[0] = ACC[0] + np.maximum(Lr, 0.0)
    for key, v in ((f'{pre}{r}_assessed', np.maximum(Lr, 0.0)), (f'{pre}{r}_paid', np.maximum(d, 0.0)), (f'{pre}{r}_refund_assessed', np.maximum(-Lr, 0.0)), (f'{pre}{r}_refunded', np.maximum(-d, 0.0))):
        PEND[key] = PEND.get(key, 0.0) + _agg(v, tap)


def _spy_assess(book, *a, **k):
    ACC[0] = 0.0
    fl = _assess(book, *a, **k)
    tap, pre = SPY[-1], 'd_' if DEATH[0] else ''
    L = np.asarray(fl.L, float)
    un = np.maximum(L, 0.0) - ACC[0]                                                                          # assessed (gain) tax that no route was charged: tot <= 0 in kernel.assess, with no pension move to fall back on
    band = np.tile(np.array(list(tap.base.band)), book.n // len(tap.base.labels))
    pen = (np.asarray(book.pen) != 0.0) | (np.asarray(book.penp) != 0.0)
    nou = sum(np.asarray(book.R[r]['f'], float) for r in book.routes) == 0.0                                    # the line holds no units on any route: only its pension is left
    for key, m in (('nounits', nou), ('units', ~nou)):
        PEND[f'{pre}UNALLOC_{key}'] = PEND.get(f'{pre}UNALLOC_{key}', 0.0) + _agg(np.where(m, un, 0.0), tap)
        PEND[f'{pre}ASSESSED_{key}'] = PEND.get(f'{pre}ASSESSED_{key}', 0.0) + _agg(np.where(m, np.maximum(L, 0.0), 0.0), tap)
    PEND[f'{pre}ADULTS_nounits'] = PEND.get(f'{pre}ADULTS_nounits', 0.0) + _agg(nou.astype(float), tap)           # thousands of adults on such lines at the assessment
    PEND[f'{pre}ADULTS_all'] = PEND.get(f'{pre}ADULTS_all', 0.0) + _agg(np.ones(book.n), tap)
    for key, m in (('nopen', ~pen), ('pen', pen), *[(str(b), band == b) for b in sorted(set(tap.base.band))]):
        PEND[f'{pre}UNALLOC_{key}'] = PEND.get(f'{pre}UNALLOC_{key}', 0.0) + _agg(np.where(m, un, 0.0), tap)
    PEND[f'{pre}ALL_assessed'] = PEND.get(f'{pre}ALL_assessed', 0.0) + _agg(np.maximum(L, 0.0), tap)             # the whole assessment the kernel makes (rate x delta, gains), before it is split over the routes
    PEND[f'{pre}ALL_refund_assessed'] = PEND.get(f'{pre}ALL_refund_assessed', 0.0) + _agg(np.maximum(-L, 0.0), tap)
    return fl


def _spy_death(*a, **k):
    DEATH[0] = True
    try:
        return _step_death(*a, **k)
    finally:
        DEATH[0] = False


SPY = []


class Spy(_Tap):
    def __init__(self, *a, **k):
        super().__init__(*a, **k)
        self.routes = {}
        SPY.append(self)

    def year(self, i, t, w0, tax):
        super().year(i, t, w0, tax)
        for key, v in PEND.items():
            self.routes.setdefault(key, np.zeros((self.w0.shape[0], self.P)))[t - 1] += v
        PEND.clear()


_bd.Tap, _K._route_tax, _K.step_death, _K.assess = Spy, _spy_route, _spy_death, _spy_assess
hr.lt.theta_for, hr.lt.levy_cfg = theta_for, lambda spec: {**_cfg(spec), 'couple': ('corporation_tax', 'business_rates')}
P10 = dict(effect_productivity_pct=10.0, effect_capital_share=0.4, effect_asset_pass=0.5)
CELLS = [dict(name='none', eff={}), dict(name='p10', eff=P10), dict(name='p10_full_pass', eff=dict(effect_productivity_pct=10.0, effect_capital_share=1.0, effect_asset_pass=1.0)),
         dict(name='none_flat', eff={}, flat=True), dict(name='p10_flat', eff=P10, flat=True)]
BASE = {'p10': 'none', 'p10_full_pass': 'none', 'p10_flat': 'none_flat'}
EXPECT = {'p10': 1.033, 'p10_full_pass': 1.029, 'p10_flat': 0.993}


def line_sums(tap, base, yy, flat, years):
    """Per group of lines, the mean over `years` (1-based) and paths of: payers (thousands of adults, W0 at or above the threshold), their wealth, their wealth above the threshold, the delta taxed on them, and the whole net (billions of pounds)."""
    k, L = tap.k, len(base.labels)
    A = base.adults_k.sum()
    om, cn = np.tile(base.weights / k, k) * A, np.tile(base.adults_k / k, k)
    band = np.array(list(base.band) * k)
    groups = {'overall': np.ones(len(band), bool), **{str(b): band == b for b in sorted(set(band))}}
    acc = {g: dict(payers=0.0, wealth=0.0, headroom=0.0, delta=0.0, gains=0.0, losses=0.0, receipts=0.0) for g in groups}
    for y in years:
        th = base.w_min * (np.ones(yy.shape[1]) if flat else yy[y - 1])            # (P,): the threshold, million pounds a person
        w0, dl, net = tap.w0[y - 1], tap.dl[y - 1], tap.net[y - 1]                 # (k L, P)
        pay = w0 >= th[None, :]
        for g, m in groups.items():
            a = acc[g]
            a['payers'] += float((cn[m, None] * pay[m]).sum(axis=0).mean())
            a['wealth'] += float((om[m, None] * w0[m] * pay[m]).sum(axis=0).mean())
            a['headroom'] += float((om[m, None] * (w0[m] - th[None, :]) * pay[m]).sum(axis=0).mean())
            a['delta'] += float((om[m, None] * dl[m] * pay[m]).sum(axis=0).mean())
            a['gains'] += float((om[m, None] * np.maximum(dl[m], 0.0) * pay[m]).sum(axis=0).mean())
            a['losses'] += float((om[m, None] * np.minimum(dl[m], 0.0) * pay[m]).sum(axis=0).mean())
            a['receipts'] += float((om[m, None] * net[m]).sum(axis=0).mean())
    for a in acc.values():
        for key in a:
            a[key] /= len(years)
    return acc


def line_means(tap, base, yy, flat, years):
    """Per base line (collapsed over the phases and paths), the mean per adult over `years` of: wealth, wealth above the threshold (zero where under it), the delta assessed and the net, million pounds."""
    k, L = tap.k, len(base.labels)
    out = {key: np.zeros(L) for key in ('wealth', 'headroom', 'delta', 'receipts')}
    for y in years:
        th = base.w_min * (np.ones(yy.shape[1]) if flat else yy[y - 1])
        for key, x in (('wealth', tap.w0[y - 1]), ('headroom', np.maximum(tap.w0[y - 1] - th[None, :], 0.0)), ('delta', tap.dl[y - 1]), ('receipts', tap.net[y - 1])):
            out[key] += x.reshape(k, L, -1).mean(axis=(0, 2))
    return {key: v / len(years) for key, v in out.items()}


def run(c):
    t0 = time.time()
    FLAT['on'], CAP[:], SPY[:] = bool(c.get('flat')), [], []
    raw, hk, ctx0, th2, x = hr.run_cell(hr.cell('a', eff=c['eff']), SEED, 0, N)
    run_d, tap, base = CAP[-1]
    assert tap is not None, 'the legacy arm has no Tap: the cell must run the household arm'
    yy = np.asarray(run_d['gdp_index'], float)
    r = raw.r
    f = ch.chain(run_d, LO, HI, r['wdt_bn'])
    led = (run_d.get('ledger') or {}).get('rec', {})
    lien = {f'lien_{k}': float(np.mean(np.asarray(v, float)[LO - 1:HI])) for k, v in led.items()}          # the pension-secured lien, billions a year (132c): accrued, the cap's excess, settled
    yrs = tuple(range(LO, HI + 1))
    b = line_sums(tap, base, yy, bool(c.get('flat')), yrs)
    gdp = np.asarray(r['gdp'], float)
    pounds_wdt = float((np.asarray(r['M1a'], float) / 100.0 * gdp)[LO - 1:HI].mean())            # 419c's receipts line, in pounds
    errs = dict(product=abs(ch.product(f) / f['receipts'] - 1.0), run_vs_pounds=abs(f['receipts'] / pounds_wdt - 1.0), tap_vs_run=abs(b['overall']['receipts'] / f['assessed_net'] - 1.0),
                payers_tap_vs_run=abs(b['overall']['payers'] / f['payers'] - 1.0))
    ybyy = {y: line_sums(tap, base, yy, bool(c.get('flat')), (y,))['overall'] for y in YEARS if y <= tap.w0.shape[0]}
    lm = line_means(tap, base, yy, bool(c.get('flat')), yrs)
    rt = {k: float(v[LO - 1:HI].mean()) for k, v in tap.routes.items()}                   # route by route, mean over years 91 to 100 and paths, billions: assessed, paid, refund assessed, refunded (d_: at a death)
    print('done', c['name'], f"{time.time() - t0:.0f} s receipts {f['receipts']:.4f}", {k: f'{v:.1e}' for k, v in errs.items()}, flush=True)
    return dict(f={**f, **lien}, b=b, y=ybyy, lm=lm, errs=errs, labels=list(base.labels), band=list(base.band), pounds=pounds_wdt, rt=rt)


def write(path, rows):
    with open(path, 'w', newline='') as fh:
        w = csv.DictWriter(fh, fieldnames=list(rows[0]))
        w.writeheader()
        for r in rows:
            w.writerow({k: (f'{v:.10g}' if isinstance(v, (float, np.floating)) else v) for k, v in r.items()})


def per_payer(a):
    n = a['payers'] if a['payers'] else float('nan')
    return dict(wealth_per_payer=a['wealth'] / n, headroom_per_payer=a['headroom'] / n, delta_per_payer=a['delta'] / n, receipts_per_payer=a['receipts'] / n)


def main():
    os.makedirs(ARGS.out, exist_ok=True)
    t0 = time.time()
    res = {c['name']: run(c) for c in CELLS}
    write(f'{ARGS.out}/factors.csv', [dict(cell=n, **{k: v for k, v in r['f'].items()}) for n, r in res.items()])
    write(f'{ARGS.out}/bands.csv', [dict(cell=n, band=g, **a, **per_payer(a)) for n, r in res.items() for g, a in r['b'].items()])
    write(f'{ARGS.out}/years.csv', [dict(cell=n, year=y, **{k: a[k] for k in ('payers', 'wealth', 'delta', 'receipts')}, wealth_per_payer=per_payer(a)['wealth_per_payer'], delta_per_payer=per_payer(a)['delta_per_payer']) for n, r in res.items() for y, a in r['y'].items()])
    keys = sorted({k for r in res.values() for k in r['rt']})
    write(f'{ARGS.out}/routes.csv', [dict(cell=n, key=k, value=r['rt'].get(k, 0.0)) for n, r in res.items() for k in keys])
    top = np.argsort(-res['none']['lm']['receipts'])[:NLINES]                                    # the same lines in every cell: the largest by receipts per adult in none
    lines = []
    for n, r in res.items():
        b = BASE.get(n, n if n.startswith('none') else None)
        for i in top:
            row = dict(line=r['labels'][i], band=r['band'][i], cell=n, **{k: float(r['lm'][k][i]) for k in ('wealth', 'headroom', 'delta', 'receipts')})
            for k in ('wealth', 'delta', 'receipts'):
                row[f'{k}_ratio'] = float(r['lm'][k][i] / res[b]['lm'][k][i]) if b and res[b]['lm'][k][i] else float('nan')
            lines.append(row)
    write(f'{ARGS.out}/lines.csv', lines)
    early = {n: round(res[n]['f']['receipts'] / res[b]['f']['receipts'], 4) for n, b in BASE.items()}
    prod = max(abs(ch.product(ch.ratios(res[n]['f'], res[b]['f'])) / (res[n]['f']['receipts'] / res[b]['f']['receipts']) - 1.0) for n, b in BASE.items())
    json.dump(dict(cells=len(res), paths=N, seed=SEED, lo=LO, hi=HI, wall_s=round(time.time() - t0), early=early, max_product_err=max(max(r['errs']['product'] for r in res.values()), prod),
                   max_tap_err=max(max(r['errs']['tap_vs_run'], r['errs']['payers_tap_vs_run']) for r in res.values()), max_pounds_err=max(r['errs']['run_vs_pounds'] for r in res.values())), open(f'{ARGS.out}/meta.json', 'w'), indent=1)
    m = json.load(open(f'{ARGS.out}/meta.json'))
    if not ARGS.smoke:
        bad = {n: v for n, v in early.items() if abs(v - EXPECT[n]) > 0.0006}
        if bad:
            sys.exit(f'EARLY CHECK FAILED: receipts ratios {bad} against 419c {EXPECT}')
    if m['max_product_err'] > 1e-8 or m['max_tap_err'] > 1e-8 or m['max_pounds_err'] > 1e-8:
        sys.exit(f'FAIL: the factors do not multiply back to the receipts, or the tap does not match run_lines: {m}')


if __name__ == '__main__':
    main()
