"""217c stage 2: the report tables from `<arm>_2_<family>_points.json` (offline). One matrix per arm, family, case and measure: rows x = 1 to 10, columns the values of the one setting the family changes
(the stage 1 value is the X family's column). Run:  python -I results/217c-screening/tables2.py [dir]  > tables_stage2.md"""
import sys, json
D = sys.argv[1] if len(sys.argv) > 1 else 'results/217c-screening'
FAM = dict(X=(None, [None]), P=('p', [0.5, 0.75, 0.9, 1.0]), N=('n', [0, 1, 2, 3, 5]), O=('o', [5.0, 20.0, 55.0]))
NAME = dict(X='the stage 1 settings (n 3, p 0.75, o 20 bp)', P='p (pause level), others at stage 1', N='n (L multiple), others at stage 1', O='o (running cost, bp of assets), others at stage 1')
pc = lambda v: f'{100 * v:.0f}' if abs(100 * v - round(100 * v)) < 1e-9 else f'{100 * v:.1f}'
MEAS = {'political success % (100 - failure)': lambda m: pc(1 - m['political_failure_share']), 'fund failure %': lambda m: pc(m['fund_failure_share']),
        'T six 0.5, median (never %)': lambda m: (f"{m['T_six_0.5']['p10_p50_p90'][1]:g}" if m['T_six_0.5']['p10_p50_p90'] else '-') + f" ({pc(m['T_six_0.5']['never_share'])})",
        'T all 0.5 never %': lambda m: pc(m['T_all_0.5']['never_share']), 'paused years, share of the 100 (mean) %': lambda m: pc(m['paused_year_share_mean'])}
data = {}
for arm in ('legacy', 'household'):
    for f in 'XPNO':
        try:
            data[arm, f] = json.load(open(f'{D}/{arm}_2_{f}_points.json'))
        except FileNotFoundError:
            pass
for arm in ('legacy', 'household'):
    for f in 'XPNO':
        if (arm, f) not in data:
            continue
        d = data[arm, f]
        s, vals = FAM[f]
        if f == 'X':
            vals = [None]
        print(f"\n## {arm}, family {f}: {NAME[f]} (commit {d['commit']}, {len(d['points'])} points, {d['seconds']} s)\n")
        pts = {**data[arm, 'X']['points'], **d['points']}                      # the X family holds the stage 1 value of the changed setting
        for c in (0, 1, 2, 3):
            for mn, fn in MEAS.items():
                heads = ['x %'] + ([f'{s} = {v:g}' for v in vals] if s else ['value'])
                print(f'\n**E{c}: {mn}**\n\n| ' + ' | '.join(heads) + ' |\n|' + '--:|' * len(heads))
                for x in range(1, 11):
                    cells = []
                    for v in vals:
                        pt = next(p for p in pts.values() if p['settings']['x'] == x and p['settings']['case'] == c and (s is None or p['settings'][s] == v))
                        cells.append(fn(pt['measures']))
                    print(f'| {x} | ' + ' | '.join(cells) + ' |')
