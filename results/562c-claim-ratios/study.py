"""562c S2. Run from the repo root:
python -I results/562c-claim-ratios/study.py --job J --out DIR [--workers N] [--smoke]
J 0..7: one asset type x rate rule (best cheat chosen on one set of paths, everything scored on 543c's set, then the variants). J 8: the checks, the hand cases and the matched paths."""
import argparse
import csv
import sys
from multiprocessing import get_context
from pathlib import Path

import numpy as np

HERE = Path(__file__).parent
sys.path.insert(0, str(HERE))
import sim as S                                                        # noqa: E402
import checks                                                          # noqa: E402
E, K = S.E, S.K

KINDS = list(E.SIGMA)
RULES = ('area', 'end-point')
GRID = (0.25, 0.5, 0.67, 0.8, 0.9, 1.0, 1.1, 1.25, 1.5, 2.0, 3.0, 4.0)
CLAIMS = tuple(round(0.7 + 0.05 * i, 2) for i in range(15))
CHUNK = 20


def band_strategies():
    out = []
    for k in (1, 5, 0):
        for kind, label in ((S.NONE, 'none'), (S.RANDOM, 'random'), (S.LEAN, 'lean')):
            out += [S.strategy(f'band {label} c={c} k={k}', e=c, k=k, kind=kind) for c in CLAIMS]
    return out


def rhythm_strategies():
    """Rhythms 2 and 10, beside the band's 1, 5 and once."""
    out = [S.strategy(f'band none c={c} k={k}', e=c, k=k) for k in (2, 10) for c in (0.7, 0.85, 1.0, 1.15, 1.4)]
    return out + [S.strategy(f'band {label} c=1.0 k={k}', e=1.0, k=k, kind=kind) for k in (2, 10) for kind, label in ((S.RANDOM, 'random'), (S.LEAN, 'lean'))]


def grid_strategies():
    out = [S.strategy(f'ratio e={a} l={b} k={k}', e=a, l=b, k=k) for k in (1, 5) for a in GRID for b in GRID]
    return out + [S.strategy(f'hold e={a}', e=a, k=0) for a in GRID]


def other_strategies():
    out = []
    for trig in (0.0, 0.1, 0.25):
        for any_fall in (False, True):
            out += [S.strategy(f'helps fall={trig} {"any" if any_fall else "refund"} e={a}', e=a, l=1.0, mode=S.HELPS, k=1, trig=trig, any_fall=any_fall) for a in (1.0, 2.0)]
    for trig in (0, 5, 10):
        label = 'fall' if trig == 0 else f'age{trig}'
        out.append(S.strategy(f'high-low {label} e=1.0 l=1.0', mode=S.HTL, trig=trig))
        out += [S.strategy(f'high-low {label} e={a} l={b}', e=a, l=b, mode=S.HTL, trig=trig) for a in (1.25, 1.5, 2.0, 3.0, 4.0) for b in (0.5, 1.0)]
    return out + [S.strategy(f'last-word k={k}', e=1.0, l=0.5, k=k, mode=S.LASTWORD) for k in (1, 5, 0)]


def gift_strategies():
    return [S.strategy(f'low-gift honest k={k}', k=k, gift=0.5) for k in (1, 5, 0)] + [S.strategy('low-gift hold e=2.0', e=2.0, k=0, gift=0.5)]


def nine():
    return [S.strategy(f'ratio e={a} l={b} k={k}', e=a, l=b, k=k) for k in (1, 5) for a in (0.5, 1.0, 2.0) for b in (0.5, 1.0, 2.0)] + [S.strategy(f'hold e={a}', e=a, k=0) for a in (0.5, 1.0, 2.0)]


death = lambda **kw: dict(end='death', **kw)
gift = lambda year, **kw: dict(end='gift', end_year=year, **kw)
# The author's ruling after S3: a new figure is looked at as one 1 year old; swept around it (age 0 is the model as it stands).
HEADLINE = dict(new_age=1)
SWEEP = {f'rate {r:g}% age {a:g}': dict(hazard=r / 100, new_age=a) for r in (1, 5) for a in (0, 2)}
VARIANTS = {
    'central': {}, 'new figure age 0': dict(new_age=0), 'new figure age 0.5': dict(new_age=0.5), 'new figure age 2': dict(new_age=2), **SWEEP,
    'rate 0.5%': dict(hazard=0.005), 'rate 10%': dict(hazard=0.10), 'rate 1%': dict(hazard=0.01), 'rate 5%': dict(hazard=0.05), 'rho 0': dict(rho=0.0), 'rho 0.6': dict(rho=0.6), 'body errors for life': dict(life=True),
    'new figure looked at': dict(look_new=True), 'keeps misstating': dict(persist=True), 'spread half': dict(spread='half'),
    'size 100': dict(size=100.0), 'size 1000': dict(size=1000.0), 'window 5': dict(window=5), 'unit price 543c': dict(unit_price='asset'), 'hand paths': dict(paths='hand'),
    'death30 Q0': death(), 'death30 Q10': death(Q=10.0), 'death30 Q100': death(Q=100.0), 'death30 Q0 scrutiny': death(scrutiny=True),
    'gift30 Q0': gift(30), 'gift30 Q10': gift(30, Q=10.0), 'gift30 Q100': gift(30, Q=100.0),
    'death20 Q0 sale': death(end_year=20), 'death20 Q0 held': death(end_year=20, heir_sells=False), 'gift20 Q0': gift(20),
    'gift10 Q0': gift(10), 'gift10 Q10': gift(10, Q=10.0), 'gift10 Q100': gift(10, Q=100.0),
}


def scenario(kind, rule, over):
    p = {**S.DEFAULT, **HEADLINE, 'rule': rule, 'sigma': E.SIGMA[kind][1], **{k: v for k, v in over.items() if k != 'paths'}}
    if p['spread'] == 'half':
        p['spread'] = p['sigma'] / 2
    return p


def paths_and_draws(p, which, npaths, reps):
    """'score': 543c's paths and draws. 'choose': a second set, which only picks the best cheat. 'hand': the six hand paths."""
    if which == 'hand':
        V = E.paths_of('hand', 0)
        return V, S.draws(p, V.shape[1], reps * 50)
    if which == 'choose':
        g = E.rt.ar1_paths(np.random.default_rng(np.random.SeedSequence([E.rt.SEED, 562, 2])), *E.SIM, E.T, npaths)
        return np.vstack([np.ones(npaths), np.cumprod(1 + g, axis=0)]), S.draws({**p, 'seed': (E.rt.SEED, 562, 1)}, npaths, reps)
    V = E.paths_of('simulated', npaths)
    return V, S.draws(p, npaths, reps)


def chunk(job):
    p, which, npaths, reps, strats = job
    V, d = paths_and_draws(p, which, npaths, reps)
    money, count = S.simulate(strats, V, d, p)
    out = []
    for i in range(len(strats)):
        m = {k: v[:, i] for k, v in money.items()}
        tot = lambda n: m[n] + m[n + '_2']
        H = tot('tax') - tot('refunds') + tot('fee_owner')
        St = tot('tax') - tot('refunds') - tot('fee_state')
        H2 = m['tax_2'] - m['refunds_2'] + m['fee_owner_2']            # the recipient or heir
        rec = dict(H=H.astype(np.float64), S=St, H2=H2, charge={c: tot(f'charge_{c}')[0] for c in ('yearly', 'total', 'half')})
        rec.update({k: (v[i] if v.ndim == 1 else v[i].copy()) for k, v in count.items()})
        rec['H_all'] = H.astype(np.float32)
        rec['lines'] = V.shape[1] * d['look_u'].shape[2]
        out.append(rec)
    return out


def run_set(pool, p, which, npaths, reps, strats):
    jobs = [(p, which, npaths, reps, strats[i:i + CHUNK]) for i in range(0, len(strats), CHUNK)]
    return [r for part in pool.map(chunk, jobs) for r in part]


def baseline(s, by_key):
    """The honest holder of the same kind: same rhythm, adaptive rule and ending, truthful figures."""
    mode = S.FIXED if s['mode'] == S.LASTWORD else s['mode']
    return by_key[mode, s['k'], s['trig'], s['any']]


def f4(x):
    return '' if x is None else f'{x:.4g}'


def rows(variant, kind, rule, strats, res, size):
    by_key = {(s['mode'], s['k'], s['trig'], s['any']): r for s, r in zip(strats, res) if s['e'] == 1 and s['l'] == 1 and s['kind'] == S.NONE and s['gift'] == 1}
    hold = by_key[S.FIXED, 0, 0.0, False]
    out = []
    for s, r in zip(strats, res):
        b = baseline(s, by_key)
        row = dict(variant=variant, type=kind, rule=rule, strategy=s['name'], e=s['e'], l=s['l'], k=s['k'], spread=('none', 'random', 'lean')[s['kind']],
                   auction_ever=f4(r['ever'] / r['lines']), unpaid_mean=f4(r['unpaid'] / r['lines']), unpaid_share=f4(r['short'] / r['lines']), end_wealth=f4(r['wealth'].mean()))
        for j, rate in enumerate(('474', '175', '0')):
            for who, key, sign in (('h', 'H', -1.0), ('s', 'S', 1.0)):
                diff = sign * (r[key][j] - b[key][j])                   # positive: better for the side named
                per_path = diff.mean(axis=-1)
                base = b[key][j].mean()
                row[f'{who}{rate}_honest'] = f4(base)
                row[f'{who}{rate}_mean'] = f4(diff.mean())
                row[f'{who}{rate}_share'] = f4(diff.mean() / base if base > 0.001 * size else None)
                row[f'{who}{rate}_p50'], row[f'{who}{rate}_p5'], row[f'{who}{rate}_p95'] = (f4(v) for v in np.quantile(diff, (0.5, 0.05, 0.95)))
                row[f'{who}{rate}_paths'] = f4((per_path > 1e-9).mean() if who == 'h' else (per_path < -1e-9).mean())      # holder gains / state loses
        for c in ('yearly', 'total', 'half'):
            row[f'h474_charge_{c}'] = f4((b['H'][0] + b['charge'][c] - r['H'][0] - r['charge'][c]).mean())
        row['h474_recipient'] = f4((b['H2'][0] - r['H2'][0]).mean())
        row['h474_vs_hold'] = f4((hold['H'][0] - r['H'][0]).mean())
        out.append(row)
    return out


def redeclare_rows(variant, kind, rule, strats, res, V):
    """Not redeclaring (declares once) against redeclaring every k years, at the same ratio and spread, line by line.
    Every difference is once minus redeclaring: tax above zero, not redeclaring pays more; wealth above zero, it ends richer."""
    plain = lambda s: s['mode'] == S.FIXED and s['e'] == s['l'] and s['gift'] == 1 and s['sched'] is None
    once = {(s['e'], s['kind']): r for s, r in zip(strats, res) if plain(s) and s['k'] == 0}
    end = V[-1]
    third = np.argsort(np.argsort(end)) * 3 // len(end)                # paths by closing value: low, middle, high
    out = []
    for s, r in zip(strats, res):
        if not (plain(s) and s['k'] > 0 and (s['e'], s['kind']) in once):
            continue
        o = once[s['e'], s['kind']]
        row = dict(variant=variant, type=kind, rule=rule, e=s['e'], k=s['k'], spread=('none', 'random', 'lean')[s['kind']])
        for name, a, b in (('tax0', o['H_all'][2], r['H_all'][2]), ('tax474', o['H_all'][0], r['H_all'][0]), ('tax175', o['H_all'][1], r['H_all'][1]), ('wealth', o['wealth'], r['wealth'])):
            diff = a.astype(np.float64) - b
            row[f'{name}_redeclaring'], row[f'{name}_once'] = f4(b.mean()), f4(a.mean())
            row[f'{name}_diff'] = f4(diff.mean())
            row[f'{name}_p50'], row[f'{name}_p5'], row[f'{name}_p95'] = (f4(v) for v in np.quantile(diff, (0.5, 0.05, 0.95)))
            row[f'{name}_paths_higher'], row[f'{name}_paths_lower'] = f4((diff > 1e-4).mean()), f4((diff < -1e-4).mean())
            for i, label in enumerate(('low', 'mid', 'high')):
                row[f'{name}_{label}'] = f4(diff[third == i].mean()) if (third == i).any() else ''
        out.append(row)
    return out


def catch_rows(kind, rule, strats, res):
    out = []
    for s, r in zip(strats, res):
        n, first = r['lines'], r['first']
        cum = np.cumsum(first) / n
        caught = first.sum()
        d, h = r['decl'], r['hit_decl']
        out.append(dict(type=kind, rule=rule, strategy=s['name'], entry_flag=f4(r['entry_flag'] / n), looks=f4(r['looks'] / n), flags=f4(r['flags'] / n), auctions=f4((r['calls']) / n),
                        auction_entry_figure=f4(h[0] / d[0] if d[0] else None), auction_later_declared_figure=f4(h[1:].sum() / d[1:].sum() if d[1:].sum() else None),
                        by1=f4(cum[1]), by5=f4(cum[5]), by10=f4(cum[10]), by20=f4(cum[20]), by30=f4(cum[-1]),
                        mean_year_if_caught=f4(float(first @ np.arange(len(first))) / caught if caught else None), never=f4(1 - cum[-1])))
    return out


def hand_rows(kind, rule, strats, res):
    names = list(E.S1.PATHS)
    by_key = {(s['mode'], s['k'], s['trig'], s['any']): r for s, r in zip(strats, res) if s['e'] == 1 and s['l'] == 1 and s['kind'] == S.NONE and s['gift'] == 1}
    out = []
    for s, r in zip(strats, res):
        b = baseline(s, by_key)
        for i, name in enumerate(names):
            out.append(dict(type=kind, rule=rule, path=name, strategy=s['name'], h_honest=f4(b['H'][0][i].mean()), h_gain=f4((b['H'][0][i] - r['H'][0][i]).mean()),
                            s_honest=f4(b['S'][0][i].mean()), s_diff=f4((r['S'][0][i] - b['S'][0][i]).mean()), tax0=f4(r['H_all'][2][i].mean()), wealth=f4(r['wealth'][i].mean())))
    return out


def write(path, data):
    with open(path, 'w', newline='') as f:
        w = csv.DictWriter(f, fieldnames=list(data[0]), lineterminator='\n')
        w.writeheader()
        w.writerows(data)


def study(kind, rule, out, pool, smoke):
    npaths, reps = (20, 1) if smoke else (1000, 4)
    band, grid, other = band_strategies(), grid_strategies(), other_strategies()
    if smoke:
        grid = nine()
        band = [s for s in band if s['e'] in (0.9, 1.0, 1.4)]
    # choose the best cheat: deliberate strategies only, highest mean holder gain at 4.74% on the second set
    p = scenario(kind, rule, {})
    pick = grid + other
    res = run_set(pool, p, 'choose', npaths, reps, pick)
    chosen = rows('choose', kind, rule, pick, res, p['size'])
    ok = [i for i in range(len(pick)) if float(chosen[i]['unpaid_share']) <= 0.001]      # not a "gain" made of tax the kernel could not collect
    best = max(ok, key=lambda i: float(chosen[i]['h474_mean']))
    best_name, best_strategy = pick[best]['name'], pick[best]
    print(f'best on the choosing set: {best_name} {chosen[best]["h474_mean"]}', flush=True)
    write(out / 'choose.csv', sorted(chosen, key=lambda r: -float(r['h474_mean']))[:15])
    del res
    allrows, hand, again = [], [], []
    variants = {k: v for k, v in VARIANTS.items() if not smoke or k in ('central', 'rate 1% age 0', 'window 5', 'hand paths', 'death30 Q10', 'death30 Q0 scrutiny', 'gift10 Q0', 'death20 Q0 held')}
    for name, over in variants.items():
        p = scenario(kind, rule, over)
        strats = band + rhythm_strategies() + other
        full = nine() + ([best_strategy] if best_name not in {s['name'] for s in nine()} else [])
        strats = strats + (grid if name == 'central' else [s for s in full if s['name'] not in {x['name'] for x in strats}])
        if p['end'] == 'gift':
            strats = strats + gift_strategies()
        res = run_set(pool, p, 'hand' if over.get('paths') == 'hand' else 'score', npaths, reps, strats)
        if over.get('paths') == 'hand':
            hand = hand_rows(kind, rule, strats, res)
        else:
            got = rows(name, kind, rule, strats, res, p['size'])
            for r in got:
                r['best_cheat'] = int(r['strategy'] == best_name)
            allrows += got
            again += redeclare_rows(name, kind, rule, strats, res, paths_and_draws(p, 'score', npaths, reps)[0])
        if name == 'central':
            write(out / 'catch.csv', catch_rows(kind, rule, strats, res))
        print(name, len(strats), flush=True)
    write(out / 'cells.csv', allrows)
    write(out / 'handpaths.csv', hand)
    write(out / 'redeclare.csv', again)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--job', type=int, required=True)
    ap.add_argument('--out', required=True)
    ap.add_argument('--workers', type=int, default=1)
    ap.add_argument('--smoke', action='store_true')
    a = ap.parse_args()
    out = Path(a.out)
    out.mkdir(parents=True, exist_ok=True)
    checks.quick()
    if a.job == 8:
        checks.full(out, a.smoke)
        return
    kind, rule = KINDS[a.job // 2], RULES[a.job % 2]
    with get_context('spawn').Pool(a.workers) as pool:
        study(kind, rule, out, pool, a.smoke)


if __name__ == '__main__':
    main()
