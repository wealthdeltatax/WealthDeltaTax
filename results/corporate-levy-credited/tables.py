"""285c tables. Run after the study on Actions:  python -I results/corporate-levy-credited/tables.py out
Reads boundary.json and checks.json (stage 1) and writes tables.md. The stage 2 and 3 tables are added at S2 and S3."""
import sys, os, json

out = sys.argv[1] if len(sys.argv) > 1 else 'out'
L = []
if os.path.exists(f'{out}/checks.json'):
    c = json.load(open(f'{out}/checks.json'))
    L += ['# 285c stage 1: neutral check and wiring', '',
          f'Neutral check: the `constant` case against 268c\'s stored first-1,000-path council figures at its x_used (seed 20261118, scenario none). Differences: **{c["differences"]}**.', '',
          '| sit | x | political failures (this run / 268c) | fund failures (this run / 268c) | differences |', '|---|---|---|---|---|']
    for sit, v in c['neutral'].items():
        L.append(f'| {sit} | {v["this_run"]["x"]} | {v["this_run"]["political_failures"]} / {v["stored_268c"]["political_failures"]} | {v["this_run"]["fund_failures"]} / {v["stored_268c"]["fund_failures"]} | {v["differences"]} |')
    w = c['wiring']
    L += ['', f'Wiring (central case, 20 paths, x 5): M1b = 0.7 x gross: {w["net_equals_70pct_of_gross"]}; credit + net = gross: {w["credit_plus_net_equals_gross"]}; gross mean {w["gross_mean_pct_gdp"]:.4f}% of GDP, net mean {w["net_mean_pct_gdp"]:.4f}%; zero share of path-years {w["zero_share_of_path_years"]:.3f}.', '']
if os.path.exists(f'{out}/boundary.json'):
    b = json.load(open(f'{out}/boundary.json'))
    L += [f'# 285c stage 1: the 75% boundary of each case (seeds {b["seeds"]}, {b["paths_per_seed"]} paths each, pooled; scenario none; {b["rounds"]} search rounds, {b["minutes"]} min)', '',
          'x is 268c\'s pace (one tax at a time, a step of x% of that tax\'s original receipts a year). `x*` is the linear crossing of the 75% line; the three x nearest it are the stage 2 points. Ranges are low and high values of 283r (OA-20261205-07), not P10 and P90.', '']
    for sit in ('a', 'b'):
        L += [f'## Situation {sit}', '', '| case | status | x* | x used | nearest x | lowest x run | success at lowest x run |', '|---|---|---|---|---|---|---|']
        for k, v in b['cases'].items():
            if v['sit'] != sit:
                continue
            lo = v['curve'][0] if v['curve'] else None
            f = lambda z: '-' if z is None else f'{z:.2f}'
            L.append(f'| {v["label"]} | {v["status"]} | {f(v["x_star"])} | {v["x_used"] if v["x_used"] is not None else "-"} | {", ".join(str(x) for x in v["nearest_x"])} | {lo["x"] if lo else "-"} | {f"{100 * lo["success"]:.1f}%" if lo else "-"} |')
        L.append('')
    L += ['## Success curves (pooled, with Wilson 95% interval)', '']
    for k, v in b['cases'].items():
        L += [f'**{v["label"]}, situation {v["sit"]}**: ' + '; '.join(f'x {p["x"]:g}: {100 * p["success"]:.1f}% ({100 * p["success_lo_hi"][0]:.1f} to {100 * p["success_lo_hi"][1]:.1f}), fund failure {100 * p["fund_failure"]:.1f}%' for p in v['curve']), '']
open(f'{out}/tables.md', 'w').write('\n'.join(L) + '\n')
print('\n'.join(L))
