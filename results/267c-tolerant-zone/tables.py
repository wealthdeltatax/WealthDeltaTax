"""267c: csv and markdown tables from results.json (nothing is computed here but the layout). Run: python -I results/267c-tolerant-zone/tables.py [DIR]"""
import csv, json, sys, os
D = sys.argv[1] if len(sys.argv) > 1 else 'results/267c-tolerant-zone'
d = json.load(open(os.path.join(D, 'results.json')))
S = ('mean', 'p10', 'p50', 'p90')
with open(os.path.join(D, 'zones.csv'), 'w', newline='') as f:
    w = csv.writer(f)
    w.writerow(['growth', 'band', 'schedule', 'variant', 'q_route_C', 'denominator', 'edge', *S, 'share_at_grid_end', 'share_zone_under_one_step'])
    for r in d['runs']:
        for den, z in (('TW(1)', r['zone']), ('TW(alpha)', r['zone_tw_alpha'])):
            for e in ('lower', 'upper'):
                w.writerow([r['growth'], r['band'], r['sched'], r['var'], r['q'], den, e, *(round(z[e][k], 4) for k in S), round(z[e]['share_at_grid_end'], 4), round(z['share_width_under_one_step'], 4)])
with open(os.path.join(D, 'curve.csv'), 'w', newline='') as f:
    w = csv.writer(f)
    M = ('M7c', 'M7d', 'M7c_tw_alpha', 'dTW_pct', 'net', 'net_over_V0_pct', 'refunds', 'verified_share')
    w.writerow(['growth', 'band', 'schedule', 'variant', 'q_route_C', 'alpha', 'share_paths_inside_zone', *[f'{m}_{k}' for m in M for k in S]])
    for r in d['runs']:
        for a, c in r['curve'].items():
            w.writerow([r['growth'], r['band'], r['sched'], r['var'], r['q'], a, round(c['share_inside'], 4), *[round(c[m][k], 5) for m in M for k in S]])
print('written zones.csv, curve.csv', len(d['runs']), 'runs')

# tables.md: the zone tables the report quotes (edges: p10 / median / mean / p90 over paths; "end" is the share of paths whose edge sits on the grid end, 0.5 or 5.0, so the zone runs past the grid)
f = lambda e: f"{e['p10']:.3f} / {e['p50']:.3f} / {e['mean']:.3f} / {e['p90']:.3f}"
def row(r, z='zone'):
    zz = r[z]
    return f"| {r['growth']} | {r['band']} | {r['sched']} | {r['var']} | {r['q']:g} | {f(zz['lower'])} | {f(zz['upper'])} | {zz['lower']['share_at_grid_end']:.3f} / {zz['upper']['share_at_grid_end']:.3f} | {zz['share_width_under_one_step']:.3f} |"
H = '| growth | band | schedule | variant | q | lower edge p10 / p50 / mean / p90 | upper edge p10 / p50 / mean / p90 | end share lower / upper | zone under one step |\n|---|---|---|---|---|---|---|---|---|'
sec = lambda t, fl, z='zone': f'## {t}\n\n{H}\n' + '\n'.join(row(r, z) for r in d['runs'] if fl(r)) + '\n'
md = [f"# 267c tables ({d['paths']} paths, seed {d['seed']}, commit {d['commit']}, tolerance {d['tol']} points, TW(1) denominator unless stated)\n",
      sec('1. Zone, 217c, Route C line only (q 1), every growth case, band and run setting', lambda r: r['sched'] == '217c' and r['q'] == 1.0 and r['growth'] != 'gconst'),
      sec('2. Schedule: weaker, 217c, stronger (growth g0, q 1)', lambda r: r['growth'] == 'g0' and r['q'] == 1.0),
      sec('3. Third-party reporting share: the line holds Route C for q and Route A for the rest (217c, g0)', lambda r: r['growth'] == 'g0' and r['sched'] == '217c' and r['var'] in ('asis', 'both')),
      sec('4. Denominator TW(alpha) (217c, g0, q 1)', lambda r: r['growth'] == 'g0' and r['sched'] == '217c' and r['q'] == 1.0, 'zone_tw_alpha'),
      sec('6. The zone read off the manifest\'s eight alphas only (0.5, 0.75, 1, 1.25, 1.5, 2, 3, 5), as O7 computes it (217c, q 1)', lambda r: r['sched'] == '217c' and r['q'] == 1.0 and r['growth'] == 'g0', 'zone_coarse'),
      sec("5. v1's growth: constant 10.45% a year, 217c, V20", lambda r: r['growth'] == 'gconst')]
open(os.path.join(D, 'tables.md'), 'w').write('\n'.join(md))
print('written tables.md')
