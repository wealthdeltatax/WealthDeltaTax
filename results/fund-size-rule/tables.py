"""426c S1: tables.md from terms.csv of a run (the folder given as the argument). Reads only; no model. Medians and P90 over paths, % of the year's GDP."""
import sys, csv
d = sys.argv[1] if len(sys.argv) > 1 else 'out'
rows = list(csv.DictReader(open(f'{d}/terms.csv')))
f = lambda r, k, n=1: f'{float(r[k]):,.{n}f}'
pc = lambda r, k: f'{100 * float(r[k]):.0f}%'
L = ['# 426c S1: the unconstrained fund against the four actuarial terms', '',
     'Run 9 council cells (proactive council lag 1, levy N1, seed 20261118, no fund_cap). Medians (P90 where marked) of % of the year\'s GDP over paths. a accrued refund provisions, b 12-month liquidity, d the full replacement commitment, T the target at commit_share 0 / 0.5 / 1 (confidence 1-in-n, horizon h); "fund / T" the median ratio.', '']
for n, h in sorted({(r['n'], r['h']) for r in rows}, key=lambda v: (float(v[1]), float(v[0]))):
    L += [f'## confidence 1-in-{n}, horizon {h} year(s)', '',
          '| council | sit | x | year | fund P50 | P90 | mean | S*+L* | a | b | d (share 1) | lam | shock | T0 | T0.5 | T1 | fund / T0 | / T0.5 | / T1 | fund above T0.5 |', '|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|']
    for r in rows:
        if (r['n'], r['h']) == (n, h):
            L.append(f'| {r["council"][:5]} | {r["situation"]} | {r["x"]} | {r["year"]} | {f(r, "fund_p50", 0)} | {f(r, "fund_p90", 0)} | {f(r, "fund_mean", 0)} | {f(r, "floor_p50", 0)} | {f(r, "a_p50", 2)} | {f(r, "b_p50", 2)} | {f(r, "d_p50", 0)} | {float(r["lam"]):.2f} | {f(r, "shock_pct_gdp", 1)} | '
                     f'{f(r, "T0_p50", 0)} | {f(r, "T0.5_p50", 0)} | {f(r, "T1_p50", 0)} | {f(r, "over0_p50", 1)} | {f(r, "over0.5_p50", 1)} | {f(r, "over1_p50", 1)} | {pc(r, "above0.5")} |')
    L.append('')
open(f'{d}/tables.md', 'w').write('\n'.join(L) + '\n')
print('\n'.join(L))
