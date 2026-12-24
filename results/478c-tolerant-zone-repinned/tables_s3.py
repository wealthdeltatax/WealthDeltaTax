"""478c S3: merge and tables. `--merge DIR` joins the jobs' printed files (decoded by project/tools/decode_read.py into DIR/<job>/) into rows-s3.csv, zone-s3.csv and series-s3.csv.gz (the columns below); it computes nothing.
Without it, tables-s3.md from those files and 488c's rows.csv (the 0% haircut). A share is the mean over the three seeds (pooled paths); a year or a level the median over seeds (9999: over 300). ANALYSIS ONLY.
  python -I results/478c-tolerant-zone-repinned/tables_s3.py [--merge DIR]"""
import csv
import gzip
import io
import statistics
import sys
from pathlib import Path

HERE = Path(__file__).parent
POLICY = 'fast-T2-band40-80'
HAIR = (0, 5, 10, 15, 20)
TOL = 1.0                                                                          # % of paths: run 10's breach tolerance
SERIES = ('cell', 'seed', 'year', 'nine_complete_cum', 'fund_pct_gdp_p10', 'fund_pct_gdp_p50', 'fund_pct_gdp_p90', 'M1a_p10', 'M1a_p50', 'M1a_p90')
# the figures' cells (first seed): the group is the chart scenario's `arm`
DRAWN = {'central': ('W0-a-r4.74-l1', 'W0-b-r4.74-l1'), 'worst': ('X5-y30-a', 'X5-y30-b')}
SEED = '20261118'


def write(path, rows, cols):
    buf = io.StringIO()
    w = csv.DictWriter(buf, fieldnames=cols, lineterminator='\n', extrasaction='ignore')
    w.writeheader()
    w.writerows(rows)
    data = buf.getvalue().encode()
    path.write_bytes(gzip.compress(data, mtime=0) if path.suffix == '.gz' else data)


def read(path):
    with (gzip.open(path, 'rt') if path.suffix == '.gz' else open(path)) as f:
        return list(csv.DictReader(f))


def merge(root):
    got = {n: [r for p in sorted(Path(root).glob(f'*/{n}.csv')) for r in read(p)] for n in ('rows', 'zone', 'series')}
    rows = sorted(got['rows'], key=lambda r: (r['cell'], int(r['seed'])))
    write(HERE / 'rows-s3.csv', rows, list(dict.fromkeys(k for r in rows for k in r)))
    zone = sorted(got['zone'], key=lambda r: (r['scenario'], r['mix'], float(r['verify']), r['opening'], float(r['alpha'])))
    write(HERE / 'zone-s3.csv', zone, list(zone[0]))
    ser = sorted(got['series'], key=lambda r: (r['cell'], int(r['seed']), int(r['year'])))
    assert not set(SERIES) - set(ser[0]), set(SERIES) - set(ser[0])
    write(HERE / 'series-s3.csv.gz', ser, list(SERIES))
    print(len(rows), 'rows', len(zone), 'zone rows', len(ser), 'series rows')


def export():
    """charts/export/series.csv.gz in the chart generator's long format: the drawn cells at haircut 0 (488c's series) and 20%, one seed, nothing averaged."""
    src = {0: read(HERE.parent / '488c-confirmation' / 'series.csv.gz'), 20: read(HERE / 'series-s3.csv.gz')}
    out = []
    for h, rows in src.items():
        name = f'{POLICY}|' if h == 0 else f'{POLICY}-h{h}|'
        for group, sns in DRAWN.items():
            for sn in sns:
                for r in rows:
                    if r['cell'] != name + sn or r['seed'] != SEED or int(r['year']) >= 300:   # year 300 holds the terminal settlement
                        continue
                    cid = f'arm={group}|x=30|levy=N1|sit={sn[-1] if group == "worst" else sn.split("-")[1]}|h={h}'
                    for q, lo, mid, hi in (('nine_complete_cum', None, 'nine_complete_cum', None), ('fund', 'fund_pct_gdp_p10', 'fund_pct_gdp_p50', 'fund_pct_gdp_p90'), ('wealth_tax', 'M1a_p10', 'M1a_p50', 'M1a_p90')):
                        out.append(dict(cell_id=cid, quantity=q, year=r['year'], p10=r[lo or mid], p50=r[mid], p90=r[hi or mid], n_paths=1000))
    (HERE / 'charts' / 'export').mkdir(parents=True, exist_ok=True)
    write(HERE / 'charts' / 'export' / 'series.csv.gz', out, list(out[0]))
    (HERE / 'charts' / 'export' / 'manifest.json').write_text('{"run_id": "51540295412 (20% haircut) and 51456549465 (0%)"}\n')


def table(head, body):
    return ['| ' + ' | '.join(head) + ' |', '|' + '---|' * len(head)] + ['| ' + ' | '.join(str(x) for x in r) + ' |' for r in body] + ['']


def pooled(rs, k, how=statistics.mean):
    return how(float(r[k]) for r in rs)


def year(v):
    return 'over 300' if v > 300 else f'{v:.0f}'


def cells():
    """{(haircut %, scenario): the seed rows}; 0% is 488c's run of the same cells."""
    out = {}
    for r in read(HERE.parent / '488c-confirmation' / 'rows.csv'):
        p, sn = r['cell'].split('|')
        if p == POLICY:
            out.setdefault((0, sn), []).append(r)
    for r in read(HERE / 'rows-s3.csv'):
        h = round(100 * float(r['haircut']))
        if h:
            out.setdefault((h, r['cell'].split('|')[1]), []).append(r)
    return out


def inside(rs):
    return pooled(rs, 'shortfall_paths_pct_gt_0p5') <= TOL and pooled(rs, 'tier2_paths_pct') <= TOL


def viable(got):
    L = []
    sns = sorted({sn for _, sn in got})
    for sit in 'ab':
        mine = [s for s in sns if f'-{sit}-' in s or s.endswith(f'-{sit}')]
        L += [f'## Situation {sit}: {len(mine)} scenarios', '', 'Worst over the scenarios, column by column.', '']
        body = []
        for h in HAIR:
            rs = [got[h, s] for s in mine]
            body.append([f'{h}%', f'{sum(map(inside, rs))} of {len(mine)}', f'{sum(inside(r) and pooled(r, "unfinished_paths_pct") <= TOL for r in rs)} of {len(mine)}',
                         f'{max(pooled(r, "shortfall_paths_pct_gt_0p5") for r in rs):.2f}', f'{max(pooled(r, "shortfall_paths_pct_gt_2") for r in rs):.2f}', f'{max(pooled(r, "tier2_paths_pct") for r in rs):.2f}',
                         f'{max(pooled(r, "unfinished_paths_pct") for r in rs):.1f}', year(max(pooled(r, 'retired_year_p50', statistics.median) for r in rs)),
                         f'{min(pooled(r, "fund_pct_gdp_p50_y100", statistics.median) for r in rs):.0f}'])
        L += table(['haircut', 'breach inside 1%', 'and unfinished ≤ 1%', 'short >0.5% %', 'short >2% %', 'tier 2 %', 'unfinished %', 'retired P50', 'fund y100 smallest, % GDP'], body)
    L += ['## Every scenario', '', 'Per cell: paths short over 0.5% of GDP % / unfinished % / median year the nine are retired. **Bold**: the breach is outside 1% (short or tier 2).', '']
    body = []
    for s in sns:
        row = [s]
        for h in HAIR:
            r = got[h, s]
            t = f'{pooled(r, "shortfall_paths_pct_gt_0p5"):.2f} / {pooled(r, "unfinished_paths_pct"):.1f} / {year(pooled(r, "retired_year_p50", statistics.median))}'
            row.append(t if inside(r) else f'**{t}**')
        body.append(row)
    L += table(['scenario'] + [f'{h}%' for h in HAIR], body)
    L += ['## Receipts and fund under the haircut, central scenarios', '', 'Median of each path\'s mean, % of GDP. M1a is the wealth tax; M1b (the levy) is not cut.', '']
    body = [[s, f'{h}%'] + [f'{pooled(got[h, s], k, statistics.median):.2f}' for k in ('M1a_mean_y1_30_p50', 'M1a_mean_y31_100_p50', 'M1b_mean_y1_30_p50')] + [f'{pooled(got[h, s], "fund_pct_gdp_p50_y100", statistics.median):.0f}']
            for s in ('W0-a-r4.74-l1', 'W0-b-r4.74-l1') for h in HAIR]
    L += table(['scenario', 'haircut', 'M1a y1-30', 'M1a y31-100', 'M1b y1-30', 'fund y100'], body)
    return L


def zone_bound(rs, col, eps, side):
    """The first alpha, walking from 1 to `side` (-1 down, 1 up), at which |col - 1| passes eps, by linear interpolation; None: not on the grid."""
    pts = sorted(rs, key=lambda r: side * float(r['alpha']))
    pts = [(float(r['alpha']), float(r[col]) - 1.0) for r in pts if side * (float(r['alpha']) - 1.0) >= 0]
    for (a0, d0), (a1, d1) in zip(pts, pts[1:]):
        if abs(d1) > eps:
            t = eps if d1 > 0 else -eps
            return a0 + (a1 - a0) * (t - d0) / (d1 - d0)
    return None


def zone_tables(zone):
    L = ['## Tolerant zone', '', 'The range of alpha (declared over true) in which final wealth stays within ε of honest, rich lines and deciles apart. "< 0.1" and "> 5": no bound on the grid.', '']
    pick = lambda s, m, v, o: [r for r in zone if r['scenario'] == s and r['mix'] == m and float(r['verify']) == v and (r['opening'] == o or float(r['alpha']) == 1.0)]
    keys = sorted({(r['scenario'], r['mix'], float(r['verify'])) for r in zone})
    fmt = lambda lo, hi: f'{"< 0.1" if lo is None else f"{lo:.2f}"} to {"> 5" if hi is None else f"{hi:.2f}"}'
    for o, name in (('alpha', 'grandfathered (the opening basis is declared at alpha too)'), ('honest', 'honest opening basis')):
        body = []
        for s, m, v in keys:
            rs = pick(s, m, v, o)
            body.append([s, m, f'{v:g}%'] + [fmt(zone_bound(rs, c, e, -1), zone_bound(rs, c, e, 1)) for c in ('wealth_vs_honest_rich', 'wealth_vs_honest_deciles') for e in (0.01, 0.02, 0.05)])
        L += [f'### {name}', ''] + table(['scenario', 'mix', 'verify', 'rich ε 1%', 'rich ε 2%', 'rich ε 5%', 'deciles ε 1%', 'deciles ε 2%', 'deciles ε 5%'], body)
    L += ['## Revenue against honest, across and beyond the zone', '', 'Present value of all receipts over the same run\'s honest, per discount rate. Lowest and highest over both openings and every alpha on the grid.', '']
    body = []
    for s, m, v in keys:
        rs = [r for r in zone if r['scenario'] == s and r['mix'] == m and float(r['verify']) == v]
        body.append([s, m, f'{v:g}%'] + [f'{min(float(r[c]) for r in rs):.3f} to {max(float(r[c]) for r in rs):.3f}' for c in ('pv_safe_30', 'pv_safe_300', 'pv_fund_300', 'pv_social_300')]
                    + [f'{min(float(r[c]) for r in rs):.2f} to {max(float(r[c]) for r in rs):.2f}' for c in ('wdt_pct_gdp_1_30', 'shortfall_paths_pct_gt_0p5')]
                    + [f'{min(float(r["nine_p50"]) for r in rs):.0f} to {max(float(r["nine_p50"]) for r in rs):.0f}'])
    L += table(['scenario', 'mix', 'verify', 'safe 30 y', 'safe 300 y', 'fund 300 y', 'social 300 y', 'WDT % GDP y1-30', 'short >0.5% %', 'nine P50'], body)
    return L


if __name__ == '__main__':
    if '--merge' in sys.argv:
        merge(sys.argv[sys.argv.index('--merge') + 1])
    else:
        export()
        head = ['# 478c S3 tables', '', 'Run 51540295412 (commit 967477a6), Fast T2 with the council runway band 40 to 80, short reserve 1.46% flat. Model results under named scenarios, not forecasts. The 0% haircut column is 488c\'s run 51456549465.', '']
        (HERE / 'tables-s3.md').write_text('\n'.join(head + viable(cells()) + zone_tables(read(HERE / 'zone-s3.csv'))).rstrip() + '\n')
