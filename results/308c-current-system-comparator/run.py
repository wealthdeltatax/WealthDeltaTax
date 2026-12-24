"""308c: the current tax system under the same draws and shocks as the WDT (model-specs/comparator.md). ANALYSIS ONLY: nothing under `model/` changes.
Run from the repo root (Actions only):  NPY_DISABLE_CPU_FEATURES=X86_V4 python -I results/308c-current-system-comparator/run.py --workers 4 --out out    (--smoke: 20 paths, one seed, two scenarios)
One job = (situation, path, scenario): the council run of 299c's base cell on 200 paths for each of three seeds (the 299c route: `n_draw = n`), the current system's receipts built from the run (spec sections 2 and 3),
both systems' funding gaps per path, and the per-path metrics pooled over the seeds before they are summarised. Output: `rows.jsonl` (one row per pooled cell: system x unit x response case x drift), `marks.jsonl`
(the WDT's own marks per job), `checks.jsonl` (the identities of spec section 2), `meta.json`.
Response cases: R0 fixed shares (eps 1, eta 0); R1 GDP response (eps_k); R2 GDP and asset response (eps_k and the D15 central eta). Eps and the window one at a time (low, high of each I-C1 row) at R2, drift (0, 0), scenario none only.
Drift grid (ageing a pp of GDP per decade x labour-share fall d % per decade): scenario none; the other scenarios at (0, 0). The six unit at drift (0, 0), R0 to R2. Elasticity and window sweeps at ng10."""
import sys, os, csv, json, time, argparse, importlib.util, subprocess, multiprocessing as mp
from dataclasses import replace

sys.path.insert(0, 'model')
ap = argparse.ArgumentParser()
ap.add_argument('--workers', type=int, default=1)
ap.add_argument('--out', default='out')
ap.add_argument('--smoke', action='store_true')
ap.add_argument('--vintage', choices=('pack', 'real'), default='pack')              # real: the nine starting receipts of inputs-real.csv (OBR EFO October 2026, National Accounts); the WDT's relief is re-sized to them at the same pace (378c S2 rerun)
ap.add_argument('--ranges', choices=('judgement', 'real'), default='judgement')      # real: the ageing and erosion ranges of inputs-real.csv (378c S2); the vintage stays the pack's
ARGS = ap.parse_args()
_argv = sys.argv
sys.argv = ['x', '--workers', '1', '--stage', 'smoke', '--paths', '40']        # 299c's parser runs at import; nothing of its stages runs
_s = importlib.util.spec_from_file_location('pd', 'results/299c-phased-design/run.py')
pd = importlib.util.module_from_spec(_s)
sys.modules['pd'] = pd
_s.loader.exec_module(pd)
sys.argv = _argv
import numpy as np
from model_v3.core import revenue as rv

cs, lt = pd.cs, pd.lt
T0 = time.time()
SEEDS = (20261118,) if ARGS.smoke else (20261118, 20261119, 20261120)
N = 20 if ARGS.smoke else 200
SITS = ('a', 'b')
PATHS = (None, 'w10m_n100_log_linear')                                          # fixed (the base cell) and the 10 million pound start over 100 years
SCENS = ('none', 'ng5') if ARGS.smoke else ('none', 'A1', 'A2', 'A3', 'A4', 'ng5', 'ng10', 'ng20')
NG = {'ng5': 5, 'ng10': 10, 'ng20': 20}
GAP_MIN = 0.1                                                                    # percent of GDP: a year "has a gap" above this
NINE = ('iht', 'stamp_duties', 'cgt', 'business_rates', 'council_tax', 'corporation_tax', 'income_tax', 'nics', 'vat')
B0 = {'iht': 0.27, 'stamp_duties': 0.66, 'cgt': 0.77, 'business_rates': 1.29, 'council_tax': 1.75, 'corporation_tax': 3.37, 'income_tax': 10.6, 'nics': 6.53, 'vat': 6.22}   # pack receipts.csv, 2025-26
EPS = {'income_tax': (1.0, 1.2, 1.5), 'nics': (0.9, 1.0, 1.1), 'vat': (0.9, 1.0, 1.1), 'corporation_tax': (1.0, 1.5, 2.0), 'business_rates': (0.0, 0.3, 0.6), 'council_tax': (0.0, 0.2, 0.5)}   # I-C1a to I-C1f (low, central, high)
ETA = {'cgt': 0.5, 'iht': 0.5, 'stamp_duties': 0.5, 'income_tax': 0.5, 'nics': 0.5}                                        # I-D15a to I-D15e, central
WINDOW = (3, 5, 10)                                                              # I-C1g: years over which GDP growth is compared with trend growth (low, central, high)
AGE, ERO = (0.0, 1.5, 3.0), (0.0, 2.5, 5.0)                                     # I-C2a, I-C2b (low, central, high)
ERODED = ('income_tax', 'nics')
B0P = dict(B0)                                                                   # the pack's shares, kept for the identity against the council run
if 'real' in (ARGS.ranges, ARGS.vintage):
    _R = {r['id']: r for r in csv.DictReader(open('results/308c-current-system-comparator/inputs-real.csv', encoding='utf-8'))}
if ARGS.ranges == 'real':                                                        # 378c S2: the real ranges of ageing and erosion
    AGE = tuple(float(_R['ageing'][c]) for c in ('real_low', 'real_central', 'real_high'))
    ERO = tuple(float(_R['erosion'][c]) for c in ('real_low', 'real_central', 'real_high'))
if ARGS.vintage == 'real':                                                       # the headline basis of the 378c rerun; the pack vintage is the sensitivity (run 48978219136 and 48979981730 are the pack-vintage runs)
    B0 = {k: float(_R['b0_' + k]['real_central']) for k in B0}
REACH_YEARS = (10, 25, 50, 100)


def commit():
    try:
        return subprocess.check_output(['git', 'rev-parse', '--short=8', 'HEAD'], text=True).strip()
    except Exception:
        return 'unknown'


def run_cell(c, n, gd_start=None):
    """pd.run_cell on the context of this seed; gd_start sets real GDP growth to 0 for ten years from that year (the ng shocks). Returns (raw, hook, gd of the draw, unshocked)."""
    ctx0, th, gr, gd = cs.context(pd.ARGS.seed, n)
    cs.set_sit(c['sit'], ctx0)
    gd0 = np.asarray(gd, float)
    gd1 = gd0.copy()
    if gd_start:
        gd1[gd_start - 1:gd_start + 9, :] = 0.0
    spec = dict(levy='tranche', K=c['K'])
    object.__setattr__(ctx0, 'thr', c['thr'])
    try:
        ctx = replace(ctx0, levy=lt.levy_cfg(spec))
        raw = cs.ct.core(ctx, lt.theta_for(spec, th), gr, gd1, c['x'], council=dict(cs.COUNCIL), adv=None if c['adv'] == 'none' else c['adv'], spec=dict(cs.sw.SPEC, ratio=c['ratio']))
        return raw, cs.ct.HOOK[0], gd0
    finally:
        object.__setattr__(ctx0, 'thr', None)


def receipts(raw, gd0, eps, eta, ero, win=WINDOW[1]):
    """b_k(t), percent of GDP, (T, P) each, for the nine taxes (spec section 3); `win` the response window of I-C1g."""
    r = raw.r
    gdp = np.asarray(r['gdp'], float)
    gdp0 = float((gdp[0] / np.asarray(raw.run['gdp_index'])[0])[0])
    trend = gdp0 * np.cumprod(1.0 + gd0, axis=0)
    T = gdp.shape[0]
    pre = np.full((win, gdp.shape[1]), gdp0)                                       # years before year 1 count as the base year's GDP
    dev = (gdp / np.vstack([pre, gdp])[:T]) / (trend / np.vstack([pre, trend])[:T])   # growth over the last `win` years against the trend's: transitory, so a no-growth decade fades `win` years after it ends
    base = rv.follow(dict(B0), eta, raw.fl, gdp0, gdp) if eta else dict(B0)
    t = np.arange(1, T + 1, dtype=float)[:, None]
    out = {}
    for k in NINE:
        b = np.broadcast_to(np.asarray(base[k], float), gdp.shape) * dev ** (eps.get(k, 1.0) - 1.0)
        out[k] = b * ((1.0 - ero / 100.0) ** (t / 10.0) if k in ERODED else 1.0)
    return out


def wealth_multiple(raw):
    """w_t / w_1 (T, P): household wealth over GDP relative to year 1, as the revenue module's `follow` builds it (only the ratio is used, so the units of W and GDP cancel)."""
    gdp = np.asarray(raw.r['gdp'], float)
    gdp0 = float((gdp[0] / np.asarray(raw.run['gdp_index'])[0])[0])
    W = np.einsum('tnp,n->tp', raw.fl['w0'], raw.fl['wt']) * raw.fl['adults_k']
    w = W / np.vstack([np.full((1, gdp.shape[1]), gdp0), gdp[:-1]])
    return w / w[0]


def longest_run(mask):
    run = np.zeros(mask.shape[1])
    best = np.zeros(mask.shape[1])
    for t in range(mask.shape[0]):
        run = (run + 1.0) * mask[t]
        best = np.maximum(best, run)
    return best


def metrics(rev, spend):
    """Per path: the largest gap (percent of GDP, floored at 0), the longest run of years with a gap, the share of years with a gap, the volatility (sd of the annual change of the revenue share)."""
    gap = spend[:, None] - rev
    mask = gap > GAP_MIN
    return dict(gap_max=np.maximum(gap.max(axis=0), 0.0), run=longest_run(mask), gap_years=mask.mean(axis=0), vol=np.diff(rev, axis=0).std(axis=0))


def q(v, ps=(10, 50, 90)):
    return [float(x) for x in np.percentile(v, ps)]


def summarise(m):
    return dict(n=int(m['gap_max'].size), gap_max=q(m['gap_max']), run=q(m['run']), any_gap=float((m['gap_max'] > GAP_MIN).mean()), run_gt3=float((m['run'] > 3).mean()), run_gt10=float((m['run'] > 10).mean()),
                gap_years=float(m['gap_years'].mean()), vol=q(m['vol'], (50,))[0])


def cases(scen):
    """(name, response, eps, eta, a, d, unit) cells of one scenario."""
    eps_c = {k: v[1] for k, v in EPS.items()}
    out = []   # (response, eps, eta, a, d, unit, tag, win)
    drift = [(a, d) for a in AGE for d in ERO] if scen == 'none' else [(0.0, 0.0)]
    for rn, eps, eta in (('R0', {}, {}), ('R1', eps_c, {}), ('R2', eps_c, ETA)):
        for a, d in drift:
            out.append((rn, eps, eta, a, d, 'nine', '', WINDOW[1]))
        out.append((rn, eps, eta, 0.0, 0.0, 'six', '', WINDOW[1]))
    if scen == 'ng10':                                                           # the sweeps need a GDP deviation: scenario none has none (dev = 1)
        for k, v in EPS.items():
            for j, tag in ((0, 'low'), (2, 'high')):
                out.append(('R2', {**eps_c, k: v[j]}, ETA, 0.0, 0.0, 'nine', f'eps_{k}_{tag}', WINDOW[1]))
        for j, tag in ((0, 'low'), (2, 'high')):
            out.append(('R2', eps_c, ETA, 0.0, 0.0, 'nine', f'window_{tag}', WINDOW[j]))
    return out


def job(item):
    sit, path, scen = item
    t0 = time.time()
    pool = {}
    marks = dict(sit=sit, path=path or 'fixed', scen=scen, seeds=list(SEEDS), n=0, success=0, fund_fail=0, refund_unpaid_y1_5=0, cost_unpaid_y1_5=0, six_years=[], nine_years=[])
    checks = []
    reach = {}
    for seed in SEEDS:
        pd.ARGS.seed = seed
        c = pd.cell(sit, path, adv=scen if scen.startswith('A') else 'none')
        raw, hk, gd0 = run_cell(c, N, NG.get(scen))
        r, f = raw.r, raw.r['fund']
        names = list(hk.names)
        assert names == list(NINE), names
        phi, relief, m1, m1d = np.asarray(hk.PHI, float), np.asarray(r['relief'], float), np.asarray(r['M1'], float), np.asarray(r['M1d'], float)
        if ARGS.vintage == 'real':                                               # relief = M1 + sum PHI x B0 (identity of spec section 2): the net take M1 stays, the retired receipts it pays for are the real shares; the retirement pace is not re-solved
            relief = m1 + np.einsum('tkp,k->tp', phi, np.array([B0[k] for k in NINE]))
        P = phi.shape[2]
        marks['n'] += P
        marks['success'] += int((np.asarray(f['political_n']) == 0).sum())
        marks['fund_fail'] += int((np.asarray(f['insolvent_year']) > 0).sum())
        ru, cu = np.asarray(f['refund_unpaid_year']), np.asarray(f['cost_unpaid_year'])
        marks['refund_unpaid_y1_5'] += int(((ru >= 1) & (ru <= 5)).sum())
        marks['cost_unpaid_y1_5'] += int(((cu >= 1) & (cu <= 5)).sum())
        for key, grp in (('six_years', hk.names[:6]), ('nine_years', None)):
            ph = hk.phi_group(grp)
            full = ph >= 1.0 - 1e-9
            marks[key] += np.where(full.any(axis=0) & (hk.start_year > 0), full.argmax(axis=0) + 1 - hk.start_year + 1, np.nan).tolist()
        if scen == 'none':                                                       # the identities of spec section 2, at the stored reference
            b0 = receipts(raw, gd0, {}, {}, 0.0)
            cur = sum(b0[k] for k in NINE)
            w = sum((1.0 - phi[:, i, :]) * b0[k] for i, k in enumerate(NINE)) + relief
            checks.append(dict(sit=sit, path=path or 'fixed', seed=seed, max_abs_cur_minus_pack=float(np.abs(cur - sum(B0.values())).max()), max_abs_W_minus_cur_minus_M1=float(np.abs(w - cur - m1).max()),
                               max_abs_sumPhiB_minus_M1d=float(np.abs(np.einsum('tkp,k->tp', phi, np.array([B0P[k] for k in NINE])) - m1d).max())))
        for rn, eps, eta, a, d, unit, tag, win in cases(scen):
            b = receipts(raw, gd0, eps, eta, d, win)
            T = relief.shape[0]
            spend0 = sum(B0.values()) if unit == 'nine' else sum(B0[k] for k in NINE[:6])
            spend = spend0 + a * np.arange(1, T + 1) / 10.0
            keys = NINE if unit == 'nine' else NINE[:6]
            cur = sum(b[k] for k in keys)
            rel = relief if unit == 'nine' else relief - sum(phi[:, i, :] * B0[k] for i, k in enumerate(NINE) if i >= 6)   # six: the relief is sized at constant shares, so the retired receipts of taxes 7 to 9 leave it at constant shares
            wdt = sum((1.0 - phi[:, i, :]) * b[k] for i, k in enumerate(NINE) if k in keys) + rel
            if scen == 'none' and unit == 'nine' and not tag and a == 0.0 and d == 0.0 and rn in ('R0', 'R2'):   # 378c S2: receipts per unit of household wealth (zero drift, no shock)
                mw = wealth_multiple(raw)
                for system, rev in (('current', cur), ('WDT', wdt)):
                    reach.setdefault((system, rn), []).append((rev, (rev / rev[:1]) / mw, mw))
            for system, rev in (('current', cur), ('WDT', wdt)):
                m = metrics(rev, spend)
                slot = pool.setdefault((system, unit, rn, a, d, tag), {k: [] for k in m})
                for k, v in m.items():
                    slot[k].append(v)
        print('job', sit, path, scen, 'seed', seed, f'{time.time() - t0:.0f} s', flush=True)
    rows = []
    for (system, unit, rn, a, d, tag), sl in pool.items():
        m = {k: np.concatenate(v) for k, v in sl.items()}
        rows.append(dict(sit=sit, path=path or 'fixed', scen=scen, system=system, unit=unit, response=rn, age=a, ero=d, variant=tag, **summarise(m)))
    for k in ('six_years', 'nine_years'):
        v = np.array(marks[k], float)
        marks[k] = dict(done=float(np.isfinite(v).mean()), median=float(np.nanmedian(v)) if np.isfinite(v).any() else None, p90=float(np.nanpercentile(v, 90)) if np.isfinite(v).any() else None)
    rr = []
    for (system, rn), v in reach.items():
        rev, idx, mw = (np.concatenate([x[i] for x in v], axis=1) for i in range(3))
        for y in REACH_YEARS:
            if y <= rev.shape[0]:
                p10, p50, p90 = np.percentile(idx[y - 1], (10, 50, 90))
                rr.append(dict(sit=sit, path=path or 'fixed', system=system, response=rn, year=y, n=int(idx.shape[1]), receipts_pct_gdp_median=float(np.median(rev[y - 1])), wealth_multiple_median=float(np.median(mw[y - 1])),
                               index_p10=float(p10), index_p50=float(p50), index_p90=float(p90)))
    return rows, marks, checks, rr


def main():
    os.makedirs(ARGS.out, exist_ok=True)
    print('308c comparator, commit', commit(), 'workers', ARGS.workers, 'smoke', ARGS.smoke, flush=True)
    jobs = [(s, p, sc) for s in SITS for p in PATHS for sc in SCENS]
    for sd in SEEDS:
        cs.context(sd, N)
    ctx = mp.get_context('fork')
    fr, fm, fc, fx = (open(f'{ARGS.out}/{n}.jsonl', 'w') for n in ('rows', 'marks', 'checks', 'reach'))
    with ctx.Pool(ARGS.workers) as p:
        for rows, marks, checks, rr in p.imap_unordered(job, jobs, chunksize=1):
            for x in rows:
                fr.write(json.dumps(x) + '\n')
            fm.write(json.dumps(marks) + '\n')
            for x in checks:
                fc.write(json.dumps(x) + '\n')
            for x in rr:
                fx.write(json.dumps(x) + '\n')
            for f in (fr, fm, fc, fx):
                f.flush()
    json.dump(dict(commit=commit(), minutes=round((time.time() - T0) / 60, 1), seeds=list(SEEDS), paths=N, gap_min=GAP_MIN, jobs=len(jobs), eps=EPS, eta=ETA, window=WINDOW, age=AGE, ero=ERO, ranges=ARGS.ranges, vintage=ARGS.vintage, b0_nine=round(sum(B0.values()), 3)), open(f'{ARGS.out}/meta.json', 'w'), indent=1)
    print('done', round((time.time() - T0) / 60, 1), 'min', flush=True)


if __name__ == '__main__':
    main()
