"""514c S2: what a unit is worth to its holder, and what each lever costs the fund. ANALYSIS ONLY, no model change. 508c's end-point central arm (the committed assessment rule; 5% loan, lower-of cap) on the two central
scenarios, 488c's seeds, over the levers and the share of A and B refunds taken in units. Holder's value per path of 1 pound of refund taken in units at year y and held h years: v = price at use (plus dividends reinvested) over price at issue,
divided by what the holder's own money grew at the path's market return. Cash is v = 1. A certainty equivalent (CRRA 0, 2, 5) is taken over the paths, with a chance q a year of needing cash before vesting ends and losing a share k.
  NPY_DISABLE_CPU_FEATURES=X86_V4 python -I results/514c-unit-takeup/run.py --groups N --group K --workers 2 --fresh --out out      (--plan; --paths, --horizon, --only: smoke)"""
import importlib.util
import sys
from pathlib import Path

HERE = Path(__file__).parent
spec = importlib.util.spec_from_file_location('s508', HERE.parent / '508c-new-design' / 'run.py')
N = importlib.util.module_from_spec(spec)
sys.modules['s508'] = N
spec.loader.exec_module(N)
S, C, E = N.S, N.C, N.E

CAP, DIV, PREMIUM = dict(share=0.1, closes_below_pct=-10), 0.02, 0.05          # the smoke entries' values: the author set none
LEVERS = {'base': {}, 'cap': dict(unit_redemption_cap=CAP), 'dividend': dict(unit_dividend=DIV), 'premium': dict(unit_bill_premium=PREMIUM), 'return': dict(unit_price_rule='return'),
          'vest0': N.hold(vesting_years=0), 'vest10': N.hold(vesting_years=10)}
TAKEUP = {'u0': 0.0, 'u50': 0.5, 'u100': 1.0}
ISSUE, HELD, GAMMA = (1, 10, 30), (5, 10, 20), (0, 2, 5)
NEED = {'q0': (0.0, 0.0), 'q10k10': (0.1, 0.1), 'q10k25': (0.1, 0.25), 'q25k10': (0.25, 0.1), 'q25k25': (0.25, 0.25)}
WORK = E.work


def cells():
    have = {c['cell']: c for c in C.cells()}
    out = []
    for name, lever in LEVERS.items():
        for tag, u in TAKEUP.items():
            for s in S.CENTRALS:
                c = N.one(have[f'{S.T.POLICY}|{s}'], 'endpoint', 'central', E.SEEDS)
                out.append(dict(c, cell=f'{name}-{tag}|{c["cell"].split("|", 1)[1]}', new={**c['new'], **lever, 'refund_unit_share': u}))
    return out


def certainty(v, gamma):
    """The certainty equivalent of v over paths under CRRA gamma; v = 0 on any path makes it 0 from gamma 1."""
    import numpy as np
    if gamma == 0:
        return float(v.mean())
    if gamma >= 1 and v.min() <= 0:
        return 0.0
    return float(np.mean(v ** (1 - gamma)) ** (1 / (1 - gamma)))


def values(price, no_price, g, lv):
    """{column: value} from the ledger's (T, P) price and the (T, P) market return."""
    import numpy as np
    T, row = len(price), {}
    d, prem, cap = lv.get('unit_dividend', 0.0), lv.get('unit_bill_premium', 0.0), lv.get('unit_redemption_cap')
    vest = lv['unit_holders']['vesting_years']
    grow = np.cumprod(1.0 + g[:T], axis=0)
    for y in ISSUE:
        for h in HELD:
            i, j = y - 1, y - 1 + h
            if j >= T:
                continue
            ok = ~no_price[i]                                                     # a path with no price issues no unit
            own = grow[i:j + 1] / grow[i]                                         # (h + 1, P): the holder's own money from the issue year
            rel = np.where(no_price[i:j + 1], 0.0, price[i:j + 1]) / price[i]
            paid = d * (rel[1:] / own[1:]).sum(axis=0)                            # dividends, reinvested at the market return
            if cap:                                                               # redeeming under the cap: a share a year from year j, none in a gated year; what is left at the end counts at the end's price
                left, got = np.ones(price.shape[1]), np.zeros(price.shape[1])
                for t in range(j, T):
                    take = np.where(g[t] < cap['closes_below_pct'] / 100.0, 0.0, cap['share']) * left
                    got, left = got + take * np.where(no_price[t], 0.0, price[t]) / price[i] / (grow[t] / grow[i]), left - take
                use = got + left * np.where(no_price[T - 1], 0.0, price[T - 1]) / price[i] / (grow[T - 1] / grow[i])
                use = np.minimum(use, rel[-1] / own[-1])                          # a holder free to redeem could also have waited: a cap only takes away
            else:
                use = rel[-1] / own[-1]
            v = (use + paid)[ok]
            row[f'vpaths_y{y}_h{h}'] = round(float(ok.mean()), 4)
            if not len(v):
                continue
            for need, (q, k) in NEED.items():
                p = 1.0 - (1.0 - q) ** vest                                       # needs cash before vesting ends, and then has 1 - k
                for gm in GAMMA:
                    if gm and ((v.min() <= 0) or (p and k >= 1)):
                        ce = 0.0 if gm >= 1 else certainty(v, gm)
                    elif gm == 0:
                        ce = (1 - p) * float(v.mean()) + p * (1 - k)
                    else:
                        ce = float(((1 - p) * np.mean(v ** (1 - gm)) + p * (1 - k) ** (1 - gm)) ** (1 / (1 - gm)))
                    row[f'v_y{y}_h{h}_g{gm}_{need}'] = round(ce, 4)
            row[f'vbill_y{y}_h{h}_g2'] = round(certainty((1.0 + prem) * v, 2), 4)      # the unit used to pay a bill, at the premium
    return row


def work(item):
    i, row, series, err = WORK(item)
    if row is not None and not err:
        import numpy as np
        raw = E.ENV['got']['raw']
        f = raw.r['fund']
        price = np.asarray(f['units_price'], float)
        g = np.asarray(raw.g, float)
        assert g.shape[1] == price.shape[1] and len(g) >= len(price), (g.shape, price.shape)
        row.update(values(price, np.asarray(f['units_no_price'], bool), g, item[1]['new']))
    return i, row, series, err


E.work = work
E.OWN.update({f'{k}_y{y}_h{h}{t}': ('float64', 'chart', 'ratio' if k != 'vpaths' else 'share of paths', 'holder value of a unit against cash (514c)')
              for y in ISSUE for h in HELD for k, tails in (('v', [f'_g{g}_{n}' for g in GAMMA for n in NEED]), ('vbill', ['_g2']), ('vpaths', [''])) for t in tails})

if __name__ == '__main__':
    C.M.selftest()
    a = E.args_parser().parse_args()
    got = cells()
    assert len({c['cell'] for c in got}) == len(got) == 2 * len(LEVERS) * len(TAKEUP)
    E.main('514c', got, a, lambda j: 870.0)
