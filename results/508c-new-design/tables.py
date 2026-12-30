"""508c: tables.md from rows-core.csv, rows-central.csv and rows-tails.csv. 488c's frontier and 489c's bound, per arm. ANALYSIS ONLY, standard library.
  python -I results/508c-new-design/tables.py"""
import csv
import importlib.util
from pathlib import Path
from statistics import mean

HERE = Path(__file__).parent


def load(path, name):
    spec = importlib.util.spec_from_file_location(name, path)
    m = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(m)
    return m


B = load(HERE.parent / '489c-tails' / 'tables.py', 't489')                          # upper(), count(), phrase()
ARMS, POLICIES, REC = ('control', 'area', 'endpoint'), ('fast-T2', 'fast-T2-band40-80', 'light75-T2'), 'fast-T2-band40-80'
CENTRALS = ('W0-a-r4.74-l1', 'W0-b-r4.74-l1')


def read(name):
    rows = list(csv.DictReader(open(HERE / name)))
    for r in rows:
        r['tag'], r['policy'], r['scenario'] = r['cell'].split('|')
    return rows


def group(rows, *keys):
    by = {}
    for r in rows:
        by.setdefault(tuple(r[k] for k in keys), []).append(r)
    return by


def val(rs, col):
    v = [float(r[col]) for r in rs if r.get(col, '') not in ('', 'None', 'nan')]
    return mean(v) if v else None


def fmt(x, n=2):
    return '-' if x is None else f'{x:.{n}f}'


def table(head, body):
    return ['| ' + ' | '.join(head) + ' |', '|' + '---|' * len(head)] + ['| ' + ' | '.join(r) + ' |' for r in body] + ['']


def situation(s):
    return 'b' if '-b-' in s or s.endswith('-b') else 'a'


def frontier(core):
    by = group(core, 'tag', 'policy', 'scenario')
    out = []
    cols = [('short >0.5% GDP %', 'shortfall_paths_pct_gt_0p5', max), ('tier 2 %', 'tier2_paths_pct', max), ('tier 1 %', 'tier1_paths_pct', max), ('fund failure %', 'management_failure_paths_pct', max),
            ('unfinished %', 'unfinished_paths_pct', max), ('retired P50, latest', 'retired_year_p50', max), ('fund y100 smallest, % GDP', 'fund_pct_gdp_p50_y100', min)]
    for p in POLICIES:
        body = []
        for title, col, worst in cols:
            row = [title]
            for arm in ARMS:
                v = {s: [val(rs, col) for (a, q, sc), rs in by.items() if (a, q) == (arm, p) and situation(sc) == s] for s in 'ab'}
                row.append(' / '.join(fmt(worst(v[s])) for s in 'ab'))
            body.append(row)
        out += [f'### {p}', ''] + table(['worst scenario, a / b', *ARMS], body)
    return out


def bounds(core, tails):
    six = sorted({r['scenario'] for r in tails})
    old = list(csv.DictReader(open(HERE.parent / '489c-tails' / 'rows.csv')))
    body = []
    for s in six:
        for arm in ('control', 'area', 'endpoint'):
            if arm == 'control':                                                     # not rerun: core control equals 488c's, so 489c's rows stand where it ran the scenario
                rs = [r for r in old if r['cell'].split('|')[1] == s]
            else:
                rs = [r for r in core + tails if (r['tag'], r['policy'], r['scenario']) == (arm, REC, s)]
            if not rs:
                continue
            assert len({r['seed'] for r in rs}) == 10 == len(rs), (arm, s, len(rs))
            body.append([s, arm + (' (489c)' if arm == 'control' else '')] + [B.phrase(*B.count(rs, c)) for c in ('tier2_paths_pct', 'shortfall_paths_pct_gt_0p5', 'tier1_paths_pct', 'unfinished_paths_pct')])
    return table(['scenario', 'arm', 'tier 2', 'short >0.5% GDP', 'tier 1', 'unfinished at 300'], body)


def central(core, cen):
    cols = [('receipts y1-30, % GDP', 'receipts_pct_gdp_y1_30', 3), ('levy', 'levy_pct_gdp_y1_30', 3), ('short %', 'shortfall_paths_pct_gt_0p5', 2), ('tier 1 %', 'tier1_paths_pct', 1),
            ('fund failure %', 'management_failure_paths_pct', 2), ('retired P50', 'retired_year_p50', 1), ('fund y100 % GDP', 'fund_pct_gdp_p50_y100', 0)]
    out = []
    for s in CENTRALS:
        base = [r for r in core if r['policy'] == REC and r['scenario'] == s]
        body = [[f'core {a}'] + [fmt(val([r for r in base if r['tag'] == a], c), n) for _, c, n in cols] for a in ARMS]
        by = group([r for r in cen if r['scenario'] == s], 'tag')
        body += [[t] + [fmt(val(rs, c), n) for _, c, n in cols] for (t,), rs in sorted(by.items())]
        out += [f'### {s}', ''] + table(['cell'] + [c[0] for c in cols], body)
    return out


def declarations(cen):
    body = []
    by = group([r for r in cen if r['tag'].startswith('decl')], 'scenario', 'tag')
    for (s, t), rs in sorted(by.items()):
        rule = 'endpoint' if t.endswith('@endpoint') else 'area'
        name = t.split('@')[0]
        honest = by[s, 'decl1-' + name.split('-')[1] + ('@endpoint' if rule == 'endpoint' else '')]
        paid = val(rs, 'decl_paid_to_death')
        body.append([s, rule, name, fmt(paid, 4), f'{100 * (paid / val(honest, "decl_paid_to_death") - 1):+.1f}', fmt(val(rs, 'receipts_pct_gdp_y1_30'), 3)])
    return table(['scenario', 'rule', 'cell (ratio, hazard %)', 'paid to death, per adult', 'against honest, %', 'receipts y1-30'], body)


def units(core):
    body = []
    for s in CENTRALS:
        for arm in ('area', 'endpoint'):
            rs = [r for r in core if (r['tag'], r['policy'], r['scenario']) == (arm, REC, s)]
            u, u30 = val(rs, 'unit_issued_gdpyears_p50'), val(rs, 'unit_issued_gdpyears_y1_30_p50')
            body.append([s, arm, fmt(u30, 3), fmt(u, 2)] + [fmt(d * u, 2) for d in (.1, .2, .3)])
    return table(['scenario', 'arm', 'units issued y1-30, % GDP summed', 'all 300 years', 'holder gives up at d=10%', '20%', '30%'], body)


def main():
    core, cen, tails = read('rows-core.csv'), read('rows-central.csv'), read('rows-tails.csv')
    assert (len(core), len(cen), len(tails)) == (999, 204, 98)
    out = ['# 508c tables', '', 'Runs 52724716294 (core, central) and 52763818349 (tails). Model results under named scenarios, not forecasts. Control has no unit ledger, so its fund failure is zero by construction.', '',
           '## Frontier', ''] + frontier(core) + ['## Bounds, Fast T2 band 40 to 80, 10,000 paths (exact one-sided 95%)', ''] + bounds(core, tails)
    out += ['## One change at a time (new-area central cells; `@endpoint` rows are end-point)', ''] + central(core, cen)
    out += ['## Declarations (auctions on, worst case: the auction picks at random)', ''] + declarations(cen)
    out += ['## Unit refunds sold at a discount d (median path; the fund\'s books do not change)', ''] + units(core)
    (HERE / 'tables.md').write_text('\n'.join(out))


if __name__ == '__main__':
    main()
