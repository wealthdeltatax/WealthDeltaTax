"""299c: tables of the phased design. Run from the repo root: python -I results/phased-design/tables.py DIR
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
for sit in sorted({c['sit'] for c in CELLS.values()}):
    keys = [k for k in R if CELLS[k]['sit'] == sit]
    if not keys:
        continue
    md += [f'## Situation {sit}', '', '### Fund and refund guarantee', '',
           f'| cell | paths | fund y5 / y10 / y30 (% GDP, median) | years to {RES:g}% (median of reached; never) | no unpaid refund yrs 1-5 | by yr 30 | by yr 100 |', '|---|---:|---|---|---:|---:|---:|']
    for k in keys:
        z, c = R[k], CELLS[k]
        st = z['stock_pct']
        yr = z['years_reserve']
        reached = yr > 0
        row = dict(sit=sit, cell=k, label=label(c), paths=int(st.shape[1]), fund_y5=med(st[4]), fund_y10=med(st[9]), fund_y30=med(st[29]), reserve_year_median=med(np.where(reached, yr, np.nan)),
                   reserve_never=float(1 - reached.mean()), cover_1_5=cover(z, 5), cover_30=cover(z, 30), cover_100=cover(z, 100), w_min_m=float(z['w_min']))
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
                  f"{pct(row['cover_1_5'])}% | {pct(row['cover_30'])}% | {pct(row['cover_100'])}% |")
    md += ['', '### Payers, net WDT receipts and the levy (medians over paths)', '',
           '| cell | payers % adults y1 / y5 / y10 / y30 / y100 | net WDT % GDP, decade means 1-10 / 21-30 / 91-100 | levy share of inflow y1-5 / 6-10 / 11-30 (%) | six: median yrs; never; replaced y30 |', '|---|---|---|---|---|']
    for k, row in zip(keys, [r for r in rows if r['sit'] == sit]):
        z, c = R[k], CELLS[k]
        pay = ' / '.join(f2(med(z['payers_pct'][y - 1])) for y in (1, 5, 10, 30, 100))
        net = ' / '.join(f2(med(z['net_pct'][a:b].astype(float).mean(axis=0))) for a, b in ((0, 10), (20, 30), (90, 100)))
        lv = ' / '.join(f1(row[f'levy_share_y{a}_{b}']) for a, b in ((1, 5), (6, 10), (11, 30)))
        md.append(f"| {label(c)} | {pay} | {net} | {lv} | {f1(row['six_years_median'])}; {pct(row['six_never'])}%; {f2(row['six_replaced_y30_median'])} |")
    md.append('')
md += ['Limits: the payer set is a step function of the base lines (14 steps), so cells with different start or N can coincide; the first years of a high start have 0% payers until the threshold passes the first line.']
open(f'{D}/tables.md', 'w').write('\n'.join(md) + '\n')
if rows:
    names = list(rows[0])
    with open(f'{D}/cells.csv', 'w', newline='') as f:
        w = csv.DictWriter(f, fieldnames=names)
        w.writeheader()
        w.writerows(rows)
print('\n'.join(md))
