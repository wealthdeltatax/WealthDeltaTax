"""300c: tables of the transition burden (M17). Run from the repo root: python -I results/300c-transition-burden/tables.py DIR
Reads run.py's output in DIR; writes tables.md, burden_by_year.csv, burden_summary.csv and burden_by_decile.csv. Paths of all the seeds in DIR are pooled. Cells are P10 / mean / P90 over paths.
Limits (every table): one mean saving per income decile and no joint income-by-wealth table, so wealth and income are independent and every decile holds the base's share of payers; the burden is a gross shortfall net of the retired taxes."""
import sys, json, csv, glob
import numpy as np

D = sys.argv[1]
M = json.load(open(f'{D}/meta.json'))
R0 = next(iter(M['runs'].values()))                                            # income and gdp_hh are per run (the same in all)
INCOME, GDP_HH = np.array(R0['income']), R0['gdp_hh']
SITS = {'a': '(a) 1.1% growth, net financial and pension', 'b': '(b) 2.1% growth, all four classes'}
ADVS = ('none', 'A1', 'A2', 'A3', 'A4')
YEARS = (5, 10, 15, 20, 25, 30, 40, 50, 60, 75, 100)
DY = (5, 10, 15, 20, 30, 50, 100)
SETS = ('six', 'nine')
PP = ('peak', 'year', 'cum', 'before', 'never_pos', 'peaks', 'never', 'payers', 'worst', 'rebate')
LIMIT = '*Limit: one mean saving per income decile, no joint income-by-wealth table (wealth and income independent; every decile holds the same share of payers); the burden is a gross shortfall net of the retired taxes.*'


def load(s, a):
    zs = [np.load(f) for f in sorted(glob.glob(f'{D}/burden_{s}_{a}_*.npz'))]
    ax = lambda k: 0 if k.split('_')[0] in PP or k.startswith(('dshare', 'dagg')) else -1
    return {k: np.concatenate([z[k].astype(float) for z in zs], axis=ax(k)) for k in zs[0].files}


def q(v):
    v = np.asarray(v, float)
    v = v[np.isfinite(v)]
    return [float(np.percentile(v, 10)), float(v.mean()), float(np.percentile(v, 90))] if len(v) else [None] * 3


def cell(v, d=1):
    return ' / '.join('n/a' if x is None else f'{x:.{d}f}' for x in v)


def dmean(x):
    """Mean over the deciles that have the quantity (nan where no payer is ever in burden in the decile), per path."""
    with np.errstate(all='ignore'):
        return np.nanmean(np.asarray(x, float), axis=-1)


md, yr_rows, sm_rows, dec_rows = [], [], [], []
md += ['# 300c: the transition burden (M17)', '', f"Study run: brief 300c, commit `{M['commit']}`, seeds {M['seeds']}, {M['paths']} paths a seed (pooled). Payer households: {100 * M['payer_household_share']:.3f}% of households at the start (W_min {M['w_min']:.4f} million pounds an adult). Base-year GDP a household £{GDP_HH:,.0f}. Pounds are base-year pounds a household a year. Cells are P10 / mean / P90 over paths.", '', LIMIT, '',
       '## Early check: the share in burden against one minus the 296c bloc share', '', 'The difference between the two (largest over years and paths) must lie within the share at exactly zero (`near0`, positions within 0.1% of income of zero).', '', '| run | set | largest difference | mean zero band | largest excess over the band | year-paths outside the band |', '|---|---|---|---|---|---|']
for key, r in M['runs'].items():
    for t in SETS:
        c = r['check'][t]
        md.append(f"| {key} | {t} | {c['max_abs_diff']:.2e} | {c['mean_zero_band']:.2e} | {c['max_excess_over_zero_band']:.2e} | {c['years_paths_outside']} |")
md += ['']
for s in SITS:
    md += [f'## {SITS[s]}', '']
    for a in ADVS:
        d = load(s, a)
        n = d['share_six'].shape[1]
        md += [f'### scenario {a} ({n} paths): by year', '', LIMIT, '', '| year | ' + ' | '.join(f'{lab} {t}' for t in SETS for lab in ('in burden %', 'mean burden of those in burden, £ (P10 / median / P90)', 'aggregate burden, % of GDP')) + ' |', '|---|' + '---|' * 6]
        for y in YEARS:
            cs_ = []
            for t in SETS:
                for m, sc, dd in (('share', 100, 1), ('meanb', 1, 0), ('aggpct', 1, 2)):
                    v = sc * d[f'{m}_{t}'][y - 1]
                    qq = q(v)
                    if m == 'meanb':
                        qq[1] = float(np.nanmedian(v))                                  # the mean of those in burden has a heavy tail (a few top lines pay millions): the median across paths
                    cs_.append(cell(qq, dd))
                    yr_rows.append([s, a, t, m, y, *qq])
            md.append(f'| {y} | ' + ' | '.join(cs_) + ' |')
        md += ['', f'### scenario {a}: peak, cumulative and years in burden (payers in burden at some point; mean over the ten deciles; by decile in `burden_by_decile.csv`)', '',
               '| set | peak £ a year | peak % of income | peak year | cumulative, years of income | years in burden before the position turns positive | never positive % | payers never in burden % | rebate-sized: mean peak x payers, % of GDP | largest yearly aggregate of the worst decile, % of GDP |', '|---|---|---|---|---|---|---|---|---|---|']
        for t in SETS:
            pk = d[f'peak_{t}']
            row = dict(peak=q(dmean(pk)), peak_inc=q(dmean(pk / INCOME * 100)), year=q(dmean(d[f'year_{t}'])), cum=q(dmean(d[f'cum_{t}'])), before=q(dmean(d[f'before_{t}'])), never_pos=q(100 * dmean(d[f'never_pos_{t}'])),
                       never=q(100 * dmean(d[f'never_{t}'])), rebate=q(d[f'rebate_{t}'].sum(1)), worst=q(d[f'worst_{t}'].max(1)))
            md.append(f'| {t} | ' + ' | '.join(cell(v, dd) for v, dd in ((row['peak'], 0), (row['peak_inc'], 2), (row['year'], 0), (row['cum'], 2), (row['before'], 1), (row['never_pos'], 1), (row['never'], 1), (row['rebate'], 2), (row['worst'], 2))) + ' |')
            sm_rows.append([s, a, t, *[v for k in ('peak', 'peak_inc', 'year', 'cum', 'before', 'never_pos', 'never', 'rebate', 'worst') for v in row[k]]])
            for i in range(10):
                dec_rows.append([s, a, t, i + 1, *[x for k in ('peak', 'year', 'cum', 'before', 'never_pos', 'never', 'payers', 'rebate', 'worst') for x in q(d[f'{k}_{t}'][:, i])], *q(d[f'peak_{t}'][:, i] / INCOME[i] * 100)])
        md += ['']
    d = load(s, 'none')
    md += ['### the share of each income decile in burden (scenario none, mean over paths, %)', '', LIMIT, '', '| set, year | ' + ' | '.join(f'D{i}' for i in range(1, 11)) + ' |', '|---|' + '---|' * 10]
    for t in SETS:
        for y in DY:
            md.append(f'| {t} y{y} | ' + ' | '.join(f'{100 * v:.1f}' for v in d[f'dshare_{t}_y{y}'].mean(0)) + ' |')
    md += ['', '### the worst decile (scenario none): the largest yearly aggregate burden and the rebate-sized figure, by decile, % of GDP (mean over paths)', '', '| set | ' + ' | '.join(f'D{i}' for i in range(1, 11)) + ' |', '|---|' + '---|' * 10]
    for t in SETS:
        md.append(f'| {t} largest yearly aggregate | ' + ' | '.join(f'{v:.3f}' for v in d[f'worst_{t}'].mean(0)) + ' |')
        md.append(f'| {t} mean peak x payers | ' + ' | '.join(f'{np.nanmean(d[f"rebate_{t}"][:, i]):.3f}' if np.isfinite(d[f'rebate_{t}'][:, i]).any() else 'n/a' for i in range(10)) + ' |')
    md += ['']
NO_AXES = "**Failure axes: no axes.** This is a burden study, not a failure study: it reports no political-failure or fund-failure flags, and \"never\" means not by the horizon."
md.insert(1, '')
md.insert(2, NO_AXES)
open(f'{D}/tables.md', 'w').write('\n'.join(md) + '\n')
for name, head, rows in (('burden_by_year', ['situation', 'scenario', 'set', 'measure', 'year', 'p10', 'mean', 'p90'], yr_rows),
                         ('burden_summary', ['situation', 'scenario', 'set'] + [f'{k}_{c}' for k in ('peak_gbp', 'peak_pct_income', 'peak_year', 'cum_years_income', 'years_before_positive', 'never_positive_pct', 'never_in_burden_pct', 'rebate_pct_gdp', 'worst_decile_pct_gdp') for c in ('p10', 'mean', 'p90')], sm_rows),
                         ('burden_by_decile', ['situation', 'scenario', 'set', 'decile'] + [f'{k}_{c}' for k in ('peak_gbp', 'year', 'cum', 'before', 'never_pos', 'never', 'payers', 'rebate_pct_gdp', 'worst_pct_gdp', 'peak_pct_income') for c in ('p10', 'mean', 'p90')], dec_rows)):
    with open(f'{D}/{name}.csv', 'w', newline='') as f:
        w = csv.writer(f)
        w.writerow(head)
        w.writerows(rows)
print('tables ok')
