"""337r: income and liquid assets of the lowest wealth lines (D1 to D3). Extends the 012r method (research/notes/012r-b1-derivations.md section 2, `income_by_wealth.py`) from D4 to D1 to D3.
Run from the repo root:  python3 -I research/scripts/337r_d1_d3.py [outdir]    (reads data/rates/totalwealthtables.xlsx only; writes d1_d3.json and the tables to outdir, default research/tables/337r-d1-d3)
Parts: (1) wealth decile bounds from the Table 2.5 national CDF (012r `wmin_share.py`), (2) income by wealth decile from Table 2.6 round 8 quartiles (lognormal per income decile, 012r), the reproduction of 012r's D4 to D10 as the check,
(3) the add-up identity and the rank correlation, (4) net financial wealth by wealth decile from Table 2.2 (rounds 6, 7, 8), (5) the persons in the two lowest wealth bands by economic activity and age (Tables 2.13, 2.11)."""
import sys, os, json, math
from statistics import NormalDist
import openpyxl

N = NormalDist()
OUT = sys.argv[1] if len(sys.argv) > 1 else 'research/tables/337r-d1-d3'
os.makedirs(OUT, exist_ok=True)
WB = openpyxl.load_workbook('data/rates/totalwealthtables.xlsx', read_only=True, data_only=True)
Z75 = 0.6744897501960817

# ---- (1) Table 2.5 national CDF, round 8 (copied from 012r wmin_share.py; households, p25, p50, p75 by wealth band)
BANDS = [(-1e9, 20000, 3132000, 3500, 8300, 14800), (20000, 85000, 4237000, 29300, 42900, 63700), (85000, 200000, 3650000, 109200, 135900, 165500), (200000, 300000, 2655000, 224400, 247800, 274000),
         (300000, 500000, 4084000, 344200, 396200, 447000), (500000, 1e6, 5416000, 579700, 681100, 823200), (1e6, 1e9, 3816000, 1161200, 1437600, 1938500)]
TOTAL_H = sum(b[2] for b in BANDS)


def cdf_points():
    pts, cum = [], 0
    for lo, hi, h, p25, p50, p75 in BANDS:
        for w, f in ((max(lo, 0), 0.0), (p25, .25), (p50, .5), (p75, .75), (hi, 1.0)):
            pts.append((w, (cum + f * h) / TOTAL_H))
        cum += h
    return pts


PTS = cdf_points()


def F(w):
    prev = None
    for x, y in PTS:
        if prev and w <= x:
            x0, y0 = prev
            return y if x == x0 else y0 + (y - y0) * (w - x0) / (x - x0)
        prev = (x, y)
    return 1.0


def inv_F(q):
    lo, hi = 0.0, 5e6
    for _ in range(80):
        m = (lo + hi) / 2
        lo, hi = (m, hi) if F(m) < q else (lo, m)
    return lo


BOUNDS = [0.0] + [inv_F(q / 10) for q in range(1, 10)] + [1e9]

# ---- (2) Table 2.6, round 8 quartiles by net equivalised income decile (read from the workbook, last column)
rows = [[c for c in r if c is not None] for r in WB['Table 2.6'].iter_rows(values_only=True)]
qs, cur = {}, None
for r in rows:
    if not r:
        continue
    s0 = str(r[0])
    if 'percentile point' in s0 or 'Unweighted' in s0 or 'Weighted' in s0:
        cur = '25' if '25th' in s0 else '50' if '50th' in s0 else '75' if '75th' in s0 else None
        if cur:
            qs.setdefault(cur, []).append(r[-1])
        continue
    if cur and ('decile' in s0.lower()) and len(r) > 2 and isinstance(r[-1], (int, float)) and len(qs[cur]) < 10:
        qs[cur].append(r[-1])
T26 = list(zip(qs['25'][:10], qs['50'][:10], qs['75'][:10]))
assert len(T26) == 10 and T26[0] == (17200, 132000, 376600) and T26[9] == (459900, 932200, 1645400), T26


def cdf_d(d, w):
    p25, p50, p75 = T26[d]
    return N.cdf((math.log(max(w, 1.0)) - math.log(p50)) / ((math.log(p75) - math.log(p25)) / (2 * Z75)))


INCOMES = {'central': [16000, 20000, 26000, 32000, 41000, 49000, 57000, 69000, 85000, 155000], 'steep': [16000, 20000, 26000, 32000, 41000, 49000, 57000, 69000, 70000, 170000],
           'flat': [16000, 20000, 26000, 32000, 41000, 49000, 57000, 69000, 95000, 145000]}


def mix(k):
    """Share of wealth decile k+1's households in each income decile (equal-size income deciles, lognormal per decile)."""
    a, b = BOUNDS[k], BOUNDS[k + 1]
    pdx = [(cdf_d(d, b) - cdf_d(d, a)) * 0.1 for d in range(10)]
    t = sum(pdx)
    return [x / t for x in pdx]


MIX = [mix(k) for k in range(10)]
INC = {nm: [sum(p * i for p, i in zip(MIX[k], inc)) for k in range(10)] for nm, inc in INCOMES.items()}
NOTE_CENTRAL = [46255, 54256, 60568, 65508, 69652, 73345, 71413]                  # 012r note, wealth D4 to D10, central
repro = [round(INC['central'][k]) for k in range(3, 10)]
assert all(abs(a - b) <= 2 for a, b in zip(repro, NOTE_CENTRAL)), (repro, NOTE_CENTRAL)

# ---- (3) add-up identity and rank correlation
anchor = sum(INCOMES['central']) / 10
addup = sum(INC['central']) / 10                                                    # wealth deciles have equal households (2.70m each, Table 2.2)
joint = [[MIX[k][d] * 0.1 for d in range(10)] for k in range(10)]                    # P(wealth decile k, income decile d)
mw = mi = 4.5
cov = sum(joint[k][d] * (k - mw) * (d - mi) for k in range(10) for d in range(10))
sd = (sum(0.1 * (k - mw) ** 2 for k in range(10))) ** 0.5
rank_corr = cov / (sd * sd)
p_low5 = [sum(MIX[k][:5]) for k in range(10)]

# ---- (4) net financial wealth by wealth decile, Table 2.2 (aggregates, £ million; weighted frequency), rounds 6 to 8
t22 = [[c for c in r if c is not None] for r in WB['Table 2.2'].iter_rows(values_only=True)]
hdr = [str(c).replace('\n', ' ') for c in [r for r in WB['Table 2.2'].iter_rows(values_only=True)][2] if c is not None]
blocks, cur = {}, None
for r in t22:
    if not r:
        continue
    s0 = str(r[0])
    cur = {'Aggregate total': 'tot', 'Aggregate financial': 'fin', 'Aggregate property': 'prop', 'Aggregate physical': 'phys', 'Aggregate private': 'pen', 'Weighted Frequency': 'hh'}.get(next((k for k in ('Aggregate total', 'Aggregate financial', 'Aggregate property', 'Aggregate physical', 'Aggregate private', 'Weighted Frequency') if s0.startswith(k)), ''), cur if not s0.startswith(('Unweighted', 'Table', 'Source')) else None)
    if not cur:
        continue
    if s0.startswith(('Aggregate', 'Weighted')):
        if len(r) > 2 and 'Decile' in str(r[1]):
            blocks.setdefault(cur, []).append([float(x) for x in r[2:]])
    elif 'Decile' in s0:
        blocks.setdefault(cur, []).append([float(x) for x in r[1:]])
WAVES = {'R6 2016-18': -3, 'R7 2018-20': -2, 'R8 2020-22': -1}
nfw = {}
for k in range(3):
    nfw[f'D{k + 1}'] = {w: dict(fin_m=blocks['fin'][k][j], tot_m=blocks['tot'][k][j], hh=blocks['hh'][k][j], share_pct=100 * blocks['fin'][k][j] / blocks['tot'][k][j], per_hh=1e6 * blocks['fin'][k][j] / blocks['hh'][k][j]) for w, j in WAVES.items()}
r8 = {f'D{k + 1}': {c: blocks[c][k][-1] for c in ('tot', 'prop', 'fin', 'phys', 'pen')} for k in range(3)}

# ---- (5) persons by economic activity and age in the two lowest wealth bands, round 8 (the last block of Tables 2.13 and 2.11)


def last_block(sheet):
    out, rows_ = {}, [[c for c in r if c is not None] for r in WB[sheet].iter_rows(values_only=True)]
    start = max(i for i, r in enumerate(rows_) if r and str(r[0]).startswith('April 2020'))
    for r in rows_[start:]:
        if not r or str(r[0]).startswith(('Source', '1:', '2:', '3:')):
            continue
        lab = [x for x in r if isinstance(x, str)][-1].strip()
        nums = [x for x in r if isinstance(x, (int, float))]
        if len(nums) >= 9:
            out[lab] = nums[-9:]
    return out


act, age = last_block('Table 2.13'), last_block('Table 2.11')


def lowband(tab, labels):
    """Of the persons in the two lowest wealth bands (under £85,000, about 27% of households), the share in each group (percent of the group's persons in a band x the group's weighted total)."""
    tot = {k: tab[k][8] for k in labels}
    low = {k: (tab[k][0] + tab[k][1]) / 100 * tot[k] for k in labels}
    s = sum(low.values())
    allp = sum(tot.values())
    return {k: dict(share_of_lowest_bands_pct=round(100 * low[k] / s, 1), share_of_all_persons_pct=round(100 * tot[k] / allp, 1)) for k in labels}


ACT_L = ['In employment', 'Unemployed', 'Student', 'Looking after family/home', 'Sick/disabled (2)', 'Retired', 'Other inactive']
AGE_L = ['Under 16', '16-24', '25-34', '35-44', '45-54', '55-64', '65+']
res = dict(bounds_gbp=[round(b) for b in BOUNDS[1:10]], income=dict(INC), mix_p_income_deciles_1_to_5=[round(x, 3) for x in p_low5], addup_mean=round(addup), anchor_mean=anchor, rank_corr=round(rank_corr, 3), repro_d4_d10=repro,
           net_financial=nfw, round8_components=r8, activity_lowest_two_bands=lowband(act, [k for k in ACT_L if k in act]), age_lowest_two_bands=lowband(age, [k for k in AGE_L if k in age]),
           mix=[[round(x, 3) for x in m] for m in MIX[:4]])
json.dump(res, open(f'{OUT}/d1_d3.json', 'w'), indent=1)

print('wealth decile bounds (GBP):', res['bounds_gbp'])
for nm in INC:
    print(nm, 'E[income] D1..D10:', [round(x) for x in INC[nm]])
print('reproduction of 012r D4 to D10 central:', repro, 'note:', NOTE_CENTRAL)
print('add-up: household-weighted mean of the ten deciles', round(addup), 'against the anchor mean of the central decile set', round(anchor))
print('rank correlation (wealth decile, income decile), implied:', round(rank_corr, 3))
print('P(income decile 1 to 5 | wealth decile), D1..D10:', [round(x, 2) for x in p_low5])
for k in range(3):
    print(f'D{k + 1} mix over income deciles:', [round(x, 3) for x in MIX[k]])
for d, v in nfw.items():
    print(d, {w: (round(x['per_hh']), round(x['share_pct'], 1)) for w, x in v.items()}, 'round 8 components (GBP m):', r8[d])
print('activity (share of persons in the two lowest bands vs all persons):', res['activity_lowest_two_bands'])
print('age:', res['age_lowest_two_bands'])
