"""562c: the checks (claim ratio 1 gains zero; 543c's cells; the split death step; the hand cases of design.md) and the matched paths."""
import csv
from pathlib import Path

import numpy as np

import sim as S

E, K = S.E, S.K
T = 30
NOLOOK = dict(hazard=0.0, m_entry=1e9, m=1e9, fee=0.0)


def path(points, years):
    return np.interp(np.arange(years + 1), *zip(*points))[:, None]


def total(money, i=0, rate=0):
    """Holder's tax less refunds plus his fees, strategy i, one path, one draw."""
    return float(sum(money[f'tax{w}'][rate, i, 0, 0] - money[f'refunds{w}'][rate, i, 0, 0] + money[f'fee_owner{w}'][rate, i, 0, 0] for w in ('', '_2')))


def run(strats, V, count=False, **over):
    p = {**S.DEFAULT, **NOLOOK, **over}
    got = S.simulate(strats, V, S.draws(p, V.shape[1], 1), p)
    return got if count else got[0]


def hand():
    """design.md section 6, area rule, GBP 10m, looks off. Figures to 0.002."""
    d = lambda t: 1.0474 ** -t
    close = lambda got, want: (abs(got - want) < 0.002, f'{got:.4f} against {want:.4f}')
    out = {}
    V = path(((0, 1), (5, 2), (10, 2)), 10)
    m = run([S.strategy('honest'), S.strategy('hold 2', e=2.0), S.strategy('hold half', e=0.5)], V, T=10)
    out['1 hold'] = [close(total(m, 0), 7.366 * d(10)), close(total(m, 1), 0.0), close(total(m, 2), 10.487 * d(10))]
    V = path(((0, 1), (5, 1), (7, 1), (8, 0.8), (9, 0.8), (10, 1.5)), 10)
    m = run([S.strategy('high low', e=2.0, l=1.0, mode=S.HTL, trig=0), S.strategy('honest high low', mode=S.HTL, trig=0), S.strategy('hold 1')], V, T=10)
    out['2 high then low'] = [close(total(m, 0), 4.893 * d(10)), close(total(m, 1), 4.893 * d(10)), close(total(m, 2), 3.569 * d(10))]
    V = path(((0, 1), (5, 2), (30, 2)), T)
    m = run([S.strategy('honest'), S.strategy('last word', l=0.5, mode=S.LASTWORD)], V, end='death')
    out['3 last word'] = [close(total(m, 0, 2), 14.111), close(total(m, 1, 2), 10.154), close(total(m, 0) - total(m, 1), 0.941)]
    V = path(((0, 1), (10, 2), (20, 2)), 20)
    m = run([S.strategy('honest'), S.strategy('low gift', gift=0.5)], V, T=20, end='gift', end_year=10)
    out['4 gift'] = [close(total(m, 0, 2), 12.267), close(total(m, 1, 2), 10.154), close(total(m, 0), 7.720), close(total(m, 1), 5.165)]
    V = path(((0, 1), (3, 2), (5, 2), (6, 0.8), (9, 0.8), (10, 2)), 10)
    m = run([S.strategy('paid then quiet', sched=(3,)), S.strategy('paid then reset', sched=(3, 6))], V, T=10)
    out['5 reset after paying'] = [close(total(m, 1) - total(m, 0), 0.184)]
    return out


def split_death():
    """The two-half death step equals K.step_death when the heir has no wealth of his own."""
    rule = E.S1.RULES['area']

    def book():
        b = K.Book(3, {'D': np.full(3, 10.0)}, **E.KW)
        x = b.R['D']
        x['bp'], x['dd'], x['Wp'], x['ppu'] = (np.array([5.0, 10.0, 20.0]) for _ in range(4))
        for t, g in enumerate((0.5, 0.4, -0.2), 1):
            K.step_year(b, rule, 1.0, np.full(3, g), 0.0, t=t)
        b.t_reset = np.array([-np.inf, 3.0, 3.0])
        return b

    a, b = book(), book()
    a.t = b.t = 3
    K.step_death(a, rule, 1.0)
    p = {**S.DEFAULT, 'Q': 0.0}
    side = S.Side(b, '')
    S.die(side, p, 3, rule, None, lambda s, t: None, 3, 3)
    for name in ('paid', 'refunded', 'U', 'Up', 'E_cash'):
        assert np.allclose(getattr(a, name), getattr(b, name), atol=1e-9), (name, getattr(a, name), getattr(b, name))
    assert np.allclose(a.R['D']['f'], b.R['D']['f'], atol=1e-9) and np.allclose(a.R['D']['Wp'], b.R['D']['Wp'], atol=1e-9)


def against_543c(npaths, reps):
    """With 543c's unit price, 'declares once' and 'every 5 years' at one ratio equal ext.simulate: holder and state, line by line."""
    p = {**S.DEFAULT, 'unit_price': 'asset'}
    V = E.paths_of('simulated', npaths)
    d = S.draws(p, npaths, reps)
    disc = (1 + E.DISC) ** -np.minimum(np.arange(E.T + 3), E.T + 1.0)
    ratios = np.array([0.5, 0.85, 1.0, 1.15, 1.5, 2.0])
    for end in ('sale', 'death'):
        for k, name in ((0, 'declares once'), (5, 'every 5 years')):
            detail = {}
            E.simulate(ratios, V, reps, name, p['sigma'], {**E.CENTRAL, 'end': end}, detail=detail)
            m = S.simulate([S.strategy(str(r), e=float(r), k=k) for r in ratios], V, d, {**p, 'end': end})[0]
            net = lambda n: m[n][0] + m[n + '_2'][0]
            want_h = (disc @ (detail['paid'] - detail['refunded'] + detail['fee_owner'])).reshape(len(ratios), npaths, reps)
            want_s = (disc @ (detail['paid'] - detail['refunded'] - detail['fee_state'])).reshape(len(ratios), npaths, reps)
            for got, want in ((net('tax') - net('refunds') + net('fee_owner'), want_h), (net('tax') - net('refunds') - net('fee_state'), want_s)):
                assert np.allclose(got, want, atol=1e-9), (end, name, np.abs(got - want).max())


def quick():
    split_death()
    against_543c(20, 1)
    bad = {k: [t for ok, t in v if not ok] for k, v in hand().items()}
    bad = {k: v for k, v in bad.items() if v}
    assert not bad, bad
    V = E.paths_of('simulated', 20)
    p = {**S.DEFAULT, 'hazard': 0.05}
    for end in ('sale', 'death', 'gift'):
        m = S.simulate([S.strategy('a'), S.strategy('b')], V, S.draws(p, 20, 2), {**p, 'end': end})[0]
        assert all((v[:, 0] == v[:, 1]).all() for v in m.values()), end
    print('quick checks passed: split death step, 543c lines, five hand cases, claim ratio 1 gains zero', flush=True)


def against_state_csv(out):
    """The committed 543c table (five figures): property and the rest, simulated paths, 4.74%."""
    ref = [r for r in csv.DictReader(open(Path(__file__).parent.parent / '543c-declaration-envelope' / 'state.csv')) if r['paths'] == 'simulated' and r['discount'] == '4.74%']
    V = E.paths_of('simulated', 1000)
    rows = []
    for kind in E.SIGMA:
        p = {**S.DEFAULT, 'unit_price': 'asset', 'sigma': E.SIGMA[kind][1]}
        d = S.draws(p, 1000, 4)
        for k, holder in ((0, 'declares once'), (5, 'every 5 years')):
            want = {float(r['ratio']): r for r in ref if r['type'] == kind and r['holder'] == holder}
            ratios = sorted(set(want) & {0.5, 0.85, 1.0, 1.15, 1.5, 1.75, 2.0})
            m = S.simulate([S.strategy(str(r), e=r, k=k) for r in ratios], V, d, p)[0]
            H = (m['tax'][0] - m['refunds'][0] + m['fee_owner'][0]) / 10.0
            Z = (m['tax'][0] - m['refunds'][0] - m['fee_state'][0]) / 10.0
            one = ratios.index(1.0)
            for i, r in enumerate(ratios):
                for name, got, col in (('holder', float((H[one] - H[i]).mean()), 'holder_after_mean'), ('state', float((Z[i] - Z[one]).mean()), 'position_vs1_mean')):
                    w = float(want[r][col])
                    rows.append(dict(type=kind, holder=holder, ratio=r, side=name, here=f'{got:.5g}', state_csv=f'{w:.5g}', match=int(abs(got - w) <= max(1e-4 * abs(w), 2e-6))))
    write(out / 'check543c.csv', rows)
    print('543c state.csv:', sum(r['match'] for r in rows), 'of', len(rows), 'match', flush=True)


def write(path_, data):
    with open(path_, 'w', newline='') as f:
        w = csv.DictWriter(f, fieldnames=list(data[0]), lineterminator='\n')
        w.writeheader()
        w.writerows(data)


MATCHED = {'steady': ((0, 1), (10, 2), (30, 2)), 'one jump': None, 'jump then fall': None}


def matched_path(name):
    v = np.ones(T + 1)
    if name == 'steady':
        v = path(((0, 1), (10, 2), (30, 2)), T)[:, 0]
    else:
        v[5:] = 2.0 if name == 'one jump' else 3.0
        if name == 'jump then fall':
            v[8:] = 2.0
    return v[:, None]


def every_window(route, v, window, rule):
    """An asset assessed every window (Route A or B): K.assess at window ends only, tax from the asset, refunds in cash, closed at year 10; no window interest."""
    b = K.Book(1, {route: np.array([10.0])})
    x = b.R[route]
    tax, ref, pv, last = 0.0, 0.0, [0.0, 0.0], (0.0, 0.0)
    for t in range(1, 11):
        x['V'] = x['V'] * v[t, 0] / v[t - 1, 0]
        b.t = t
        if t % window == 0 or t == 10:
            x['dd'] = x['V'].copy()
            K.assess(b, rule, 1.0)
            K.rebase(b)
            paid, back = float(b.paid[0]), float(b.refunded[0])
            flow = (paid - last[0]) - (back - last[1])
            pv = [pv[i] + flow * (1 + r) ** -t for i, r in enumerate((0.0474, 0.0175))]
            last = (paid, back)
    return last[0], last[1], pv, float(b.family_true()[0])


def matched(out):
    rows = []
    for name in MATCHED:
        v = matched_path(name)
        for rule in ('area', 'end-point'):
            for holder, k in (('yearly', 1), ('every 5', 5), ('held', 0)):
                m, c = run([S.strategy(holder, k=k)], v[:11], count=True, rule=rule, T=10)
                tax, ref = float(m['tax'][2, 0, 0, 0]), float(m['refunds'][2, 0, 0, 0])
                rows.append(dict(asset='Route D', path=name, rule=rule, holder=holder, window=1, tax=f'{tax:.4g}', refunds=f'{ref:.4g}',
                                 pv474=f'{total(m):.4g}', pv175=f'{total(m, 0, 1):.4g}', end_wealth=f'{float(c["wealth"][0, 0, 0]):.4g}'))
            for window in (1, 3, 7):
                tax, ref, pv, wealth = every_window('A', v, window, E.S1.RULES[rule])
                rows.append(dict(asset='Route A', path=name, rule=rule, holder='assessed', window=window, tax=f'{tax:.4g}', refunds=f'{ref:.4g}',
                                 pv474=f'{pv[0]:.4g}', pv175=f'{pv[1]:.4g}', end_wealth=f'{wealth:.4g}'))
    write(out / 'matched.csv', rows)


def full(out, smoke):
    (out / 'hand.txt').write_text(''.join(f'{k}: {[t for _, t in v]}\n' for k, v in hand().items()))
    matched(out)
    if not smoke:
        against_543c(1000, 4)
        print('543c lines equal on 1,000 paths x 4 draws', flush=True)
        against_state_csv(out)
