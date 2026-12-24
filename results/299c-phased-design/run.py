"""299c: the phased design on 268c's council: reserve fill, refund guarantee and payers as the threshold falls. ANALYSIS ONLY: nothing under `model/` changes.
Run from the repo root (Actions only):  NPY_DISABLE_CPU_FEATURES=X86_V4 python -I results/299c-phased-design/run.py --workers 4 --stage smoke --paths 40 --out out

Base cell: the 268c council (scenario none), situations a and b, the tranche levy at net 1% of GDP (K = net / 6.09, 293c: net levy = K x 6.09% of GDP on a mean path), the central schedule, end threshold GBP 150,000,
decoupled retirement, x = 293c's stored stage-1 boundary pace (`x_star`) interpolated in K for the fixed end state, floored to a tenth as 268c does (`x_solved`).
Units: the model's `ratio` is the threshold over the median house price per adult (GBP 300,000, data/country-packs/GBR/wealth_distribution.csv), so GBP 150,000 is ratio 0.5. Everything here is stated in pounds and
mapped by `RATIO`; the brief's "ratio 1.0 = GBP 150,000" is the threshold over GBP 150,000, a factor 2 from the model's lever.

Stages (--stage):
  smoke  the early checks, then the base cell and one descending path in both situations, plus one seed-reserve cell (S1; use --paths 40)
  core   the base cell, `fixed`, and the 48 descending paths (starts GBP 1, 2, 5, 10m x N 20, 40, 60, 100 x three shapes), both situations (200 paths)
  crash  the core grid again under the stated crashes A1 to A4 at x 10 (the share of paths where a crash is fully refunded)
  oat    one factor at a time around the base cell (end threshold, net levy, pace x) at the two paths nearest the extremes of the core grid, both situations
  seed   the seed-reserve search (S3): the base cell (fixed) and the two extreme paths, both situations, over the grid SEEDS of opening reserves (% of year-1 GDP); per-path scalars only (use 1000 paths: 99.9%
         of paths needs at least 1,000)
  support the beneficiary bloc (M16) and the transition burden (M17) on the base cell, the two extreme paths and a middle path, both situations (303c made them path-aware; 200 paths)
--part k/n takes every n-th cell starting at k (to split a stage across jobs).
Seed reserve (`seeded`): the model's opening balance `S0` of `waterfall_fund` (core/waterfall.py; the short reserve S, in the units of the receipts), set to a percent of year-1 GDP by wrapping `wf.waterfall_fund`
from here; no change under `model/`. `seed_pct` None leaves the model as it is; 0.0 is checked equal to None."""
import sys, os, json, time, argparse, importlib.util, subprocess, multiprocessing as mp
from dataclasses import replace

sys.path.insert(0, 'model')
ap = argparse.ArgumentParser()
ap.add_argument('--workers', type=int, default=1)
ap.add_argument('--stage', choices=('smoke', 'core', 'crash', 'oat', 'seed', 'support'), default='smoke')
ap.add_argument('--paths', type=int, default=200)
ap.add_argument('--seed', type=int, default=20261118)
ap.add_argument('--part', default='1/1')
ap.add_argument('--out', default='out')
ARGS = ap.parse_args()

_argv = sys.argv
sys.argv = ['x', '--stage', 'checks']                                            # 293c's parser runs at import and so does its load of 268c's driver; nothing of either runs (their stages sit under __main__)
_s = importlib.util.spec_from_file_location('lt', 'results/293c-corporate-levy-tranche/run.py')
lt = importlib.util.module_from_spec(_s)
sys.modules['lt'] = lt
_s.loader.exec_module(lt)
sys.argv = _argv
cs = lt.m                                                                        # 268c's driver, one copy only (it patches the council hook)
import numpy as np
from model_v3.core import burden as bd, support as su, threshold as th, waterfall as wf
from model_v3.runner import runner as R

SITS = ('a', 'b')
SLICE = 50                                                                       # paths a call of bloc and burden: their (T, lines, paths) arrays are large
HOUSE, END_GBP = 300_000.0, 150_000.0
NET_BASE, NET_PER_K = 1.0, 6.09                                                  # net levy of the base cell, % of GDP; the mean unit gain U of 293c (K x U = net levy)
RESERVE = 5.0                                                                    # the stated reserve: the fund's closing stock (S + L) at 5% of GDP
STARTS = {'1m': 1e6, '2m': 2e6, '5m': 5e6, '10m': 10e6}
NS = (20, 40, 60, 100)
SHAPES = ('log_linear', 'slow_early', 'slow_late')
ADVS = ('A1', 'A2', 'A3', 'A4')
RATIO = lambda gbp: gbp / HOUSE
CHECK_N = 200                                                                    # the early checks run on 200 paths: 268c's stored row is a 200-path row


def thr(start, n, shape):
    return dict(path='descending', w_start=start / END_GBP, years=n, shape=shape)


THR = {f'w{s}_n{n}_{sh}': thr(v, n, sh) for s, v in STARTS.items() for n in NS for sh in SHAPES}
SEEDS = (0.0, 0.5, 1.0, 2.0, 3.0, 5.0, 8.0, 12.0, 20.0)                      # opening short reserve S0, % of year-1 GDP: the grid the search reads
MIDDLE = 'w5m_n40_log_linear'
EXTREMES = ('w10m_n100_log_linear', 'w1m_n20_log_linear')                        # the slowest and the fastest of the core grid (the middle shape): the two paths the one-at-a-time sweeps use
X_CACHE = {}


def x_solved(sit, K):
    """293c's stored stage-1 boundary (200 paths by five seeds) interpolated in K, floored to a tenth."""
    if sit not in X_CACHE:
        b = json.load(open(f'{lt.HERE}/stage1/boundary.json'))['cases']
        X_CACHE[sit] = sorted((v['K'], v['x_star']) for k, v in b.items() if k.endswith('|' + sit) and v['K'] is not None and v['x_star'])
    ks, xs = zip(*X_CACHE[sit])
    return float(np.floor(np.interp(K, ks, xs) * 10) / 10)


def cell(sit, path=None, net=NET_BASE, x=None, end=END_GBP, adv='none', seed_pct=None):
    return dict(sit=sit, path=path, thr=THR[path] if path else None, net=net, K=net / NET_PER_K, x=x if x is not None else x_solved(sit, NET_BASE / NET_PER_K), end=end, ratio=RATIO(end), adv=adv, seed_pct=seed_pct)


def name(c, tag=''):
    return '_'.join([c['sit'], c['path'] or 'fixed', f"end{c['end'] / 1000:g}k", f"net{c['net']:g}", f"x{c['x']:g}", c['adv']] + ([tag] if tag else [])) + (f"_seed{c['seed_pct']:g}" if c['seed_pct'] is not None else '')


class seeded:
    """Wrap `waterfall_fund` so that the short reserve S opens at `pct` percent of year-1 GDP (S0); None leaves it alone."""
    def __init__(self, pct):
        self.pct = pct

    def __enter__(self):
        if self.pct is not None:
            self.o, pct, o = wf.waterfall_fund, self.pct, wf.waterfall_fund

            def f(rec, ref, r, gdp=None, *a, **k):
                k.setdefault('S0', pct / 100.0 * np.asarray(gdp, float)[0])
                return o(rec, ref, r, gdp, *a, **k)
            wf.waterfall_fund = f
        return self

    def __exit__(self, *e):
        if self.pct is not None:
            wf.waterfall_fund = self.o


def run_cell(c, n):
    """One council run of a cell on the first n paths of the draw. Returns (raw, hook)."""
    ctx0, th, gr, gd = cs.context(ARGS.seed, n)
    cs.set_sit(c['sit'], ctx0)
    spec = dict(levy='tranche', K=c['K'])
    object.__setattr__(ctx0, 'thr', c['thr'])                                    # the frozen Ctx of the cached context carries the lever for this run (298c)
    try:
        ctx = replace(ctx0, levy=lt.levy_cfg(spec))
        with seeded(c['seed_pct']):
            raw = cs.ct.core(ctx, lt.theta_for(spec, th), gr, gd, c['x'], council=dict(cs.COUNCIL), adv=None if c['adv'] == 'none' else c['adv'], spec=dict(cs.sw.SPEC, ratio=c['ratio']))
        return raw, cs.ct.HOOK[0]
    finally:
        object.__setattr__(ctx0, 'thr', None)


def record(raw, hk):
    """The arrays of one run kept for the tables: (100, P) by year unless named; per-path (P,) scalars."""
    r, f, run = raw.r, raw.r['fund'], raw.run
    gdp = np.asarray(r['gdp'])
    lev = np.asarray(r['M1b'])
    gross = 100.0 * (np.asarray(r['wdt_bn']) - np.asarray(run['refund'])) / gdp          # gross WDT receipts, % of GDP (refunds in `run` are negative)
    out = dict(stock_pct=np.asarray(r['S_gdp']), L_pct=100.0 * np.asarray(f['L']) / gdp, payers_pct=np.asarray(r['B1a']), net_pct=np.asarray(r['M1a']), levy_pct=lev, gross_pct=gross,
               refunds_pct=-100.0 * np.asarray(run['refund']) / gdp, unpaid_pct=100.0 * np.asarray(f['unpaid']) / gdp)
    six = hk.phi_group(hk.names[:6])
    start = hk.start_year
    full = six >= 1.0 - 1e-9
    out['phi6'] = np.asarray(six)
    out['years_six'] = np.where(full.any(axis=0) & (start > 0), full.argmax(axis=0) + 1 - start + 1, np.nan)
    st = out['stock_pct']
    out['years_reserve'] = np.where((st >= RESERVE).any(axis=0), (st >= RESERVE).argmax(axis=0) + 1, 0)      # first year the closing stock reaches RESERVE % of GDP; 0 never
    for k in ('insolvent_year', 'refund_unpaid_year', 'cost_unpaid_year', 'political_n', 'fill', 's_fill', 'l_fill'):
        out[k] = np.asarray(f[k])
    out = {k: np.asarray(v, np.float32) for k, v in out.items()}
    out['w_min'], out['adults_k'] = np.float64(raw.base.w_min), np.float64(run['adults_k'])
    return out


def slim(raw, hk):
    """The seed stage keeps per-path scalars only: when the first unpaid refund and the first unpaid cost fall, the fund at year 5 and the reserve year."""
    f, st = raw.r['fund'], np.asarray(raw.r['S_gdp'])
    out = {k: np.asarray(f[k], np.float32) for k in ('insolvent_year', 'refund_unpaid_year', 'cost_unpaid_year', 's_fill', 'fill')}
    out['fund_y5'] = np.asarray(st[4], np.float32)
    out['years_reserve'] = np.asarray(np.where((st >= RESERVE).any(axis=0), (st >= RESERVE).argmax(axis=0) + 1, 0), np.float32)
    out['unpaid_max_pct'] = np.asarray((100.0 * np.asarray(f['unpaid']) / np.asarray(raw.r['gdp']))[:5].max(axis=0), np.float32)
    out['w_min'] = np.float64(raw.base.w_min)
    return out


def support_record(c, raw, hk, n):
    """M16 and M17 on the walk's lines with the payer flag of each year (303c's call): `six` replaced taxes; series (100, P), per-path scalars (P,) as the mean over income deciles."""
    ctx, th_ = cs.context(ARGS.seed, n)[:2]
    cs.set_sit(c['sit'], ctx)
    fl, base = raw.fl, raw.base
    L = len(base.labels)
    k = len(fl['wt']) // L
    hw = np.tile(base.households_k, k)
    hw = hw / hw.sum()
    wdt = 1e6 * bd._net(fl, True) * np.tile(base.adults_k / base.households_k, k)[None, :, None] / fl['idx'][:, None, :]
    T, P = wdt.shape[0], wdt.shape[2]
    bill, income = base.income_deciles['total_tax'], base.income_deciles['gross_income']
    inc = R.patched(ctx, th_)
    inc = bd.incidence(inc, list(hk.names), ctx.mp['parts'], ctx.mp['payer_taxes'])
    flag = fl['w0'] >= base.w_min * fl['idx'][:, None, :] * th.phase(T, c['thr'])[:, None, None]
    ph, ic, out = hk.PHI[:, :6], inc[:6], {}
    parts = []
    for a in range(0, P, SLICE):
        w, f, p = wdt[:, :, a:a + SLICE], flag[:, :, a:a + SLICE], ph[:, :, a:a + SLICE]
        parts.append((su.bloc(p, ic, bill, income, w, hw, f), su.burden(p, ic, income, w, hw, f)))
    for key in ('share', 'half', 'net_gbp', 'payer'):
        out[f'bloc_{key}'] = np.concatenate([q[0][key] for q in parts], axis=1)
    out['burden_share'] = np.concatenate([q[1]['share'] for q in parts], axis=1).mean(-1)
    out['burden_agg'] = np.concatenate([q[1]['agg'] for q in parts], axis=1).mean(-1)
    for key in ('peak', 'year', 'before', 'never_pos', 'peaks', 'never', 'payers'):
        out[f'burden_{key}'] = np.nanmean(np.concatenate([q[1][key] for q in parts], axis=0), axis=-1)
    return {k: np.asarray(v, np.float32) for k, v in out.items()}


def job(item):
    key, c, n = item
    t0 = time.time()
    try:
        raw, hk = run_cell(c, n)
        res = slim(raw, hk) if ARGS.stage == 'seed' else record(raw, hk)
        if ARGS.stage == 'support':
            res.update(support_record(c, raw, hk, n))
    except Exception as e:                                                       # a cell the base cannot build (an end threshold with no line data) is reported, not hidden
        print('FAILED', key, repr(e), flush=True)
        return key, None, repr(e)
    print('done', key, f'{time.time() - t0:.0f} s', flush=True)
    return key, res, None


# ---- the early checks ---------------------------------------------------------------------------------------------------------------------------------------------------------------------------
def run268(path, n, x, council=None, seed=None):
    """268c's own core on the constant levy, with the threshold lever set (298c's check)."""
    council = cs.COUNCIL if council is None else council
    ctx = cs.context(ARGS.seed, n)[0]
    object.__setattr__(ctx, 'thr', path)
    try:
        return cs.core('a', 0, n, council, x, 'none', seed=ARGS.seed, n_draw=n)
    finally:
        object.__setattr__(ctx, 'thr', None)


def cells_differing(a, b, keys=None):
    d = {}
    for k in (keys or [k for k in a if k != 'ledger']):
        if k in b and np.asarray(a[k]).dtype.kind == 'f':
            u, v = np.asarray(a[k]), np.asarray(b[k])
            d[k] = int((~((u == v) | (np.isnan(u) & np.isnan(v)))).sum())
    return dict(cells_differing=int(sum(d.values())), keys_differing=[k for k, v in d.items() if v])


def checks():
    x = json.load(open('results/268c-council-scenario/solve_a_20261118.json'))['x_used']
    runs = {k: run268(s, CHECK_N, x)[0].run for k, s in (('unset', None), ('fixed', {'path': 'fixed'}), ('degenerate', dict(path='descending', w_start=1.0, years=1, shape='log_linear')))}
    out = {k: cells_differing(runs['unset'], v) for k, v in runs.items()}
    raw, hk = run268(None, CHECK_N, 3, dict(g1=cs.G1, s1=cs.HOLD, det=cs.DET))               # 272c's D5 row at x 3 (parallel, no order), as 298c checked
    c = cs.collect(raw, hk, None)
    stored = json.load(open('results/268c-council-scenario/checks.json'))['272c_D5_n10_m8_a_x3']
    got = dict(success=float(1 - c['political_failure'].mean()), fund_failure=float(c['fund_failure'].mean()), years_six_median=float(np.nanmedian(c['years_six'])),
               phi6_y30_mean=float(c['replaced_six'][2].mean()), phi6_y30_median=float(np.median(c['replaced_six'][2])))
    out['stored_272c_D5_a_x3'] = dict(got=got, stored=stored, max_abs_diff=max(abs(got[k] - stored[k]) for k in stored), paths=CHECK_N)
    n = min(ARGS.paths, 40)                                                      # the base cell's own wiring (tranche levy, ratio spec, seed wrapper), cheap
    for sit in SITS:
        base = cell(sit)
        r0 = run_cell(base, n)[0]
        for tag, c2 in (('degenerate_vs_fixed', dict(base, thr=dict(path='descending', w_start=1.0, years=1, shape='log_linear'))), ('seed0_vs_unset', dict(base, seed_pct=0.0)),
                        ('fixed_setting_vs_unset', dict(base, thr=dict(path='fixed')))):
            r1 = run_cell(c2, n)[0]
            d = cells_differing(r0.run, r1.run)
            f0, f1 = r0.r['fund'], r1.r['fund']
            d['fund_cells_differing'] = int(sum((np.asarray(f0[k]) != np.asarray(f1[k])).sum() for k in ('stock', 'L', 'unpaid')))
            out[f'base_{sit}_{tag}'] = dict(paths=n, **d)
    print(json.dumps(out, indent=1), flush=True)
    return out


# ---- the stages ---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------
def stage_cells():
    s = ARGS.stage
    out = {}
    for sit in SITS:
        if s == 'smoke':
            for c in (cell(sit), cell(sit, 'w5m_n40_log_linear')) + ((cell(sit, seed_pct=2.0),) if sit == 'a' else ()):
                out[name(c)] = c
        elif s in ('core', 'crash'):
            for p in (None, *THR):
                if s == 'core':
                    c = cell(sit, p)
                    out[name(c)] = c
                    if p is None:                                                # the fixed paces beside the solved one
                        for xv in (10.0, 20.0):
                            c = cell(sit, p, x=xv)
                            out[name(c)] = c
                else:
                    for a in ADVS:
                        c = cell(sit, p, x=10.0, adv=a)
                        out[name(c)] = c
        elif s == 'seed':
            for p in (None, *EXTREMES):
                for sd in SEEDS:
                    c = cell(sit, p, seed_pct=sd)
                    out[name(c)] = c
        elif s == 'support':
            for p in (None, *EXTREMES, MIDDLE):
                c = cell(sit, p)
                out[name(c)] = c
        else:                                                                    # oat: one factor at a time at the two extreme paths
            for p in EXTREMES:
                for c in ([cell(sit, p)] + [cell(sit, p, end=e) for e in (75_000.0, 150_000.0, 300_000.0, 600_000.0)] + [cell(sit, p, net=v) for v in (0.0, 0.5, 1.0, 2.0)] + [cell(sit, p, x=v) for v in (5.0, 10.0, 20.0)]):
                    out[name(c)] = c
    k, m = (int(v) for v in ARGS.part.split('/'))
    return {key: c for i, (key, c) in enumerate(sorted(out.items())) if i % m == k - 1}


def main():
    os.makedirs(ARGS.out, exist_ok=True)
    cs.context(ARGS.seed, CHECK_N)                                               # the contexts are built before the fork: each worker inherits them
    cs.context(ARGS.seed, ARGS.paths)
    chk = checks() if ARGS.part.split('/')[0] == '1' else {}
    cells = stage_cells()
    items = [(k, c, ARGS.paths) for k, c in cells.items()]
    failed = {}
    t0 = time.time()
    with mp.get_context('fork').Pool(max(1, min(ARGS.workers, len(items))), maxtasksperchild=1) as p:
        for key, res, err in p.imap_unordered(job, items, chunksize=1):
            if err:
                failed[key] = err
            else:
                np.savez_compressed(f'{ARGS.out}/cell_{key}.npz', **res)
    commit = subprocess.run(['git', 'rev-parse', '--short', 'HEAD'], capture_output=True, text=True).stdout.strip()
    json.dump(dict(commit=commit, stage=ARGS.stage, part=ARGS.part, paths=ARGS.paths, seed=ARGS.seed, reserve_pct_gdp=RESERVE, net_per_k=NET_PER_K, x_base={s: x_solved(s, NET_BASE / NET_PER_K) for s in SITS},
                   cells=cells, failed=failed, checks=chk, wall_s=round(time.time() - t0)), open(f'{ARGS.out}/meta.json', 'w'), indent=1)


if __name__ == '__main__':
    main()
