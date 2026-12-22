"""486c S: Run 2 of the council design: nine policies (Fast, Light-75, Light-50, each with T0, T1, T2) on the eight scenarios of 485c (design.md 6.2 R2; brief 486c). ANALYSIS ONLY.
The baseline is not run again: it is 485c's rows for the same eight cells and seeds (run 51025376211).
  core    9 policies x 8 scenarios x 3 seeds at the centre setting = 216 cell-seeds
  sweep   one parameter at a time from the centre, first seed, on central a and b, W2-a-r3.5-l3 and X5-y30-a (the lag on the first three: X5 is defined at lag 3)
CENTRE (this brief's readings; none is a model default): x_max 30% (the baseline's pace, so the core differs from the baseline by the instruments only), T1 m 20, T2 k 1.0, lag the scenario's, council runway band 10 to 30 years,
calendar w_start 67, 30 years, log_linear, slow 0, fast 2; rate and levy on; release 0.25 (Fast with T1 or T2: T0 has no target to release above, Light never releases).
Under a policy the calendar's own r_low and r_high are not read (runner.py `_controlled`: the policy sets the levels); what hurries or holds it is the council's runway band, so that band is what is swept for them.
  NPY_DISABLE_CPU_FEATURES=X86_V4 python -I results/486c-policies/run.py --groups 48 --group K --workers 1 --fresh --out out      (--plan: counts and hours; --paths, --horizon, --only: smoke)"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent.parent / '484c-pilot'))
import engine as E

CAL = dict(slow=0, fast=2)
CLASSES = {'fast': dict(policy='fast'), 'light75': dict(policy='light', rate_floor=0.75), 'light50': dict(policy='light', rate_floor=0.5)}
TARGETS = ('T0', 'T1', 'T2')
# the eight of 485c: (sit, window, fund return shift or None, lag, stress)
SCEN = {
    'W0-a-r4.74-l1': ('a', 'W0', None, 1, None), 'W0-b-r4.74-l1': ('b', 'W0', None, 1, None),
    'W2-a-r3.5-l3': ('a', 'W2', 3.5, 3, None), 'W5-a-r3.5-l3': ('a', 'W5', 3.5, 3, None), 'W3-a-r3.5-l3': ('a', 'W3', 3.5, 3, None), 'W1-a-r3.5-l3': ('a', 'W1', 3.5, 3, None),
    'X5-y30-a': ('a', 'W0', 3.5, 3, 'X5-y30'), 'X3-a': ('a', 'W0', None, 1, 'X3'),
}
SWEPT = ('W0-a-r4.74-l1', 'W0-b-r4.74-l1', 'W2-a-r3.5-l3', 'X5-y30-a')


def policy_cell(cls, tg, scen, variant='centre', seeds=E.SEEDS[:1], x_max=None, m=20, k=1.0, lag=None, band=(10, 30), slow=CAL['slow'], fast=CAL['fast']):
    sit, window, ret, slag, stress = SCEN[scen]
    pol = dict(CLASSES[cls], **({'x_max': x_max} if x_max else {}))
    target = None if tg == 'T0' else dict(form=tg, m=m) if tg == 'T1' else dict(form=tg, k=k)
    c = E.cell(f'{cls}-{tg}-{variant}|{scen}', 'core' if variant == 'centre' else 'sweep', sit=sit, window=window, ret=ret, lag=slag if lag is None else lag, stress=stress, policy=pol, target=target, rate=True, levy_topup={},
               release=0.25 if cls == 'fast' and tg != 'T0' else 0, calendar=dict(slow=slow, fast=fast), seeds=seeds, block=False, band=band)
    if stress and stress.startswith('X5'):
        c['window_label'] = 'W4'
    return c


def variants(tg):
    v = {'xmax5': dict(x_max=0.05), 'xmax10': dict(x_max=0.10), 'xmax20': dict(x_max=0.20), 'fast1': dict(fast=1), 'fast3': dict(fast=3), 'slow1': dict(slow=1), 'band20-40': dict(band=(20, 40)), 'band40-80': dict(band=(40, 80))}
    if tg == 'T1':
        v.update(m10=dict(m=10), m30=dict(m=30))
    if tg == 'T2':
        v.update(k1p5=dict(k=1.5))
    return v


def cells():
    out = [policy_cell(c, t, s, seeds=E.SEEDS) for c in CLASSES for t in TARGETS for s in SCEN]
    for c in CLASSES:
        for t in TARGETS:
            out += [policy_cell(c, t, s, name, **kw) for name, kw in variants(t).items() for s in SWEPT]
            out += [policy_cell(c, t, s, f'lag{lag}', lag=lag) for s in SWEPT[:3] for lag in (1, 2, 3) if lag != SCEN[s][3]]
    return out


def sec(j):
    return 690.0                                                                    # 484c: the middle of the three combined cells


if __name__ == '__main__':
    a = E.args_parser().parse_args()
    E.main('486c', cells(), a, sec)
