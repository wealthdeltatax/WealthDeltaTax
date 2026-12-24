"""252c: why 237c and 247c give different 75% boundaries at the same wealth growth. A study driver; NOTHING under `model/` changes.
237c adds an extra real holding gain to all four classes (1.82 pp for 1.1% a year of payer wealth over GDP: boundary about 5.2); 247c adds it to net financial and pension only (2.13 pp at s 50 for 1.07%: boundary 3.2). Both are
driver overrides of `arm.household_inputs` (a class -> rate dict that every line, every year, receives). This driver matches the realised growth in every case (target 1.07% a year, the 237c/247c measure: the median over
paths of ln(R10/R1)/90, R the path's mean payer wealth over GDP in years 91 to 100 and 1 to 10, calibrated by secant at x 5%) and varies four things one at a time:
  1 which class carries it (property, physical, net financial, pension, net financial + pension, all classes flat in pp, all classes scaled to each class's own gain);
  2 who carries it (all lines, payer lines only, the top lines only (opening wealth at or above 20 W_min), the body lines only (payers below that));
  3 when it arrives (constant, or the same pp-years back-loaded: a ramp 2t/(T+1));
  4 the settlement clock (read, not set: F4, the tax/refund/death split, the M1a by year modulo n).
Two mechanisms. 'gn' is 237c's and 247c's (the extra rate is added to `HouseholdHook.gn`, so the ledger's class returns carry it); 'ln' adds a per-line, per-year rate inside `HouseholdHook._gn` (the rate the household step reads;
`gn` and so the ledger's class returns are unchanged). The two are compared on the two uniform cases (`all_flat`, `finpen` against `all_flat_ln`, `finpen_ln`) and the 'ln' mechanism is used for every non-uniform case.
The fund's safe return (taken from the net financial gain in `arm.build`) is held at its 217c value in the 'gn' cases, as in 237c and 247c (it is unchanged by construction in 'ln').
Base point as 247c: household arm, `median_mid`, 217c schedule (tau_0 0.04, tau_m 0.9, k_ln 1, ratio 0.5), seed 20261118, 200 paths, n 3, p 0.75, o 20 bp, E0, x 1 to 10%.
Run from the repo root:  NPY_DISABLE_CPU_FEATURES=X86_V4 python -I results/252c-gap/gap.py [--cases a,b] [--workers 2] [--out results/252c-gap]
Writes per case under --out: `<case>.json` (the extra gain, the match error, the headline measures by x, the factors by decade at x 5%, wealth by decade, who gets the extra pounds, the M1a clock), `<case>_factors.csv`."""
import sys, json, argparse, importlib.util, time, subprocess, csv, os, multiprocessing as mp
sys.path.insert(0, 'model')
ap = argparse.ArgumentParser()
ap.add_argument('--cases', default='all')
ap.add_argument('--paths', type=int, default=200)
ap.add_argument('--workers', type=int, default=1)
ap.add_argument('--out', default='results/252c-gap')
ap.add_argument('--target', type=float, default=0.0107)
ARGS = ap.parse_args()                                              # before the screening modules load: sweep_series3 rewrites sys.argv at import
from model_v3 import numerics  # noqa: F401  (before numpy: the numerics path, 169c)
from dataclasses import replace
import numpy as np


def _load(name, path):
    s = importlib.util.spec_from_file_location(name, path)
    m = importlib.util.module_from_spec(s)
    s.loader.exec_module(m)
    return m


sw = _load('sw', 'results/217c-screening/sweep.py')
tr = _load('tr', 'results/235c-rate-trace/trace.py')                      # run_point and table_factors: the 235c factor identity
from model_v3.runner import runner as R, fund_switches as fs, arm as AB

XS = tuple(range(1, 11))
T = R.T
CLS4 = ('property', 'net_financial', 'physical', 'pension')
STATE = dict(base=None, st=None, gain=None, delta={}, hold=True, ln=None)      # delta: the 'gn' mechanism's class -> extra rate; ln: the 'ln' mechanism's (classes, line mask (L,), profile (T,), rate)
_hi, _build, _gn0 = AB.household_inputs, AB.build, AB.HouseholdHook._gn


def _household_inputs(ctx, base, inp, sav, regime='mid'):
    st, gain, growth = _hi(ctx, base, inp, sav, regime)
    STATE.update(base=base, st=st, gain=dict(gain))
    return st, {k: v + STATE['delta'].get(k, 0.0) for k, v in gain.items()}, growth


def _build_arm(arm, ctx, theta, base, g=None, gdp_g=None):
    ar = _build(arm, ctx, theta, base, g, gdp_g)
    if not STATE['delta'] or not STATE['hold']:
        return ar
    keep = dict(STATE['delta'])
    STATE['delta'].clear()
    try:
        ar0 = _build(arm, ctx, theta, base, g, gdp_g)                # the same arm with no extra gain: its safe series is the 217c one
    finally:
        STATE['delta'].update(keep)
    return replace(ar, safe=ar0.safe)


def _gn_ln(self, g):
    """The year's class gains as the hook has them, plus the 'ln' mechanism's extra rate by line (tiled over paths and phases, the line index fastest, as `HouseholdHook._start`) and year (`len(self.gh)` years are done)."""
    out = _gn0(self, g)
    ln = STATE['ln']
    if ln is None:
        return out
    cls, mask, prof, d = ln
    t = min(len(self.gh), len(prof) - 1)
    n = np.asarray(self.q['property']).shape[0]
    add = np.tile(d * prof[t] * mask, n // len(mask))
    out = dict(out)
    for k in cls:
        out[k] = np.asarray(out[k], float) + add
    return out


AB.household_inputs, AB.build, AB.HouseholdHook._gn = _household_inputs, _build_arm, _gn_ln
CTX = None


def cases():
    """name -> spec. cls: classes; who: all | payers | top | body; prof: flat | back; mech: gn | ln; scale: 'pp' (the same rate on each class) or 'gain' (the rate proportional to the class's base gain)."""
    C = {}
    add = lambda n, grp, cls, who='all', prof='flat', mech='ln', scale='pp', note='': C.__setitem__(n, dict(name=n, group=grp, cls=cls, who=who, prof=prof, mech=mech, scale=scale, note=note))
    add('all_flat', 'class', CLS4, mech='gn', note='237c form: the same pp on all four classes, every line, every year')
    add('finpen', 'class', ('net_financial', 'pension'), mech='gn', note='247c form: net financial and pension only')
    add('property', 'class', ('property',), mech='gn')
    add('physical', 'class', ('physical',), mech='gn')
    add('netfin', 'class', ('net_financial',), mech='gn')
    add('pension', 'class', ('pension',), mech='gn')
    add('all_scaled', 'class', CLS4, mech='gn', scale='gain', note='all classes, the extra rate proportional to each class\'s own base gain')
    add('all_flat_ln', 'mech', CLS4, note="'ln' mechanism, same as all_flat")
    add('finpen_ln', 'mech', ('net_financial', 'pension'), note="'ln' mechanism, same as finpen")
    add('all_payers', 'who', CLS4, who='payers', note='all classes, payer lines only')
    add('all_top', 'who', CLS4, who='top', note='all classes, lines at or above 20 W_min only')
    add('all_body', 'who', CLS4, who='body', note='all classes, payer lines below 20 W_min only')
    add('finpen_payers', 'who', ('net_financial', 'pension'), who='payers')
    add('finpen_top', 'who', ('net_financial', 'pension'), who='top')
    add('finpen_body', 'who', ('net_financial', 'pension'), who='body')
    add('all_back', 'time', CLS4, prof='back', note='all classes, the pp-years back-loaded (ramp 2t/(T+1))')
    add('finpen_back', 'time', ('net_financial', 'pension'), prof='back')
    return C


# reproduction cases: not matched; the extra rate is given (237c central: calibration.json; 247c s 50: s x regime yield; 0: the 217c point)
REPRO = {'flat0': dict(cls=CLS4, rate=0.0), 'central237': dict(cls=CLS4, rate='cal:central'), 's50': dict(cls=('net_financial', 'pension'), rate='yield:0.5')}


def run_x(x):
    ctx, th, gr, gd = CTX
    rows = {'I-D8o': x / 100.0, 'I-D8l': 3.0, 'I-D8s': 0, 'I-D8q': 0.75, 'I-D8m': 20.0}
    return R.core_run(replace(ctx, fund=fs.setting('waterfall', sw.TAXES, rows)), th, sw.SPEC, gr, gd, full=True)


def wealth_series(raw):
    fl, gdp = raw.fl, np.asarray(raw.r['gdp'])
    return np.asarray(raw.run['wbase']) / gdp


def growth(raw):
    f = wealth_series(raw)
    r1, r10 = f[:10].mean(axis=0), f[-10:].mean(axis=0)
    ok = (r1 > 0) & (r10 > 0)
    return float(np.median(np.log(r10[ok] / r1[ok]) / 90.0)), float(ok.mean())


def masks():
    b = STATE['base']
    w, wm = np.asarray(b.wealth, float), float(b.w_min)
    pay = w >= wm
    top = w >= 20.0 * wm
    return dict(all=np.ones_like(pay, float), payers=pay.astype(float), top=top.astype(float), body=(pay & ~top).astype(float))


def apply(spec, d):
    """Set the mechanism for the extra rate d (a fraction) of a case spec; nothing is changed in the model."""
    STATE['delta'] = {}
    STATE['ln'] = None
    if d == 0.0:
        return
    rate = {k: d for k in spec['cls']}
    if spec.get('scale') == 'gain':
        base = {k: STATE['gain'][k] for k in spec['cls']}
        rate = {k: d * base[k] / np.mean(list(base.values())) for k in spec['cls']}          # the extra rate follows the class's own gain; d is the mean over the classes
    if spec['mech'] == 'gn' and spec['who'] == 'all' and spec['prof'] == 'flat':
        STATE['delta'] = rate
    else:
        if len(set(rate.values())) > 1:
            raise ValueError('scaled rates need the gn mechanism or a per-class ln: not used')
        m = masks()[spec['who']]
        prof = np.ones(T) if spec['prof'] == 'flat' else 2.0 * (np.arange(T) + 1.0) / (T + 1.0)
        STATE['ln'] = (tuple(spec['cls']), m, prof, d)
    STATE['hold'] = True


def calibrate(spec, target, d0, tol=1e-5, it=16):
    """The extra rate d (fraction; the scale of the case's shape) for which the realised growth is `target`: a secant on one core run at x 5% per evaluation. Returns d, the realised growth and the evaluations."""
    log = []

    def f(d):
        apply(spec, d)
        g = growth(run_x(5))[0]
        log.append((d, g))
        return g - target
    a, fa, b = 0.0, f(0.0), d0
    fb = f(b)
    for _ in range(it):
        if abs(fb) < tol:
            break
        nb = b - fb * (b - a) / (fb - fa)
        nb = min(max(nb, 0.25 * d0), 3.0 * d0)                                          # the model's account check (1e-9 absolute) fails on enormous wealth: keep the secant inside a sane bracket
        a, fa, b = b, fb, nb
        fb = f(b)
    return b, fb + target, log


def extra_pounds(spec, d):
    """Who gets the extra gain in year 1, as shares of the extra pounds (adults-weighted opening balances x rate): by line group and by class."""
    st, base = STATE['st'], STATE['base']
    ak = np.asarray(base.adults_k, float)
    mk = masks()
    pos = {k: np.asarray(st['pos'][k], float) for k in CLS4}
    out = {}
    cls_rates = {k: d for k in spec['cls']}
    if spec.get('scale') == 'gain':
        bg = {k: STATE['gain'][k] for k in spec['cls']}
        cls_rates = {k: d * bg[k] / np.mean(list(bg.values())) for k in spec['cls']}
    m = mk[spec['who']]
    tot = sum((ak * m * np.maximum(pos[k], 0.0) * r).sum() for k, r in cls_rates.items())
    for g, mm in mk.items():
        out[f'share_to_{g}_lines'] = float(sum((ak * m * mm * np.maximum(pos[k], 0.0) * r).sum() for k, r in cls_rates.items()) / tot) if tot > 0 else None
    for k, r in cls_rates.items():
        out[f'share_{k}'] = float((ak * m * np.maximum(pos[k], 0.0) * r).sum() / tot) if tot > 0 else None
    wealth_all = sum((ak * np.maximum(pos[k], 0.0)).sum() for k in CLS4)
    out['extra_pounds_over_wealth_year1'] = float(tot / wealth_all) if wealth_all > 0 else None
    out['payer_line_share_of_wealth'] = float(sum((ak * mk['payers'] * np.maximum(pos[k], 0.0)).sum() for k in CLS4) / wealth_all)
    out['top_line_share_of_wealth'] = float(sum((ak * mk['top'] * np.maximum(pos[k], 0.0)).sum() for k in CLS4) / wealth_all)
    out['class_shares_of_payer_wealth'] = {k: float((ak * mk['payers'] * np.maximum(pos[k], 0.0)).sum() / sum((ak * mk['payers'] * np.maximum(pos[kk], 0.0)).sum() for kk in CLS4)) for k in CLS4}
    out['class_shares_of_top_wealth'] = {k: float((ak * mk['top'] * np.maximum(pos[k], 0.0)).sum() / sum((ak * mk['top'] * np.maximum(pos[kk], 0.0)).sum() for kk in CLS4)) for k in CLS4}
    return out


def measures(raw):
    rec = sw.per_path(raw.r)
    a = sw.agg(rec)
    keep = ('political_failure_share', 'fund_failure_share', 'l_backstop_share', 's_empty_share', 'political_years_mean', 'political_gbp_bn_sum_mean', 'D_over_3A_max_median', 'refund_unpaid_share', 'cost_unpaid_share')
    return {k: a[k] for k in keep}, a


def one_case(name):
    try:
        return _one_case(name)
    except ValueError as e:                                  # a rate so large that the model's own account check (1e-9 absolute on balances) fails: recorded, not hidden
        json.dump(dict(case=name, status='failed', reason=str(e)[:300]), open(f'{ARGS.out}/{name}.json', 'w'))
        print(f'{name}: FAILED {str(e)[:90]}', flush=True)
        return name


def _one_case(name):
    spec = {**cases(), **{k: dict(name=k, group='repro', who='all', prof='flat', mech='gn', scale='pp', cls=v['cls']) for k, v in REPRO.items()}}[name]
    t0 = time.time()
    STATE['hold'] = True
    ctx = CTX[0]
    if name in REPRO:
        r = REPRO[name]['rate']
        y = float(ctx.arm['inputs']['yreg']['mid'])
        d = 0.0 if r == 0.0 else (json.load(open('results/237c-wealth-growth/calibration.json'))['central']['extra_gain'] if r == 'cal:central' else float(r.split(':')[1]) * y)
        log = []
        STATE['delta'], STATE['ln'] = {}, None
        run_x(5)                                            # the first run sets STATE['st'] and ['base'] for the who tables
        apply(spec, d)
    else:
        STATE['delta'], STATE['ln'] = {}, None
        run_x(5)                                            # fills STATE['base'], ['st'], ['gain'] (no extra gain set yet)
        e1 = extra_pounds(spec, 1.0)['extra_pounds_over_wealth_year1']              # extra pounds over wealth per unit rate in year 1; the matched cases (0.97% to 1.76% of wealth) set the first guess
        d0 = 0.014 / e1
        d, g_cal, log = calibrate(spec, ARGS.target, d0)
        apply(spec, d)
    res = [run_x(x) for x in XS]
    gro = [growth(r) for r in res]
    ms = {x: measures(r) for x, r in zip(XS, res)}
    g5 = gro[XS.index(5)]
    # factors at x 5 from the run in hand (the trace's own reconstruction needs core_run again; one more run at x 5 is cheaper than reimplementing it)
    pt = tr.run_point(*CTX, 5)
    scratch = f'{ARGS.out}/.scratch_{name}'
    os.makedirs(scratch, exist_ok=True)
    rows, wy, wd = tr.table_factors([pt], scratch)
    assert wy < tr.TOL and wd < tr.TOL, f'factor identity fails: {wy} {wd}'
    ts = pt['ts']
    pay = {dd: float(np.median(tr.dec_sum(ts['payers'], dd) / 10.0)) for dd in range(10)}
    f = wealth_series(res[XS.index(5)])
    wdec = [float(np.median(f[10 * i:10 * i + 10].mean(axis=0))) for i in range(10)]
    m1a = np.asarray(res[XS.index(5)].r['M1a'])                       # (T, P)
    clock = [float(m1a[i::3].mean()) for i in range(3)]               # the mean M1a of the years t = 1, 4, 7 .. / 2, 5, 8 .. / 3, 6, 9 ..
    out = dict(case=name, spec={k: (list(v) if isinstance(v, tuple) else v) for k, v in spec.items()}, extra_rate=d, extra_pp=100 * d, target=ARGS.target, realised_growth=g5[0], match_error=g5[0] - ARGS.target, paths_share_used=g5[1],
               growth_by_x={x: g[0] for x, g in zip(XS, gro)}, calibration=[dict(rate=a, growth=b) for a, b in log], measures={x: m for x, (m, _) in ms.items()}, political_success={x: 1.0 - m['political_failure_share'] for x, (m, _) in ms.items()},
               who=extra_pounds(spec, d), payer_wealth_over_gdp_decade=wdec, payers_k_decade_median=[pay[i] for i in range(10)], m1a_year_mod3_mean=clock, factors=rows,
               commit=subprocess.run(['git', 'rev-parse', '--short', 'HEAD'], capture_output=True, text=True).stdout.strip(), paths=ARGS.paths, seed=sw.SEED, seconds=round(time.time() - t0, 1))
    json.dump(out, open(f'{ARGS.out}/{name}.json', 'w'), indent=1, default=float)
    json.dump({x: a for x, (_, a) in ms.items()}, open(f'{ARGS.out}/{name}_points.json', 'w'), default=float)
    with open(f'{ARGS.out}/{name}_factors.csv', 'w', newline='') as fh:
        w = csv.DictWriter(fh, fieldnames=list(rows[0]))
        w.writeheader(), w.writerows(rows)
    import shutil
    shutil.rmtree(scratch, ignore_errors=True)
    print(f'{name}: extra {100 * d:.4f} pp, growth {100 * g5[0]:.4f}% (error {1e4 * (g5[0] - ARGS.target):+.2f} bp), success x5 {1 - ms[5][0]["political_failure_share"]:.3f}, {time.time() - t0:.0f} s', flush=True)
    return name


if __name__ == '__main__':
    os.makedirs(ARGS.out, exist_ok=True)
    CTX = sw.setup('household', ARGS.paths)
    names = list(cases()) + list(REPRO) if ARGS.cases == 'all' else ARGS.cases.split(',')
    if ARGS.workers > 1:
        with mp.get_context('fork').Pool(ARGS.workers) as pool:
            list(pool.imap_unordered(one_case, names, chunksize=1))
    else:
        for n in names:
            one_case(n)
