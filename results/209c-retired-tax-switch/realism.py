#!/usr/bin/env python3
"""realism.py -- brief 209c: the base receipts b(t) of the retired taxes under the wealth switch against the 174r and 206r bands (swf-redesign.md 10; report only, not a gate).

    python -I results/209c-retired-tax-switch/realism.py

b(t) = b(0) (w_t / w_0)^eta (revenue.follow), no policy cut. All 27 grid schedules at the median saving, mid regime point, 200 paths, the tornado's innovation stream. eta applies to the wealth-linked
taxes: the three of the six the model retires (read through the switch), and income tax, which the model does not retire yet (208c): its b(t) is computed here with the same function, for this report only.
Writes `realism.csv` (a row per arm, eta, schedule and series) and prints the summary tables of the report.
"""
import csv
import os
import sys
from dataclasses import replace
from pathlib import Path
from types import SimpleNamespace

os.environ.setdefault('NPY_DISABLE_CPU_FEATURES', 'X86_V4')
ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / 'model'))

from model_v3 import run as RU                                              # noqa: E402  (imports numerics before numpy)
import numpy as np                                                          # noqa: E402
from model_v3.core import pack as pk, revenue as rv                         # noqa: E402

PATHS, BAND_SD, BAND_RANGE, HIST = 200, (0.3, 0.4), 2.7, 43                  # 174r, 206r: sd of the annual change (six 0.38, income tax 0.35), the six's trough-to-peak (4.89 to 7.61), 43 outturn years
SIX_LINKED, EXTRA = ('cgt', 'iht', 'stamp_duties'), 'income_tax'
OUT = Path(__file__).with_name('realism.csv')


def measures(x):
    """Per path of a (T, P) series in points of GDP: sd of the annual change, range over all years, largest range within any HIST-year window."""
    return (np.diff(x, axis=0).std(axis=0, ddof=1), np.ptp(x, axis=0),
            np.max([np.ptp(x[j:j + HIST], axis=0) for j in range(len(x) - HIST + 1)], axis=0))


def main():
    R, rt, S = RU.R, RU.rt, RU.S
    g = RU.setup(SimpleNamespace(size='quick', arm='household', point=['median_mid'], paths=PATHS, o1e_draws=0))
    ctx = g.ctx
    hh = dict(arm='household', inputs=g.inp, saving='median', regime='mid')
    arms = {'household': hh, 'household, market paths': {**hh, 'paths': True}, 'legacy': dict(arm='legacy')}
    extra = pk.lookup(ctx.pack, 'receipts', line=EXTRA)[0]['pct_gdp']
    eps = rt.streams(RU.SEED)['tornado_crn'].standard_normal((R.T, PATHS))
    paths = R.paths(eps, *(ctx.centre[R.RET[k]] for k in ('mean', 'sd', 'phi')))
    rows, failed = [], []
    for arm, a in arms.items():
        c = replace(ctx, arm=a)
        for spec in S.grid(g.lv):
            try:                                                                            # the switch off: b(t) is a function of the walk's wealth, applied below for each eta
                raw = R.core_run(c, c.centre, spec, paths, np.full(paths.shape, c.gdp_g))
            except ValueError as exc:                                                       # a walk the model itself refuses (the switch is off): counted and named, never repaired
                failed.append((arm, spec['tau_m'], spec['k_ln'], spec['ratio'], str(exc)))
                continue
            for eta in (0.5, 1.0):
                rec = rv.follow({**c.rec, EXTRA: extra}, dict.fromkeys((*SIX_LINKED, EXTRA), eta), raw.fl, c.gdp0, raw.r['gdp'])
                six = sum(np.broadcast_to(rec[k], paths.shape) for k in c.rec)
                for name, x in (('six together', six), ('income tax', rec[EXTRA])):
                    sd, full, win = measures(x)
                    med = np.median(x, axis=1)
                    rows.append(dict(arm=arm, eta=eta, tau_m=spec['tau_m'], k_ln=spec['k_ln'], ratio=spec['ratio'], series=name,
                                     sd_median=np.median(sd), sd_below=100 * np.mean(sd < BAND_SD[0]), sd_inside=100 * np.mean((sd >= BAND_SD[0]) & (sd <= BAND_SD[1])), sd_above=100 * np.mean(sd > BAND_SD[1]),
                                     range_100_median=np.median(full), over_100=100 * np.mean(full > BAND_RANGE), range_43_median=np.median(win), over_43=100 * np.mean(win > BAND_RANGE),
                                     median_path_range=np.ptp(med), median_path_min=med.min(), median_path_max=med.max()))
    with OUT.open('w', newline='') as f:
        w = csv.DictWriter(f, list(rows[0]), lineterminator='\n')
        w.writeheader()
        w.writerows([{k: (round(float(v), 4) if isinstance(v, (float, np.floating)) else v) for k, v in r.items()} for r in rows])
    cols = ('sd_median', 'sd_below', 'sd_inside', 'sd_above', 'range_100_median', 'over_100', 'range_43_median', 'over_43', 'median_path_range')
    for x in failed:
        print('FAILED', *x, sep=' | ')
    print(f'walks failed: {len(failed)} of {len(arms) * len(S.grid(g.lv))}')
    print('| arm | eta | series | ' + ' | '.join(cols) + ' |\n|' + '---|' * (3 + len(cols)))
    for arm in arms:
        for eta in (0.5, 1.0):
            for name in ('six together', 'income tax'):
                s = [r for r in rows if (r['arm'], r['eta'], r['series']) == (arm, eta, name)]
                if not s:
                    continue
                rng = lambda k: (lambda v: f'{min(v):.2f}' if f'{min(v):.2f}' == f'{max(v):.2f}' else f'{min(v):.2f} to {max(v):.2f}')([r[k] for r in s])
                print(f'| {arm} | {eta} | {name} | ' + ' | '.join(rng(k) for k in cols) + ' |')


if __name__ == '__main__':
    main()
