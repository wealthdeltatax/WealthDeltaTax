"""TEMPORARY (389c): prints what two pack-pinned tests see, in a failure message, so the CI log carries the numbers. Deleted in the next commit."""
from dataclasses import replace

import numpy as np

from model_v3.runner import fund_switches as fs, runner as R, sweeps as S
from test_effects import GD, P2, SPEC
from test_fund_cap import CAP
from test_runner import ctx, lv, out, tier1  # noqa: F401
from test_runner import SPEC as RSPEC


def test_diag_fund_cap(ctx):
    g = np.full((100, 6), 0.05)
    c = replace(ctx, fund=fs.setting('waterfall', P2, {'I-D8s': 0}))
    base, capped = (R.core_run(replace(c, fcap=x), c.centre, SPEC, g, GD, full=True).r for x in (None, CAP('replace')))
    pb, pc = np.asarray(base['repl']['phi_all']), np.asarray(capped['repl']['phi_all'])
    m = [f'shape {pb.shape}', f'rec {getattr(c, "rec", None)}']
    ge = pc >= pb - 1e-9
    m.append(f'mean {ge.mean():.3f}')
    ax = tuple(range(1, ge.ndim))
    m.append('by first axis (every 10): ' + str([round(float(ge[i].mean()), 2) for i in range(0, ge.shape[0], 10)]))
    if ge.ndim == 3:
        m.append('by tax: ' + str([round(float(ge[:, k].mean()), 2) for k in range(ge.shape[1])]))
    m.append('base phi last: ' + str(np.round(pb[-1], 3).tolist())[:300])
    m.append('capped phi last: ' + str(np.round(pc[-1], 3).tolist())[:300])
    m.append('base phi t=30: ' + str(np.round(pb[30], 3).tolist())[:300])
    m.append('capped phi t=30: ' + str(np.round(pc[30], 3).tolist())[:300])
    m.append('stock max base %.3f capped %.3f' % (base['fund']['stock'].max(), capped['fund']['stock'].max()))
    assert False, ' | '.join(m)


def test_diag_tornado(ctx, lv):
    ev = R.make_ev(ctx, np.random.default_rng(5).standard_normal((100, 30)))
    rows = {i: ctx.reg[i] for i in ('I-D1a', 'I-D5a', 'I-D9a')}
    t = [r for r in S.tornado(ev, {'S': RSPEC}, rows, R.reads(ctx)) if r['headline'] == 'M1']
    assert False, ' | '.join(f"{r['input']} {r['horizon']} lo {r['low']:.4f} hi {r['high']:.4f} " + str({k: (round(v, 4) if isinstance(v, float) else v) for k, v in r.items() if k not in ('input', 'headline', 'horizon', 'low', 'high')}) for r in t)
