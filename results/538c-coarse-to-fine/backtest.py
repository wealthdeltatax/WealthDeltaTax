"""538c S1: seed spread, and the backtest of coarse-to-fine rules on 488c's and 489c's rows. ANALYSIS ONLY: reads two committed csv files, runs no model, writes tables.md beside itself.
Screen: every cell on one seed of 1,000 paths. Refine: the cells a rule picks get 488c's other two seeds. A cell not picked keeps its screen value. Each of the three seeds is tried as the screen seed.
  python -I results/538c-coarse-to-fine/backtest.py"""
import csv
import statistics
from pathlib import Path

HERE = Path(__file__).parent
SEEDS = (20261118, 20261125, 20261201)                                              # 484c engine SEEDS
REC = 'fast-T2-band40-80'
POLICIES = ('fast-T2', REC, 'light75-T2')
CENTRAL = ('W0-a-r4.74-l1', 'W0-b-r4.74-l1')
TIER2, TIER1, SHORT = 'tier2_paths_pct', 'tier1_paths_pct', 'shortfall_paths_pct_gt_0p5'
UNFIN, P50, P90, FUND = 'unfinished_paths_pct', 'retired_year_p50', 'retired_year_p90', 'fund_pct_gdp_p50_y100'
ORDER = (TIER2, TIER1, SHORT)                                                       # 489c's worst order
# column: (label, pooled by, worst is the highest)
COLS = {TIER2: ('tier 2, % of paths', 'mean', True), TIER1: ('tier 1, %', 'mean', True), SHORT: ('short >0.5% GDP, %', 'mean', True), UNFIN: ('unfinished, %', 'mean', True),
        P50: ('retired P50, year', 'median', True), P90: ('retired P90, year', 'median', True), FUND: ('fund y100 P50, % GDP (smallest)', 'median', False)}
# The options put to the author. `margin`: a cell is refined while its value is within this much of a reported worst (None: no such step; a column not named: 0). Repeated until no new cell comes within it.
OPTIONS = {
    'A conclusions': None,
    'B chase the worst': {},
    'C frontier exact': {SHORT: 1.5},
}
# Fixed thresholds, tried for comparison: refine a cell above any of them, or among the `top` worst of a column, or the `tail` worst of a policy by ORDER.
FIXED = {
    'any rare outcome': dict(short=0.0, unfin=None, top=3, tail=10),
    'short 1%, unfinished 5%': dict(short=1.0, unfin=5.0, top=3, tail=10),
    'short 2%, unfinished 10%': dict(short=2.0, unfin=10.0, top=1, tail=8),
}


def read(path):
    """{(policy, scenario): {seed: {column: value}}} and {(policy, scenario): situation}."""
    cells, sit = {}, {}
    with open(path) as fh:
        for r in csv.DictReader(fh):
            k = tuple(r['cell'].split('|'))
            cells.setdefault(k, {})[int(r['seed'])] = {c: float(r[c]) for c in COLS}
            sit[k] = r['sit']
    return cells, sit


def pool(by_seed, seeds):
    """A share is the mean over seeds (pooled paths), a year or a level the median (488c tables.py)."""
    return {c: (statistics.mean if how == 'mean' else statistics.median)([by_seed[s][c] for s in seeds]) for c, (_, how, _) in COLS.items()}


def order_key(v):
    return tuple(v[c] for c in ORDER)


def worst(vals, sit, p, a, c):
    v = [vals[k][c] for k in vals if k[0] == p and sit[k] == a]
    return max(v) if COLS[c][2] else min(v)


def refine(cells, sit, seed, margin):
    """Margin options. Round 0 refines the centrals (and, unless `margin` is None, every cell with a tier 2 path); each later round the cells still within the margin of a worst. Returns (values, refined, rounds)."""
    got = {k: by[seed] for k, by in cells.items()}
    new = {k for k in cells if k[1] in CENTRAL or (margin is not None and got[k][TIER2] > 0)}
    picked, rounds = set(), 0
    while new:
        picked |= new
        rounds += 1
        got.update({k: pool(cells[k], SEEDS) for k in new})
        new = set()
        if margin is None:
            break
        for p in POLICIES:
            for a in 'ab':
                for c, (_, _, high) in COLS.items():
                    w = worst(got, sit, p, a, c)
                    if w == 0 and c in (TIER2, SHORT, UNFIN):                       # a column of zeros has no worst cell
                        continue
                    m = margin.get(c, 0.0)
                    new |= {k for k in cells if k not in picked and k[0] == p and sit[k] == a and (got[k][c] >= w - m if high else got[k][c] <= w + m)}
    return got, picked, rounds


def refine_fixed(cells, sit, seed, rule):
    """Fixed-threshold rules: one round, chosen from the screen values alone."""
    screen = {k: by[seed] for k, by in cells.items()}
    picked = {k for k in cells if k[1] in CENTRAL or screen[k][TIER2] > 0 or (screen[k][SHORT] > 0 and screen[k][SHORT] >= rule['short']) or (rule['unfin'] is not None and screen[k][UNFIN] >= rule['unfin'])}
    for p in POLICIES:
        mine = [k for k in cells if k[0] == p]
        picked |= set(sorted(mine, key=lambda k: order_key(screen[k]), reverse=True)[:rule['tail']])
        for a in 'ab':
            for c, (_, _, high) in COLS.items():
                here = [k for k in mine if sit[k] == a]
                edge = sorted((screen[k][c] for k in here), reverse=high)[rule['top'] - 1]
                if edge != 0:
                    picked |= {k for k in here if (screen[k][c] >= edge if high else screen[k][c] <= edge)}
    return {k: pool(cells[k], SEEDS) if k in picked else screen[k] for k in cells}, picked, 1


def five(vals):
    return set(sorted((k for k in vals if k[0] == REC), key=lambda k: order_key(vals[k]), reverse=True)[:5])


def most_short(vals):
    top = max(vals[k][SHORT] for k in vals if k[0] == REC)
    return {k for k in vals if k[0] == REC and vals[k][SHORT] == top}


def ranking(vals, sit):
    """{(situation, column, policy pair): sign} of the policies' worst values: the frontier's order."""
    sign = lambda x: (x > 1e-9) - (x < -1e-9)
    return {(a, c, p, q): sign(worst(vals, sit, p, a, c) - worst(vals, sit, q, a, c)) for a in 'ab' for c in COLS for i, p in enumerate(POLICIES) for q in POLICIES[i + 1:]}


def claims(vals):
    """488c's statements about the policies, each as the number of scenarios where it fails."""
    scen = sorted({k[1] for k in vals})
    d = lambda s, c: vals[REC, s][c] - vals['fast-T2', s][c]
    return {'band short share above Fast': sum(d(s, SHORT) > 1e-9 for s in scen), 'band retired P50 over 1 year from Fast': sum(abs(d(s, P50)) > 1 for s in scen),
            'band unfinished over 0.1 point from Fast': sum(abs(d(s, UNFIN)) > 0.1 + 1e-9 for s in scen),
            'Light-75 not slower than band': sum(vals['light75-T2', s][P50] <= vals[REC, s][P50] for s in scen),
            'Light-75 has tier 2 paths': sum(vals['light75-T2', s][TIER2] > 0 for s in scen)}


def measure(cells, sit, got, picked, rounds):
    full = {k: pool(by, SEEDS) for k, by in cells.items()}
    diff = {c: [abs(worst(got, sit, p, a, c) - worst(full, sit, p, a, c)) for p in POLICIES for a in 'ab'] for c in COLS}
    rest = [k for k in cells if k not in picked]
    r0, r1 = ranking(full, sit), ranking(got, sit)
    return dict(picked=len(picked), runs=len(cells) + 2 * len(picked), rounds=rounds, err={c: max(v) for c, v in diff.items()}, wrong={c: sum(e > 1e-9 for e in v) for c, v in diff.items()},
                five=len(five(got) & five(full)), short=bool(most_short(got) & most_short(full)), rank=sum(r0[x] != r1[x] for x in r0), pairs=len(r0),
                claims={n: v - claims(full)[n] for n, v in claims(got).items()}, t2=sum(full[k][TIER2] > 0 for k in rest),
                cell={c: max((abs(got[k][c] - full[k][c]) for k in rest), default=0.0) for c in COLS})


def paired(cells):
    """The difference of two policies on the same scenario and seed, and its spread over the three seeds, over the 37 scenarios."""
    out = []
    for p in (q for q in POLICIES if q != REC):
        for c in (SHORT, UNFIN, P50, FUND):
            size, spread = [], []
            for s in sorted({k[1] for k in cells}):
                d = [cells[p, s][x][c] - cells[REC, s][x][c] for x in SEEDS]
                size.append(abs(statistics.mean(d)))
                spread.append(max(d) - min(d))
            out.append([f'{p} less {REC}', COLS[c][0], f'{statistics.median(size):g}', f'{statistics.median(spread):g}', f'{sorted(spread)[int(.9 * len(spread))]:g}', f'{max(spread):g}'])
    return out


def table(head, lines):
    return ['| ' + ' | '.join(head) + ' |', '|' + '---|' * len(head)] + ['| ' + ' | '.join(str(x) for x in ln) + ' |' for ln in lines] + ['']


def span(v, f='g'):
    return format(min(v), f) if min(v) == max(v) else f'{min(v):{f}} to {max(v):{f}}'


def main():
    cells, sit = read(HERE.parent / '488c-confirmation' / 'rows.csv')
    tails, _ = read(HERE.parent / '489c-tails' / 'rows.csv')
    assert len(cells) == 111 and all(sorted(v) == list(SEEDS) for v in cells.values())
    out = ['# 538c S1 tables', '', "From 488c's and 489c's rows (no model run). Written by `backtest.py`. Model results under named scenarios, not forecasts.", '']

    out += ["## Seed spread: highest less lowest of the three seeds of 1,000 paths, over 488c's 111 cells", '']
    lines = []
    for c, (label, _, _) in COLS.items():
        sp = sorted(max(v[c] for v in by.values()) - min(v[c] for v in by.values()) for by in cells.values())
        lines.append([label, f'{statistics.median(sp):g}', f'{sp[int(.9 * len(sp))]:g}', f'{sp[-1]:g}', f'{sum(any(v[c] > 0 for v in by.values()) for by in cells.values())} of {len(cells)}'])
    out += table(['column', 'median', 'P90', 'largest', 'cells above zero'], lines)
    out += ['## Policy differences on the same scenario and seed', ''] + table(['pair', 'column', 'median size', 'spread over seeds: median', 'P90', 'largest'], paired(cells))

    res = {n: [measure(cells, sit, *refine(cells, sit, s, m)) for s in SEEDS] for n, m in OPTIONS.items()}
    res.update({n: [measure(cells, sit, *refine_fixed(cells, sit, s, r)) for s in SEEDS] for n, r in FIXED.items()})
    names = list(res)
    out += ['## Backtest on 488c: cost and misses (range over the three screen seeds)', '', 'Full run: 333 cell-seeds. Screen: 111. Each refined cell adds 2.', '']
    out += table(['rule', 'cells refined', 'cell-seeds', 'of full %', 'rounds', 'worst five found', 'most-short scenario found', 'policy order pairs changed', 'unrefined cells with tier 2'],
                 [[n, span([x['picked'] for x in v]), span([x['runs'] for x in v]), span([100 * x['runs'] / 333 for x in v], '.0f'), span([x['rounds'] for x in v]), span([x['five'] for x in v]) + ' of 5',
                   f'{sum(x["short"] for x in v)} of 3 seeds', span([x['rank'] for x in v]) + f' of {v[0]["pairs"]}', span([x['t2'] for x in v])] for n, v in res.items()])
    out += ['### The frontier (worst over scenarios, 3 policies x 2 situations = 6 values a column): largest error (how many of the 6 differ), worst screen seed', '']
    out += table(['column'] + names, [[COLS[c][0]] + [f'{max(x["err"][c] for x in res[n]):.3g} ({max(x["wrong"][c] for x in res[n])})' for n in names] for c in COLS])
    out += ['### Largest error of any one unrefined cell, worst screen seed', '']
    out += table(['column'] + names, [[COLS[c][0]] + [f'{max(x["cell"][c] for x in res[n]):.3g}' for n in names] for c in COLS])
    full = {k: pool(by, SEEDS) for k, by in cells.items()}
    out += ["### 488c's policy statements: scenarios where the statement fails, extra against the full run (worst screen seed)", '']
    out += table(['statement', 'full run'] + names, [[s, claims(full)[s]] + [f'{max((x["claims"][s] for x in res[n]), key=abs):+d}' for n in names] for s in claims(full)])

    out += ['## 489c: what stopping at three seeds would have missed (6 scenarios, paths with the event)', '']
    lines = []
    for k in sorted(tails):
        by = tails[k]
        for c, label in ((TIER2, 'tier 2'), (SHORT, 'short >0.5%')):
            n3, n10 = (round(sum(by[s][c] for s in ss) * 10) for ss in (SEEDS, sorted(by)))
            lines.append([k[1], label, f'{n3} of 3,000', f'{n10} of 10,000', ' '.join(str(round(by[s][c] * 10)) for s in sorted(by))])
    out += table(['scenario', 'event', 'three seeds', 'ten seeds', 'by seed'], lines)
    (HERE / 'tables.md').write_text('\n'.join(out))
    print('\n'.join(out))


if __name__ == '__main__':
    main()
