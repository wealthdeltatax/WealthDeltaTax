"""385c S2: the joint grid of coverage pace (the threshold path) and replacement pace (x) on 288c's settings. READ-ONLY on the model: every cell is 288c's own `cell()` and `run_cell()` (results/292c-headline/run.py, imported, not changed) with
the end threshold, the threshold path and (block D) the levy moved; the guru's approval of the grid is in project/briefs/open/385c-*.md ("Guru approval of the grid", 2026-12-12) and the grid is results/385c-threshold-grid/grid.md.

Blocks (a unit = one cell, run in one process; a grid cell pools SEEDS paths of 1,000 on three seeds, a point case 10,000 paths of 1,000 on seed 20261118):
  A core    sit x pace x 5,10,20,30 x end 75k,150k,300k,600k x {fixed; descending from GBP 10m over 20,50,100,200 years (log-linear)}, levy N1      160 units
  B shapes  slow_early and slow_late over 50 years from 10m, end 150k, x 5,10,20,30, N1                                                          16
  C starts  start 1m and 2m over 20,50,100,200 years, x 10, end 150k, N1                                                                          16
  D levy    N2 and N3 at fixed (end 150k) and at the centre descent (10m over 50 years, end 150k), x 5,10,20,30                                    32
  E points  x 10, N1, end 150k, fixed and the centre descent, both situations, 10,000 paths on seed 20261118                                       4
A descent is `descending` from `start` pounds: w_start = start / end, so the start stays in pounds when the end moves (319c's cell()).
Per unit one row (cells_part<k>.csv) and per decade rows (decades_part<k>.csv). Failure is read on 382c's three axes (the author's ruling of 2026-12-12): severity (the maximum annual gap, % of GDP: under 5, 5 to 10, 10 to 20, 20 or more), persistence (years in breach:
1 to 9, 10 to 49, 50 to 99, 100 or more) and the lowest runway from year 50 (30 or more, 20 to 30, 10 to 20, 5 to 10, under 5 years), each as a share of ALL paths (severity and persistence count the breaching paths only, as 382c's tables), a breach being the annual shortfall above 0.01% of GDP;
censoring at the horizon is stated. The old flags (political failure, the 1e-9 flag, unpaid refund) are written as labelled `diag_` columns only: they are what run 8's cells report, and the reproduction check compares them.
Usage (Actions only): NPY_DISABLE_CPU_FEATURES=X86_V4 python -I results/385c-threshold-grid/run.py --parts 4 --part 0 --workers 3 --out out [--smoke]"""
import sys, os, csv, json, time, argparse, importlib.util, multiprocessing as mp
ap = argparse.ArgumentParser()
ap.add_argument('--parts', type=int, default=4)
ap.add_argument('--part', type=int, default=0)
ap.add_argument('--workers', type=int, default=1)
ap.add_argument('--out', default='out')
ap.add_argument('--smoke', action='store_true', help='4 units of the part, 50 paths, 30 years, one seed: a check of the driver, not the study')
ap.add_argument('--list', action='store_true', help='print the plan (units, weights, parts) and stop; no model is run')
ARGS = ap.parse_args()
if ARGS.workers < 0:
    ARGS.workers = max(1, (os.cpu_count() or 2) + ARGS.workers)
sys.path.insert(0, 'model')
_argv = sys.argv
sys.argv = ['x', '--mode', 'full', '--confirm-full', '288c', '--workers', '1', '--chunk', '1000', '--out', '/tmp/_hr_unused']          # 288c's driver parses its own arguments at import; its main() sits under __main__ and does not run
_s = importlib.util.spec_from_file_location('hr', 'results/292c-headline/run.py')
hr = importlib.util.module_from_spec(_s)
sys.modules['hr'] = hr
_s.loader.exec_module(hr)
sys.argv = _argv
import numpy as np

SMOKE = ARGS.smoke
if SMOKE:
    hr.H = 30
SEEDS3 = (20261118,) if SMOKE else (20261118, 20261125, 20261201)
CELL_N = 50 if SMOKE else 1000
CHUNK = 50 if SMOKE else 1000
POINT_N = 100 if SMOKE else 10_000
XS = (5.0, 10.0, 20.0, 30.0)
ENDS = (75_000, 150_000, 300_000, 600_000)
LENS = (20, 50, 100, 200)
HI = 10_000_000
CENTRE = dict(x=10.0, end=150_000)
BREACH = 0.01                                                    # % of GDP: 288c's materiality tier
SEV = (5.0, 10.0, 20.0)
PER = (10, 50, 100)
RUN = (30.0, 20.0, 10.0, 5.0)
GBR = 'data/country-packs/GBR/'
RECEIPTS = next(float(r['pct_gdp']) for r in csv.DictReader(open(GBR + 'receipts.csv')) if r['line'] == 'total_current')              # 41.2% of GDP, the pack's total current receipts (383c): a constant share
PAY_YEARS = (100, 200, 300)
PAYER_YEARS = (10, 30, 50, 100, 200, 300)


def label(start, n, shape):
    return 'fixed' if start is None else f'{start / 1e6:g}m_{n}y_{shape}'


def unit(block, sit, x, lev, end, start=None, n=None, shape='log_linear', kind='grid'):
    return dict(block=block, sit=sit, x=x, levy=lev, end=end, start=start, n=n, shape=shape, kind=kind, path=label(start, n, shape),
                key=f'{block}|{sit}|x{x:g}|{lev}|e{end // 1000}k|{label(start, n, shape)}', weight=11.7 if kind == 'point' else 3.0 if len(SEEDS3) == 3 else 1.0)


def units():
    u = []
    for sit in 'ab':
        for x in XS:
            for end in ENDS:
                u.append(unit('A', sit, x, 'N1', end))
                u += [unit('A', sit, x, 'N1', end, HI, n) for n in LENS]
    for sit in 'ab':
        for x in XS:
            u += [unit('B', sit, x, 'N1', 150_000, HI, 50, shp) for shp in ('slow_early', 'slow_late')]
    for sit in 'ab':
        u += [unit('C', sit, 10.0, 'N1', 150_000, st, n) for st in (1_000_000, 2_000_000) for n in LENS]
    for sit in 'ab':
        for lev in ('N2', 'N3'):
            for x in XS:
                u += [unit('D', sit, x, lev, 150_000), unit('D', sit, x, lev, 150_000, HI, 50)]
    for sit in 'ab':
        u += [unit('E', sit, 10.0, 'N1', 150_000, kind='point'), unit('E', sit, 10.0, 'N1', 150_000, HI, 50, kind='point')]
    return u


def assign(us, parts):
    """Longest first onto the lightest part; deterministic, so a part's units never change with the run."""
    load, mine = [0.0] * parts, [[] for _ in range(parts)]
    for u in sorted(us, key=lambda v: (-v['weight'], v['key'])):
        i = min(range(parts), key=lambda j: (load[j], j))
        mine[i].append(u)
        load[i] += u['weight']
    return mine, load


def first_year(m):
    return np.where(m.any(axis=0), m.argmax(axis=0) + 1, 0)


def longest_spell(pos):
    cur, best = np.zeros(pos.shape[1]), np.zeros(pos.shape[1])
    for row in pos:
        cur = (cur + 1.0) * row
        best = np.maximum(best, cur)
    return best


def path_features(raw, hk, ex):
    """Per path scalars (P,) and per-decade means (P, T/10) of one chunk. The runway is 382c's (L at the start of the year over the structural gap D minus cash paid), read from year 50."""
    s, f = ex['series'], raw.r['fund']
    gdp = np.asarray(raw.r['gdp'], float)
    T, P = gdp.shape
    a = lambda k: np.asarray(f[k], float)
    un = np.asarray(s['shortfall_pct_gdp'], float)
    L, D, rL = a('L'), a('D'), a('dL_repl')
    g = D - (a('repl_paid') - rL)
    gp = 100.0 * g / gdp
    L_open = np.vstack([np.zeros((1, P)), L[:-1]])
    with np.errstate(divide='ignore', invalid='ignore'):
        rw = np.minimum(np.where(gp > 1e-9, L_open / np.maximum(g, 1e-300), 999.0), 999.0)
    breach = un > BREACH
    Lp = np.asarray(s['fund_pct_gdp'], float)
    pay = 100.0 * a('repl_paid') / gdp / (RECEIPTS / 100.0)
    payer, bloc, maj = (np.asarray(s[k], float) for k in ('payer_share', 'bloc', 'maj50'))
    at = lambda m, y: m[min(y, T) - 1]
    out = dict(maxgap=un.max(axis=0), nb=breach.sum(axis=0).astype(float), spell=longest_spell(breach), fb=first_year(breach), still=breach[-1].astype(float), minrw50=rw[49:].min(axis=0) if T > 49 else np.full(P, 999.0),
               Lpk=Lp.max(axis=0), Lpk_year=Lp.argmax(axis=0) + 1.0, pay_peak=pay.max(axis=0), payer_first50=first_year(payer >= 0.5), maj_first=first_year(maj >= 0.5), maj_above=(maj >= 0.5).mean(axis=0),
               six=ex['times']['six'], nine=ex['times']['nine'], start=ex['times']['start'], diag_fb9=(un > 1e-9).any(axis=0).astype(float), diag_pol=(np.asarray(s['political_failure'][-1], float) > hr.TOL).astype(float),
               diag_unpaid=(np.asarray(s['refund_peak'][-1], float) > hr.TOL).astype(float), diag_draw=(np.asarray(s['borrowing_on'], float).max(axis=0) > 0).astype(float))
    for y in (25, 50, 100, 300):
        out[f'L{y}'] = at(Lp, y)
    for y in PAY_YEARS:
        out[f'pay{y}'] = at(pay, y)
    for y in PAYER_YEARS:
        out[f'payer{y}'] = at(payer, y)
    out['bloc30'], out['bloc100'] = at(bloc, 30), at(bloc, 100)
    nd = T // 10
    dec = lambda m: m[:nd * 10].reshape(nd, 10, P).mean(axis=1).T
    out['dec_payer'], out['dec_bloc'], out['dec_maj'] = dec(payer), dec(bloc), dec(maj)
    out['dec_L'] = Lp[9:nd * 10:10].T
    out['dec_maj_ok'] = (maj >= 0.5)[:nd * 10].reshape(nd, 10, P).mean(axis=1).T
    return out


def pct(v, p):
    v = np.asarray(v, float)
    v = v[np.isfinite(v)]
    return float(np.percentile(v, p)) if v.size else float('nan')


def cell_row(u, c, cat, x_solved, wall):
    N = len(cat['maxgap'])
    br = cat['nb'] > 0
    row = dict(block=u['block'], situation=u['sit'], x=u['x'], x_solved=round(float(x_solved), 6), levy=u['levy'], end_gbp=u['end'], path=u['path'], start_gbp=u['start'] or '', years=u['n'] or '', shape=u['shape'] if u['start'] else '',
               kind=u['kind'], seeds=len(SEEDS3) if u['kind'] == 'grid' else 1, paths=N, wall_s=round(wall, 1))
    for g in ('six', 'nine'):
        t = cat[g]
        done = t[np.isfinite(t)]
        row.update({f'{g}_median': pct(t, 50), f'{g}_p10': pct(t, 10), f'{g}_p90': pct(t, 90), f'{g}_never_pct': 100.0 * float(np.isnan(t).mean())})
        sa = (t - cat['start'] + 1)[np.isfinite(t) & (cat['start'] > 0)]
        row[f'{g}_from_start_median'] = float(np.median(sa)) if sa.size else float('nan')
    row['started_pct'] = 100.0 * float((cat['start'] > 0).mean())
    row['breach_pct'] = 100.0 * float(br.mean())
    row['still_in_breach_at_horizon_pct'] = 100.0 * float(cat['still'].mean())
    sev = np.digitize(cat['maxgap'], SEV)
    per = np.digitize(cat['nb'], PER)
    for i, nm in enumerate(('S1_under5', 'S2_5to10', 'S3_10to20', 'S4_20plus')):
        row[f'sev_{nm}_pct'] = 100.0 * float(((sev == i) & br).mean())
    for i, nm in enumerate(('P1_1to9', 'P2_10to49', 'P3_50to99', 'P4_100plus')):
        row[f'per_{nm}_pct'] = 100.0 * float(((per == i) & br).mean())
    r = cat['minrw50']
    for nm, m in (('R0_30plus', r >= 30), ('R1_20to30', (r >= 20) & (r < 30)), ('R2_10to20', (r >= 10) & (r < 20)), ('R3_5to10', (r >= 5) & (r < 10)), ('R4_under5', r < 5)):
        row[f'run_{nm}_pct'] = 100.0 * float(m.mean())
    row['first_breach_median_breaching'] = pct(cat['fb'][br], 50)
    row['gap_years_median_breaching'] = pct(cat['nb'][br], 50)
    row['longest_spell_median_breaching'] = pct(cat['spell'][br], 50)
    row['max_gap_median_breaching'] = pct(cat['maxgap'][br], 50)
    row['max_gap_p90_all'] = pct(cat['maxgap'], 90)
    for y in (25, 50, 100, 300):
        row[f'L{y}_pct_gdp_median'] = pct(cat[f'L{y}'], 50)
    row['L_peak_pct_gdp_median'], row['L_peak_year_median'] = pct(cat['Lpk'], 50), pct(cat['Lpk_year'], 50)
    for y in PAY_YEARS:
        row[f'fund_payments_y{y}_pct_receipts_median'] = pct(cat[f'pay{y}'], 50)
    row['fund_payments_peak_pct_receipts_median'] = pct(cat['pay_peak'], 50)
    for y in PAYER_YEARS:
        row[f'payers_y{y}_pct_households_mean'] = 100.0 * float(np.nanmean(cat[f'payer{y}']))
    t = cat['payer_first50']
    row['payers_half_first_year_median'] = pct(t[t > 0], 50)
    row['payers_half_never_pct'] = 100.0 * float((t == 0).mean())
    t = cat['maj_first']
    row['maj50_first_year_median'] = pct(t[t > 0], 50)
    row['maj50_never_pct'] = 100.0 * float((t == 0).mean())
    row['maj50_share_of_horizon_mean_pct'] = 100.0 * float(cat['maj_above'].mean())
    row['bloc_y30_pct_households_mean'], row['bloc_y100_pct_households_mean'] = 100.0 * float(np.nanmean(cat['bloc30'])), 100.0 * float(np.nanmean(cat['bloc100']))
    row['diag_political_failure_pct'] = 100.0 * float(cat['diag_pol'].mean())
    row['diag_fund_flag_1e-9_pct'] = 100.0 * float(cat['diag_fb9'].mean())
    row['diag_unpaid_refund_pct'] = 100.0 * float(cat['diag_unpaid'].mean())
    row['diag_government_draw_pct'] = 100.0 * float(cat['diag_draw'].mean())
    return row


def decade_rows(u, cat):
    nd = cat['dec_payer'].shape[1]
    rows = []
    for d in range(nd):
        rows.append(dict(block=u['block'], situation=u['sit'], x=u['x'], levy=u['levy'], end_gbp=u['end'], path=u['path'], decade=f'{10 * d + 1}-{10 * d + 10}', payers_pct_households_mean=100.0 * float(np.nanmean(cat['dec_payer'][:, d])),
                         bloc_pct_households_mean=100.0 * float(np.nanmean(cat['dec_bloc'][:, d])), maj50_pct_households_mean=100.0 * float(np.nanmean(cat['dec_maj'][:, d])), maj50_met_pct_paths=100.0 * float(np.nanmean(cat['dec_maj_ok'][:, d])),
                         L_pct_gdp_median_end=float(np.median(cat['dec_L'][:, d]))))
    return rows


def job(u):
    t0 = time.time()
    try:
        thr = None if u['start'] is None else dict(path='descending', w_start=u['start'] / u['end'], years=u['n'], shape=u['shape'])
        c = hr.cell(u['sit'], x=u['x'], levy=u['levy'], end=float(u['end']), thr=thr)
        chunks = [(sd, 0, CELL_N) for sd in SEEDS3] if u['kind'] == 'grid' else [(SEEDS3[0], a, min(CHUNK, POINT_N - a)) for a in range(0, POINT_N, CHUNK)]
        feats, xs = [], None
        for sd, a, n in chunks:
            raw, hk, ctx0, th2, xs = hr.run_cell(c, sd, a, a + n)
            ex = hr.extract(c, raw, hk, ctx0, th2, full=False)
            feats.append(path_features(raw, hk, ex))
            del raw, hk, ex
        cat = {k: np.concatenate([f[k] for f in feats]) for k in feats[0]}
        return u, cell_row(u, c, cat, xs, time.time() - t0), decade_rows(u, cat), None
    except Exception as e:                                       # a cell the model cannot build is reported with its reason, not hidden
        import traceback
        print('FAILED', u['key'], repr(e)[:300], flush=True)
        traceback.print_exc()
        return u, None, None, repr(e)[:300]


def wcsv(path, rows):
    with open(path, 'w', newline='\n') as fh:
        w = csv.DictWriter(fh, fieldnames=list(rows[0]))
        w.writeheader()
        w.writerows({k: (f'{v:.6g}' if isinstance(v, float) else v) for k, v in r.items()} for r in rows)


def main():
    t0 = time.time()
    allu = units()
    mine, load = assign(allu, ARGS.parts)
    if ARGS.list:
        print(json.dumps(dict(units=len(allu), weight=round(sum(u['weight'] for u in allu), 1), parts=ARGS.parts, part_weights=[round(v, 1) for v in load], part_units=[len(m) for m in mine]), indent=1))
        return
    us = mine[ARGS.part]
    if SMOKE:
        us = [u for u in us if u['kind'] == 'grid'][:3] + [u for u in us if u['kind'] == 'point'][:1] if any(u['kind'] == 'point' for u in us) else us[:4]
    out = ARGS.out
    os.makedirs(out, exist_ok=True)
    print(f'385c part {ARGS.part} of {ARGS.parts}: {len(us)} units, weight {sum(u["weight"] for u in us):.1f}, horizon {hr.H}, seeds {SEEDS3}, workers {ARGS.workers}', flush=True)
    res = list(mp.get_context('fork').Pool(ARGS.workers, maxtasksperchild=1).imap_unordered(job, us, chunksize=1)) if ARGS.workers > 1 else [job(u) for u in us]
    ok = sorted([(u['key'], r, d) for u, r, d, e in res if r is not None])
    failed = [dict(unit=u['key'], why=e) for u, r, d, e in res if r is None]
    if ok:
        wcsv(f'{out}/cells_part{ARGS.part}.csv', [r for _, r, _ in ok])
        wcsv(f'{out}/decades_part{ARGS.part}.csv', [x for _, _, d in ok for x in d])
    meta = dict(part=ARGS.part, parts=ARGS.parts, smoke=SMOKE, horizon=hr.H, seeds=list(SEEDS3), units=len(us), done=len(ok), failed=failed, weight=round(sum(u['weight'] for u in us), 1), wall_s=round(time.time() - t0, 1),
                receipts_pct_gdp=RECEIPTS, unit_wall_s={k: r['wall_s'] for k, r, _ in ok})
    json.dump(meta, open(f'{out}/part.json', 'w'), indent=1, sort_keys=True)
    md = [f'# 385c part {ARGS.part}: {len(ok)} of {len(us)} units, wall {meta["wall_s"]} s', '', '| block | sit | x | levy | end | path | paths | six med / never % | nine med / never % | breach % | S4 20+ % | P4 100+ % | R4 <5y % | L100 % GDP | pay y200 % rec | half payers yr | maj50 first / never % |',
          '|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|']
    f1 = lambda v, d=1: f'{float(v):,.{d}f}' if v == v and v != '' else ''
    for _, r, _ in ok:
        md.append(f"| {r['block']} | {r['situation']} | {r['x']:g} | {r['levy']} | {r['end_gbp'] // 1000}k | {r['path']} | {r['paths']} | {f1(r['six_median'], 0)} / {f1(r['six_never_pct'])} | {f1(r['nine_median'], 0)} / {f1(r['nine_never_pct'])} | {f1(r['breach_pct'])} | "
                  f"{f1(r['sev_S4_20plus_pct'])} | {f1(r['per_P4_100plus_pct'])} | {f1(r['run_R4_under5_pct'])} | {f1(r['L100_pct_gdp_median'], 0)} | {f1(r['fund_payments_y200_pct_receipts_median'])} | {f1(r['payers_half_first_year_median'], 0)} | "
                  f"{f1(r['maj50_first_year_median'], 0)} / {f1(r['maj50_never_pct'])} |")
    open(f'{out}/tables.md', 'w').write('\n'.join(md) + '\n')
    print('\n'.join(md), flush=True)
    print(json.dumps({k: v for k, v in meta.items() if k != 'unit_wall_s'}, sort_keys=True), flush=True)
    if failed:
        sys.exit(1)


if __name__ == '__main__':
    main()
