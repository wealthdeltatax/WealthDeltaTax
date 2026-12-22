"""484c S: Run 0 of the council design, the pilot: about one cell of each kind, timed, unsettled paths counted (results/479c-council-design/design.md 6.2, R0). ANALYSIS ONLY.
  NPY_DISABLE_CPU_FEATURES=X86_V4 python -I results/484c-pilot/run.py --groups 6 --group K --workers 1 --out out      (--plan: counts; --paths, --horizon, --only: smoke). The off-equals-run-11 check is equal.py."""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))
import engine as E

FAST = dict(policy='fast')
LIGHT50 = dict(policy='light', rate_floor=0.5)
CAL = {'hold': dict(r_low=10.0, r_high=25.0, slow=0, fast=2), 'agent': dict(r_low=20.0, r_high=40.0, slow=0, fast=2), 'hurry': dict(r_low=40.0, r_high=80.0, slow=1, fast=3)}


def cells():
    c = E.cell
    out = [c('pace', 'pace'), c('unreactive', 'pace', arm='U'), c('pace-b', 'pace', sit='b'),
           c('rate', 'rates', rate=True),
           c('cal-hold', 'threshold', calendar=CAL['hold']), c('cal-agent', 'threshold', calendar=CAL['agent']), c('cal-hurry', 'threshold', calendar=CAL['hurry']),
           c('win-W2', 'windows', window='W2'), c('win-W5', 'windows', window='W5'),
           c('res-3', 'blocks', res=3), c('res-10', 'blocks', res=10), c('stress-X5', 'blocks', stress='X5-y30', lag=3),
           c('levy', 'levy', levy_topup={'signal': 'runway'}),
           c('481-priority', 'combined', policy=FAST, rate=True, levy_topup={}, calendar=CAL['agent']),
           c('fast-T1', 'combined', policy=FAST, target={'form': 'T1'}, release=0.25, rate=True, levy_topup={}, calendar=CAL['agent']),
           c('light50-T2', 'combined', policy=LIGHT50, target={'form': 'T2'}, release=0.25, rate=True, levy_topup={}, calendar=CAL['agent']),
           c('fast-T1-pace', 'combined', policy=dict(policy='fast', x_max=0.1), target={'form': 'T1'})]
    return out


def sec(j):
    return 600.0 if j['rate'] or j['calendar'] else 55.0


if __name__ == '__main__':
    ap = E.args_parser()
    a = ap.parse_args()
    E.main('484c', cells(), a, sec)
