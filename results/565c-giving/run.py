"""565c S2: what giving does. ANALYSIS ONLY, no edit under model/. Cells are 560c's central ones (results/560c-baseline/run.py, loaded) on the two centrals and each rule's worst tier 1 scenario, under area, end-point and peak. Share 0 is 560c's
own cell. Two gift forms, named beside every figure:
  death  561c's death-step gift, `death_gift_share`: every household, one recipient (the heir). This driver patches the gift step to measure its parts: `norefund` (the giver's gift assessment is skipped) and `sepN` (the recipients' tax
         taken apart from the estate: F(estate) + N F(gift / N), on one line, which afterwards goes on joined).
  life   `top_gift` (503c): rich-list lines only, a lifetime gift in year 1 or yearly, N recipients on their own lines. Each (N, starting wealth) has its own share-0 baseline, because carving the recipient lines moves the base.
Gift shares are assumed.
  NPY_DISABLE_CPU_FEATURES=X86_V4 python -I results/565c-giving/run.py --groups N --group K --workers 2 --fresh --out out      (--plan; --paths, --horizon, --only: smoke)"""
import importlib.util
import sys
from dataclasses import replace
from pathlib import Path

HERE = Path(__file__).parent
ROOT = HERE.parents[1]
spec = importlib.util.spec_from_file_location('n560', HERE.parent / '560c-baseline' / 'run.py')
B = importlib.util.module_from_spec(spec)
sys.modules['n560'] = B
spec.loader.exec_module(B)
N, C, E, S = B.N, B.C, B.E, B.S

SCENARIOS = tuple(S.CENTRALS) + ('X5-y30-a', 'res10-a-r5.5')          # 561c's four
RULES = ('area', 'endpoint', 'peak')
DEATH = [('s0', 0.0, False, 0)] + [(f's{round(100 * s)}', s, False, 0) for s in (0.1, 0.25, 0.5, 1.0)]
DEATH += [(f's{p}-{tag}', p / 100, nr, n) for p in (50, 100) for tag, nr, n in (('norefund', True, 0), ('sep1', False, 1), ('sep10000', False, 10000), ('norefund-sep1', True, 1))]
DEATH += [('s100-sep10', 1.0, False, 10), ('s100-sep100', 1.0, False, 100)]
ONCE, YEARLY = 50, 2                                                  # % of a rich-list line's wealth (assumed)
VARIANTS = ((1, 0.001), (10, 0.001), (100, 0.001), (10000, 0.001), (1, 10.0), (10, 10.0))          # (recipients a giver, what each holds at the start, GBP m)
LIFE = [(f'n{n}-w{w:g}-base', n, w, 0, 'once') for n, w in VARIANTS] + [(f'n{n}-w{w:g}-once', n, w, ONCE, 'once') for n, w in VARIANTS] + [(f'n{n}-w{w:g}-yearly', n, w, YEARLY, 'yearly') for n, w in ((1, 0.001), (10000, 0.001))]
NOW = {'rec': None, 'cell': None, 'heir': False}
SERIES = ('gift_bn', 'gift_refund_bn', 'heir_tax_bn', 'gift_tax_bn', 'estate_tax_bn', 'heir_bn')            # death form, by year
PERIODS = (('y1_30', 0, 30), ('y31_100', 30, 100), ('y101_300', 100, 300))
YEARS = (1, 30, 100, 300)                                             # life form: the years the holdings are read


def cells(seeds):
    have = {c['cell']: c for c in C.cells()}
    out = []
    for arm in RULES:
        for s in SCENARIOS:
            c = N.one(have[f'{S.T.POLICY}|{s}'], arm, 'central', seeds)
            for tag, share, nr, n in DEATH:
                new = {**c['new'], **({'death_gift_share': share} if share else {})}
                out.append(dict(c, cell=c['cell'] if tag == 's0' else f'death-{tag}@{c["cell"]}', new=new, form='death', tag=tag, norefund=nr, sep=n))
            for tag, n, w, share, every in LIFE:
                new = {**c['new'], 'top_gift': dict(share=share, to=n, every=every, wealth=w)}
                out.append(dict(c, cell=f'life-{tag}@{c["cell"]}', new=new, form='life', tag=tag, norefund=False, sep=0))
    return out


def add(key, x):
    """A per-line quantity (GBP m an adult) into GBP bn by year and path: times the line's thousands of adults, summed over lines, divided by the death phases."""
    import numpy as np
    rec, t = NOW['rec'], NOW['t']
    L, P = len(rec['adults_k']), rec['P']
    v = (np.broadcast_to(x, NOW['n']).reshape(-1, P, L) * rec['adults_k']).sum(axis=(0, 2)) / rec['phases']
    rec.setdefault(key, np.zeros((rec['T'], P)))[t] += v


def split_rate(rate_fn, g, p, n):
    """The rate for the heir's assessment with the gift `g` taxed apart, as `n` receipts of g / n, each from nothing. `p`: what already stands on the heir's record (the pension, which the model does not tax as a receipt); `g` and `p` deflated.
    Tax on wealth W (record p before): estate alone, from p to W - g, plus n recipients on g / n."""
    import numpy as np
    from model_v3.core import schedule as sc
    F = getattr(rate_fn, 'area', None)
    if F is not None:
        return sc.with_area(lambda W: rate_fn(W), lambda W: np.where(W > p, F(np.maximum(W - g, 0.0)) + n * F(g / n), F(W)), rate_fn.top)

    def one(W):
        d = np.where(W > p, W - p, 1.0)
        tax = np.asarray(rate_fn(W - g), float) * (W - g - p) + np.asarray(rate_fn(g / n), float) * g
        return np.where(W > p, tax / d, np.asarray(rate_fn(W), float))
    return sc.with_peak(one) if getattr(rate_fn, 'peak', False) else one


def watch():
    import numpy as np
    from model_v3.core import kernel as K, revenue as rv
    from model_v3.runner import transfers as tx
    if getattr(K, 'c565', False):
        return
    K.c565 = True
    walk, death, gift, assess, move = rv.run_lines, K.step_death, K._gift, K.assess, tx.move

    def gifted(book, rate_fn, thr):
        s = book.death_gift
        value = s * (sum(book.declared().values()) + book.U * book.price)           # without the pension: no receipt for it is taxed at the death
        if NOW['cell']['norefund']:
            gave = {r: s * book.R[r]['f'] for r in book.routes}
            z = np.zeros(book.n)
            fl, gpen, gU = K.Flows(book.n, rate=z, delta=z, W_new=z, L=z), s * book.pen, s * book.U
        else:
            fl, gave, gpen, gU = gift(book, rate_fn, thr)
        NOW['value'] = value
        if NOW['rec'] is not None:
            add('gift_bn', value)
            add('gift_refund_bn', np.maximum(-fl.L, 0.0))
        return fl, gave, gpen, gU

    def assessed(book, rate_fn, idx, Wn=None, Wp=None):
        heir = NOW['heir'] and Wp is not None and book.start is None and not any(np.any(v) for v in Wp.values())
        if not heir:
            return assess(book, rate_fn, idx, Wn, Wp)
        W = np.maximum(sum(Wn.values()) + book.pen + K.unit_value(book), 0.0)
        P = np.broadcast_to(book.penp, W.shape)
        g = np.clip(NOW['value'], 0.0, np.maximum(W - P, 0.0))
        n = NOW['cell']['sep']
        use = split_rate(rate_fn, g / idx, P / idx, n) if n else rate_fn
        fl = assess(book, use, idx, Wn, Wp)
        if NOW['rec'] is not None:
            add('heir_tax_bn', fl.L)
            if n:                                                      # the two parts of the receipts' tax, by the schedule alone
                F = getattr(rate_fn, 'area', None)
                tax = (lambda w, was: idx * (F(w / idx) - F(was / idx))) if F is not None else (lambda w, was: np.asarray(rate_fn(w / idx), float) * (w - was))
                add('gift_tax_bn', n * tax(g / n, 0.0 * g))
                add('estate_tax_bn', tax(W - g, P))
        return fl

    def step_death(book, rate_fn, idx, death_verify=False, thr=None):
        if not book.death_gift:
            return death(book, rate_fn, idx, death_verify, thr)
        NOW.update(n=book.n, t=int(book.t) - 1, heir=True, value=0.0)
        try:
            ops = death(book, rate_fn, idx, death_verify, thr)
        finally:
            NOW['heir'] = False
        if NOW['rec'] is not None:
            add('heir_bn', K.net_worth(book))
        return ops

    def run_lines(base, rate_fn, g, *a, **k):
        NOW['rec'] = rec = dict(T=np.shape(g)[0], P=np.shape(g)[1], adults_k=np.asarray(base.adults_k, float), phases=k.get('n_phase', 6), labels=[str(x) for x in base.labels], w_min=float(base.w_min))
        try:
            out = walk(base, rate_fn, g, *a, **k)
        finally:
            NOW['rec'] = None
        (out[0] if isinstance(out, tuple) else out)['c565'] = rec
        return out

    def moved(q, plan, L, t):
        q1, net = move(q, plan, L, t)
        rec = NOW['rec']
        if rec is not None and plan['gift']:
            wealth = sum(q1[k] for k in (*tx.CLASSES, 'pension'))
            line = np.arange(len(net)) % L
            lines = len(net) / L                                       # paths (and phases) in this call
            per = lambda x: np.bincount(line, x, L) / lines            # mean by line, GBP m an adult
            got = rec.setdefault('life', {}).setdefault(t, [0.0, np.zeros(L), np.zeros(L)])
            got[0] += lines
            got[1] += per(wealth) * lines
            got[2] += per(net) * lines
            rec['pairs'] = plan['pairs']
        return q1, net
    rv.run_lines, K.step_death, K._gift, K.assess, tx.move = run_lines, step_death, gifted, assessed, moved


SETUP, WORK = E.setup, E.work


def setup(*a, **k):
    from model_v3.runner import transfers as tx
    R = SETUP(*a, **k)
    inner = R.hl.cs.ct.core

    def core(ctx, *x, **y):
        lv = E.ENV['NOW']['lv'] or {}
        return inner(replace(ctx, xfer=tx.setting(lv)) if 'top_gift' in lv else ctx, *x, **y)          # 503c: the context reads the lever once, at its set-up
    R.hl.cs.ct.core = core
    watch()
    return R


def work(item):
    NOW['cell'], NOW['value'] = item[1], 0.0
    i, row, ser, err = WORK(item)
    if err:
        return i, row, ser, err
    import numpy as np
    c, raw = item[1], E.ENV['got']['raw']
    run, gdp = raw.run, np.asarray(raw.r['gdp'], float)
    rec, T = run['c565'], len(gdp)
    z = np.zeros((rec['T'], rec['P']))
    row.update(form=c['form'], tag=c['tag'], rule565=c['rule'])
    for k, lo, hi in PERIODS:
        w = slice(lo, min(hi, T))
        pct = lambda x: round(float(np.mean(100.0 * np.asarray(x, float)[:T][w] / gdp[w])), 5) if lo < T else float('nan')
        row[f'receipts_{k}'] = pct(np.maximum(run['tax'], 0) + run['death_tax'] * (run['death_tax'] > 0) + run['heir'] + run['death_B'] + run['death_D'])
        row[f'refunds_{k}'] = pct(-(run['refund'] + np.minimum(run['death_tax'], 0)))
        for s in SERIES:
            row[f'{s[:-3]}_pct_gdp_{k}'] = pct(rec.get(s, z))
    nan = float('nan')
    life = rec.get('life', {})
    pairs = rec.get('pairs', [])
    a = rec['adults_k']
    d, r = [i for i, _ in pairs], [j for _, j in pairs]
    rich = [i for i, v in enumerate(rec['labels']) if v.startswith('RL')]
    row.update(life_givers_k=float(a[d].sum()) if pairs else nan, life_recipients_k=float(a[r].sum()) if pairs else nan, threshold_start_m=rec['w_min'])
    for y in YEARS:
        got = life.get(y)
        vals = (nan,) * 6
        if got:
            wealth, net = got[1] / got[0] * a, got[2] / got[0] * a                # GBP bn by line
            vals = (float(-net[d].sum()), float(net[r].sum()), float(wealth[d].sum()), float(wealth[r].sum()), float(100 * wealth[d].sum() / wealth.sum()), float(100 * wealth[rich].sum() / wealth.sum()) if rich else nan)
        for name, v in zip(('given_bn', 'received_bn', 'givers_wealth_bn', 'recipients_wealth_bn', 'givers_share_pct', 'rich_share_pct'), vals):
            row[f'life_{name}_y{y}'] = round(v, 5)
    return i, row, ser, None


E.setup, E.work = setup, work
_own = lambda unit, text: ('float64', 'chart', unit, text)
E.KEYS.update(form=('str', 'key', '-', 'gift form: death (561c, one recipient) or life (top_gift, rich list only)'), tag=('str', 'key', '-', '565c arm'), rule565=('str', 'key', '-', 'assessment rule'))
for k, lo, hi in PERIODS:
    t = f'mean over paths and years {lo + 1} to {hi}'
    E.OWN.update({f'receipts_{k}': _own('% of GDP', f'wealth tax paid, deaths included, before refunds; {t}'), f'refunds_{k}': _own('% of GDP', f'cash refunds; {t}')})
    E.OWN.update({f'{s[:-3]}_pct_gdp_{k}': _own('% of GDP', f'death form: {s[:-3]} at deaths; {t}') for s in SERIES})
E.OWN.update(life_givers_k=_own('thousand', 'life form: adults who give'), life_recipients_k=_own('thousand', 'life form: recipients'), threshold_start_m=_own('GBP m', 'threshold at the start'))
for y in YEARS:
    E.OWN.update({f'life_{n}_y{y}': _own(u, f'life form, year {y}: {n}') for n, u in (('given_bn', 'bn'), ('received_bn', 'bn'), ('givers_wealth_bn', 'bn'), ('recipients_wealth_bn', 'bn'), ('givers_share_pct', '%'), ('rich_share_pct', '%'))})

if __name__ == '__main__':
    C.M.selftest()
    sys.path.insert(0, str(ROOT / 'model'))
    a = E.args_parser().parse_args()
    todo = cells(E.SEEDS)
    assert len({c['cell'] for c in todo}) == len(todo)
    E.main('565c', todo, a, lambda j: 300.0)
