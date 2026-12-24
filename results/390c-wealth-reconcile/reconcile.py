"""390c: why the run starts at household wealth 5.65 x GDP against the register's I-D4a 6.14. Run from the repo root: python -I results/390c-wealth-reconcile/reconcile.py [--out DIR]
Plain arithmetic on the committed pack, register and lever files (no model code is imported and no model runs): it rebuilds the opening wealth line by line as `core/base.py` (the tail, the lines) and
`runner/runner.py` `shaped` (the wealth scale and the launch loss I-D5a on the payer lines) do, and sets each step against the register's 6.14 and the run's 5.65 (results/340c-fund-targets/report.md section 3; results/383c-fund-size/report.md).
Writes reconcile.csv (the steps) and lines.csv (the 14 lines). Every constant is read from a file; the two that are not in a file are named below (WAVE_GDP_BN from research/notes/102r, RUN_Y1 from fund-targets)."""
import csv, json, os, sys

ROOT = os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..'))
OUT = sys.argv[sys.argv.index('--out') + 1] if '--out' in sys.argv else os.path.dirname(os.path.abspath(__file__))
WAVE_GDP_BN, RUN_Y1, GDP_G = 2284.0, 5.65, 0.0157                         # 102r: the register's 5.94 is on GDP 2,284bn (the wave midpoint year); fund-targets: median all-wealth over GDP in year 1 (both situations); GDP_G the run's constant GDP growth (fund-targets report: 1.57%, the mean the runner reads from the JST series), so year-1 GDP is gdp0 x (1 + GDP_G): `gdp_index` is cumprod(1 + g)
pack = lambda f: list(csv.DictReader(open(os.path.join(ROOT, 'data/country-packs/GBR', f), encoding='utf-8')))
reg = {r['id']: r for r in json.load(open(os.path.join(ROOT, 'data/input-register/inputs.json'), encoding='utf-8'))['inputs']}
R = lambda i: float(reg[i]['central'])
wd = {(r['variable'], r['band']): float(r['value']) for r in pack('wealth_distribution.csv')}
dec = [wd['wealth_total', f'D{i}'] for i in range(1, 11)]
hh_d = [wd['households', f'D{i}'] for i in range(1, 11)]
total, hh_all, gdp = wd['wealth_total', 'all'], wd['households', 'all'], wd['gdp', 'all']
per_hh, w_min_m = R('I-D4h'), 0.5 * wd['median_house_price', 'all'] / 1e6                          # adults per household; W_min = ratio 0.5 (levers.json default) x the median house price per adult, millions of pounds
assert abs(sum(dec) - total) <= max(0.5, 1e-4 * total) and abs(sum(hh_d) - hh_all) <= 0.5
s1, extra, n, list_bn, alpha, c1, c2 = R('I-D4d') / 100, R('I-D4e') / 100, int(R('I-D4j')), R('I-D4f'), R('I-D4i'), R('I-D4k') / 100, R('I-D4l') / 100
# the tail (core/base.py `tail`): the survey total grows by the missing wealth, all at the top; D10a is D10 less the survey's top 1%; D10b the top 1% less the named list; the list in three Pareto tiers
d10 = dec[9] * total / sum(dec)
top1, b = s1 * total + extra * total, 1 - 1 / alpha
d10a, d10b = d10 - s1 * total, top1 - list_bn
ranks = [0] + [int(round(f * n)) for f in (c1, c2, 1.0)]
pairs = list(zip(ranks, ranks[1:]))[::-1]
tier_bn = [list_bn * ((hi / n) ** b - (lo / n) ** b) for lo, hi in pairs]
tier_n = [hi - lo for lo, hi in pairs]
labels = [f'D{i}' for i in range(1, 10)] + ['D10a', 'D10b', 'RL3', 'RL2', 'RL1']
wealth_bn = [d * total / sum(dec) for d in dec[:9]] + [d10a, d10b] + tier_bn
hh = [h for h in hh_d[:9]] + [hh_d[9] * 0.9, hh_d[9] * 0.1]
hh = [h * hh_all / sum(hh) for h in hh]
members = [m / 1e3 / per_hh for m in tier_n]
hh = hh[:10] + [hh[10] - sum(members)] + members
adults_k = [h * per_hh for h in hh]
per_adult = [w / a for w, a in zip(wealth_bn, adults_k)]                                                # millions of pounds per adult
payer = [x >= w_min_m for x in per_adult]
loss = R('I-D5a') / 100
shaped_bn = [w * (1 - loss) if p else w for w, p in zip(wealth_bn, payer)]
base_total, shaped_total = sum(wealth_bn), sum(shaped_bn)
assert abs(base_total - total * (1 + extra)) < 1e-6
y1 = shaped_total / (gdp * (1 + GDP_G))
steps = [('R', 'the register I-D4a (on the pack GDP 2,211.48bn, rounded)', R('I-D4a') * gdp, R('I-D4a'), 'data/input-register/inputs.json'),
         ('A', 'the pack total: the ten deciles summed (WAS Round 8, GB households 2020-22) over the pack GDP', total, total / gdp, 'data/country-packs/GBR/wealth_distribution.csv'),
         ('D', f'+ the missing wealth at the top (I-D4e {100 * extra:g}% of the survey total): the base the model builds (`wealth_to_gdp`)', base_total, base_total / gdp, 'core/base.py `tail`'),
         ('E', f'x one minus the launch loss I-D5a ({100 * loss:g}%) on the payer lines (wealth per adult at or above W_min {1e6 * w_min_m:,.0f} pounds)', shaped_total, shaped_total / gdp, 'runner/runner.py `shaped`'),
         ('F', f'over the year-1 GDP, gdp0 x (1 + {100 * GDP_G:g}%): the run\'s own divisor', shaped_total, y1, 'core/revenue.py `gdp_index`; results/340c-fund-targets/report.md'),
         ('G', 'the run, year 1 (median over paths), both situations (observed)', RUN_Y1 * gdp * (1 + GDP_G), RUN_Y1, 'results/340c-fund-targets/report.md section 3; results/383c-fund-size/report.md')]
side = ('C', 'side note, not in the chain: the same pack total on the wave-midpoint GDP 2,284bn (102r: the register\'s 5.94, a GDP not in the pack)', total, total / WAVE_GDP_BN, 'research/notes/102r')
os.makedirs(OUT, exist_ok=True)
with open(os.path.join(OUT, 'reconcile.csv'), 'w', newline='', encoding='utf-8') as f:
    w = csv.writer(f); w.writerow(['step', 'what', 'household_wealth_bn', 'x_gdp', 'step_change_x_gdp', 'where'])
    prev = None
    for s, wh, bn, x, src in steps:
        w.writerow([s, wh, f'{bn:.1f}', f'{x:.4f}', '' if prev is None else f'{x - prev:+.4f}', src]); prev = x
    w.writerow([side[0], side[1], f'{side[2]:.1f}', f'{side[3]:.4f}', '', side[4]])
with open(os.path.join(OUT, 'lines.csv'), 'w', newline='', encoding='utf-8') as f:
    w = csv.writer(f); w.writerow(['line', 'households_k', 'adults_k', 'wealth_bn', 'per_adult_gbp', 'payer', 'wealth_bn_after_launch_loss'])
    for r in zip(labels, hh, adults_k, wealth_bn, per_adult, payer, shaped_bn):
        w.writerow([r[0], f'{r[1]:.1f}', f'{r[2]:.1f}', f'{r[3]:.1f}', f'{1e6 * r[4]:,.0f}', int(r[5]), f'{r[6]:.1f}'])
print('step | wealth bn | x GDP | change')
prev = None
for s_, wh, bn, x, src in steps:
    print(f'{s_} | {bn:,.1f} | {x:.4f} | ' + ('' if prev is None else f'{x - prev:+.4f}')); prev = x
print(f'{side[0]} | {side[2]:,.1f} | {side[3]:.4f} | (side note)')
named = y1 - R('I-D4a')
print(f'gap register to run: {R("I-D4a") - RUN_Y1:.4f} x GDP; named steps A, D, E, F sum to {named:+.4f} (rounding of 6.14: {total / gdp - R("I-D4a"):+.4f}); left over against the observed {RUN_Y1}: {y1 - RUN_Y1:+.4f}')
print('payer lines:', [l for l, p in zip(labels, payer) if p]); print('non-payer lines:', [l for l, p in zip(labels, payer) if not p])
print(f'payer wealth share of the base {sum(w for w, p in zip(wealth_bn, payer) if p) / base_total:.4f}; payers over GDP after loss and year-1 GDP {sum(w for w, p in zip(shaped_bn, payer) if p) / (gdp * (1 + GDP_G)):.4f} (fund-targets year 1: 5.06); non-payers {sum(w for w, p in zip(shaped_bn, payer) if not p) / (gdp * (1 + GDP_G)):.4f} (5.65 less 5.06: 0.59)')
