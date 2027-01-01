"""555c S1: hand cases. The yearly sums of WDT.md 3 and 5 written out in plain Python for one Route D holder, compared year by year with run.py's kernel lines.
Only the rate curve (tau, and F the area under it) is shared with the driver. Run from the repo root: python -I results/555c-timing/hand.py (writes hand.md; fails on a difference)."""
import importlib.util
from pathlib import Path

import numpy as np

HERE = Path(__file__).parent
spec = importlib.util.spec_from_file_location('timing555c', HERE / 'run.py')
R = importlib.util.module_from_spec(spec)
spec.loader.exec_module(R)

SIZE = 10.0                                                              # GBP m
F = lambda w: float(np.asarray(R.H.AREA.area(w)))
tau = lambda w: float(np.asarray(R.H.END(w)))
# name -> (path of true value from 1, {year: declared over true}); year 0 is the entry figure, the last year is the sale (always true)
CASES = {
    'rise then fall, declared yearly':            ((1, 2, 1, 1), {0: 1, 1: 1, 2: 1}),
    'rise then fall, held to the sale':           ((1, 2, 1, 1), {0: 1}),
    'rise then fall, declared at the peak only':  ((1, 2, 1, 1), {0: 1, 1: 1}),
    'flat, double declared the year before a fall': ((1, 3, 3, 1, 1), {0: 1, 1: 1, 2: 2, 3: 1}),
    'long rise, declared once at the end':        ((1, 1.5, 2, 2.5, 3), {0: 1}),
    'long rise, declared yearly':                 ((1, 1.5, 2, 2.5, 3), {0: 1, 1: 1, 2: 1, 3: 1}),
    'flat, honest entry then half, then honest':  ((1, 1, 1, 1), {0: 1, 1: 0.5}),
    'flat, half at entry then honest':            ((1, 1, 1, 1), {0: 0.5, 1: 1}),
    'flat, double at entry then honest':          ((1, 1, 1, 1), {0: 2, 1: 1}),
}


def by_hand(path, declared, rule):
    """Per year (tax paid, refund in units) and the holder's end wealth. f: share of the asset still held (tax is paid by selling); b: declared value of the whole asset;
    U: fund units, priced at the path; E: paid and not had back (the refund cap)."""
    T = len(path) - 1
    f, b, U, E, start = 1.0, SIZE * declared[0], 0.0, 0.0, None
    last_w = b
    flows = [(0.0, 0.0)]
    for t in range(1, T + 1):
        v, price = SIZE * path[t], path[t]
        if t == T or t in declared:
            b = v * (1.0 if t == T else declared[t])
        w = f * b + U * price
        start = last_w if start is None else start
        start = min(start, w + E)                                        # WDT 5.4: the earlier low
        x = w + E
        floor = max(F(x) - F(start), 0.0) if rule == 'area' else max((x - start) * tau(x), 0.0)
        due = F(w) - F(last_w) if rule == 'area' else tau(w) * (w - last_w)
        if rule == 'end-point':
            due = min(due, max(f * v + U * price - R.W_MIN, 0.0))         # WDT 3.6
        paid = refund = 0.0
        if due > 0:
            from_units = min(due, U * price)
            U, E = U - from_units / price, E + from_units
            cash = due - from_units
            f, E, paid = f - cash / v, E + cash, due
        else:
            refund = min(-due, max(E - floor, 0.0))                       # WDT 5.3 (cap) and 5.4 (floor)
            U, E = U + refund / price, E - refund
        flows.append((paid, refund))
        last_w = f * b + U * price
    return np.array(flows), f * SIZE * path[T] + U * path[T]


def kernel(path, declared, rule, p=R.NO_CHECKS):
    V = np.array(path, float)[:, None]
    plan = R.plan(V, entry=declared[0], years=())
    for t, a in declared.items():
        plan[t] = a
    res = R.simulate([plan], V, 1, R.RULES[rule], SIZE, p)
    flows = np.stack([res['paid'][:, 0, 0, 0], res['refunded'][:, 0, 0, 0]], axis=1)
    return flows, float(res['wealth'][0, 0, 0]), res


def main():
    out = ['# 555c hand cases', '', '`hand.py`. One Route D holder, GBP 10m at entry, study schedule, no checks. Each row is computed by hand (plain Python) and by the kernel; the two agree to 1e-9 in every year.', '',
           'Tax is the sum paid; refund is in fund units at their value when passed; PV is tax less refund at 4.74%. GBP m.', '',
           '| case | rule | tax | refund | PV | holder ends with |', '|---|---|---|---|---|---|']
    for name, (path, declared) in CASES.items():
        for rule in R.RULES:
            h, hw = by_hand(path, declared, rule)
            k, kw, _ = kernel(path, declared, rule)
            assert np.allclose(h, k, atol=1e-9) and abs(hw - kw) < 1e-9, (name, rule, h.tolist(), k.tolist(), hw, kw)
            pv = sum((a - r) * 1.0474 ** -t for t, (a, r) in enumerate(h))
            out.append(f'| {name} | {rule} | {h[:, 0].sum():.4f} | {h[:, 1].sum():.4f} | {pv:.4f} | {hw:.4f} |')
    # one case with the check: an opening figure of 1% of true is flagged and auctioned with near certainty, whatever the draw
    out += ['', '## With the check', '', 'An opening figure of 1% of the true value, flat path: the auction is all but certain. Tax on the correction, by hand and by the kernel; the owner pays the fee (the price is outside 1 sigma of the figure).', '',
            '| rule | tax by hand | tax, kernel | fee paid by owner |', '|---|---|---|---|']
    for rule in R.RULES:
        low = 0.01 * SIZE
        hand = F(SIZE) - F(low) if rule == 'area' else tau(SIZE) * (SIZE - low)
        _, _, res = kernel((1, 1, 1), {0: 0.01}, rule, dict(R.CHECKS, hazard=0.0))
        got, fee = res['paid'].sum(), res['fee_owner'].sum()
        assert abs(got - hand) < 1e-9 and abs(fee - R.CHECKS['fee']) < 1e-12 and res['fee_state'].sum() == 0, (rule, got, hand, fee)
        out.append(f'| {rule} | {hand:.4f} | {got:.4f} | {fee:.4f} |')
    text = '\n'.join(out) + '\n'
    (HERE / 'hand.md').write_text(text)
    print(text)


if __name__ == '__main__':
    main()
