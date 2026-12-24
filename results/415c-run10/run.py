"""415c S2: run 10, the viability map. ANALYSIS ONLY: nothing under `model/` changes; this driver sets cells (design: results/415c-run10/design.md; predictions: results/415c-run10/predictions.md, written before any dispatch).
One job is one seed of one cell on paths a to a + n of the seed's draw, through 288c's `run_cell` (the household arm, the proactive council of arms9 when the cell has a control). Every switch is a patch that is inert unless a job sets it (413c's fund return and size lever, 410c's required-tax factor, 411c's coupling, 433c's netting, the external anchor of the line growth); `--check` proves the patches are inert and the equalities the design relies on.
Run on Actions:  NPY_DISABLE_CPU_FEATURES=X86_V4 python -I results/415c-run10/run.py --confirm-full 415c --parts 4 --part K --workers 4 --out out      (--plan: the job list and the weights, no model; --dry: one cell-seed of every arm kind, timed, and the checks; --p2: the refinement cells of results/415c-run10/p2_cells.json)"""
import sys, os, json, time, argparse, importlib.util, gzip, csv, hashlib
import multiprocessing as mp
from dataclasses import replace
from pathlib import Path
ap = argparse.ArgumentParser()
ap.add_argument('--confirm-full', default='')
ap.add_argument('--plan', action='store_true')
ap.add_argument('--dry', action='store_true')
ap.add_argument('--p2', action='store_true')
ap.add_argument('--parts', type=int, default=4)
ap.add_argument('--part', type=int, default=0)
ap.add_argument('--workers', type=int, default=1)
ap.add_argument('--paths', type=int, default=0, help='override the paths of a job (smoke only)')
ap.add_argument('--horizon', type=int, default=0, help='override the horizon (smoke only)')
ap.add_argument('--out', default='out')
A_ = ap.parse_args()
SMOKE = bool(A_.paths or A_.horizon)
if not (A_.plan or A_.dry or SMOKE or A_.confirm_full == '415c'):
    sys.exit('refused: the full run needs --confirm-full 415c (or --plan, --dry)')
XS10 = (5.0, 10.0, 15.0, 20.0, 25.0, 30.0, 40.0, 50.0, 70.0, 100.0)
XB, X5, XW = (125.0, 150.0), (10.0, 20.0, 30.0, 50.0, 100.0), (20.0, 50.0)
SITS, SEEDS, LEVIES = ('a', 'b'), (20261118, 20261125, 20261201), ('N1', 'N2', 'N3', 'constant')
RET = (2.5, 3.0, 3.5, 4.0, 4.74, 5.0, 5.5)
WEALTH = {'a': (0.5, 1.0, 1.1, 1.5, 2.0, 3.0), 'b': (0.5, 1.0, 1.5, 2.1, 2.5, 3.0)}      # a's default anchor is 1.1 and b's 2.1; the anchor is a ceiling on the line growth (413c: about 1.7 a, 3.3 b; the dry run measures it: in a it is between 2.0 and 2.5), so a's W 3.0 is the ceiling cell and the region above it is unknown
P2F, P2Y, P2X = (0.1, 0.25, 0.5, 0.75), (5, 10, 20, 40, 60), (20.0, 40.0, 70.0, 100.0)
ZS, RS_, KS = (0.2, 1.0, 5.0), (5.0, 10.0), (False, True)
MEAN = 4.74                                                                              # I-D1a, checked against the register in every run
B0, G0 = 81.0, 0.025                                                                     # 413c's middle base for arm Z and for the fund-to-base ratio of every row (an assumption)
CENTRAL = (15.0, 2.0, 50.0, 41.2)                                                         # 411c's holder rows (tau_f, ratio, attributed share, native share): K's matched pair differs only in the phase
REQ_N = 20                                                                               # 410c's ramp years of the required-tax cut (an assumption)
BASE_CTL = dict(levels=5, r_low=10.0, r_high=30.0, k=3, lag=1, ewma=1, dead=0.0, step=None, dwell=0)      # 364c's base_lag1, as arms9 and run 9
PAYER_X = (10.0, 30.0, 100.0)                                                            # payer shares (the household bill by decile) are taken on arms U and C at these paces only: the extract costs about two thirds of a cell
WINDOWS = ((1, 20), (21, 50), (51, 100), (101, 200), (201, 300))
YEARS = (100, 200, 300)


def job(arm, sit, x, seed, a=0, n=1000, levy='N1', **kw):
    d = dict(arm=arm, sit=sit, x=float(x), seed=seed, a=a, n=n, levy=levy, ctl=None, thr=None, W=None, R=None, z=None, gross=False, req=None, rows=None, coupled=None, p2=None)
    d.update(kw)
    return d


def jobs_all():
    out = []
    for sit in SITS:
        for x in XS10:
            for lev in LEVIES:
                out += [job('G', sit, x, SEEDS[0], a=a, levy=lev) for a in range(0, 10_000, 1000)]
    for sit in SITS:
        for x in XS10 + XB:
            for s in SEEDS:
                out.append(job('U', sit, x, s))
                out.append(job('C', sit, x, s, ctl=dict(BASE_CTL)))
    for sit in SITS:
        for x in XW:
            for w in WEALTH[sit]:
                for r in RET:
                    out += [job('W', sit, x, s, ctl=dict(BASE_CTL), W=w, R=r) for s in SEEDS]
        for x in XS10:
            out += [job('L', sit, x, s, ctl=dict(BASE_CTL), gross=True) for s in SEEDS]
        for x in X5:
            out += [job('T', sit, x, s, ctl=dict(BASE_CTL), thr={'path': 'fixed', 'index': 'asset'}) for s in SEEDS]
            out += [job('R', sit, x, s, ctl=dict(BASE_CTL), req=(1.0, r, REQ_N)) for r in RS_ for s in SEEDS]
            out += [job('K', sit, x, s, ctl=dict(BASE_CTL), rows=CENTRAL, coupled=cp) for cp in KS for s in SEEDS]
            out += [job('Z', sit, x, s, ctl=dict(BASE_CTL), z=z) for z in ZS for s in SEEDS]
        for x in P2X:
            for f in P2F:
                for y in P2Y:
                    out += [job('P1', sit, x, s, n=500, ctl=dict(BASE_CTL, phase2_f=f, phase2_year=y)) for s in SEEDS[:2]]
    return out


def jobs_p2():
    cells = json.load(open('results/415c-run10/p2_cells.json'))
    return [job('P2', c['sit'], c['x'], s, ctl=dict(BASE_CTL, phase2_f=c['p2_f'], phase2_year=c['p2_year'])) for c in cells for s in SEEDS]


def jobs_dry():
    pick = {}
    for j in jobs_all():
        k = (j['arm'], j['levy'] if j['arm'] == 'G' else '')
        if j['sit'] == 'a' and k not in pick and (j['arm'] not in ('U', 'C', 'W', 'P1') or j['x'] in (20.0,)):
            pick[k] = dict(j, n=1000, a=0, seed=SEEDS[0])
    js = list(pick.values())
    base = next(j for j in js if j['arm'] == 'C')
    js += [dict(base, arm='CHK_pay', x=30.0), dict(base, arm='CHK_W11', W=1.1, R=MEAN), dict(base, arm='CHK_R0', R=MEAN)]
    js += [dict(base, arm=f'CHK_Wa{w:g}', W=w, R=MEAN) for w in (1.7, 2.0, 2.5, 3.0, 5.0)] + [dict(base, arm=f'CHK_Wb{w:g}', sit='b', W=w, R=MEAN) for w in (2.1, 3.0, 3.3, 3.5, 4.0, 5.0)]
    return js


def weight(j):
    return j['n'] / 1000.0


def assign(js, parts):
    load, who = [0.0] * parts, {}
    order = sorted(range(len(js)), key=lambda i: (-weight(js[i]), i))
    for i in order:
        p = min(range(parts), key=lambda k: (load[k], k))
        who[i], load[p] = p, load[p] + weight(js[i])
    return who, load


SEC = 53.0
if A_.plan:
    js = jobs_all()
    by = {}
    for j in js:
        by[j['arm']] = by.get(j['arm'], 0.0) + weight(j)
    who, load = assign(js, A_.parts)
    print(json.dumps(dict(jobs=len(js), weight=sum(by.values()), by_arm=by, part_weights=load, wall_hours_4_at_a_time=round(sum(by.values()) * SEC / 3600 / 4, 2), part_minutes=[round(l * SEC / 4 / 60, 1) for l in load]), indent=1))
    sys.exit(0)

sys.path.insert(0, 'model')
_argv = sys.argv
sys.argv = ['x', '--mode', 'full', '--confirm-full', '288c', '--workers', '1']
_s = importlib.util.spec_from_file_location('hl288', 'results/292c-headline/run.py')
hl = importlib.util.module_from_spec(_s)
sys.modules['hl288'] = hl
_s.loader.exec_module(hl)
_a = importlib.util.spec_from_file_location('arms9', 'results/292c-headline/arms9.py')
AR = importlib.util.module_from_spec(_a)
sys.modules['arms9'] = AR
_a.loader.exec_module(AR)
sys.argv = _argv
import numpy as np
from model_v3.core import waterfall as wf, replacement as rpm
from model_v3.runner import fund_switches as FS, switches as SW
AR.install(hl)
if A_.horizon:
    hl.H = A_.horizon
    hl.cs.ARGS.horizon = A_.horizon
H = hl.H
NOW = dict(W=None, shift=0.0, rsize=None, gross=False, req=None, rows=None, coupled=None, mean=None)
_orig_wf = wf.waterfall_fund
wf.waterfall_fund = lambda rec, ref, r, *a, **k: _orig_wf(rec, ref, r + NOW['shift'], *a, **k)                 # the fund's mean return only (413c); 0 changes nothing
_core = hl.cs.ct.core


def _core2(ctx, *a, **k):
    NOW['mean'] = float(ctx.reg['I-D1a'].central)
    return _core(replace(ctx, rsize=NOW['rsize']) if NOW['rsize'] else ctx, *a, **k)


hl.cs.ct.core = _core2
_ln = SW.lien_netting
SW.lien_netting = lambda levers: 'gross' if NOW['gross'] else _ln(levers)                                      # 433c's arm; the default netting otherwise
_factor = rpm.factor


def _factor2(gdp, e, ramp):
    F = _factor(gdp, e, ramp)
    if NOW['req'] is None:
        return F
    c, R, N = NOW['req']
    G = 1.0 - c * R / 100.0 * np.minimum(np.arange(gdp.shape[0]) / float(N), 1.0)                          # 410c's factor on the replaced revenue, no administration cost (adm 0)
    G = np.ones_like(np.asarray(gdp, float)) * G[:, None]
    return G if F is None else G * F


rpm.factor = _factor2
_theta, _cfg = hl.lt.theta_for, hl.lt.levy_cfg
CT, BR = 'corporation_tax', 'business_rates'


def _theta2(spec, th):
    out = _theta(spec, th)
    if NOW['rows'] is not None:
        out.update(zip(('I-D7g', 'I-D7h', 'I-D7i', 'I-D7j'), NOW['rows']))
    return out


def _cfg2(spec):
    c = _cfg(spec)
    return {**c, 'couple': (CT, BR)} if NOW['coupled'] else c


hl.lt.theta_for, hl.lt.levy_cfg = _theta2, _cfg2
BREACH = AR.summary_functions()['BREACH']


def q(v, p):
    v = np.asarray(v, float)
    v = v[np.isfinite(v)]
    return float(np.percentile(v, p)) if v.size else float('nan')


def combined(r, f, gdp):
    """The combined-funding condition per path and window: T + p F >= D. T is the net flow (M1a + M1b, net of refunds as the model reports it) less costs paid and backstop repayments: reserve and stress-capital additions are not netted (they sit inside the fund), so T is still an upper bound of the spendable flow, labelled so. p by two rules from the window means: p1 = max(mean r - mean g, 0) (a constant share of GDP), p2 = max(mean r, 0) (a constant real value). F opens the year. The 13.8 to 15.4% legacy take is not used."""
    T, P = gdp.shape
    g = lambda k: np.asarray(f[k], float)
    T0 = (np.asarray(r['M1a'], float) + np.asarray(r['M1b'], float)) / 100.0 * gdp
    cost, rep = g('cost_paid'), g('gov_repaid')
    T1 = T0 - cost - rep
    D, F, rr = g('D'), g('stock'), g('rr')
    Fo = np.vstack([np.zeros((1, P)), F[:-1]])
    gg = gdp / np.vstack([gdp[:1], gdp[:-1]]) - 1.0
    gg[0] = gg[1]
    out = {}
    for lo, hi in WINDOWS:
        if hi > T:
            continue
        s = slice(lo - 1, hi)
        n, SG = hi - lo + 1, gdp[s].sum(axis=0)
        sT0, sT1, sD, sF = T0[s].sum(axis=0), T1[s].sum(axis=0), D[s].sum(axis=0), Fo[s].sum(axis=0)
        mr, mg = rr[s].mean(axis=0), gg[s].mean(axis=0)
        for tag, p in (('p1', np.maximum(mr - mg, 0.0)), ('p2', np.maximum(mr, 0.0))):
            ok = sT1 + p * sF >= sD
            with np.errstate(divide='ignore', invalid='ignore'):
                be = np.where(p > 0, np.maximum(sD - sT1, 0.0) / (p * np.maximum(SG, 1e-300)) * 100.0 * 1.0, np.nan)
            out[f'cf_{tag}_ok_pct_w{lo}_{hi}'] = 100.0 * float(ok.mean())
            out[f'cf_{tag}_breakeven_F_pct_gdp_p50_w{lo}_{hi}'] = q(be * n, 50)
            out[f'cf_{tag}_fund_ge_breakeven_pct_w{lo}_{hi}'] = 100.0 * float(np.mean(np.where(np.isfinite(be), 100.0 * sF / np.maximum(SG, 1e-300) >= be * n, False)))
            out[f'cf_{tag}_pF_pct_gdp_p50_w{lo}_{hi}'] = q(100.0 * p * sF / SG, 50)
        out[f'cf_T0_pct_gdp_p50_w{lo}_{hi}'] = q(100.0 * sT0 / SG, 50)
        out[f'cf_T1_pct_gdp_p50_w{lo}_{hi}'] = q(100.0 * sT1 / SG, 50)
        out[f'cf_D_pct_gdp_p50_w{lo}_{hi}'] = q(100.0 * sD / SG, 50)
        out[f'cf_F_pct_gdp_p50_w{lo}_{hi}'] = q(100.0 * sF / SG, 50)
    return out


def run_job(j):
    t0 = time.time()
    n = A_.paths or j['n']
    sit = j['sit']
    c = hl.cell(sit, x=j['x'], levy=j['levy'], **({'thr': j['thr']} if j['thr'] else {}))
    own = hl.ANCHOR[sit]
    rs = wf.return_size_setting(dict(return_size_effect='share', fund_base_gdp=B0, fund_base_growth=G0, fund_base_elasticity=j['z'])) if j['z'] else None
    NOW.update(W=j['W'], shift=0.0 if j['R'] is None else (j['R'] - MEAN) / 100.0, rsize=rs, gross=j['gross'], req=j['req'], rows=j['rows'], coupled=j['coupled'])
    AR.CTL[0] = j['ctl']
    if j['W'] is not None:
        hl.ANCHOR[sit] = j['W'] / 100.0
    try:
        raw, hk, ctx0, th2, x = hl.run_cell(c, j['seed'], j['a'], j['a'] + n)
        if abs(NOW['mean'] - MEAN) > 1e-9:
            raise RuntimeError(f'the register mean return is {NOW["mean"]}, the driver assumes {MEAN}')
        if j['ctl'] is not None and (hk.ctl is None or type(hk).__name__ != 'ProCouncil'):
            raise RuntimeError('the run built the plain hook, not the study hook with the control: the level would not act')
        row = AR.summary_functions()['summarize'](raw, hk, H)
        r, f = raw.r, raw.r['fund']
        gdp = np.asarray(r['gdp'], float)
        T, P = gdp.shape
        names = list(hk.names)
        six, nine = AR.summary_functions()['times'](hk.time(1.0, names[:6]), H), AR.summary_functions()['times'](hk.time(1.0, None), H)
        phi6, phi9 = np.asarray(hk.phi_group(names[:6]), float), np.asarray(hk.phi_group(None), float)
        stock = np.asarray(f['stock'], float)
        Lp = 100.0 * stock / gdp
        base_ = B0 * gdp[0] * (1.0 + G0) ** np.arange(T)[:, None]
        for y in YEARS:
            if y > T:
                continue
            for tag, v in (('fund_pct_gdp', Lp[y - 1]), ('fund_pct_base', 100.0 * stock[y - 1] / base_[y - 1])):
                row.update({f'{tag}_p10_y{y}': q(v, 10), f'{tag}_p50_y{y}': q(v, 50), f'{tag}_p90_y{y}': q(v, 90)})
            for tag, tt, ph in (('six', six, phi6), ('nine', nine, phi9)):
                rep = tt <= y
                row.update({f'{tag}_replaced_pct_y{y}': 100.0 * float(rep.mean()), f'{tag}_kept_pct_y{y}': 100.0 * float((rep & (ph[y - 1] >= 0.999)).mean())})
        row['unpaid_refund_paths_pct'] = 100.0 * float((np.asarray(f['unpaid'], float) > 1e-9).any(axis=0).mean())
        row['backstop_paths_pct'] = 100.0 * float((np.asarray(f['gov_draw'], float) > 1e-9).any(axis=0).mean()) if 'gov_draw' in f else float('nan')
        row['wdt_pct_gdp_y91_100'] = float(np.mean(np.asarray(r['M1a'], float)[90:100])) if T >= 100 else float('nan')
        row['levy_pct_gdp_y91_100'] = float(np.mean(np.asarray(r['M1b'], float)[90:100])) if T >= 100 else float('nan')
        row.update(combined(r, f, gdp))
        if j['arm'] in ('U', 'C', 'CHK_pay') and j['x'] in PAYER_X and j['levy'] == 'N1':
            m17 = hl.extract(c, raw, hk, ctx0, th2, full=True)['m17']['payers']
            row.update({f'payers_d{d + 1}_mean': float(np.mean(m17[:, d])) for d in range(m17.shape[1])})
        arrays = dict(six=six.astype(np.float32), nine=nine.astype(np.float32), fund_pct_gdp=Lp[[y - 1 for y in YEARS if y <= T]].astype(np.float32), phi_six=phi6[[y - 1 for y in YEARS if y <= T]].astype(np.float32), phi_nine=phi9[[y - 1 for y in YEARS if y <= T]].astype(np.float32),
                      unmet_max=(100.0 * np.asarray(f['unmet'], float) / gdp).max(axis=0).astype(np.float32), start_year=np.asarray(hk.start_year, float).astype(np.float32))
        K = hk.PHI.shape[1]
        arrays['phi_taxes'] = np.asarray(hk.PHI, float)[[y - 1 for y in YEARS if y <= T], :min(K, 9)].astype(np.float32)             # the final schedule's state, each tax, years 100, 200, 300
        if hk.ctl is not None:
            lv = np.asarray(hk.ctl.LEVEL)
            arrays['level'] = lv[[y - 1 for y in (50,) + YEARS if y <= T]].astype(np.int8)
            res = hk.council_result(10)
            arrays['changes'] = np.asarray(res['changes']).astype(np.int16)
            arrays['years_at'] = np.asarray(res['years_at']).astype(np.int16)
    finally:
        NOW.update(W=None, shift=0.0, rsize=None, gross=False, req=None, rows=None, coupled=None)
        AR.CTL[0] = None
        hl.ANCHOR[sit] = own
    meta = {k: ('' if v is None else v) for k, v in j.items() if k not in ('ctl',)}
    meta.update(ctl_lag=(j['ctl'] or {}).get('lag', ''), p2_f=(j['ctl'] or {}).get('phase2_f', ''), p2_year=(j['ctl'] or {}).get('phase2_year', ''), paths=int(gdp.shape[1]), horizon=int(gdp.shape[0]), seconds=round(time.time() - t0, 1), K_levels='')
    meta['req'] = json.dumps(j['req']) if j['req'] else ''
    meta['thr'] = json.dumps(j['thr']) if j['thr'] else ''
    meta['rows'] = json.dumps(j['rows']) if j['rows'] else ''
    return {**meta, **{k: (float(v) if isinstance(v, (int, float, np.floating, np.integer)) else v) for k, v in row.items()}}, arrays


def key(j):
    return hashlib.sha1(json.dumps({k: v for k, v in j.items()}, sort_keys=True).encode()).hexdigest()[:12]


def work(item):
    i, j = item
    try:
        row, arrays = run_job(j)
        row['job'] = i
        np.savez_compressed(Path(A_.out) / 'frag' / f'job{i:05d}.npz', **arrays)
        return i, row, None
    except Exception as e:
        import traceback
        return i, None, f'{type(e).__name__}: {e}\n{traceback.format_exc()[-1500:]}'


def check_rows(rows):
    """The equalities the design relies on: R at the register mean and W at the default are arm C (to 1e-8); and the ceiling of the growth anchor, measured: the smallest W whose row equals W 5.0 (413c says about 1.7 in a and 3.3 in b; a W above it does nothing)."""
    by = {r['arm']: r for r in rows}
    out = {}
    if all(k in by for k in ('C', 'CHK_R0', 'CHK_W11')):
        cols = [k for k in by['C'] if k not in ('seconds', 'arm', 'job', 'W', 'R', 'x') and isinstance(by['C'][k], float)]
        d = lambda u, v: max((abs(by[u][c] - by[v][c]) / max(abs(by[u][c]), 1e-12) for c in cols if by[u][c] == by[u][c]), default=0.0)
        out = dict(R_at_mean_equals_C=d('C', 'CHK_R0'), W_default_equals_C=d('C', 'CHK_W11'))
        for sit, ws in (('a', (1.7, 2.0, 2.5, 3.0)), ('b', (2.1, 3.0, 3.3, 3.5, 4.0))):
            top = f'CHK_W{sit}5'
            if top in by:
                out[f'ceiling_{sit}_rel_diff_to_W5'] = {w: d(f'CHK_W{sit}{w:g}', top) for w in ws if f'CHK_W{sit}{w:g}' in by}
    return out


def main():
    out = Path(A_.out)
    (out / 'frag').mkdir(parents=True, exist_ok=True)
    t0 = time.time()
    if A_.dry:
        js, mine = jobs_dry(), None
        items = list(enumerate(js))
    else:
        js = jobs_p2() if A_.p2 else jobs_all()
        who, load = assign(js, A_.parts)
        items = [(i, js[i]) for i in range(len(js)) if who[i] == A_.part]
        if SMOKE:
            items = items[::max(1, len(items) // 6)][:6]
    print(f'415c run 10: {len(items)} jobs of {len(js)}, weight {sum(weight(j) for _, j in items):.1f}, workers {A_.workers}, horizon {H}', flush=True)
    rows, bad = [], []
    pool = mp.get_context('fork').Pool(A_.workers, maxtasksperchild=1) if A_.workers > 1 else None
    it = pool.imap_unordered(work, items, chunksize=1) if pool else map(work, items)
    for i, row, err in it:
        if err:
            bad.append((i, err))
            print('FAILED job', i, err, flush=True)
            continue
        rows.append(row)
        print(f'done {len(rows)}/{len(items)} job {i} {row["arm"]} {row["sit"]} x {row["x"]:g} seed {row["seed"]} {row["seconds"]} s breach {row["fail_pct"]:.2f}', flush=True)
    rows.sort(key=lambda r: r['job'])
    cols = sorted({k for r in rows for k in r}, key=lambda k: (k not in ('job', 'arm', 'sit', 'x', 'levy', 'seed', 'a', 'n'), k))
    with open(out / 'rows.csv', 'w', newline='') as fh:
        w = csv.DictWriter(fh, fieldnames=cols)
        w.writeheader()
        w.writerows(rows)
    chk = check_rows(rows) if A_.dry else {}
    meta = dict(brief='415c', part=None if A_.dry or A_.p2 else A_.part, parts=A_.parts, jobs=len(items), failed=len(bad), horizon=H, smoke=SMOKE, wall_s=round(time.time() - t0), checks=chk, seconds_by_arm={a: round(float(np.median([r['seconds'] for r in rows if r['arm'] == a])), 1) for a in sorted({r['arm'] for r in rows})},
                tolerance_relative=1e-8, mean_return=MEAN, base_B0=B0, base_g=G0)
    json.dump(meta, open(out / 'meta.json', 'w'), indent=1)
    print(json.dumps(meta, indent=1), flush=True)
    if bad:
        sys.exit(1)
    if A_.dry and chk and not (chk['R_at_mean_equals_C'] < 1e-8 and chk['W_default_equals_C'] < 1e-8):
        sys.exit('a check failed: ' + json.dumps(chk))


if __name__ == '__main__':
    main()
