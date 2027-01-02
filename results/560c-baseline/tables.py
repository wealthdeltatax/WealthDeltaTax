"""560c: tables.md from this folder's rows and series, against 508c's and 554c's rows. ANALYSIS ONLY, standard library.
  python -I results/560c-baseline/tables.py"""
import csv
import gzip
import importlib.util
from pathlib import Path

HERE = Path(__file__).parent


def load(path, name):
    spec = importlib.util.spec_from_file_location(name, path)
    m = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(m)
    return m


T = load(HERE.parent / '508c-new-design' / 'tables.py', 't508')
B, val, fmt, table, group, situation, REC, CENTRALS = T.B, T.val, T.fmt, T.table, T.group, T.situation, T.REC, T.CENTRALS
ARMS, NEW = ('control', 'area', 'endpoint', 'peak'), ('area', 'endpoint', 'peak')
COLS = [('short >0.5% GDP %', 'shortfall_paths_pct_gt_0p5', max, 2), ('tier 2 %', 'tier2_paths_pct', max, 2), ('tier 1 %', 'tier1_paths_pct', max, 1), ('fund failure %', 'management_failure_paths_pct', max, 2),
        ('unfinished %', 'unfinished_paths_pct', max, 2), ('retired P50, latest', 'retired_year_p50', max, 0), ('fund y100 smallest, % GDP', 'fund_pct_gdp_p50_y100', min, 0)]


def read(path):
    rows = list(csv.DictReader(open(path)))
    for r in rows:
        r['tag'], r['policy'], r['scenario'] = r['cell'].split('|')
    return rows


def here(*blocks):
    return [r for b in blocks for r in read(HERE / f'rows-{b}.csv')]


def by_scenario(rows, arm, policy, col):
    return {s: val(rs, col) for (a, p, s), rs in group(rows, 'tag', 'policy', 'scenario').items() if (a, p) == (arm, policy)}


def frontier(new, old):
    out = []
    for p in T.POLICIES:
        body = []
        for title, col, worst, n in COLS:
            row = [title]
            for src, arm in [(new, a) for a in ARMS] + [(old, a) for a in ARMS[:3]]:
                v = by_scenario(src, arm, p, col)
                cells = []
                for sit in 'ab':
                    w = {s: x for s, x in v.items() if situation(s) == sit}
                    s = worst(w, key=w.get)
                    cells.append(fmt(w[s], n))
                row.append(' / '.join(cells))
            body.append(row)
        out += [f'### {p}', ''] + table(['worst scenario, a / b', *ARMS, '508c control', '508c area', '508c end-point'], body)
    return out


def worst_six(core):
    body = []
    for arm in NEW:
        by = group([r for r in core if r['tag'] == arm and r['policy'] == REC], 'scenario')
        key = lambda s: tuple(sum(float(r[k]) for r in by[(s,)]) / len(by[(s,)]) for k in T_ORDER)
        body.append([arm, ', '.join(sorted((s for s, in by), key=key, reverse=True)[:6])])
    return table(['arm', 'worst six of banded Fast T2, worst first'], body)


def bounds(core, peak, tails):
    rows = core + peak + tails
    body = []
    for s in sorted({r['scenario'] for r in tails}):
        for arm in NEW:
            rs = [r for r in rows if (r['tag'], r['policy'], r['scenario']) == (arm, REC, s)]
            if not rs:
                continue
            assert len({r['seed'] for r in rs}) == 10 == len(rs), (arm, s, len(rs))
            body.append([s, arm] + [B.phrase(*B.count(rs, c)) for c in ('tier2_paths_pct', 'shortfall_paths_pct_gt_0p5', 'tier1_paths_pct', 'unfinished_paths_pct')])
    return table(['scenario', 'arm', 'tier 2', 'short >0.5% GDP', 'tier 1', 'unfinished at 300'], body)


CEN = [('receipts y1-30, % GDP', 'receipts_pct_gdp_y1_30', 3), ('levy', 'levy_pct_gdp_y1_30', 3), ('short %', 'shortfall_paths_pct_gt_0p5', 2), ('tier 1 %', 'tier1_paths_pct', 1),
       ('fund failure %', 'management_failure_paths_pct', 2), ('retired P50', 'retired_year_p50', 1), ('fund y100 % GDP', 'fund_pct_gdp_p50_y100', 0)]


def one_lever(core, cen, old_cen):
    out = []
    for s in CENTRALS:
        base = [r for r in core + here('peak') if r['policy'] == REC and r['scenario'] == s]
        body = [[f'core {a}'] + [fmt(val([r for r in base if r['tag'] == a], c), n) for _, c, n in CEN] + ['-'] for a in ARMS]
        by, was = group([r for r in cen if r['scenario'] == s], 'tag'), group([r for r in old_cen if r['scenario'] == s], 'tag')
        body += [[t] + [fmt(val(rs, c), n) for _, c, n in CEN] + [fmt(val(was.get((t,), []), 'receipts_pct_gdp_y1_30'), 3)] for (t,), rs in sorted(by.items())]
        out += [f'### {s}', ''] + table(['cell'] + [c[0] for c in CEN] + ['508c receipts y1-30'], body)
    return out


def against_554(core):
    old = [r for r in read(HERE.parent / '554c-lien-as-ruled' / 'rows.csv') if r['tag'].startswith('both-')]
    cols = [('receipts y1-30', 'receipts_pct_gdp_y1_30', 3), ('net wealth tax y91-100', 'net_tax_pct_gdp_y91_100', 2), ('tier 1 %', 'tier1_paths_pct', 1), ('retired P50', 'retired_year_p50', 1), ('fund y100', 'fund_pct_gdp_p50_y100', 0)]
    body = []
    for s in CENTRALS:
        for arm in ('area', 'endpoint'):
            a = [r for r in old if r['tag'] == f'both-{arm}' and r['scenario'] == s]
            b = [r for r in core if (r['tag'], r['policy'], r['scenario']) == (arm, REC, s)]
            assert {r['seed'] for r in a} == {r['seed'] for r in b}
            body.append([s, arm] + [f'{fmt(val(a, c), n)} / {fmt(val(b, c), n)}' for _, c, n in cols])
    return table(['scenario', 'arm'] + [f'{c[0]}: 554c / 560c' for c in cols], body)


def fund_low():
    """The lowest yearly figure after year 50 of the 10th-percentile path's fund (mean over seeds a year first)."""
    body = []
    rows = []
    for b in ('core', 'peak'):
        with gzip.open(HERE / f'series-{b}.csv.gz', 'rt', newline='') as fh:
            rows += [r for r in csv.DictReader(fh) if int(r['year']) > 50 and f'|{REC}|' in r['cell']]
    low = {}
    for (cell, year), rs in group(rows, 'cell', 'year').items():
        v = val(rs, 'fund_pct_gdp_p10')
        low[cell] = min(v, low.get(cell, v))
    years = {int(r['year']) for r in rows}
    for s in (*CENTRALS, 'X5-y30-a'):
        body.append([s] + [fmt(low.get(f'{a}|{REC}|{s}'), 0) for a in ARMS])
    return [f'Report years after 50 in the series: {len(years)}, {min(years)} to {max(years)}.', ''] + table(['scenario', *ARMS], body)


def main():
    global T_ORDER
    T_ORDER = load(HERE.parent / '508c-new-design' / 'run.py', 'n508t').S.T.ORDER
    core, peak, cen = here('core'), here('peak'), here('central')
    tails = here('tails', 'tails-new', 'peak-tails', 'peak-tails-new')
    old = read(HERE.parent / '508c-new-design' / 'rows-core.csv')
    old_cen = read(HERE.parent / '508c-new-design' / 'rows-central.csv')
    assert (len(core), len(peak), len(cen), len(tails)) == (999, 333, 126, 168)
    out = ['# 560c tables', '', 'Runs 53209584113, 53209595304, 53267154590, 53267163875. Model results under named scenarios, not forecasts. Control has no unit ledger, so its fund failure is zero by construction.', '',
           '## Frontier: new against 508c', ''] + frontier(core + peak, old)
    out += ['## Worst six', ''] + worst_six(core + peak)
    out += ['## Bounds, Fast T2 band 40 to 80, 10,000 paths (exact one-sided 95%)', ''] + bounds(core, peak, tails)
    out += ['## One change at a time (area central cells), with 508c receipts', ''] + one_lever(core, cen, old_cen)
    out += ['## The two central cases against 554c (mean of three seeds)', ''] + against_554(core)
    out += ['## The fund\'s low point after year 50, 10th percentile path, % of GDP, banded Fast T2', ''] + fund_low()
    (HERE / 'tables.md').write_text('\n'.join(out))


if __name__ == '__main__':
    main()
