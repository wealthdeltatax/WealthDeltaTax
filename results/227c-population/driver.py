"""227c population sensitivity driver. EXPLORATORY. No model file is touched: population enters the model only through the pack (household counts, wealth totals and GDP in pounds billions,
read by core/base.py `build_base` and runner `context`), so each case below edits a copy of the pack (and ctx.gdp0) and calls `core_run` exactly as results/217c-screening/sweep.py does.
One 217c point: x 2%, n 3, E0, p 0.75, o 20 bp, median_mid (household arm), 200 paths, seed 20261118, the sweep's schedule and taxes.
Run from the repo root:  NPY_DISABLE_CPU_FEATURES=X86_V4 python -I results/227c-population/driver.py [--paths 200] [--out results/227c-population]"""
import sys, json, copy, argparse
sys.path.insert(0, 'model'); sys.path.insert(0, 'results/217c-screening')
from dataclasses import replace
import numpy as np
import sweep as SW
from model_v3.runner import runner as R, fund_switches as fs

POINT = dict(x=2, n=3, case=0, p=0.75, o=20.0)
GDP_ROWS = {('gdp', 'all')}


def scale_pack(pack, f=1.0, d1_extra=0.0):
    """Copy of the pack. f: every population-extensive row of wealth_distribution (unit thousand or gbp_bn: households, wealth_total, gain_bearing_wealth, gdp) times f (uniform growth: more adults, same
    per adult wealth and output). d1_extra: households added to decile 1 as a share of all households with no wealth and no output (the zero-wealth stress bound; wealth and GDP unchanged)."""
    tabs = {k: copy.deepcopy(v) for k, v in pack.tables.items()}
    for r in tabs['wealth_distribution']:
        if r['unit'] in ('thousand', 'gbp_bn'):
            r['value'] *= f
    if d1_extra:
        hh_all = next(r['value'] for r in tabs['wealth_distribution'] if r['variable'] == 'households' and r['band'] == 'all')
        for r in tabs['wealth_distribution']:
            if r['variable'] == 'households' and r['band'] in ('D1', 'all'):
                r['value'] += d1_extra * hh_all
    return replace(pack, tables=tabs)


def run(arm, mod, n):
    ctx, th, gr, gd = SW.setup(arm, n)
    rows = {'I-D8o': POINT['x'] / 100.0, 'I-D8l': float(POINT['n']), 'I-D8s': POINT['case'], 'I-D8q': POINT['p'], 'I-D8m': POINT['o']}
    c = replace(ctx, fund=SW.fs.setting('waterfall', SW.TAXES, rows), cache={})
    if mod:
        c = replace(c, pack=scale_pack(c.pack, mod.get('f', 1.0), mod.get('d1', 0.0)), gdp0=c.gdp0 * mod.get('gdp', mod.get('f', 1.0)))
        if mod.get('list'):                                                                    # the Rich List total (I-D4f, pounds bn) and member count (I-D4j) are absolute register inputs: scaled too
            rg = dict(c.reg)
            for i in ('I-D4f', 'I-D4j'):
                r = rg[i]
                rg[i] = replace(r, low=r.low * mod['f'], central=r.central * mod['f'], high=r.high * mod['f'])
            c = replace(c, reg=rg)
        if mod.get('adults_only'):                                                           # control: adults_k alone times f, wealth and GDP unchanged (not uniform growth)
            c = replace(c, pack=scale_pack(ctx.pack, 1.0, mod['adults_only']), gdp0=ctx.gdp0)
    raw = R.core_run(c, th, SW.SPEC, gr, gd, full=True)
    rec = SW.per_path(raw.r)
    ser = SW.series(raw, gr)
    A = float(raw.base.adults_k.sum())                                                        # thousands of adults
    f = rec['fill']
    yr = np.where(f > 0, f, 0)
    S, L = np.asarray(raw.r['fund']['S']), np.asarray(raw.r['fund']['L'])
    y50 = 49
    extra = dict(adults_k=A, gdp_bn_y1=float(np.mean(raw.r['gdp'][0])), S_bn_y50=float(S[y50].mean()), L_bn_y50=float(L[y50].mean()),
                 S_gbp_per_adult_y50=float(S[y50].mean() * 1e9 / (A * 1e3)), S_pct_gdp_y50=float(ser['S_pct_gdp'][y50].mean()),
                 refunds_paid_bn_sum=float(ser['refunds_paid'].sum(axis=0).mean()), M1_pct_gdp_y50=float(ser['M1'][y50].mean()))
    return rec, SW.agg(rec), extra


def flat(d, p=''):
    for k, v in d.items():
        if isinstance(v, dict):
            yield from flat(v, f'{p}{k}.')
        elif isinstance(v, (list, tuple)):
            for i, x in enumerate(v):
                yield f'{p}{k}[{i}]', x
        else:
            yield p + k, v


EXT_AGG = ('unpaid_gbp_bn_sum_mean', 'political_gbp_bn_sum_mean', 'l_backstop_draw_mean')       # pounds-billions amounts: they scale with the economy, so a uniform-growth run is divided by f first
EXT_PATH = ('unmet', 'unpaid', 'dL_refund', 'dL_S', 'dL_plan', 'dL_repl', 'cost_paid', 'release', 'extra_used')


def compare(a, b, f=1.0):
    """Largest change between two aggregate-measure dicts (relative to max(|a|, 1), so a share of 0.01 moving by 0.01 reads as 0.01) and the largest per-path array change (relative)."""
    fa, fb = dict(flat(a)), dict(flat(b))
    worst = (0.0, '')
    for k in fa:
        x, y = fa[k], fb[k]
        if y is not None and k in EXT_AGG:
            y = y / f
        if x is None and y is None:
            continue
        if x is None or y is None:
            worst = max(worst, (1e9, k + ' (None vs value)'))
            continue
        e = abs(float(x) - float(y)) / max(abs(float(x)), 1.0)
        worst = max(worst, (e, k))
    return worst


def per_path_diff(ra, rb, f=1.0):
    w = (0.0, '')
    for k in ra:
        x, y = np.asarray(ra[k], float), np.asarray(rb[k], float) / (f if k in EXT_PATH else 1.0)
        e = float(np.max(np.abs(x - y) / np.maximum(np.abs(x), 1.0))) if x.size else 0.0
        w = max(w, (e, k))
    return w


# cumulative net inflow of adults over 25 and 50 years as a share of 2024 GB adults 16+ (55.142m): ONS long-term net international migration from mid-2027, UK, a year:
# low 105k, principal 230k, high 455k; (all inflow counted as adult; UK flow over a GB base; two years before 2027 not counted). An upper bound on dilution: the stock is added at once.
ADULTS_2024 = 55142140
INFLOW = {'low': 105e3, 'principal': 230e3, 'high': 455e3}

if __name__ == '__main__':
    ap = argparse.ArgumentParser(); ap.add_argument('--paths', type=int, default=200); ap.add_argument('--out', default='results/227c-population')
    a = ap.parse_args()
    out = {}
    for arm in ('legacy', 'household'):
        res = {}
        cases = {'base': None, 'uniform_x1.25': dict(f=1.25), 'uniform_x2': dict(f=2.0), 'uniform_x1.25_list_scaled': dict(f=1.25, list=True), 'uniform_x2_list_scaled': dict(f=2.0, list=True), 'control_adults_only_+25%': dict(adults_only=0.25)}
        for yrs in (25, 50):
            for v, per in INFLOW.items():
                cases[f'zero_wealth_{v}_{yrs}y'] = dict(d1=per * yrs / ADULTS_2024)
        for name, mod in cases.items():
            res[name] = run(arm, mod, a.paths)
            print(arm, name, flush=True)
        base_rec, base_agg, base_x = res['base']
        out[arm] = {}
        for name, (rec, ag, ex) in res.items():
            f = (cases[name] or {}).get('f', 1.0)
            wm, wk = compare(base_agg, ag, f)
            pm, pk = per_path_diff(base_rec, rec, f)
            out[arm][name] = dict(measures=ag, extra=ex, max_change_aggregate=dict(value=wm, measure=wk), max_change_per_path=dict(value=pm, array=pk))
    json.dump(dict(point=POINT, paths=a.paths, seed=SW.SEED, schedule=SW.SPEC, results=out), open(f'{a.out}/results.json', 'w'), indent=1)
    print('done')
