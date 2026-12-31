"""538c S2: the backtest on 508c's rows with the ruled rules unchanged (project/decisions.md 2026-12-28; report.md sections 2 to 5). ANALYSIS ONLY: reads committed csv files, runs no model, writes tables508.md beside itself.
Core cells: option B, per arm, with `backtest.py`'s own `refine`. Levers: a variant is screened on seed 20261118 against its arm's central on the same seed and refined at half a threshold. Tails: the union of each arm's worst six, ten seeds.
  python -I results/538c-coarse-to-fine/backtest508.py"""
import csv
import importlib.util
import statistics
from datetime import datetime
from pathlib import Path

HERE = Path(__file__).parent
OLD = HERE.parent / '508c-new-design'
spec = importlib.util.spec_from_file_location('b538', HERE / 'backtest.py')
B = importlib.util.module_from_spec(spec)
spec.loader.exec_module(B)

ARMS, REC, SEEDS, SCREEN = ('control', 'area', 'endpoint'), B.REC, B.SEEDS, B.SEEDS[0]
CENTRALS = B.CENTRAL
RULE = B.OPTIONS['B chase the worst']
FAIL, RECEIPTS = 'management_failure_paths_pct', 'receipts_pct_gdp_y1_30'
# report.md section 5 point 2: a lever moves the result at this difference from its arm's central, both scenarios pooled
MOVE = {B.TIER2: 0.1, B.SHORT: 0.5, B.UNFIN: 1.0, B.P50: 5.0, B.FUND: 200.0}
# Not under any ruled threshold: reported so the miss can be seen
OTHER = {RECEIPTS: 'receipts y1-30, % GDP', B.TIER1: 'tier 1, %', FAIL: 'fund failure, %'}
# jobs508.tsv: run, job, started_at, completed_at of the two runs' successful jobs, from `gh api .../actions/runs/<id>/jobs`, read 2026-12-31


def read(name):
    """{(tag, policy, scenario): {seed: {column: value}}} and the situations."""
    cells, sit = {}, {}
    with open(OLD / name) as fh:
        for r in csv.DictReader(fh):
            k = tuple(r['cell'].split('|'))
            cells.setdefault(k, {})[int(r['seed'])] = {c: float(r[c]) for c in (*B.COLS, *OTHER) if r[c] != ''}
            sit[k] = r['sit']
    return cells, sit


def of_arm(cells, sit, arm):
    return ({(p, s): v for (a, p, s), v in cells.items() if a == arm}, {(p, s): v for (a, p, s), v in sit.items() if a == arm})


def span(v, f='g'):
    return B.span(list(v), f)


def mean(rows, col):
    return statistics.mean(r[col] for r in rows)


def pooled(by_cell, col, seeds):
    """Both scenarios pooled, as `backtest.pool`: a share is the mean over the seeds and scenarios, a year or a level the median."""
    v = [by[s][col] for by in by_cell for s in seeds]
    return statistics.median(v) if col in (B.P50, B.FUND) else statistics.mean(v)


def order_vals(cells, sit, got):
    """The recommended policy's six worst scenarios, 489c's order."""
    mine = [k for k in got if k[0] == REC]
    return [k[1] for k in sorted(mine, key=lambda k: B.order_key(got[k]), reverse=True)[:6]]


def core_tables(core, sit):
    full_cells, res = {}, {}
    for arm in ARMS:
        cells, s = of_arm(core, sit, arm)
        assert len(cells) == 111 and all(sorted(v) == list(SEEDS) for v in cells.values()), arm
        full = {k: B.pool(by, SEEDS) for k, by in cells.items()}
        full_cells[arm] = (cells, s, full)
        res[arm] = []
        for seed in SEEDS:
            got, picked, rounds = B.refine(cells, s, seed, RULE)
            m = B.measure(cells, s, got, picked, rounds)
            m.update(got=got, pick=picked, six=order_vals(cells, s, got))
            # fund failure is a frontier column 508c added; option B was not ruled on it
            fail = [(worst_fail(got, cells, s, seed, picked, p, a), max(mean(cells[k].values(), FAIL) for k in cells if k[0] == p and s[k] == a)) for p in B.POLICIES for a in 'ab']
            m.update(fail=max(abs(x - y) for x, y in fail), receipts=max((abs(cells[k][seed][RECEIPTS] - mean(cells[k].values(), RECEIPTS)) for k in cells if k not in picked), default=0.0),
                     tier1=m['cell'][B.TIER1])
            res[arm].append(m)
    return full_cells, res


def worst_fail(got, cells, sit, seed, picked, p, a):
    """The worst fund failure as the rule would report it: three seeds in a refined cell, the screen seed elsewhere."""
    return max(mean(cells[k].values(), FAIL) if k in picked else cells[k][seed][FAIL] for k in cells if k[0] == p and sit[k] == a)


def arm_order(vals_by_arm, sits):
    """{(situation, column, policy, arm pair): sign} of the arms' worst values."""
    sign = lambda x: (x > 1e-9) - (x < -1e-9)
    return {(a, c, p, x, y): sign(B.worst(vals_by_arm[x], sits[x], p, a, c) - B.worst(vals_by_arm[y], sits[y], p, a, c))
            for a in 'ab' for c in B.COLS for p in B.POLICIES for i, x in enumerate(ARMS) for y in ARMS[i + 1:]}


def levers(core, central):
    """One record per variant: what the full run says moves it, what the screen refines, on each screen seed."""
    tags = sorted({k[0] for k in central})
    out = []
    for tag in tags:
        arm = 'endpoint' if tag.endswith('@endpoint') else 'area'
        keys = [(tag, REC, s) for s in CENTRALS]
        var = [central[k] for k in keys]
        base = [core[arm, REC, s] for s in CENTRALS]
        full = {c: pooled(var, c, SEEDS) - pooled(base, c, SEEDS) for c in (*MOVE, *OTHER)}
        screen = {seed: {c: pooled(var, c, (seed,)) - pooled(base, c, (seed,)) for c in (*MOVE, *OTHER)} for seed in SEEDS}
        out.append(dict(tag=tag, full=full, screen=screen, moves=[c for c, t in MOVE.items() if abs(full[c]) >= t - 1e-9],
                        refined={seed: [c for c, t in MOVE.items() if abs(screen[seed][c]) >= t / 2 - 1e-9] for seed in SEEDS}))
    return out


def job_hours():
    out = {}
    with open(HERE / 'jobs508.tsv') as fh:
        for run, job, start, end in csv.reader(fh, delimiter='\t'):
            block = job.split(' ')[0]
            h = (datetime.fromisoformat(end.replace('Z', '+00:00')) - datetime.fromisoformat(start.replace('Z', '+00:00'))).total_seconds() / 3600
            n, t = out.get(block, (0, 0.0))
            out[block] = (n + 1, t + h)
    return out


def main():
    core, sit = read('rows-core.csv')
    central, _ = read('rows-central.csv')
    tails, _ = read('rows-tails.csv')
    hours = job_hours()
    out = ['# 538c S2 tables', '', "From 508c's rows (runs 52724716294 and 52763818349; no model run). Written by `backtest508.py`. Model results under named scenarios, not forecasts.", '']

    full_cells, res = core_tables(core, sit)
    out += ['## Core cells, option B, per arm (range over the three screen seeds)', '']
    rows = [('cells refined, of 111', lambda v: span(x['picked'] for x in v)), ('cell-seeds, of 333', lambda v: span(x['runs'] for x in v)), ('rounds, screen included', lambda v: span(x['rounds'] for x in v)),
            ('recommended policy: worst five found', lambda v: span(x['five'] for x in v) + ' of 5'), ('most-short scenario found, seeds', lambda v: f'{sum(x["short"] for x in v)} of 3'),
            ('policy order pairs changed', lambda v: span(x['rank'] for x in v) + f' of {v[0]["pairs"]}'), ('unrefined cells with tier 2', lambda v: span(x['t2'] for x in v)),
            ('largest fund-failure frontier error, points', lambda v: span((x['fail'] for x in v), '.3g')), ('largest receipts error, unrefined cell, points of GDP', lambda v: span((x['receipts'] for x in v), '.3f')),
            ('largest tier 1 error, unrefined cell, points', lambda v: span((x['tier1'] for x in v), '.3g'))]
    out += B.table(['measure', *ARMS], [[n, *[f(res[a]) for a in ARMS]] for n, f in rows])
    out += ['### Frontier (worst over scenarios, 3 policies x 2 situations = 6 values a column): largest error (how many of 6 differ), worst screen seed', '']
    out += B.table(['column', *ARMS], [[B.COLS[c][0], *[f'{max(x["err"][c] for x in res[a]):.3g} ({max(x["wrong"][c] for x in res[a])})' for a in ARMS]] for c in B.COLS])
    out += ['### Largest error of any one unrefined cell, worst screen seed', '']
    out += B.table(['column', *ARMS], [[B.COLS[c][0], *[f'{max(x["cell"][c] for x in res[a]):.3g}' for a in ARMS]] for c in B.COLS])
    out += ['### Policy statements (488c): scenarios of 37 where each fails, full run, and the extra under B (worst screen seed)', '']
    claims = {a: B.claims(full_cells[a][2]) for a in ARMS}
    out += B.table(['statement', *ARMS], [[s, *[f'{claims[a][s]} ({max((x["claims"][s] for x in res[a]), key=abs):+d})' for a in ARMS]] for s in claims['control']])

    sits = {a: full_cells[a][1] for a in ARMS}
    truth = arm_order({a: full_cells[a][2] for a in ARMS}, sits)
    out += ['## Order of the arms on the frontier', '']
    lines = []
    for i, seed in enumerate(SEEDS):
        got = arm_order({a: res[a][i]['got'] for a in ARMS}, sits)
        lines.append([seed, f'{sum(got[k] != truth[k] for k in truth)} of {len(truth)}', ' '.join(sorted({f'{k[1]}:{k[0]}:{k[2]}:{k[3]}/{k[4]}' for k in truth if got[k] != truth[k]})) or '-'])
    out += B.table(['screen seed', 'arm pairs changed', 'which (column:situation:policy:arms)'], lines)

    gap = [abs(B.worst(full_cells[x][2], sits[x], p, a, c) - B.worst(full_cells[y][2], sits[y], p, a, c)) for i in range(3) for (a, c, p, x, y) in truth
           if arm_order({z: res[z][i]['got'] for z in ARMS}, sits)[a, c, p, x, y] != truth[a, c, p, x, y]]
    out += [f'Largest full-run gap between two arms whose order changes on any screen seed: {max(gap, default=0):.3g} point of paths.', '']
    out += ['## The recommended policy', '', 'Worst short share over scenarios (a / b), % of paths, full run and under B on each screen seed.', '']
    lines = []
    for arm in ARMS:
        _, s, full = full_cells[arm]
        for p in B.POLICIES:
            lines.append([arm, p, ' / '.join(f'{B.worst(full, s, p, a, B.SHORT):.2f}' for a in 'ab')] + [' / '.join(f'{B.worst(x["got"], s, p, a, B.SHORT):.2f}' for a in 'ab') for x in res[arm]])
    out += B.table(['arm', 'policy', 'full', *[f'seed {s}' for s in SEEDS]], lines)

    lv_n = sorted({k[0] for k in central})
    out += [f'## Levers: {len(lv_n)} variants ({sum(not t.endswith('@endpoint') for t in lv_n)} on area, {sum(t.endswith('@endpoint') for t in lv_n)} on end-point), against the arm\'s central, two scenarios pooled', '']
    lv = levers(core, central)
    movers = [x for x in lv if x['moves']]
    lines = []
    for seed in SEEDS:
        refined = [x for x in lv if x['refined'][seed]]
        lines.append([seed, len(movers), len(refined), ', '.join(x['tag'] for x in movers if not x['refined'][seed]) or 'none', ', '.join(x['tag'] for x in refined if not x['moves']) or 'none',
                      len(lv) * 2 + len(refined) * 4])
    out += B.table(['screen seed', 'variants that move (full)', 'refined', 'movers missed', 'refined but do not move', f'cell-seeds, of {len(lv) * 6}'], lines)
    out += ['### Every variant: full three-seed difference; refined on seed 20261118?', '']
    out += B.table(['variant', *[B.COLS[c][0] for c in MOVE], *OTHER.values(), 'moves on', 'refined'],
                   [[x['tag'], *[f'{x["full"][c]:+.3g}' for c in MOVE], *[f'{x["full"][c]:+.3g}' for c in OTHER], ', '.join(B.COLS[c][0].split(',')[0] for c in x['moves']) or '-', 'yes' if x['refined'][SCREEN] else 'no']
                    for x in lv])
    out += ['### Variants never refined on seed 20261118: largest error of their screen difference', '']
    quiet = [x for x in lv if not x['refined'][SCREEN]]
    out += B.table(['column', 'largest error', 'variant'], [[({**{c: B.COLS[c][0] for c in MOVE}, **OTHER})[c], f'{abs(y["screen"][SCREEN][c] - y["full"][c]):.3g}', y['tag']]
                                                          for c in (*MOVE, *OTHER) for y in [max(quiet, key=lambda x: abs(x['screen'][SCREEN][c] - x['full'][c]))]])

    out += ["## Tails: each arm's worst six of the recommended policy", '']
    full_six = {a: order_vals(full_cells[a][0], sits[a], full_cells[a][2]) for a in ARMS}
    ran = sorted({k[2] for k in tails})
    union = sorted({s for a in ARMS for s in full_six[a]})
    out += B.table(['arm', 'worst six, full three seeds', *[f'B, screen {s}: not in full six' for s in SEEDS]],
                   [[a, ' '.join(full_six[a]), *[' '.join(sorted(set(x['six']) - set(full_six[a]))) or '-' for x in res[a]]] for a in ARMS])
    old = sorted({r['cell'].split('|')[1] for r in csv.DictReader(open(HERE.parent / '489c-tails' / 'rows.csv'))})
    for i, seed in enumerate(SEEDS):
        u = {s for a in ARMS for s in res[a][i]['six']}
        out += [f'B union on screen seed {seed}: {len(u)} scenarios; missing from the full union: {" ".join(sorted(set(union) - u)) or "none"}; added: {" ".join(sorted(u - set(union))) or "none"}.', '']
    out += [f"489c's ten-seed control rows cover: {' '.join(old)}. In the ruled union without control rows: {' '.join(sorted(set(union) - set(old))) or 'none'}.", '']
    out += [f'Union over the three arms ({len(union)}): {" ".join(union)}.', '', f'508c ran ({len(ran)}, union of area and end-point): {" ".join(ran)}. In the ruled union and not run: {" ".join(sorted(set(union) - set(ran))) or "none"}.', '']
    out += ['### The seven scenarios 508c ran: paths with the event, three seeds against ten', '']
    lines = []
    for s in ran:
        for arm in ('area', 'endpoint'):
            by = {**core[arm, REC, s], **tails[arm, REC, s]}
            assert len(by) == 10, (arm, s)
            for c, label in ((B.TIER2, 'tier 2'), (B.SHORT, 'short >0.5%')):
                n3, n10 = (round(sum(by[x][c] for x in ss) * 10) for ss in (SEEDS, sorted(by)))
                lines.append([s, arm, label, f'{n3} of 3,000', f'{n10} of 10,000', ' '.join(str(round(by[x][c] * 10)) for x in sorted(by))])
    out += B.table(['scenario', 'arm', 'event', 'three seeds', 'ten seeds', 'by seed'], lines)

    out += ['## Cost', '', "508c's own jobs:", '']
    n = {'core': 999, 'central': 204, 'tails': 98}
    out += B.table(['block', 'jobs', 'runner-hours', 'cell-seeds', 'seconds a cell-seed'], [[b, hours[b][0], f'{hours[b][1]:.1f}', n[b], f'{3600 * hours[b][1] / n[b]:.0f}'] for b in n])
    each = {b: hours[b][1] / n[b] for b in n}
    core_runs = [sum(res[a][i]['runs'] for a in ARMS) for i in range(3)]
    cen_runs = [len(lv) * 2 + 4 * sum(bool(x['refined'][s]) for x in lv) for s in SEEDS]
    tail_runs = 7 * len(union) * len(ARMS)
    tail_new = 7 * len(union) * 2                                                     # control core equals 488c's, so 489c's ten-seed rows can stand for it where it ran the scenario
    lines = [['core', 999, span(core_runs), f'{each["core"] * 999:.1f}', span((each['core'] * r for r in core_runs), '.1f')],
             ['central', 204, span(cen_runs), f'{each["central"] * 204:.1f}', span((each['central'] * r for r in cen_runs), '.1f')],
             ['tails, two new arms', 98, tail_new, f'{each["tails"] * 98:.1f}', f'{each["tails"] * tail_new:.1f}'],
             ['all, control tails reused', 1301, span(a + b + tail_new for a, b in zip(core_runs, cen_runs)), f'{sum(hours[b][1] for b in n):.1f}',
              span((each['core'] * a + each['central'] * b + each['tails'] * tail_new for a, b in zip(core_runs, cen_runs)), '.1f')]]
    out += B.table(['block', 'full run cell-seeds', 'ruled rules', 'full run runner-hours', 'ruled rules (est.)'], lines)
    out += [f'Control tails run afresh would add {tail_runs - tail_new} cell-seeds (not timed: the tail jobs ran only the new arms).', '']
    (HERE / 'tables508.md').write_text('\n'.join(out))
    print('\n'.join(out))


if __name__ == '__main__':
    main()
