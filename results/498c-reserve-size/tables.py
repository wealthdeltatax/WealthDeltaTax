"""498c: merge and tables. `--merge DIR` concatenates the jobs' rows, series and manifests (decoded by project/tools/decode_read.py into DIR/<job>/); it computes nothing. Then tables.md is written from rows.csv.
A share is the mean over the three seeds (pooled paths); a year or a level is the median over seeds (9999: over 300 or never). ANALYSIS ONLY.
  python -I results/498c-reserve-size/tables.py [--merge DIR]"""
import csv
import importlib.util
import sys
from pathlib import Path

HERE = Path(__file__).parent
spec = importlib.util.spec_from_file_location('t488', HERE.parent / '488c-confirmation' / 'tables.py')
T = importlib.util.module_from_spec(spec)
spec.loader.exec_module(T)
T.HERE = HERE

ARMS = ['s6', 's9', 's12', 's18', 's24', 'sb1.5', 'm9', 'm12', 'm18', 'm24']
COLS = [('tier 1 %', 'tier1_paths_pct', 'mean', '.1f'), ('draw years P50', 'draw_years_p50', 'median', '.0f'), ('drawn % GDP P50', 'draw_total_pct_gdp_p50', 'median', '.2f'),
        ('largest year % GDP P90', 'draw_peak_pct_gdp_p90', 'median', '.2f'), ('first draw year P50', 'draw_first_year_p50', 'median', '.0f'), ('tier 2 %', 'tier2_paths_pct', 'mean', '.2f'),
        ('short >0.5% %', 'shortfall_paths_pct_gt_0p5', 'mean', '.2f'), ('start year P50', 'start_year_p50', 'median', 'year'), ('paused years %', 'paused_years_pct', 'mean', '.1f'),
        ('retired P50', 'retired_year_p50', 'median', 'year'), ('unfinished %', 'unfinished_paths_pct', 'mean', '.1f'), ('fund y100 % GDP', 'fund_pct_gdp_p50_y100', 'median', '.0f'),
        ('cover y100 %', 'cover_paths_pct_y100', 'mean', '.1f')]
COST = ('seconds', 'block_seconds', 'peak_rss_gb')


def against_488c(rows):
    """The control (s6) cell-seeds against 488c's banded-Fast rows: every shared column but the costs and the cell name."""
    old = {(r['cell'].split('|')[1], r['seed']): r for r in csv.DictReader(open(HERE.parent / '488c-confirmation' / 'rows.csv')) if r['cell'].startswith('fast-T2-band40-80|')}
    n, bad = 0, []
    for r in rows:
        arm, s = r['cell'].split('|')
        if arm == 's6':
            o = old[s, r['seed']]
            n += 1
            bad += [(s, r['seed'], k, o[k], r[k]) for k in o if k in r and k not in COST + ('cell',) and o[k] != r[k]]
    return n, bad


def main():
    rows = list(csv.DictReader(open(HERE / 'rows.csv')))
    by = {}
    for r in rows:
        by.setdefault(tuple(r['cell'].split('|')), []).append(r)
    scen = list(dict.fromkeys(s for a, s in by))
    assert len(rows) == 240 and all(len(v) == 3 for v in by.values()) and len(by) == len(ARMS) * len(scen) == 80
    assert all(r['stepped'] == 'stepped' and r['short_return'] == '1.46' and r['unsettled_paths'] == '0' for r in rows)
    n, bad = against_488c(rows)
    out = ['# 498c tables', '', 'Recommended policy (Fast with T2, band 40 to 80). s: S target in reserve units A, added; m: the same s with L\'s target less s - 6; sb1.5: S* = 1.5 x the largest refund of 10 years, added. 3 seeds of 1,000 paths, S at 1.46%, stepped.', '']
    pooled = lambda a, s, c, how: T.pool(by[a, s], c, how)
    out += ['## Worst over the 8 scenarios (fund and cover: smallest)', ''] + T.table(['arm'] + [c[0] for c in COLS],
        [[a] + [T.fmt((min if c.startswith(('fund', 'cover')) else max)(pooled(a, s, c, how) for s in scen), f) for _, c, how, f in COLS] for a in ARMS])
    for s in scen:
        out += [f'## {s}', ''] + T.table(['arm'] + [c[0] for c in COLS], [[a] + [T.fmt(pooled(a, s, c, how), f) for _, c, how, f in COLS] for a in ARMS])
    out += [f'Control against 488c: {n} cell-seeds compared, {len(bad)} values differ.' + ''.join(f'\n- {d}' for d in bad[:20]), '']
    (HERE / 'tables.md').write_text('\n'.join(out))


if __name__ == '__main__':
    if '--merge' in sys.argv:
        T.merge(sys.argv[sys.argv.index('--merge') + 1])
    main()
