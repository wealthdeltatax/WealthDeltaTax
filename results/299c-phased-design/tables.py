"""299c: tables of the phased design. Run from the repo root: python -I results/299c-phased-design/tables.py DIR
Reads run.py's output in DIR (meta.json, cell_*.npz); writes tables.md and cells.csv. Cells are shares of paths or medians over paths [P10, P90 where stated]. A "path" here is one of the simulated return paths;
the threshold path is called the calendar path. Payers are percent of adults; the fund is the closing stock (S + L) in percent of GDP (record field r['S_gdp'] = 100 x fund['stock'] / gdp)."""
import sys, os, json, csv
import numpy as np

D = sys.argv[1]
M = json.load(open(f'{D}/meta.json'))
RES = M['reserve_pct_gdp']
CELLS = M['cells']
R = {k: np.load(f'{D}/cell_{k}.npz') for k in CELLS if os.path.exists(f'{D}/cell_{k}.npz')}
DEC = tuple(range(10, 101, 10))
YEARS = (1, 2, 3, 5, 10, 20, 30, 50, 100)

med = lambda v: float(np.nanmedian(v)) if np.isfinite(v).any() else float('nan')
p = lambda v, q: float(np.nanpercentile(v, q)) if np.isfinite(v).any() else float('nan')
pct = lambda v: f'{100 * v:.1f}'
f1 = lambda v: 'n/a' if v != v else f'{v:.1f}'
f2 = lambda v: 'n/a' if v != v else f'{v:.2f}'


def cover(z, b):
    """Share of paths with no unpaid refund or cost in years 1 to b (insolvent_year: the first such year, 0 none)."""
    iy = z['insolvent_year']
    return float(((iy == 0) | (iy > b)).mean())


def cover_refund(z, b):
    """Share of paths with no unpaid REFUND in years 1 to b (refund_unpaid_year; running-cost shortfalls are not counted)."""
    iy = z['refund_unpaid_year']
    return float(((iy == 0) | (iy > b)).mean())


def label(c):
    t = c['thr']
    if t is None:
        p = 'fixed'
    else:
        p = f"start {c['path'].split('_')[0][1:]}, N {t['years']}, {t['shape']}"
    extra = [f"end £{c['end'] / 1000:g}k", f"net levy {c['net']:g}%", f"x {c['x']:g}"] + ([c['adv']] if c['adv'] != 'none' else []) + ([f"seed {c['seed_pct']:g}% GDP"] if c['seed_pct'] is not None else [])
    return p + '; ' + ', '.join(extra)


def levy_share(z, lo, hi):
    s = lambda k: z[k][lo - 1:hi].astype(float).sum(axis=0)
    inflow = s('gross_pct') + s('levy_pct')
    return np.where(inflow > 0, 100.0 * s('levy_pct') / np.where(inflow > 0, inflow, 1.0), np.nan)


md = ['# 299c: the phased design', '', f"Study run: brief 299c, commit `{M['commit']}`, stage {M['stage']} (part {M['part']}), {M['paths']} paths, seed {M['seed']}. 268c council, scenario none unless a crash is named, tranche levy, "
      f"central schedule, decoupled retirement. Base pace (293c stage-1 boundary at K for net 1%, floored to a tenth): {json.dumps(M['x_base'])}. Stated reserve: {RES:g}% of GDP (the closing stock S + L). "
      'Not reported: the beneficiary bloc and the burden by decile (they read the base at launch and ignore the path: 303c). Retirement is decoupled only.', '']
chk = M.get('checks') or {}
if chk:
    md += ['## Early checks', '', '| check | cells differing |', '|---|---:|']
    for k in ('unset', 'fixed', 'degenerate'):
        md.append(f"| {k} (268c core, constant levy, {chk[k].get('paths', 200)} paths) vs unset | {chk[k]['cells_differing']} |")
    st = chk['stored_272c_D5_a_x3']
    md.append(f"| 268c stored D5 row at x 3 ({st['paths']} paths), largest absolute difference | {st['max_abs_diff']:.2e} |")
    for k, v in chk.items():
        if k.startswith('base_'):
            md.append(f"| {k} ({v['paths']} paths) | {v['cells_differing']} (fund {v['fund_cells_differing']}) |")
    md.append('')
if M.get('failed'):
    md += ['## Cells that did not run', ''] + [f'- `{k}`: {v}' for k, v in M['failed'].items()] + ['']

rows = []
SEEDSTAGE = M['stage'] == 'seed'


def seed_section():
    """S3: for each situation and calendar path, the share of paths with no unpaid refund or cost in years 1-5 against the opening reserve S0 (% of year-1 GDP); the smallest grid value giving 99% and 99.9%; the
    per-path smallest grid seed (inf: not covered at the largest) at quantiles. The grid is coarse: a threshold is 'the smallest grid value at or above the target'."""
    out = ['## Seed reserve (S3)', '', f"Opening short reserve S0 as a percent of year-1 GDP; {M['paths']} paths. Covered = no unpaid refund or cost in years 1 to 5 (`insolvent_year` 0 or above 5). At {M['paths']} paths 99.9% allows "
           f"{int(M['paths'] * 0.001)} uncovered paths. 'refund' and 'cost' are the shares of paths whose first unpaid item in years 1-5 is a refund or a running cost.", '']
    for sit in sorted({c['sit'] for c in CELLS.values()}):
        for path in dict.fromkeys(CELLS[k]['path'] for k in R if CELLS[k]['sit'] == sit):
            ks = sorted((CELLS[k]['seed_pct'], k) for k in R if CELLS[k]['sit'] == sit and CELLS[k]['path'] == path)
            lab = 'fixed' if path is None else path
            out += [f'### Situation {sit}, {lab}', '', '| S0 % GDP | covered | refund unpaid | cost unpaid | fund y5 % GDP (median) | years to reserve (median of reached) | max unpaid y1-5 % GDP (P99) |', '|---:|---:|---:|---:|---:|---:|---:|']
            cov, covr, mins = {}, {}, None
            for sd, k in ks:
                z = R[k]
                iy, ry, cy = z['insolvent_year'], z['refund_unpaid_year'], z['cost_unpaid_year']
                ok = (iy == 0) | (iy > 5)
                cov[sd] = ok
                r5, c5 = ((ry > 0) & (ry <= 5)), ((cy > 0) & (cy <= 5))
                covr[sd] = ~r5
                yr = z['years_reserve']
                out.append(f"| {sd:g} | {pct(ok.mean())}% | {pct(r5.mean())}% | {pct(c5.mean())}% | {f1(med(z['fund_y5']))} | {f1(med(np.where(yr > 0, yr, np.nan)))} | {f2(p(z['unpaid_max_pct'], 99))} |")
                rows.append(dict(sit=sit, path=lab, seed_pct=sd, paths=int(ok.size), covered=float(ok.mean()), covered_refund_only=float((~r5).mean()), refund_unpaid_1_5=float(r5.mean()), cost_unpaid_1_5=float(c5.mean()), fund_y5=med(z['fund_y5'])))
            grid = [sd for sd, _ in ks]
            first = lambda t: next((sd for sd in grid if cov[sd].mean() >= t), None)
            mins = np.full(len(cov[grid[0]]), np.inf)
            for sd in reversed(grid):
                mins = np.where(cov[sd], sd, mins)
            q = lambda t: 'not reached by ' + f'{grid[-1]:g}' if first(t) is None else f'{first(t):g}'
            firstr = lambda t: next((sd for sd in grid if covr[sd].mean() >= t), None)
            qr = lambda t: 'not reached by ' + f'{grid[-1]:g}' if firstr(t) is None else f'{firstr(t):g}'
            minr = np.full(len(covr[grid[0]]), np.inf)
            for sd in reversed(grid):
                minr = np.where(covr[sd], sd, minr)
            out += ['', f"REFUND ONLY (no unpaid refund in years 1-5; the refund guarantee itself): smallest grid S0 for 99%: {qr(0.99)}; for 99.9%: {qr(0.999)}; per-path smallest grid seed P99 {np.percentile(minr, 99):g}, never covered {pct(np.isinf(minr).mean())}%.",
                    '', f"REFUND OR COST (the brief's measure): smallest grid S0 for 99%: {q(0.99)}; for 99.9%: {q(0.999)}. Per-path smallest grid seed: median {np.percentile(mins, 50):g}, P90 {np.percentile(mins, 90):g}, P99 {np.percentile(mins, 99):g}, "
                        f"never covered {pct(np.isinf(mins).mean())}%.", '']
    return out


def support_section():
    """Bloc (M16) and burden (M17) with the payer flag of each year (303c), `six` replaced taxes; medians over paths."""
    out = ['## Beneficiary bloc and transition burden (path-aware, 303c)', '', 'Bloc: share of households with a position above zero; half: households saving at least half their old tax bill; payer: share of households in payer lines; burden: '
           'share in burden (mean over income deciles); peak: the largest yearly burden of the payer households that are ever in burden, pounds. Medians over paths at the years shown.', '']
    for sit in sorted({c['sit'] for c in CELLS.values()}):
        out += [f'### Situation {sit}', '', '| cell | bloc % y1 / y10 / y30 / y60 / y100 | half % y10 / y30 / y60 | payer households % y1 / y10 / y30 | burden % y1 / y10 / y30 | peak burden £ (median) | never in the bloc % (payers) |', '|---|---|---|---|---|---:|---:|']
        for k in (k for k in R if CELLS[k]['sit'] == sit and 'bloc_share' in R[k].files):
            z, c = R[k], CELLS[k]
            m = lambda key, ys, f=1: ' / '.join(f1(100 * med(z[key][y - 1])) if f else f1(med(z[key][y - 1])) for y in ys)
            out.append(f"| {label(c)} | {m('bloc_share', (1, 10, 30, 60, 100))} | {m('bloc_half', (10, 30, 60))} | {m('bloc_payer', (1, 10, 30))} | {m('burden_share', (1, 10, 30))} | "
                       f"{f1(med(z['burden_peak']))} | {pct(med(z['burden_never_pos']))} |")
        out.append('')
    return out


for sit in ([] if SEEDSTAGE else sorted({c['sit'] for c in CELLS.values()})):
    keys = [k for k in R if CELLS[k]['sit'] == sit]
    if not keys:
        continue
    md += [f'## Situation {sit}', '', '### Fund and refund guarantee', '',
           f'| cell | paths | fund y5 / y10 / y30 (% GDP, median) | years to {RES:g}% (median of reached; never) | no unpaid refund or cost yrs 1-5 | by yr 30 | by yr 100 | no unpaid refund alone yrs 1-5 | by yr 30 |', '|---|---:|---|---|---:|---:|---:|---:|---:|']
    for k in keys:
        z, c = R[k], CELLS[k]
        st = z['stock_pct']
        yr = z['years_reserve']
        reached = yr > 0
        row = dict(sit=sit, cell=k, label=label(c), paths=int(st.shape[1]), fund_y5=med(st[4]), fund_y10=med(st[9]), fund_y30=med(st[29]), reserve_year_median=med(np.where(reached, yr, np.nan)),
                   reserve_never=float(1 - reached.mean()), cover_1_5=cover(z, 5), cover_30=cover(z, 30), cover_100=cover(z, 100), cover_refund_1_5=cover_refund(z, 5), cover_refund_30=cover_refund(z, 30), w_min_m=float(z['w_min']))
        for d in DEC:
            row[f'payers_y{d}'] = med(z['payers_pct'][d - 1])
            row[f'net_pct_gdp_dec{d}'] = med(z['net_pct'][d - 10:d].astype(float).mean(axis=0))
            row[f'fund_pct_gdp_y{d}'] = med(st[d - 1])
        for lo, hi in ((1, 5), (6, 10), (11, 30)):
            row[f'levy_share_y{lo}_{hi}'] = med(levy_share(z, lo, hi))
        row['six_years_median'] = med(z['years_six'])
        row['six_never'] = float(np.isnan(z['years_six']).mean())
        row['six_replaced_y30_median'] = med(z['phi6'][29])
        rows.append(row)
        md.append(f"| {label(c)} | {row['paths']} | {f1(row['fund_y5'])} / {f1(row['fund_y10'])} / {f1(row['fund_y30'])} | {f1(row['reserve_year_median'])}; {pct(row['reserve_never'])}% | "
                  f"{pct(row['cover_1_5'])}% | {pct(row['cover_30'])}% | {pct(row['cover_100'])}% | {pct(row['cover_refund_1_5'])}% | {pct(row['cover_refund_30'])}% |")
    md += ['', '### Payers, net WDT receipts and the levy (medians over paths)', '',
           '| cell | payers % adults y1 / y5 / y10 / y30 / y100 | net WDT % GDP, decade means 1-10 / 21-30 / 91-100 | levy share of inflow y1-5 / 6-10 / 11-30 (%) | six: median yrs; never; replaced y30 |', '|---|---|---|---|---|']
    for k, row in zip(keys, [r for r in rows if r['sit'] == sit]):
        z, c = R[k], CELLS[k]
        pay = ' / '.join(f2(med(z['payers_pct'][y - 1])) for y in (1, 5, 10, 30, 100))
        net = ' / '.join(f2(med(z['net_pct'][a:b].astype(float).mean(axis=0))) for a, b in ((0, 10), (20, 30), (90, 100)))
        lv = ' / '.join(f1(row[f'levy_share_y{a}_{b}']) for a, b in ((1, 5), (6, 10), (11, 30)))
        md.append(f"| {label(c)} | {pay} | {net} | {lv} | {f1(row['six_years_median'])}; {pct(row['six_never'])}%; {f2(row['six_replaced_y30_median'])} |")
    md.append('')
if SEEDSTAGE:
    md += seed_section()
if M['stage'] == 'support':
    md += support_section()
md += ['Limits: the payer set is a step function of the base lines (14 steps), so cells with different start or N can coincide; the first years of a high start have 0% payers until the threshold passes the first line.']
open(f'{D}/tables.md', 'w').write('\n'.join(md) + '\n')
if rows:
    names = list({k: 0 for r in rows for k in r})
    with open(f'{D}/cells.csv', 'w', newline='') as f:
        w = csv.DictWriter(f, fieldnames=names, restval='')
        w.writeheader()
        w.writerows(rows)
print('\n'.join(md))
