"""217c: the report tables from `<arm>_points.json` (offline; no model run). Run:  python -I results/217c-screening/tables.py [dir]"""
import sys, json
D = sys.argv[1] if len(sys.argv) > 1 else 'results/217c-screening'
f1 = lambda v: '-' if v is None else f'{v:g}'
med = lambda m, k: (f1(m[k]['p10_p50_p90'][1]) if m[k]['p10_p50_p90'] else '-') + f" ({100 * m[k]['never_share']:.0f}%)"
for arm in ('legacy', 'household'):
    d = json.load(open(f'{D}/{arm}_points.json'))
    print(f"\n### {arm}: {len(d['points'])} points, {d['paths']} paths, seed {d['seed']}, {d['seconds']} s\n")
    print('| x % | n | case | T six 0.5 (never) | T six 0.9 | T six 1.0 | T all 0.5 | T all 0.9 | T all 1.0 | fill yr | fund fail % (closed >= 75%?) | refund unpaid % | cost unpaid % | political fail % | paused paths % | L backstop % |')
    print('|--:|--:|---|--:|--:|--:|--:|--:|--:|--:|--:|--:|--:|--:|--:|--:|')
    for k, v in d['points'].items():
        s, m = v['settings'], v['measures']
        print(f"| {s['x']} | {s['n']} | E{s['case']} | {med(m, 'T_six_0.5')} | {med(m, 'T_six_0.9')} | {med(m, 'T_six_1')} | {med(m, 'T_all_0.5')} | {med(m, 'T_all_0.9')} | {med(m, 'T_all_1')} | {med(m, 'fill')} | "
              f"{100 * m['fund_failure_share']:.1f} ({'yes' if m['closure_75_met'] else 'NO'}) | {100 * m['refund_unpaid_share']:.1f} | {100 * m['cost_unpaid_share']:.1f} | {100 * m['political_failure_share']:.1f} | {100 * m['paused_paths_share']:.0f} | {100 * m['l_backstop_share']:.0f} |")
