"""431c S3: the refund and replacement arms on the same paths. Analysis only: no default or register row changes; every arm is a set of switches (model-specs/refund-architecture.md).
Cells: 400c's 14 (situations a and b x {no shock, crash A1 to A4, the 342c effects bracket up and adverse}, levy N1), built by 400c's own driver (results/400c-council-search/run.py, loaded, not copied) with its reference rule (the proactive council, lag 1, end threshold GBP 150k),
at the paces x 10, 34, 70, seeds 20261118, 20261125, 20261201, 500 paths, 300 years; `pension_gain_lien` on in every setting.
Settings (14): `current` (the council as it is: unlimited backstop, no gate), `rule426` (426c's fund_size_rule, 1-in-20, 1 year, commit 0.5), and A (fund only, ring-fence, gate), B (ring-fence, backstop repaid 50% at 1.75% real, gate), B0 (the same, never repaid, no interest), C (pooled, gate only), each at gate tolerance 1.00, 0.90, 0.75.
Variants, on the no-shock cells only: retention 0 and 0.5 (A, B, B0, C), the ring-fence 1-in-200 over 5 years (A, B, B0), the commitment at completion (A, B, B0, C).
Usage (Actions; by hand only --list):  NPY_DISABLE_CPU_FEATURES=X86_V4 python -I results/431c-architecture/run.py --parts 4 --part 0 --workers {nproc} --out out [--smoke] | --merge DIR --out out"""
import sys, os, csv, json, glob, time, argparse, resource, importlib.util, multiprocessing as mp

ap = argparse.ArgumentParser()
ap.add_argument('--parts', type=int, default=1)
ap.add_argument('--part', type=int, default=0)
ap.add_argument('--workers', type=int, default=1)
ap.add_argument('--out', default='out')
ap.add_argument('--merge', default='')
ap.add_argument('--smoke', action='store_true', help='50 paths, 120 years, x 34, one seed: a check of the driver')
ap.add_argument('--list', action='store_true')
A_ = ap.parse_args()
PATHS, H, XS, SEEDS = (50, 120, (34,), (20261118,)) if A_.smoke else (500, 300, (10, 34, 70), (20261118, 20261125, 20261201))
TOLS = (1.0, 0.9, 0.75)
SCENS, SITS = ('none', 'A1', 'A2', 'A3', 'A4', 'up', 'adverse'), ('a', 'b')
SHOCK_YEAR = dict(A1=30, A2=40, A3=20, A4=30)                        # the first year of each crash (256c-council-stall/stall.py)
ARMS = dict(A=dict(ringfence='on', sustain_gate='on'),
            B=dict(ringfence='on', sustain_gate='on', promise_regime='backstop', repay_share=0.5, repay_rate_pct=1.75),
            B0=dict(ringfence='on', sustain_gate='on', promise_regime='backstop', repay_share=0.0),
            C=dict(sustain_gate='on'))
RULE426 = dict(fund_size_rule='on', fund_size_confidence=20, fund_size_horizon=1, commit_share=0.5, commit_basis='as_built')


def settings():
    """[(name, arm, levers, variant)]; `variant` is False for the 14 main settings."""
    out = [('current', 'current', {}, False), ('rule426', 'rule426', {}, False)]
    out += [(f'{a}_t{int(100 * t)}', a, dict(lv, gate_tolerance=t), False) for a, lv in ARMS.items() for t in TOLS]
    out += [(f'{a}_m{int(100 * m)}', a, dict(lv, gate_retention=m), True) for a, lv in ARMS.items() for m in (0.0, 0.5)]
    out += [(f'{a}_K200', a, dict(ARMS[a], ringfence_confidence=200, ringfence_horizon=5), True) for a in ('A', 'B', 'B0')]
    out += [(f'{a}_completion', a, dict(lv, gate_commitment='completion'), True) for a, lv in ARMS.items()]
    return out


def jobs():
    return [(n, sit, scen, x, seed) for n, _, _, variant in settings() for sit in SITS for scen in (('none',) if variant else SCENS) for x in XS for seed in SEEDS]


# ---- the model and 400c's driver, loaded only where a cell is run ----------------------------------------------------------------------------------------------------------------------------------------------------------------
CS = None
EXTRA = {}


def load():
    global CS, np, ar, wf, fz
    if CS is not None:
        return
    sys.path.insert(0, 'model')
    old, sys.argv = sys.argv, ['x', '--stage', 'screen']
    try:
        s = importlib.util.spec_from_file_location('cs400', 'results/400c-council-search/run.py')
        CS = importlib.util.module_from_spec(s)
        sys.modules['cs400'] = CS
        s.loader.exec_module(CS)
    finally:
        sys.argv = old
    np = CS.np
    from model_v3.core import architecture as ar, fund_size as fz, waterfall as wf
    CS.hr.H = H
    replace = CS.hr.replace
    CS.hr.replace = lambda ctx, **kw: replace(ctx, **kw, **EXTRA)          # the switches reach run_cell's context (fields of Ctx), as results/425c-pension-lien/run.py does


def pc(v, q):
    return float(np.percentile(np.asarray(v, float), q))


def spell(m):
    """(P,) the longest run of True years."""
    run, longest = np.zeros(m.shape[1], int), np.zeros(m.shape[1], int)
    for row in m:
        run = np.where(row, run + 1, 0)
        longest = np.maximum(longest, run)
    return longest


def measure(raw, hk, scen, seed_pct):
    """The four outcome groups of one run, per path first, then read across paths. Cumulative sums and peaks are in % of each year's GDP, so late years do not swamp early ones."""
    r, f = raw.r, raw.r['fund']
    g = lambda k: np.asarray(f[k], float)
    gdp, stock, rr = np.asarray(r['gdp'], float), g('stock'), g('rr')
    T, P = gdp.shape
    zero = np.zeros((T, P))
    got = lambda k: g(k) if k in f else zero
    shift = lambda v, first=0.0: np.vstack([np.zeros((1, P)) + first, v[:-1]])
    pct = lambda v: 100.0 * v / gdp[:len(v)]                                                    # `v` runs from year 1
    unpaid, carried = g('unpaid'), g('carried_paid')
    ref = np.maximum(g('due') - shift(unpaid - carried), 0.0)                                  # the year's refund claims (`due` holds the carried unpaid too)
    newly = np.maximum(unpaid - shift(unpaid - carried), 0.0)
    draw, debt = got('gov_draw'), got('gov_debt')
    fund, claim, gap = pct(stock), pct(debt), pct(g('unmet'))
    lam, shock, rg = fz.stress(rr, ref, gdp, 20, 1)
    tm = fz.terms(ref, unpaid, g('cost_due'), g('dC_plan') + g('dL_plan'), 0.0, 0.0, gdp, lam[:, None], shock[:, None], fz.RG_MIN, 0.0)
    filled = shift(np.maximum.accumulate((g('S_short') >= g('S_target') - 1e-9) & (g('S_target') > 0), axis=0).astype(float)) > 0.5
    short = filled & (stock < tm['a'] + tm['c'])
    breach = gap > 1.0
    m1a, m1b, D = (np.asarray(r[k], float) for k in ('M1a', 'M1b', 'M1d'))
    names = list(hk.names)
    out = {}
    for n in (100, 300):
        n_ = min(n, T)
        s = slice(0, n_)
        claims = np.maximum((ref[s] / gdp[s]).sum(axis=0), 1e-12)
        peak = claim[s].max(axis=0)
        at = claim[s].argmax(axis=0)
        fund_at = fund[s][at, np.arange(P)]
        out.update({
            # 1 refund payment
            f'ref_fund_share_pct_{n}': 100.0 * float(np.mean(1.0 - ((draw[s] + newly[s]) / gdp[s]).sum(axis=0) / claims)),
            f'ref_unpaid_paths_pct_{n}': 100.0 * float((unpaid[s] > 1e-9).any(axis=0).mean()),
            f'ref_unpaid_max_gdp_p99_{n}': pc(pct(unpaid[s]).max(axis=0), 99),
            f'gov_draw_paths_pct_{n}': 100.0 * float((draw[s] > 1e-9).any(axis=0).mean()),
            f'gov_draw_cum_gdp_mean_{n}': float(pct(draw[s]).sum(axis=0).mean()),
            f'gov_draw_cum_gdp_p99_{n}': pc(pct(draw[s]).sum(axis=0), 99),
            f'claim_peak_gdp_p50_{n}': pc(peak, 50), f'claim_peak_gdp_p90_{n}': pc(peak, 90), f'claim_peak_gdp_p99_{n}': pc(peak, 99),
            f'claim_peak_over_fund_p90_{n}': pc(np.where(peak > 0, peak / np.maximum(fund_at, 1e-9), 0.0), 90),
            f'claim_end_gdp_mean_{n}': float(claim[n_ - 1].mean()), f'claim_end_gdp_p99_{n}': pc(claim[n_ - 1], 99),
            f'interest_cum_gdp_mean_{n}': float(pct(got('gov_interest')[s]).sum(axis=0).mean()),
            # 2 refund solvency
            f'fund_below_capital_years_pct_{n}': 100.0 * float(short[s].sum() / max(filled[s].sum(), 1)),
            f'fund_below_capital_spell_p90_{n}': pc(spell(short[s]), 90),
            # 3 replacement stability
            f'gap_paths_pct_{n}': 100.0 * float(breach[s].any(axis=0).mean()),
            f'gap_years_mean_{n}': float(breach[s].sum(axis=0).mean()),
            f'gap_spell_p90_{n}': pc(spell(breach[s]), 90),
            f'gap_cum_gdp_p50_{n}': pc(gap[s].sum(axis=0), 50), f'gap_cum_gdp_p99_{n}': pc(gap[s].sum(axis=0), 99),
            f'paused_years_mean_{n}': float((hk.PAUSED & hk.STARTED)[s].sum(axis=0).mean()),
            f'reversal_years_mean_{n}': float((hk.REINST[s] > 1e-9).sum(axis=0).mean()),
            f'gate_shut_years_pct_{n}': 100.0 * float(got('gate_shut')[s].mean()),
            f'take_vol_pp_{n}': float(np.std(np.diff(m1a[s], axis=0), axis=0).mean()),
        })
        # 4 fund scale
        prev = shift(stock, seed_pct / 100.0 * gdp[0])
        income = (rr * prev)[s].sum(axis=0)
        out.update({
            f'fund_gdp_p50_{n}': pc(fund[n_ - 1], 50), f'fund_gdp_p90_{n}': pc(fund[n_ - 1], 90), f'fund_peak_gdp_p50_{n}': pc(fund[s].max(axis=0), 50), f'fund_peak_gdp_p90_{n}': pc(fund[s].max(axis=0), 90),
            f'return_income_over_fund_p50_{n}': pc(income / np.maximum(stock[n_ - 1], 1e-9), 50),
            f'draw_rate_pct_p50_{n}': pc(100.0 * (g('repl_paid')[s] / np.maximum(prev[s], 1e-9)).mean(axis=0), 50),
            f'return_after_cost_pct_{n}': 100.0 * float(np.median((rr - g('cost_paid') / np.maximum(prev, 1e-9))[s])),
            f'D_gdp_p50_{n}': pc(D[n_ - 1], 50), f'receipts_gdp_p50_{n}': pc((m1a + m1b)[n_ - 1], 50),
            f'endow_gdp_p50_{n}': pc(np.maximum(D[n_ - 1] - (m1a + m1b)[n_ - 1], 0.0) / max(float(rg[n_ - 1]) - 0.002, fz.RG_MIN), 50),
        })
    for label, group in (('six', names[:6]), ('nine', names)):
        t = np.asarray(hk.time(1.0, group), float)
        out[f'{label}_median_year'] = float(np.median(np.where(t > 0, t, T + 1)))
        out[f'{label}_never_pct'] = 100.0 * float((t == 0).mean())
    start = SHOCK_YEAR.get(scen)
    if start and start < T:                                                                    # recovery: years from the crash's first year until the fund is again the multiple of GDP it was the year before
        back = fund[start - 1:] >= fund[start - 2]
        yrs = np.where(back.any(axis=0), back.argmax(axis=0), T)
        out['recovery_years_p50'], out['recovery_never_pct'] = pc(yrs, 50), 100.0 * float((~back.any(axis=0)).mean())
    else:
        out['recovery_years_p50'], out['recovery_never_pct'] = '', ''
    return out


def cell(job):
    name, sit, scen, x, seed = job
    load()
    t0 = time.time()
    _, arm, levers, variant = next(s for s in settings() if s[0] == name)
    arch = ar.setting(levers)
    EXTRA.clear()
    EXTRA.update(pglien=True, arch=arch)
    r = dict(CS.DEFAULT, x=float(x))
    c = CS.cell_of(r, sit, scen)
    if arch is not None:
        c = dict(c, regime=CS.hr.BACKSTOP if levers.get('promise_regime') == 'backstop' else None)
    if arm == 'rule426':
        c = dict(c, fcap=wf.cap_setting(RULE426))
    raw, hk, ctx0, th2 = CS.run_built(c, CS.control_of(r), seed, PATHS)
    f = raw.r['fund']
    for key, rec in (('gate', 'gate_shut'), ('fence', 'ringfence'), ('repay', 'gov_interest')):
        if arch and key in arch and (key != 'repay' or arch[key]['rate']) and rec not in f:
            raise RuntimeError(f'{name}: the switch {key} did not reach the run')
    if arm == 'rule426' and 'size_T' not in f:
        raise RuntimeError('rule426: the fund-size rule did not run')
    row = dict(setting=name, arm=arm, variant=int(variant), situation=sit, scenario=scen, x=x, seed=seed, paths=PATHS, **measure(raw, hk, scen, c['seed_pct']), wall_s=round(time.time() - t0, 1), rss_mb=resource.getrusage(resource.RUSAGE_SELF).ru_maxrss // 1024)
    print('done', name, sit, scen, x, seed, row['wall_s'], 's', row['rss_mb'], 'MB', flush=True)
    return row


def write(rows, path):
    with open(path, 'w', newline='') as fh:
        w = csv.DictWriter(fh, fieldnames=list(rows[0]))
        w.writeheader()
        w.writerows(rows)


def main():
    all_ = jobs()
    if A_.list:
        print(json.dumps(dict(settings=len(settings()), runs=len(all_), paths=PATHS, years=H, parts=A_.parts)))
        return
    os.makedirs(A_.out, exist_ok=True)
    if A_.merge:
        rows = [r for f in sorted(glob.glob(f'{A_.merge}/*/runs.csv')) for r in csv.DictReader(open(f, newline=''))]
        keys = {(r['setting'], r['situation'], r['scenario'], int(r['x']), int(r['seed'])) for r in rows}
        missing = [j for j in all_ if j not in keys]
        if missing or len(rows) != len(all_):
            sys.exit(f'merge: {len(rows)} rows for {len(all_)} runs, {len(missing)} missing, e.g. {missing[:5]}')
        write(rows, f'{A_.out}/runs.csv')
        json.dump(dict(brief='431c', stage='S3', runs=len(rows), paths=PATHS, years=H, paces=XS, seeds=SEEDS, settings={n: lv for n, _, lv, _ in settings()}), open(f'{A_.out}/meta.json', 'w'), indent=1)
        return
    mine = all_[A_.part::A_.parts]
    if A_.smoke:                                                               # every setting once, and one crash cell
        mine = [(n, 'a', 'none', XS[0], SEEDS[0]) for n, *_ in settings()] + [('B_t100', 'a', 'A2', XS[0], SEEDS[0])]
    if A_.workers > 1:
        with mp.Pool(A_.workers, maxtasksperchild=8) as pool:
            rows = pool.map(cell, mine, chunksize=1)
    else:
        rows = [cell(j) for j in mine]
    write(rows, f'{A_.out}/runs.csv')


if __name__ == '__main__':
    main()
