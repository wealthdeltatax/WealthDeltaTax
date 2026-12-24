"""410c tables from the study's cells.jsonl, checks.json and meta.json. Every size is assumed, none is estimated. Breach = a political failure (replaced revenue L could not meet) or a fund failure (unpaid refund or cost) in the path."""
import sys, json, math
from collections import defaultdict

d = sys.argv[1] if len(sys.argv) > 1 else 'out'
sys.path.insert(0, 'results/311c-effects-stage-one')
import be

recs = [json.loads(l) for l in open(f'{d}/cells.jsonl')]
meta, chk = (json.load(open(f'{d}/{f}.json')) for f in ('meta', 'checks'))
assert not any('error' in r for r in recs), 'a cell failed'
grp = defaultdict(list)
for r in recs:
    c = r['cell']
    grp[(c['sit'], c['grp'], c['ch'], c['R'], c['N'], c['council'], c['adm'], c['q'], c['how'], c['lines'], c['rsize'], tuple(sorted(c['eff'].items())))].append(r)
S = len(meta['seeds'])
assert all(len(v) == S for v in grp.values()), 'a cell is not pooled over every seed'
col = lambda rs, k: [x for r in rs for x in r[k]]


def med(v):
    v = sorted(math.inf if z is None else z for z in v)
    m = v[len(v) // 2] if len(v) % 2 else (v[len(v) // 2 - 1] + v[len(v) // 2]) / 2
    return 'never' if math.isinf(m) else f'{m:g}'


def st(rs):
    n = len(col(rs, 'y6'))
    pol, fund = (sum(1 for z in col(rs, k) if z) / n for k in ('pol_years', 'insolvent'))
    both = sum(1 for a, b in zip(col(rs, 'pol_years'), col(rs, 'insolvent')) if a or b) / n
    pay = sorted(x for x in col(rs, 'payers100') if x is not None)
    p90 = be.pct_years(col(rs, 'y6'), 0.9)
    return dict(six=f"{med(col(rs, 'y6'))} / {'never' if math.isinf(p90) else f'{p90:g}'}", nine=100 * be.share_never(col(rs, 'y9')), pol=100 * pol, fund=100 * fund, breach=100 * both, pay=pay[len(pay) // 2] if pay else float('nan'), n100=(lambda v: v[len(v) // 2] if v else float('nan'))(sorted(x for x in col(rs, 'pay_n100') if x is not None)), y9=med(col(rs, 'y9')))


HEAD = '| six median / P90 | nine never | political failure | fund failure | any breach | nine median | payers yr 100 / yr 1 (median) | payers yr 100 (median, model count) |'
row = lambda s: f"| {s['six']} | {s['nine']:.1f}% | {s['pol']:.1f}% | {s['fund']:.1f}% | {s['breach']:.1f}% | {s['y9']} | {s['pay']:.2f} | {s['n100']:,.0f} |"
get = lambda sit, g, ch='single', R=0, N=20, co='un', adm=0.0, q=0, how='moved', lines='persons', rsize=False, eff=(): grp.get((sit, g, ch, R, N, co, adm, q, how, lines, rsize, tuple(sorted(dict(eff).items()))))
L = [f"# 410c: required taxes that fall as a share of GDP\n\nrun commit {meta['commit']}, brief 410c, {meta['paths']} paths x {S} seeds (pooled, {S * meta['paths']} paths a cell), {meta['horizon']} years. **Every size is an assumed effect; none is estimated.** R is a percent of the required tax D; N years ramp, then held. "
     f"Channel weights c: single (interest or health, one run) 1, pensions and NI {meta['channels']['pension']:.3f} (NI counted once), all three {meta['channels']['all']:.3f}.", '', '## 0. Checks', '', '| situation | every 311c lever at 0 | R 0, adm 0, paydown 0 equal the base | R 10 changes M1d | paydown 0.25 changes the fund | base reproduces 268c |', '|---|---|---|---|---|---|']
for s in ('a', 'b'):
    c = chk[s]
    L.append(f"| {s} | {c['zero_differences']} | {c['neutral_differences']} differences | {c['r10_differs']} | {c['paydown_differs']} | {c['same_as_268c']} |")
stop = {}
for sit in ('a', 'b'):
    b = get(sit, 'base')
    if not b:
        continue
    L += ['', f'## 1. Situation {sit}: R by channel and N (unreactive council, constant levy)', '', '| channel | R % | N ' + HEAD, '|---|---|---|' + '---|' * 8, f'| base | 0 | - {row(st(b))}']
    for ch in ('single', 'pension', 'all'):
        for R in (1, 2, 5, 10):
            for N in (10, 20, 30):
                rs = get(sit, 'pension' if ch == 'pension' else 'main', ch, R, N)
                if rs:
                    L.append(f'| {ch} | {R} | {N} {row(st(rs))}')
    for ch in ('single', 'all'):
        pts = [(R, st(get(sit, 'main', ch, R, 20))) for R in (1, 2, 5, 10) if get(sit, 'main', ch, R, 20)]
        hit = [R for R, s in pts if s['nine'] <= 1.0]
        stop[(sit, ch)] = f'nine never at most 1% from R {hit[0]}' if hit else ('already at most 1% at base' if st(b)['nine'] <= 1.0 else 'not reached in range (R 10 at N 20)')
    L += ['', f'## 2. Situation {sit}: the other arms (unreactive council, N 20 where a ramp applies)', '', '| arm | setting ' + HEAD, '|---|---|' + '---|' * 8]
    for a in (0.5, 1.0):
        rs = get(sit, 'admin', adm=a / 100)
        L += [f'| administration | D lower by {a}% every year {row(st(rs))}'] if rs else []
    for how in ('moved', 'held'):
        for q in (0.1, 0.25, 0.5):
            rs = get(sit, 'endog', q=q, how=how)
            if rs:
                ds = sum(r.get('interest_saved_mean_gdp_pct', 0) for r in rs) / len(rs)
                L.append(f'| endogenous interest, {how} | paydown share {q} (interest saved {ds:.2f}% of GDP a year on average) {row(st(rs))}')
    for R in (0, 5):
        rs = get(sit, 'lines', R=R, lines='cohort')
        L += [f'| line_growth cohort | R {R}% (single) {row(st(rs))}'] if rs else []
    for v in (0.34, 0.4, 0.45):
        rs = get(sit, 'capshare', eff={'effect_productivity_pct': 5, 'effect_capital_share': v})
        L += [f'| E3 productivity 5% | capital share {v} {row(st(rs))}'] if rs else []
    for R in (0, 2, 5, 10):
        rs = get(sit, 'retsize', R=R, rsize=True)
        L += [f'| size-dependent return (401c: M 2 x GDP, floor 1%, q 1) | R {R}% (single) {row(st(rs))}'] if rs else []
    L += ['', f'## 3. Situation {sit}: the proactive council (364c control, 5 levels, lag 1; N 20)', '', '| channel | R % ' + HEAD, '|---|---|' + '---|' * 8]
    for ch in ('single', 'all'):
        for R in (0, 1, 2, 5, 10):
            rs = get(sit, 'proactive', ch, R, 20, 'pro')
            if rs and not (R == 0 and ch == 'all'):
                L.append(f'| {ch} | {R} {row(st(rs))}')
L += ['', '## 4. Where a channel stops mattering (unreactive, N 20)', '', '| situation | single channel | all three |', '|---|---|---|'] + [f"| {s} | {stop.get((s, 'single'), '-')} | {stop.get((s, 'all'), '-')} |" for s in ('a', 'b')]
L += ['', 'Predictions P1 to P13 are scored against these tables in `report.md`. Not a forecast.']
open(f'{d}/tables.md', 'w').write('\n'.join(L) + '\n')
print('\n'.join(L))
