"""428c: a ROUGH sweep of the route mix (A, B, C, D) against a fixed declaration ratio, on the headline point cell (results/292c-headline/run.py: household arm, unreactive council, x 10, N1, 300 years). Analysis only; nothing under model/ changes.
  python -I results/428c-declaration-thorough/sweep.py --sit a [--paths 200] [--check]      (from the repo root; NPY_DISABLE_CPU_FEATURES=X86_V4)
The route mix is patched into the base here (V0 by route = wealth x share); in the household arm it applies to NON-PENSION wealth. MIXES: the fungible share f (Routes A and C) is anchored on UK composition, the self-declared
shares of each class (sC, sD) are not: no UK data say what people would self-declare. --check: two honest types at half each must equal the run without the lever, then stop."""
import argparse
import csv
import importlib.util
import sys
from dataclasses import replace
from pathlib import Path

ap = argparse.ArgumentParser()
ap.add_argument('--sit', required=True, choices=('a', 'b'))
ap.add_argument('--paths', type=int, default=200)
ap.add_argument('--check', action='store_true')
A = ap.parse_args()
sys.path.insert(0, 'model')
sys.argv = ['x', '--workers', '1', '--mode', 'full', '--confirm-full', '392c', '--suite', 'run9']      # the headline driver reads its settings at import; nothing runs (its stages are under __main__)
_s = importlib.util.spec_from_file_location('headline', 'results/292c-headline/run.py')
H = importlib.util.module_from_spec(_s)
sys.modules['headline'] = H
_s.loader.exec_module(H)
import numpy as np
from model_v3.core import declare as dc
from model_v3.runner import runner as R

# register: I-D13a..d central (50/25/8/17). ons: WAS 2020-22, net financial 14 of non-pension 64 = 0.22. business: WTC evidence paper 1, Table 1, 2016-18: (financial 1.7 + business 1.0) / 8.3 = 0.33.
F = dict(register=0.58, ons=0.22, business=0.33)
MIXES = [('register', 0.58, 8 / 58, 17 / 42), ('ons', 0.22, 8 / 58, 17 / 42), ('business', 0.33, 8 / 58, 17 / 42), ('business_all_self', 0.33, 1.0, 1.0), ('business_little_self', 0.33, 0.1, 0.1)]
CASES = [(1.0, 'alpha'), (0.8, 'alpha'), (0.8, 'honest'), (1.25, 'alpha'), (1.25, 'honest'), (0.5, 'alpha')]
_shaped = R.shaped
MIX = [None]


def shaped(ctx, theta, ratio):
    b = _shaped(ctx, theta, ratio)
    return b if MIX[0] is None else replace(b, V0={r: b.wealth * s for r, s in MIX[0].items()})


R.shaped = shaped
YEARS = (30, 100, 300)


def run(declare):
    ctx0 = H.cs.context(H.SEEDS[0], H.cs.N_ALL)[0]
    object.__setattr__(ctx0, 'declare', declare)
    try:
        return H.run_cell(H.cell(A.sit), H.SEEDS[0], 0, A.paths)[0]
    finally:
        object.__setattr__(ctx0, 'declare', None)


def row(raw):
    r, f, rp = raw.r, raw.r['fund'], raw.r['repl']
    first = lambda phi: np.where((phi >= 1 - 1e-9).any(axis=0), (phi >= 1 - 1e-9).argmax(axis=0) + 1, len(phi) + 1)
    pay = raw.base.wealth >= raw.base.w_min
    w = np.where(pay, raw.base.adults_k, 0.0)
    out = dict(wdt_1_30=r['M1a'][:30].mean(), wdt_31_100=r['M1a'][30:100].mean(), nine_year_p50=np.median(first(rp['phi_all'])), nine_year_p90=np.percentile(first(rp['phi_all']), 90),
               nine_never=(first(rp['phi_all']) > r['M1'].shape[0]).mean(), borrow_paths=(f['gov_debt'].max(axis=0) > 1e-6).mean(), borrow_peak_pct_gdp_p90=np.percentile(100 * (f['gov_debt'] / r['gdp']).max(axis=0), 90),
               unpaid_paths=(f['unpaid'].max(axis=0) > 1e-6).mean(), fund_pct_gdp_y100=np.median(100 * f['stock'][99] / r['gdp'][99]))
    for y in YEARS:
        out[f'payer_wealth_y{y}'] = (raw.run['type_wealth'][y][0].mean(axis=0) @ w).mean() / w.sum() if 'type_wealth' in raw.run else np.nan
    return {k: round(float(v), 5) for k, v in out.items()}


if A.check:
    off = row(run(None))
    two = run(dc.setting({'declaration': {'alpha': [1.0, 1.0], 'share': [0.5, 0.5]}}))
    two = row(two)
    keys = [k for k in off if not k.startswith('payer_')]
    print({k: (off[k], two[k]) for k in keys})
    assert all(np.isclose(off[k], two[k], rtol=1e-4, atol=1e-4) for k in keys), 'two honest types differ from the run without the lever'
    print('check passed')
    raise SystemExit

out = Path(f'results/428c-declaration-thorough/sweep_{A.sit}.csv')
with out.open('w', newline='') as fh:
    wr = None
    for name, f, sc, sd in MIXES:
        MIX[0] = None if name == 'register' else dict(A=f * (1 - sc), B=(1 - f) * (1 - sd), C=f * sc, D=(1 - f) * sd)
        mix = MIX[0] or dict(A=.50, B=.25, C=.08, D=.17)
        for alpha, how in CASES:
            d = dc.setting({'declaration': {'alpha': alpha, 'open': how, 'years': list(YEARS)}})
            rec = dict(sit=A.sit, mix=name, **{k: round(100 * v, 1) for k, v in mix.items()}, alpha=alpha, opening=how, paths=A.paths, **row(run(d)))
            if wr is None:
                wr = csv.DictWriter(fh, list(rec))
                wr.writeheader()
            wr.writerow(rec)
            fh.flush()
            print(rec, flush=True)
