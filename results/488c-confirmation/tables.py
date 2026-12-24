"""488c: merge and tables. `--merge DIR` concatenates the 48 jobs' rows, series and manifests (the files each job printed, decoded by project/tools/decode_read.py into DIR/<job>/); it computes nothing. Without it, tables.md is written from rows.csv.
A share is the mean over the three seeds (pooled paths); a year or a level is the median over seeds (9999: over 300). "Worst" is column by column over the scenarios named. ANALYSIS ONLY.
  python -I results/488c-confirmation/tables.py [--merge DIR]"""
import csv
import gzip
import io
import json
import statistics
import sys
from pathlib import Path

HERE = Path(__file__).parent
POLICIES = ['fast-T2', 'fast-T2-band40-80', 'light75-T2']


def write(path, rows):
    cols = list(dict.fromkeys(k for r in rows for k in r))
    buf = io.StringIO()
    w = csv.DictWriter(buf, fieldnames=cols, lineterminator='\n')
    w.writeheader()
    w.writerows(rows)
    data = buf.getvalue().encode()
    path.write_bytes(gzip.compress(data, mtime=0) if path.suffix == '.gz' else data)


def merge(root):
    jobs = sorted({p.parent for p in Path(root).rglob('rows.csv')})
    for name in ('rows.csv', 'series.csv'):
        rows = [r for d in jobs for r in csv.DictReader(open(d / name))]
        rows.sort(key=lambda r: (r['cell'], int(r['seed']), int(r.get('year') or 0)))
        write(HERE / (name if name == 'rows.csv' else 'series.csv.gz'), rows)
    man = dict(rows={}, series={})
    for d in jobs:
        m = json.loads((d / 'manifest.json').read_text())
        for k in man:
            man[k].update(m[k])
    (HERE / 'manifest.json').write_text(json.dumps(man, indent=1, sort_keys=True) + '\n')
    print(len(jobs), 'jobs merged')


def num(r, k):
    v = r.get(k, '')
    return float(v) if v not in ('', None) else float('nan')


# heading, column, how seeds pool, what is worst, format
COLS = [('tier 2 %', 'tier2_paths_pct', 'mean', max, '.2f'), ('tier 1 %', 'tier1_paths_pct', 'mean', max, '.1f'), ('short >0.5% %', 'shortfall_paths_pct_gt_0p5', 'mean', max, '.2f'),
        ('short >2% %', 'shortfall_paths_pct_gt_2', 'mean', max, '.2f'), ('unfinished %', 'unfinished_paths_pct', 'mean', max, '.1f'), ('peak short P99', 'shortfall_peak_p99', 'median', max, '.1f'),
        ('retired P50', 'retired_year_p50', 'median', max, 'year'), ('P90', 'retired_year_p90', 'median', max, 'year'), ('fund y100 P50', 'fund_pct_gdp_p50_y100', 'median', min, '.0f')]
MEASURES = [
    ('Funding mix, median of each path\'s mean, % GDP (R6)', [(f'{k} y{w}', f'{k}_mean_y{w}_p50', '.2f') for w in ('1_30', '31_100') for k in ('M1a', 'M1b', 'M1c_own', 'M1d', 'M1_own', 's_gap')]),
    ('Stability (R7)', [('receipts change P10', 'receipts_change_pct_gdp_p10', '.2f'), ('P90', 'receipts_change_pct_gdp_p90', '.2f'), ('corr. with return', 'receipts_return_corr_p50', '.2f'),
                        ('drawdown % of peak P50', 'fund_drawdown_share_of_peak_p50', '.0f'), ('P90', 'fund_drawdown_share_of_peak_p90', '.0f'), ('negative income years', 'fund_negative_income_years_p50', '.0f'),
                        ('longest short spell P90', 'shortfall_longest_spell_years_p90', '.0f')]),
    ('Payability (R8)', [('paying years over income %', 'paying_years_over_income_pct_p50', '.2f'), ('over liquid assets %', 'paying_years_over_liquid_pct_p50', '.2f'), ('paying nothing year 1 %', 'paying_nothing_y1_pct_p50', '.0f')]),
    ('Burden pair, deciles, median, % (R9; decisions 2026-12-21)', [(f'{k} y{w}', f'burden_{k}_deciles_pct_y{w}_p50', '.1f') for k in ('wealth', 'income') for w in ('1_30', '31_100', '101_300')]),
    ('Burden pair, rich lines, median, %', [(f'{k} y{w}', f'burden_{k}_rich_pct_y{w}_p50', '.1f') for k in ('wealth', 'income') for w in ('1_30', '31_100', '101_300')]),
]


def pool(rs, col, how):
    v = [num(r, col) for r in rs]
    return sum(v) / len(v) if how == 'mean' else statistics.median(v)


def fmt(v, f):
    if v != v:
        return 'none'
    if f == 'year':
        return 'over 300' if v > 300 else f'{v:.0f}'
    return format(v, f)


def share(v, col, f):
    """A share of paths that is zero is printed as a count with its bound (design.md 3.4)."""
    return '0 of 3,000' if v == 0 and col.startswith(('tier', 'shortfall_paths')) else fmt(v, f)


def table(head, lines):
    return ['| ' + ' | '.join(head) + ' |', '|' + '---|' * len(head)] + ['| ' + ' | '.join(x) + ' |' for x in lines] + ['']


def main():
    rows = list(csv.DictReader(open(HERE / 'rows.csv')))
    by = {}
    for r in rows:
        by.setdefault(tuple(r['cell'].split('|')), []).append(r)
    scen = list(dict.fromkeys(s for p, s in by))
    assert len(scen) == 37 and len(by) == 111 and all(len(v) == 3 for v in by.values())
    sit = {s: by[POLICIES[0], s][0]['sit'] for s in scen}
    group = {'central (W0, return 4.74)': lambda s: s.startswith('W0') and 'r4.74' in s, 'grid (other W cells)': lambda s: s.startswith('W') and 'r4.74' not in s,
             'resampled history': lambda s: s.startswith('res'), 'stresses (X)': lambda s: s.startswith('X'), 'all scenarios': lambda s: True}
    out = ['# 488c tables', '', 'Run 51456549465. 37 scenarios, 3 seeds of 1,000 paths (3,000 pooled), short reserve 1.46% flat. "0 of 3,000" is a share with no breaching path: at most 0.10% (95%, design.md 3.4).', '']
    for a in 'ab':
        for gname, m in group.items():
            ss = [s for s in scen if sit[s] == a and m(s)]
            if not ss:
                continue
            lines = []
            for p in POLICIES:
                cells = [p]
                for _, col, how, worst, f in COLS:
                    cells.append(share(worst(pool(by[p, s], col, how) for s in ss), col, f))
                lines.append(cells)
            out += [f'## Situation {a}: {gname}, worst of {len(ss)} (fund: smallest)', ''] + table(['policy'] + [c[0] for c in COLS], lines)
    out += ['## Every scenario', '']
    for title, col, how, f in (('short by over 0.5% of GDP, % of paths', 'shortfall_paths_pct_gt_0p5', 'mean', '.2f'), ('median year all nine are retired', 'retired_year_p50', 'median', 'year'),
                               ('tier 1, % of paths', 'tier1_paths_pct', 'mean', '.1f'), ('unfinished at year 300, % of paths', 'unfinished_paths_pct', 'mean', '.1f')):
        out += [f'### {title}', ''] + table(['scenario'] + POLICIES, [[s] + [share(pool(by[p, s], col, how), col, f) for p in POLICIES] for s in scen])
    for s in ('W0-a-r4.74-l1', 'W0-b-r4.74-l1'):
        for title, cols in MEASURES:
            out += [f'## {title}: {s}', ''] + table(['policy'] + [c[0] for c in cols], [[p] + [fmt(pool(by[p, s], col, 'median'), f) for _, col, f in cols] for p in POLICIES])
    ser = {}
    with gzip.open(HERE / 'series.csv.gz', 'rt') as fh:
        for r in csv.DictReader(fh):
            p, s = r['cell'].split('|')
            if s.startswith('W0') and 'r4.74' in s and r['year'] in ('30', '100', '300'):
                ser.setdefault((p, s, r['year']), []).append(r)
    cols = [('top 1% share', 'top1_share_taxed_p50'), ('untaxed', 'top1_share_untaxed_p50'), ('top 10% share', 'top10_share_taxed_p50'), ('untaxed', 'top10_share_untaxed_p50'),
            ('wealth % GDP', 'wealth_pct_gdp_taxed_total_p50'), ('untaxed', 'wealth_pct_gdp_untaxed_total_p50')]
    out += ['## Concentration and wealth, central (R9, 475c A1)', ''] + table(['policy', 'scenario', 'year'] + [c[0] for c in cols],
        [[*k] + [fmt(statistics.median(num(r, c) for r in v), '.3f' if 'share' in c else '.0f') for _, c in cols] for k, v in sorted(ser.items(), key=lambda x: (x[0][1], POLICIES.index(x[0][0]), int(x[0][2])))])
    (HERE / 'tables.md').write_text('\n'.join(out))


if __name__ == '__main__':
    if '--merge' in sys.argv:
        merge(sys.argv[sys.argv.index('--merge') + 1])
    main()
