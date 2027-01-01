"""561c S2: gifts before death, swept. ANALYSIS ONLY. 508c's cells on the current defaults, the two central scenarios and each rule's worst 508c tier 1 scenario, both assessment rules, death_gift_share 0 to 1. Cells, engine and row columns are
508c's. Beside them, read from the walk: heirs' wealth after tax, the gift refunds, unpaid and written-off sums, and at each death the same state without the gift (does giving pay this holder?), by wealth band.
  NPY_DISABLE_CPU_FEATURES=X86_V4 python -I results/561c-gifting/run.py --groups N --group K --workers 2 --fresh --out out      (--plan; --paths, --horizon, --only: smoke)"""
import copy
import importlib.util
import sys
from pathlib import Path

HERE = Path(__file__).parent
spec = importlib.util.spec_from_file_location('s508', HERE.parent / '508c-new-design' / 'run.py')
N = importlib.util.module_from_spec(spec)
sys.modules['s508'] = N
spec.loader.exec_module(N)
C, E, S = N.C, N.E, N.S

SHARES = (0.0, 0.25, 0.5, 0.75, 1.0)
WORST = ('X5-y30-a', 'res10-a-r5.5')                  # 508c's rows-core.csv, banded policy, highest mean tier 1: area, end-point
SCENARIOS = tuple(S.CENTRALS) + WORST
BANDS = (('lower', ('D1', 'D2', 'D3', 'D4', 'D5')), ('D6-D8', ('D6', 'D7', 'D8')), ('D9', ('D9',)), ('D10', ('D10a', 'D10b')), ('rich', ('RL3', 'RL2', 'RL1')))
NOW = {'rec': None}


def cells(seeds):
    have = {c['cell']: c for c in C.cells()}
    out = []
    for arm in ('area', 'endpoint'):
        for s in SCENARIOS:
            for share in SHARES:
                c = N.one(have[f'{S.T.POLICY}|{s}'], arm, 'central', seeds)
                name = f'g{round(100 * share)}'
                out.append(dict(c, cell=f'{name}-{arm}|{S.T.POLICY}|{s}', one=name, new={**c['new'], **({'death_gift_share': share} if share else {})}))
    return out


def watch():
    import numpy as np
    from model_v3.core import kernel as K, revenue as rv
    if getattr(K, 'c561', False):
        return
    K.c561 = True
    walk, death = rv.run_lines, K.step_death

    def heirs(book, rate_fn, idx, death_verify, thr):
        """The step on a copy with no gift: the heir's net worth by line (a tax the copy cannot pay is taken off, as the lien would)."""
        b = copy.copy(book)
        b.cap_cb = None
        b.__dict__ = copy.deepcopy(b.__dict__)
        b.death_gift = 0.0
        was = b.unpaid_B + b.unpaid_D
        death(b, rate_fn, idx, death_verify, thr)
        return K.net_worth(b) + b.to_lien - (b.unpaid_B + b.unpaid_D - was)                 # to_lien: a refund that pays the pension lien, not yet taken off it

    def step_death(book, rate_fn, idx, death_verify=False, thr=None):
        rec = NOW['rec']
        if rec is None:
            return death(book, rate_fn, idx, death_verify, thr)
        other = heirs(book, rate_fn, idx, death_verify, thr) if book.death_gift else None
        capped = (book.E_cash + book.EC) <= 1e-12
        was = book.unpaid_B + book.unpaid_D
        lost, wo = book.lost_refund.copy(), book.written_off.copy()
        ops = death(book, rate_fn, idx, death_verify, thr)
        here = K.net_worth(book) + book.to_lien - (book.unpaid_B + book.unpaid_D - was)
        L, P, t = len(rec['adults_k']), rec['P'], int(book.t) - 1
        fold = lambda x: np.broadcast_to(x, book.n).reshape(P, L)
        w = rec['adults_k'] / rec['phases']

        def add(key, x):
            rec.setdefault(key, np.zeros((rec['T'], P)))[t] += (fold(x) * w).sum(axis=1)

        def band(key, x):
            rec.setdefault(key, np.zeros(L))
            rec[key] += (fold(x) * w).sum(axis=0) / P

        add('heir_bn', here)
        add('death_lost_refund_bn', book.lost_refund - lost)
        add('death_written_off_bn', book.written_off - wo)
        add('death_unpaid_bn', book.unpaid_B + book.unpaid_D - was)
        if other is not None:
            fl = ops[next(i for i, (k, _) in enumerate(ops) if k == 'tax_death')][1]            # the gift's assessment is the first
            add('gift_refund_bn', np.maximum(-fl.L, 0.0))
            d = here - other
            tol = 1e-9 * np.maximum(np.abs(other), 1.0)
            band('deaths', np.ones(book.n))
            band('pays', (d > tol) * 1.0)
            band('costs', (d < -tol) * 1.0)
            band('nothing_paid_in', capped * 1.0)
            band('gain', d)
            band('left', other)
        return ops

    def run_lines(base, rate_fn, g, *a, **k):
        NOW['rec'] = rec = dict(T=np.shape(g)[0], P=np.shape(g)[1], adults_k=np.asarray(base.adults_k, float), phases=k.get('n_phase', 6), labels=[str(x) for x in base.labels])
        try:
            out = walk(base, rate_fn, g, *a, **k)
        finally:
            NOW['rec'] = None
        (out[0] if isinstance(out, tuple) else out)['c561'] = rec
        return out
    rv.run_lines, K.step_death = run_lines, step_death


SETUP, WORK = E.setup, E.work
SERIES = ('heir_bn', 'gift_refund_bn', 'death_lost_refund_bn', 'death_written_off_bn', 'death_unpaid_bn')
PERIODS = (('y1_30', 0, 30), ('y31_100', 30, 100), ('y101_300', 100, 300))


def setup(*a, **k):
    R = SETUP(*a, **k)
    watch()
    return R


def work(item):
    i, row, ser, err = WORK(item)
    if err:
        return i, row, ser, err
    import numpy as np
    raw = E.ENV['got']['raw']
    run, gdp = raw.run, np.asarray(raw.r['gdp'], float)
    rec, T = run['c561'], len(gdp)
    z = np.zeros((rec['T'], rec['P']))
    for k, lo, hi in PERIODS:
        w = slice(lo, min(hi, T))
        pct = lambda x: round(float(np.mean(100.0 * np.asarray(x, float)[:T][w] / gdp[w])), 5) if lo < T else float('nan')
        row[f'receipts_{k}'] = pct(np.maximum(run['tax'], 0) + run['death_tax'] * (run['death_tax'] > 0) + run['heir'] + run['death_B'] + run['death_D'])
        row[f'refunds_{k}'] = pct(-(run['refund'] + np.minimum(run['death_tax'], 0)))
        for s in SERIES:
            row[f'{s[:-3]}_pct_gdp_{k}'] = pct(rec.get(s, z))
    labels = rec['labels']
    for name, members in BANDS:
        m = [j for j, x in enumerate(labels) if x in members]
        for s in ('deaths', 'pays', 'costs', 'nothing_paid_in', 'gain', 'left'):
            row[f'band_{s}_{name}'] = round(float(rec[s][m].sum()), 6) if s in rec and m else float('nan')
    return i, row, ser, None


E.setup, E.work = setup, work
_own = lambda unit, text: ('float64', 'chart', unit, text)
for k, lo, hi in PERIODS:
    t = f'mean over paths and years {lo + 1} to {hi}'
    E.OWN.update({f'receipts_{k}': _own('% of GDP', f'wealth tax paid, deaths included, before refunds; {t}'), f'refunds_{k}': _own('% of GDP', f'cash refunds of the year and of the gift; {t}')})
    E.OWN.update({f'{s[:-3]}_pct_gdp_{k}': _own('% of GDP', f'{s[:-3]} at deaths; {t}') for s in SERIES})
for name, _ in BANDS:
    E.OWN.update({f'band_{s}_{name}': _own('', f'band {name}: {s} (thousands of adults or GBP bn, summed over deaths; mean over paths)') for s in ('deaths', 'pays', 'costs', 'nothing_paid_in', 'gain', 'left')})

if __name__ == '__main__':
    C.M.selftest()
    a = E.args_parser().parse_args()
    todo = cells(E.SEEDS)
    assert len({c['cell'] for c in todo}) == len(todo)
    E.main('561c', todo, a, lambda j: 900.0)
