"""485c S: Run 1 of the council design: the baseline council (today's, pace only, x 30) across every scenario (design.md 3 and 6.2 R1; brief 485c). ANALYSIS ONLY.
  grid    6 windows x 2 situations x 3 fund returns x 3 lags = 108 cells;  resampled history: blocks of 3 and 10 years x 2 situations x 3 returns, lag 1, annual windows = 12;
  stress  X1 1929 and 2007 at years 5, 30, 100, X2 at 30, X3, X4 1929 at 30, X5 at 30, each in a and b = 20 (W annual, 4.74, lag 1 unless the stress sets them);  every cell at three seeds of 1,000 paths.
  NPY_DISABLE_CPU_FEATURES=X86_V4 python -I results/485c-scenarios/run.py --groups 14 --group K --workers 2 --out out      (--plan: counts and hours; --paths, --horizon, --only: smoke)"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent.parent / '484c-pilot'))
import engine as E

RETS = (3.5, 4.74, 5.5)
STRESSES = [f'X1-{k}-y{y}' for k in (1929, 2007) for y in (5, 30, 100)] + ['X2-y30', 'X3', 'X4-1929-y30', 'X5-y30']
ret_of = lambda r: None if r == E.MEAN else r                                       # the register mean is run 11's cell: no shift


def scenarios():
    c = lambda name, group, **kw: E.cell(name, group, seeds=E.SEEDS, block=False, **kw)        # no block share in the screen: at 30 phases it takes a cell from about 6 to 8 GB
    out = [c(f'{w}-{s}-r{r:g}-l{l}', 'grid', sit=s, window=w, ret=ret_of(r), lag=l) for w in E.WINDOWS for s in 'ab' for r in RETS for l in (1, 2, 3)]
    out += [c(f'res{b}-{s}-r{r:g}', 'resampled', sit=s, res=b, ret=ret_of(r)) for b in (3, 10) for s in 'ab' for r in RETS]
    for s in 'ab':
        for name in STRESSES:
            kind = name.split('-')[0]
            out.append(c(f'{name}-{s}', 'stress', sit=s, stress=name, window={'X4': 'W5', 'X5': 'W4'}.get(kind, 'W0'), ret=3.5 if kind == 'X5' else None, lag=3 if kind == 'X5' else 1))
    return out


def sec(j):
    return 60.0


if __name__ == '__main__':
    a = E.args_parser().parse_args()
    cells = scenarios()
    for x in cells:                                                                  # X4 and X5 set their window through the stress lever itself (scenarios.expand)
        if x['stress'] and x['stress'].split('-')[0] in ('X4', 'X5'):
            x['window_label'], x['window'] = x['window'], 'W0'
    E.main('485c', cells, a, sec)
