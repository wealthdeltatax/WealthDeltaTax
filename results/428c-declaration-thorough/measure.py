"""428c S2: final wealth and government receipts against the declaration ratio alpha, on the headline point cell (results/292c-headline/run.py: household arm, unreactive council, x 10, N1, 300 years). ANALYSIS ONLY.
  python -I results/428c-declaration-thorough/measure.py [--paths 200] [--workers 2] [--only grid,mix,persist,haircut]      (from the repo root; NPY_DISABLE_CPU_FEATURES=X86_V4)
Writes measure.csv: one row per (set, situation, mix, alpha, opening, persist, haircut). report.py turns it into measure.md.
FINAL WEALTH is each line's wealth at its first death after the model's settlement (two dies at years 3 to 30, ten phases), per adult; the CURRENT SYSTEM is the same account and paths with a zero WDT rate, then inheritance
tax on the estate at death (40% above 500,000 pounds: nil-rate 325,000 plus residence 175,000, pensions in from April 2027, held constant in real terms; no taper, spouse or other relief). In the WDT world the same inheritance
tax is scaled by (1 - share retired) at the year of death, path by path. No other retired tax is returned to households (within 30 years only stamp duty is partly retired: omitted, which understates WDT-world wealth).
GOVERNMENT: present value of net WDT receipts (true value) at three rates: safe 2.40% real (BoE 20-year real spot, 15 Dec 2026), fund 4.74%, social 3.0/2.5/2.25% (Green Book, October 2026; 2.25% held beyond year 125, where the
Green Book gives no rate)."""
import argparse
import copy
import csv
import importlib.util
import multiprocessing as mp
import sys
from dataclasses import replace
from pathlib import Path

ap = argparse.ArgumentParser()
ap.add_argument('--paths', type=int, default=200)
ap.add_argument('--workers', type=int, default=2)
ap.add_argument('--only', default='grid,mix,persist,haircut')
ARGS = ap.parse_args()
sys.path.insert(0, 'model')
sys.argv = ['x', '--workers', '1', '--mode', 'full', '--confirm-full', '392c', '--suite', 'run9']      # the headline driver reads its settings at import; nothing runs (its stages are under __main__)
_s = importlib.util.spec_from_file_location('headline', 'results/292c-headline/run.py')
H = importlib.util.module_from_spec(_s)
sys.modules['headline'] = H
_s.loader.exec_module(H)
import numpy as np
from model_v3.core import declare as dc
from model_v3.core import revenue as rv
from model_v3.runner import runner as R

# mix name: (fungible share f, self-declared share of the fungible, of the non-fungible). None: the register's 50/25/8/17.
MIXES = dict(business=(0.33, 8 / 58, 17 / 42), register=None, ons=(0.22, 8 / 58, 17 / 42), business_little=(0.33, 0.1, 0.1), ons_little=(0.22, 0.1, 0.1), ons_all=(0.22, 1.0, 1.0), full_self=(0.33, 1.0, 1.0))
GRID = (0.1, 0.25, 0.5, 0.6, 0.75, 0.8, 0.9, 0.95, 1.0, 1.05, 1.1, 1.25, 1.5, 2.0, 3.0, 5.0)
SHORT = (0.5, 0.8, 0.9, 1.0, 1.1, 1.25, 2.0)
HAIR = (0.0, 0.05, 0.10, 0.15, 0.20)
TAXES = ('tax', 'refund', 'death_tax', 'heir', 'death_B', 'death_D')
NIL, IHT = 0.5, 0.4                                                                                    # millions of pounds per adult
STATE = dict(mix=None, zero=False, cut=0.0)
_shaped, _walk = R.shaped, rv.run_lines


def shaped(ctx, theta, ratio):
    b = _shaped(ctx, theta, ratio)
    m = STATE['mix'] and MIXES[STATE['mix']]
    if not m:
        return b
    f, sc, sd = m
    return replace(b, V0={r: b.wealth * s for r, s in dict(A=f * (1 - sc), B=(1 - f) * (1 - sd), C=f * sc, D=(1 - f) * sd).items()})


def walk(base, rate_fn, g, gdp_g, c, *a, **kw):
    if STATE['zero']:
        kw['hook'] = copy.deepcopy(kw.get('hook'))
        run = _walk(base, lambda *x, **y: 0.0 * np.asarray(rate_fn(*x, **y), float), g, gdp_g, c, *a, **kw)
    else:
        run = _walk(base, rate_fn, g, gdp_g, c, *a, **kw)
    k = 1.0 - STATE['cut']
    if k != 1.0:
        for key in TAXES + ('assessed',):
            run[key] = run[key] * k
        for part in ('rc', 'rec'):
            run['ledger'][part] = {n: v * k for n, v in run['ledger'][part].items()}
    return run


R.shaped, rv.run_lines = shaped, walk


def model(sit, mix, alpha, opening, persist, cut=0.0, zero=False):
    STATE.update(mix=mix, cut=cut, zero=zero)
    ctx0 = H.cs.context(H.SEEDS[0], H.cs.N_ALL)[0]
    object.__setattr__(ctx0, 'declare', dc.setting({'declaration': dict(alpha=alpha, open=opening, persist=persist, years=[30, 100])}))
    try:
        return H.run_cell(H.cell(sit), H.SEEDS[0], 0, ARGS.paths)[0]
    finally:
        object.__setattr__(ctx0, 'declare', None)
        STATE.update(mix=None, cut=0.0, zero=False)


def iht(estate):
    return IHT * np.maximum(estate - NIL, 0.0)


def rates(T):
    t = np.arange(1, T + 1)
    social = np.where(t <= 30, 0.030, np.where(t <= 75, 0.025, 0.0225))
    return {k: np.cumprod(1.0 / (1.0 + v)) for k, v in dict(safe=np.full(T, 0.024), fund=np.full(T, 0.0474), social=social).items()}


def records(raw, k=0):
    """What one run keeps (the taxpayer arrays of declaration type k; 0 is the only one in this study): per (phase, path, line) wealth at death net of inheritance tax, tax paid to then and year-30 wealth; receipts by (year, path)."""
    run, rp = raw.run, raw.r['repl']
    E, paid = run['death_wealth'][k], run['death_paid'][k]                                             # (phases, paths, lines)
    n = E.shape[0]
    died = [int(np.ceil((i + 1) * 30 / n)) for i in range(n)]
    phi = np.asarray(rp['phi'])[:, rp['names'].index('iht'), :]                                        # (T, P)
    keep = np.stack([1.0 - phi[y - 1] for y in died])                                                  # inheritance tax still in force at each phase's death
    if STATE['zero']:                                                                                  # the current system keeps inheritance tax in full: the replacement rule retires taxes on its
        keep = np.ones_like(keep)                                                                      # calendar even when the WDT raises nothing (428c S4's first run read a part-retired one)
    net = E - keep[:, :, None] * iht(E)
    b = raw.base
    pay = b.wealth >= b.w_min
    R_ = sum(run[k] for k in TAXES)
    gdp = raw.r['gdp']
    f = raw.r['fund']
    return dict(net=net[:, :, pay], paid=paid[:, :, pay], y30=run['type_wealth'][30][k][:, :, pay], w=np.asarray(b.adults_k)[pay], rich=np.array([str(x).startswith('RL') for x in b.labels])[pay],
                R=R_, assessed=run['assessed'], gdp=gdp, stock=f['stock'],
                nine=np.where((rp['phi_all'] >= 1 - 1e-9).any(axis=0), (rp['phi_all'] >= 1 - 1e-9).argmax(axis=0) + 1, len(rp['phi_all']) + 1),
                borrow=(f['gov_debt'].max(axis=0) > 1e-6), unpaid=(f['unpaid'].max(axis=0) > 1e-6))


def current(sit):
    """The current system on the same paths: zero WDT, inheritance tax in full."""
    r = model(sit, None, 1.0, 'honest', 'all', zero=True)
    E = r.run['death_wealth'][0]
    b = r.base
    pay = b.wealth >= b.w_min
    return dict(net=(E - iht(E))[:, :, pay], y30=r.run['type_wealth'][30][0][:, :, pay])


CUR, HON = {}, {}


def mean_ratio(a, b, w, lines):
    """Adult-weighted mean over the lines of the mean ratio over phases and paths."""
    x = (a / b).mean(axis=(0, 1))
    return float((x[lines] * w[lines]).sum() / w[lines].sum())


def ce(a, b, w, g):
    """Adult-weighted mean over lines of CE(a) / CE(b) at CRRA g, over phases and paths."""
    f = (lambda x: np.exp(np.log(x).mean(axis=(0, 1)))) if g == 1 else (lambda x: ((x / x.mean(axis=(0, 1))) ** (1 - g)).mean(axis=(0, 1)) ** (1 / (1 - g)) * x.mean(axis=(0, 1)))
    x = f(np.maximum(a, 1e-9)) / f(np.maximum(b, 1e-9))
    return float((x * w).sum() / w.sum())


def summarise(x, hon, cur):
    w, rich, every = x['w'], x['rich'], np.ones(len(x['w']), bool)
    out = {}
    for name, lines in (('', every), ('_deciles', ~rich), ('_rich', rich)):
        out['wealth_vs_honest' + name] = mean_ratio(x['net'], hon['net'], w, lines)
        out['wealth_vs_current' + name] = mean_ratio(x['net'], cur['net'], w, lines)
    out['y30_vs_honest'], out['y30_vs_current'] = mean_ratio(x['y30'], hon['y30'], w, every), mean_ratio(x['y30'], cur['y30'], w, every)
    for g in (1, 2, 4):
        out[f'ce{g}_vs_honest'] = ce(x['net'], hon['net'], w, g)
    out['share_gain'] = float((((x['net'] > hon['net'] * (1 + 1e-9)).mean(axis=(0, 1))) * w).sum() / w.sum())
    out['share_loss'] = float((((x['net'] < hon['net'] * (1 - 1e-9)).mean(axis=(0, 1))) * w).sum() / w.sum())
    for name, lines in (('_deciles', ~rich), ('_rich', rich)):
        for k, m in (('gain', x['net'] > hon['net'] * (1 + 1e-9)), ('loss', x['net'] < hon['net'] * (1 - 1e-9))):
            out[f'share_{k}{name}'] = float((m.mean(axis=(0, 1))[lines] * w[lines]).sum() / w[lines].sum())
    tot = lambda z: float((z.mean(axis=(0, 1)) * w).sum())
    out['paid_vs_honest'] = tot(x['paid']) / tot(hon['paid'])
    T = x['R'].shape[0]
    for k, d in rates(T).items():
        for h in (30, 100, T):
            pv = lambda z: float((z[:h] * d[:h, None]).sum(axis=0).mean())
            out[f'pv_{k}_{h}'] = pv(x['R']) / pv(hon['R'])
        out[f'pv_assessed_{k}_{T}'] = float((x['assessed'] * d[:, None]).sum(axis=0).mean() / (hon['assessed'] * d[:, None]).sum(axis=0).mean())
    pct = 100 * x['R'] / x['gdp']
    out['wdt_pct_gdp_1_30'], out['wdt_pct_gdp_31_100'] = float(pct[:30].mean()), float(pct[30:100].mean())
    for y in (30, 100):
        out[f'fund_stock_y{y}_vs_honest'] = float(np.median(x['stock'][y - 1] / np.where(hon['stock'][y - 1] > 0, hon['stock'][y - 1], np.nan)))
    out.update(nine_p50=float(np.median(x['nine'])), nine_p10=float(np.percentile(x['nine'], 10)), nine_p90=float(np.percentile(x['nine'], 90)), nine_never=float((x['nine'] > T).mean()),
               borrow_paths=float(x['borrow'].mean()), unpaid_paths=float(x['unpaid'].mean()))
    return {k: round(v, 6) for k, v in out.items()}


def group(job):
    """One (situation, mix): the honest run once, then each cell against it."""
    sit, mix, cells = job
    hon = records(model(sit, mix, 1.0, 'honest', 'all'))
    rows = []
    for st, alpha, opening, persist, cut in cells:
        x = hon if (alpha == 1.0 and cut == 0.0) else records(model(sit, mix, alpha, opening, persist, cut))
        rows.append(dict(set=st, sit=sit, mix=mix, alpha=alpha, opening=opening, persist=persist, haircut=cut, paths=ARGS.paths, **summarise(x, hon, CUR[sit])))
        print(sit, mix, st, alpha, opening, persist, cut, flush=True)
    return rows


def jobs():
    only, out = ARGS.only.split(','), []
    for sit in 'ab':
        for mix in MIXES:
            cells = []
            if 'grid' in only and mix in ('business', 'full_self'):
                cells += [('grid', a, o, 'all', 0.0) for o in ('alpha', 'honest') for a in GRID if a != 1.0 or o == 'alpha']
            if 'mix' in only and mix not in ('business', 'full_self'):
                cells += [('mix', a, o, 'all', 0.0) for o in ('alpha', 'honest') for a in SHORT if a != 1.0 or o == 'alpha']
            if 'persist' in only and mix == 'business':
                cells += [('persist', a, o, 'first', 0.0) for o in ('alpha', 'honest') for a in GRID if a != 1.0]
            if 'haircut' in only and mix == 'business':
                cells += [('haircut', 1.0, 'honest', 'all', h) for h in HAIR]
            if cells:
                out.append((sit, mix, cells))
    return out


if __name__ == '__main__':
    for sit in 'ab':
        CUR[sit] = current(sit)
    todo = sorted(jobs(), key=lambda j: -len(j[2]))
    out = Path('results/428c-declaration-thorough/measure.csv')
    with mp.get_context('fork').Pool(ARGS.workers) as pool, out.open('w', newline='') as fh:
        wr = None
        for rows in pool.imap_unordered(group, todo):
            for rec in rows:
                if wr is None:
                    wr = csv.DictWriter(fh, list(rec))
                    wr.writeheader()
                wr.writerow(rec)
            fh.flush()
    print('done')
