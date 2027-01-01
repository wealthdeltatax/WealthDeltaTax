"""563c S2, single holders: area, end-point and peak side by side, on the kernel and on 562c's drivers. ANALYSIS ONLY. Writes tables.md and csv files.
  python -I results/563c-peak-rate/holders.py --out DIR [--workers N] [--smoke]

Round trips and the climb (parts 2 and 3): one holder on Route A, assessed every year, no deaths. The unit price is flat at 1 (no fund_units ledger). "cash": refunds in cash, capped at what was paid, no refund floor and no stake limit.
"floor": the ruled unit refunds (half units) under the cap (lower of receipt and now) and the refund floor (WDT 5.4). "asset": the tax comes out of the holding; "outside": it does not, so the record is the market value.
562c parts: its sim.py (one Route D holder; units at the fund's price, 4.74% a year, not the holder's own return; no fund_units ledger), its matched paths and its strategies. Strategies that set a ratio to the true value use
the true value, which no real holder knows: their gains are upper bounds."""
import argparse
import csv
import sys
from multiprocessing import get_context
from pathlib import Path

import numpy as np

HERE = Path(__file__).parent
sys.path.insert(0, str(HERE.parent / '562c-claim-ratios'))
import study as ST                                                     # noqa: E402  562c's driver (puts model/ on sys.path)
import checks as CK                                                    # noqa: E402
S, E, K = ST.S, ST.E, ST.K
from model_v3.core import schedule as sc                               # noqa: E402

E.S1.RULES['peak'] = sc.with_peak(E.S1.RULES['end-point'])             # forked workers inherit it
RULES = ('area', 'end-point', 'peak')
W_MIN = float(E.S1.H.ARGS[3])
FORMS = {'cash': {}, 'floor': dict(refund_units=True, cap_shares='lower', unit_share=0.5, unit_start='low')}
SIZES = (1.0, 10.0, 100.0)


def walk(values, rule, form, pay):
    """values: the market value path in GBP m (what the holding would be with no tax). Returns per year (paid, refunded, refused by cap or floor, holder's wealth), cumulative."""
    book = K.Book(1, {'A': np.array([values[0]])}, **FORMS[form])
    x = book.R['A']
    out = []
    for t in range(1, len(values)):
        x['V'] = x['V'] * (values[t] / values[t - 1])
        x['dd'] = x['V'].copy()
        book.t = t
        if form == 'cash':
            x['s'] = np.array([1e15]) / x['V']                         # no stake limit: only the cap (what was paid)
        K.assess(book, E.S1.RULES[rule], 1.0)
        if pay == 'outside':
            x['f'] = np.ones(1)
        K.rebase(book)
        out.append((float(book.paid[0]), float(book.refunded[0]), float(book.lost_refund[0]), float(book.family_true()[0] + K.unit_value(book)[0])))
    return out


def steps(a, b, n):
    return [a + (b - a) * i / n for i in range(1, n + 1)]


def shapes(mult):
    return {'one step up, one fall': [1.0, mult, 1.0], 'climb in 5 steps, one fall': [1.0, *steps(1.0, mult, 5), 1.0], 'one jump, fall in 5 steps': [1.0, mult, *steps(mult, 1.0, 5)]}


def round_trips():
    rows = []
    for size in SIZES:
        cases = {f'x{m:g} {k}': [size * v for v in p] for m in (2.0, 10.0) for k, p in shapes(m).items()}
        cases['x2 then to half the threshold'] = [size, 2 * size, 0.5 * W_MIN]
        for name, values in cases.items():
            for pay in ('outside', 'asset'):
                for form in FORMS:
                    for rule in RULES:
                        paid, back, lost, wealth = walk(values, rule, form, pay)[-1]
                        rows.append(dict(size=size, path=name, pay=pay, form=form, rule=rule, paid=paid, refunded=back, net=paid - back, refused=lost, end_market=values[-1], end_wealth=wealth))
    return rows


def climb(cycles=5):
    """Part 3: from B, climb to 2B in n steps and fall to B in one, repeated. 'paid earlier': the holder first rose from B/10 to B (and paid on it)."""
    rows = []
    for size in SIZES:
        for n in (1, 10, 100):
            for prior in ('none', 'paid earlier'):
                head = [size] if prior == 'none' else [size / 10, size]
                values, marks = list(head), []
                for _ in range(cycles):
                    values += steps(size, 2 * size, n)
                    top = len(values) - 2                              # index in walk()'s output of the last climbing year
                    values += [size]
                    marks.append((top, len(values) - 2))
                for form in FORMS:
                    for rule in RULES:
                        got = walk(values, rule, form, 'outside')
                        before = got[len(head) - 2] if len(head) > 1 else (0.0, 0.0, 0.0, 0.0)
                        start = before
                        for c, (top, end) in enumerate(marks, 1):
                            up, down = got[top], got[end]
                            paid_up = (up[0] - start[0]) - (up[1] - start[1])
                            back = (down[1] - up[1]) - (down[0] - up[0])
                            rows.append(dict(size=size, steps=n, prior=prior, form=form, rule=rule, cycle=c, earlier_tax=before[0], paid_up=paid_up, refunded=back, refused=down[2] - up[2], excess=back - paid_up,
                                             holder_net_paid=down[0] - down[1]))
                            start = down
    return rows


def matched():
    rows = []
    for name in CK.MATCHED:
        v = CK.matched_path(name)
        for rule in RULES:
            for holder, k in (('yearly', 1), ('every 5', 5), ('held', 0)):
                m, c = CK.run([S.strategy(holder, k=k)], v[:11], count=True, rule=rule, T=10)
                rows.append(dict(asset='Route D', path=name, rule=rule, holder=holder, window=1, tax=float(m['tax'][2, 0, 0, 0]), refunds=float(m['refunds'][2, 0, 0, 0]),
                                 pv474=CK.total(m), pv175=CK.total(m, 0, 1), end_wealth=float(c['wealth'][0, 0, 0])))
            for window in (1, 3, 7):
                tax, ref, pv, wealth = CK.every_window('A', v, window, E.S1.RULES[rule])
                rows.append(dict(asset='Route A', path=name, rule=rule, holder='assessed', window=window, tax=tax, refunds=ref, pv474=pv[0], pv175=pv[1], end_wealth=wealth))
    return rows


BEST = {'property': S.strategy('562c best: 1.1 then 0.9 every 5', e=1.1, l=0.9, k=5), 'private company': S.strategy('562c best: 1.5 held', e=1.5, k=0),
        'chattels and art': S.strategy('562c best: 2 held', e=2.0, k=0), 'other': S.strategy('562c best: 1.5 held (other)', e=1.5, k=0)}
VARIANTS = {'central': {}, 'death30 Q0': dict(end='death'), 'gift10 Q0': dict(end='gift', end_year=10)}


def strategies(kind):
    out = [S.strategy(f'honest k={k}', k=k) for k in (1, 5, 0)]
    out += [S.strategy('noisy yearly, random', k=1, kind=S.RANDOM), S.strategy('noisy yearly, one lean for life', k=1, kind=S.LEAN), S.strategy('true at entry, 0.5 yearly', e=1.0, l=0.5, k=1),
            S.strategy('high and hold 1.5', e=1.5, k=0), S.strategy('high and hold 2', e=2.0, k=0), BEST[kind]]
    return [s for i, s in enumerate(out) if (s['e'], s['l'], s['k'], s['kind']) not in {(x['e'], x['l'], x['k'], x['kind']) for x in out[:i]}]


def cheats(pool, npaths, reps):
    rows = []
    for name, over in VARIANTS.items():
        for kind in ST.KINDS:
            strats = strategies(kind)
            for rule in RULES:
                p = ST.scenario(kind, rule, over)
                res = ST.run_set(pool, p, 'score', npaths, reps, strats)
                for r, x in zip(ST.rows(name, kind, rule, strats, res, p['size']), res):
                    rows.append({k: r[k] for k in ('variant', 'type', 'rule', 'strategy', 'h474_honest', 'h474_mean', 'h474_share', 'h175_share', 'h0_share', 'h474_p5', 'h474_p95', 'unpaid_share', 'end_wealth', 'h474_paths')})
                print(name, kind, rule, flush=True)
    return rows


def trace(kind, npaths, reps):
    """The yearly random-spread holder beside the honest yearly holder: where the extra tax comes from, by rule, and one line year by year."""
    strats = [S.strategy('honest', k=1), S.strategy('random', k=1, kind=S.RANDOM)]
    totals, line = [], []
    made, log = [], []
    book0, assess0 = K.Book, K.assess

    class Kept(book0):
        def __init__(self, *a, **k):
            super().__init__(*a, **k)
            made.append(self)

    def logged(book, *a, **k):
        fl = assess0(book, *a, **k)
        log.append((book.t, fl.W_new.copy(), np.asarray(fl.L, float).copy(), book.lost_refund.copy()))
        return fl
    for rule in RULES:
        made.clear(), log.clear()
        p = ST.scenario(kind, rule, {})
        V, d = ST.paths_and_draws(p, 'score', npaths, reps)
        K.Book, K.assess = Kept, logged
        try:
            money, count = S.simulate(strats, V, d, p)
        finally:
            K.Book, K.assess = book0, assess0
        assert len(made) == 1
        b, n = made[0], npaths * reps
        per = lambda v: np.asarray(v, float).reshape(2, n)
        cols = dict(tax=money['tax'][2].reshape(2, n), refunds=money['refunds'][2].reshape(2, n), fees=money['fee_owner'][2].reshape(2, n), pv474=(money['tax'][0] - money['refunds'][0] + money['fee_owner'][0]).reshape(2, n),
                    refunded_in_units=per(b.u_issued), refused_by_cap_or_floor=per(b.lost_refund), not_collected=per(b.unpaid_B + b.unpaid_D), end_wealth=count['wealth'].reshape(2, n))
        for i, s in enumerate(('honest', 'random')):
            totals.append(dict(type=kind, rule=rule, holder=s, **{k: float(v[i].mean()) for k, v in cols.items()}))
        if rule == RULES[0]:
            extra = (cols['tax'][1] - cols['refunds'][1]) - (cols['tax'][0] - cols['refunds'][0])
            pick = int(np.argsort(extra)[n // 2])                       # the median line by extra money, chosen under the area rule and followed under all three
        years = {}
        for t, w, L, lost in log:
            for i, s in enumerate(('honest', 'random')):
                j = i * n + pick
                got = years.setdefault((int(t), s), [0.0, 0.0, 0.0, 0.0])
                got[0], got[1], got[2], got[3] = float(w[j]), got[1] + float(max(L[j], 0.0)), got[2] + float(max(-L[j], 0.0)), float(lost[j])
        true = ST.paths_and_draws(p, 'score', npaths, reps)[0][:, pick // reps] * p['size']
        for (t, s), (w, up, back, lost) in sorted(years.items()):
            line.append(dict(type=kind, rule=rule, holder=s, year=t, true_value=float(true[min(t, len(true) - 1)]), assessed_wealth=w, bill=up, refund_due=back, refused_so_far=lost))
    return totals, line


def write(path, data):
    with open(path, 'w', newline='') as f:
        w = csv.DictWriter(f, fieldnames=list(data[0]), lineterminator='\n')
        w.writeheader()
        w.writerows({k: (f'{v:.5g}' if isinstance(v, float) else v) for k, v in r.items()} for r in data)


def md(title, data, cols):
    fmt = lambda v: f'{v:.4g}' if isinstance(v, float) else str(v)
    return [f'## {title}', '', '| ' + ' | '.join(cols) + ' |', '|' + '---|' * len(cols)] + ['| ' + ' | '.join(fmt(r[c]) for c in cols) + ' |' for r in data] + ['']


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--out', required=True)
    ap.add_argument('--workers', type=int, default=1)
    ap.add_argument('--smoke', action='store_true')
    a = ap.parse_args()
    out = Path(a.out)
    out.mkdir(parents=True, exist_ok=True)
    npaths, reps = (20, 1) if a.smoke else (1000, 4)
    rt, cl, mt = round_trips(), climb(), matched()
    write(out / 'roundtrips.csv', rt), write(out / 'climb.csv', cl), write(out / 'matched.csv', mt)
    with get_context('fork').Pool(a.workers) as pool:
        ch = cheats(pool, npaths, reps)
    write(out / 'cheats.csv', ch)
    totals, line = trace('private company', npaths, reps)
    write(out / 'trace.csv', totals), write(out / 'trace_line.csv', line)
    head = ['# 563c single holders', '', f'`holders.py`. GBP m. Threshold {W_MIN:.4g}. Means over {npaths} paths x {reps} draws in the 562c parts.', '']
    head += md('Yearly random-spread declarer against honest yearly, private company, GBP 10m (money undiscounted unless pv474)', totals, list(totals[0]))
    head += md('Matched paths', mt, list(mt[0]))
    head += md('Climb in steps, one fall, 5th cycle', [r for r in cl if r['cycle'] == 5], list(cl[0]))
    head += md('Round trips', rt, list(rt[0]))
    head += md('Strategies against the honest holder of the same rhythm', ch, ['variant', 'type', 'rule', 'strategy', 'h474_share', 'h175_share', 'h0_share', 'h474_mean', 'unpaid_share', 'end_wealth'])
    (out / 'tables.md').write_text('\n'.join(head))
    print('done', len(rt), len(cl), len(mt), len(ch), flush=True)


if __name__ == '__main__':
    main()
