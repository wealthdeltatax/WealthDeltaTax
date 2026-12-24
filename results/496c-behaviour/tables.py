"""496c: tables.md (stage 1) and tables-stage2.md from rows, series and paths (stage 1: 46 job logs of run 51542551037; stage 2: 22 of run 51575117163, files *-stage2; merged with project/tools/decode_read.py; computes no model).
Shares and ratios are means over the three seeds; years are medians over seeds (9999: over 300). Paired columns compare each path with the control path of the same scenario and seed. ANALYSIS ONLY.
  python -I results/496c-behaviour/tables.py [2]"""
import importlib.util
import sys
from pathlib import Path

import numpy as np
import pandas as pd

HERE = Path(__file__).parent
SHORT = 0.5                                                                         # % of GDP: a path is short when its peak unpaid amount is above this


def arm_of(d):
    return pd.concat([d.drop(columns=['arm', 'scen'], errors='ignore'), d['cell'].str.split('|', expand=True).set_axis(['arm', 'scen'], axis=1)], axis=1)


STAGE = int(sys.argv[1]) if len(sys.argv) > 1 else 1
TAG, RUN = ('', '51542551037') if STAGE == 1 else ('-stage2', '51575117163')
rows, series, paths = (arm_of(pd.read_csv(HERE / f.replace('.', TAG + '.', 1))) for f in ('rows.csv', 'series.csv.gz', 'paths.csv.gz'))
spec = importlib.util.spec_from_file_location('run496', HERE / 'run.py')
run = importlib.util.module_from_spec(spec)
spec.loader.exec_module(run)                                                        # the arm order (ARMS)
order = [a for a in run.ARMS if a in set(rows.arm)]
keys = ['scen', 'seed', 'path']
ctl = paths[paths.arm == 'control'].set_index(keys)


def one(arm, sn):
    r = rows[(rows.arm == arm) & (rows.scen == sn)]
    s = series[(series.arm == arm) & (series.scen == sn) & (series.year == 100)]
    p = paths[(paths.arm == arm) & (paths.scen == sn)].set_index(keys)
    c = ctl.loc[p.index]
    assert len(r) == 3 and len(p) == 3000
    ratio = lambda col: float(np.median(p[col] / c[col].where(c[col] != 0)))
    short, was = p.short_peak > SHORT, c.short_peak > SHORT
    return {'receipts y1-30': ratio('m1a_y1_30'), 'y31-100': ratio('m1a_y31_100'), 'realised/legislated y31-100': r.cash_over_assessed_y31_100_p50.mean(),
            'short %': 100 * short.mean(), 'newly short %': 100 * (short & ~was).mean(), 'no longer short %': 100 * (was & ~short).mean(), 'tier 2 %': r.tier2_paths_pct.mean(), 'unfinished %': r.unfinished_paths_pct.mean(),
            'retired P50': r.retired_year_p50.median(), 'fund y100 % GDP': r.fund_pct_gdp_p50_y100.mean(), 'fund y100 paired': ratio('fund_y100'),
            'wealth y100 % GDP': s.wealth_pct_gdp_taxed_total_p50.mean(), 'top 1% share y100': s.top1_share_taxed_p50.mean(), 'top 10% y100': s.top10_share_taxed_p50.mean()}


FMT = {'receipts y1-30': '{:.3f}', 'y31-100': '{:.3f}', 'realised/legislated y31-100': '{:.3f}', 'retired P50': '{:.0f}', 'fund y100 % GDP': '{:.0f}', 'fund y100 paired': '{:.3f}', 'wealth y100 % GDP': '{:.0f}',
       'top 1% share y100': '{:.3f}', 'top 10% y100': '{:.3f}'}
out = [f'# 496c stage {STAGE}: each response against the control', '', f'Run {RUN}, brief 496c, commit of the run in `report.md`. Fast T2, band 40 to 80; 3 seeds of 1,000 paths, 300 years. `receipts` and `fund y100 paired` are the median over paths of',
       'the arm divided by the control on the same path (M1a, % of GDP). Model results under named scenarios, not forecasts.']
for sn in sorted(rows.scen.unique()):
    t = [dict(arm=a, **one(a, sn)) for a in order]
    out += ['', f'## {sn}', '', '| ' + ' | '.join(t[0]) + ' |', '|' + '---|' * len(t[0])]
    out += ['| ' + ' | '.join(v if k == 'arm' else FMT.get(k, '{:.2f}').format(v) for k, v in x.items()) + ' |' for x in t]
(HERE / f'tables{TAG}.md').write_text('\n'.join(out) + '\n')
