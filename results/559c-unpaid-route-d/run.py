"""559c: where 550c's unpaid Route D balance comes from. 550c's representative household (one per group, 40 market paths), walked by 550c's own driver, with every `settle_D` recorded. No model change.

    NPY_DISABLE_CPU_FEATURES=X86_V4 python results/559c-unpaid-route-d/run.py [NAME=VALUE ...]     # extra levers, e.g. route_d_timing=reset; about a minute
"""
import collections
import importlib.util
import sys
from pathlib import Path

import numpy as np

ROOT = Path(__file__).resolve().parents[2]
spec = importlib.util.spec_from_file_location('s550', ROOT / 'results' / '550c-spread' / 'run.py')
s550 = importlib.util.module_from_spec(spec)
spec.loader.exec_module(s550)
from model_v3.core import kernel as K                                       # noqa: E402

M = 40                                                                       # 550c's market paths
extra = sys.argv[1:]
setup_ = s550.RUN.setup
s550.RUN.setup = lambda a: setup_(type(a)(**{**vars(a), 'lever': a.lever + extra}))
calls = []
settle_D_ = K.settle_D


def settle_D(book, *a, **k):
    if 'D' not in book.R:
        return settle_D_(book, *a, **k)
    x = book.R['D']
    short = np.maximum(book.A_D - x['f'] * x['V'], 0.0)                      # what the units held cannot pay
    pen = np.broadcast_to(book.pen, short.shape).copy()
    calls.append(dict(event=sys._getframe(1).f_code.co_name, t=book.t, A_D=book.A_D.copy(), held=x['f'] * x['V'], short=short, pen=pen))
    return settle_D_(book, *a, **k)


K.settle_D = settle_D

for rule in ('endpoint', 'area'):
    env = s550.setup(rule)
    ad, labels = env[2].adults_k, list(env[2].labels)
    for backdrop in ('fixed', 'market'):
        mk = None if backdrop == 'fixed' else s550.market_paths(env[0], env[1], M)
        calls.clear()
        _, out = s550.walk(env, s550.deviations('zero', 0, 1), mk)
        paths = 1 if mk is None else M
        bn = lambda c, k: (c[k].reshape(paths, -1) * ad) / paths / 10        # GBP bn: a path and a death phase carry 1/(paths x 10) of the weight
        print(f'\n## {rule}, {backdrop} returns' + (f' ({" ".join(extra)})' if extra else ''))
        for w, o in out.items():
            print(f'years {w[0]}-{w[1]}: ' + ', '.join(f'{k} {(ad * o[k]).sum():.1f}' for k in ('unpaid', 'receipts', 'refunds', 'lien_balance')) + ' (GBP bn; unpaid at the window end, the others a year)')
        total = sum(bn(c, 'short').sum() for c in calls)
        print(f'bills the Route D units cannot cover: {total:.0f} bn; of this the pension at that moment covers {sum(np.minimum(bn(c, "short"), np.maximum(bn(c, "pen"), 0)).sum() for c in calls):.0f} bn')
        if total < 0.5:
            continue
        ev, decade, line, path = collections.Counter(), collections.Counter(), np.zeros(len(labels)), np.zeros(paths)
        for c in calls:
            s = bn(c, 'short')
            ev[c['event']] += s.sum()
            decade[(c['t'] - 1) // 10 * 10 + 1] += s.sum()
            line += s.sum(axis=0)
            path += s.sum(axis=1)
        print('by event: ' + ', '.join(f'{k} {v:.0f}' for k, v in ev.items()))
        print('by decade (first year): ' + ', '.join(f'{k} {v:.0f}' for k, v in sorted(decade.items()) if v > 0.5))
        print('by group: ' + ', '.join(f'{l} {v:.0f}' for l, v in zip(labels, line) if v > 0.5))
        share = np.cumsum(np.sort(path)[::-1]) / total
        print(f'by path: {(path > 1e-6).sum()} of {paths} paths have any; the largest carries {100 * share[0]:.0f}%, the largest three {100 * share[2]:.0f}%')
