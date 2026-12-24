"""244c: the small csv files and the two figures of `report.md` from `results.json`. Run from the repo root: python -I results/244c-l-diagnostics/tables.py"""
import json, csv
import matplotlib; matplotlib.use('Agg')
import matplotlib.pyplot as plt
d = json.load(open('results/244c-l-diagnostics/results.json')); O = 'results/244c-l-diagnostics'


def w(name, rows):
    with open(f'{O}/{name}', 'w', newline='') as f:
        keys = list(dict.fromkeys(k for row in rows for k in row)); wr = csv.DictWriter(f, keys, restval=''); wr.writeheader(); wr.writerows(rows)


r = lambda v, k=2: None if v is None else round(v, k)
# item 1: L by case, and the bridge
w('item1_cases.csv', [dict(x=v['x'], case=v['case'], fund_return_minus_gdp_growth_pp=r(v['fund_return_minus_gdp_growth_mean_pp']), political_failure=v['political_failure'], unmet_pct_gdp_years=r(v['unmet_pct_gdp_years_mean'], 1),
                           peak_year_median=v['peak_year_median'], peak_bn_median=round(v['peak_bn_median']), L_zero_at_100_share=v['L_zero_at_100_share'], **{f'L_bn_median_y{y}': round(c['median']) for y, c in v['L_bn'].items() if int(y) in (20, 40, 60, 100)},
                           **{f'L_pct_gdp_median_y{y}': r(c['median'], 1) for y, c in v['L_pct_gdp'].items() if int(y) in (20, 40, 60, 100)}) for v in d['item1'].values()])
rows = []
for k, v in d['item1'].items():
    if k.endswith('base') or '/spread' in k:
        p = v['peak_to_zero']
        for unit, key in (('bn', 'bn'), ('pct_gdp', 'pct_gdp')):
            if p[key]:
                rows.append(dict(x=v['x'], case=v['case'], unit=unit, paths_draining=p['paths'], years_peak_to_zero_mean=r(p['years_peak_to_zero_mean'], 1), **{c: r(a, 1) for c, a in p[key].items()}))
w('item1_peak_to_zero_bridge.csv', rows)
w('item1_bridge_windows_base.csv', [dict(x=v['x'], unit=u, window=win, **{c: r(a[win], 1) for c, a in v[f'bridge_{u}_mean'].items()}) for k, v in d['item1'].items() if k.endswith('/base') for u in ('bn', 'pct_gdp') for win in v['bridge_bn_mean']['fund_return']])
cols = ('political_failure', 'unmet_share_mean', 'unmet_pct_gdp_years_mean', 'unpaid_refund_share', 'L_backstop_share', 'L_backstop_draw_bn_mean', 's_empty_share', 'M1a_pct_gdp_years_mean', 'refunds_due_bn_mean', 'fund_return_geo_30', 'fund_return_geo_100')
w('item2_fund_return.csv', [dict(x=v['x'], case=v['case'], subset=s, corr_yearly=r(v.get('corr_fund_taxpayer_return_yearly_mean'), 3), **{c: r(u[c], 3) for c in cols}, L_pct_gdp_median_y30=r(u['L_pct_gdp_median']['30'], 1), L_pct_gdp_median_y60=r(u['L_pct_gdp_median']['60'], 1))
                            for v in d['item2'].values() for s, u in (('all paths', v), ('worst decile of taxpayer return, years 1-30', v['worst_decile_taxpayer_return']))])
w('item3_target_bridge.csv', [{k: (r(a, 3) if isinstance(a, float) else a) for k, a in v.items() if not isinstance(a, dict)} | {f'L_over_Lt_median_y{y}': r(a, 3) for y, a in v['L_over_Lt_median_by_year'].items() if int(y) in (20, 40, 60)} | {f'Lt_bn_y{y}': round(a) for y, a in v['Lt_bn_median'].items() if int(y) in (20, 40, 60)} |
                              {f'lA_bn_y{y}': round(a) for y, a in v['lA_bn_median'].items() if int(y) in (20, 40, 60)} | {f'nDD_bn_y{y}': round(a) for y, a in v['nDD_bn_median'].items() if int(y) in (20, 40, 60)} for v in d['item3'].values()])
w('item4_timing.csv', [dict(x=v['x'], case=v['case'], **{c: r(v[c], 3) for c in ('political_failure', 'unmet_share_mean', 'unmet_pct_gdp_years_mean', 'L_backstop_share', 'L_backstop_draw_bn_mean', 's_empty_share', 'unpaid_refund_share', 'unpaid_refund_bn_mean', 'receipts_total_bn_mean', 'refunds_total_bn_mean')},
                          unpaid_first_year_median=v['unpaid_refund_first_year_median'], L_draws_total_bn=r(v['L_draws_total_bn_mean'], 1), L_bn_median_y40=round(v['L_bn_median']['40']), L_bn_median_y60=round(v['L_bn_median']['60'])) for v in d['item4'].values()])
w('item4_L_draws_by_year_base_x5.csv', [dict(year=t + 1, **{f'{c}__{k}': r(d['item4'][f'x5/{c}']['L_draws_by_year_bn_mean'][k][t], 2) for c in ('base order', 'receipts before refunds', 'receipts one year late') for k in ('refunds', 'replacement')}) for t in range(100)])
w('item5_costs.csv', [dict(x=v['x'], o_bp=v['o_bp'], political_failure=v['political_failure'], unmet_share_mean=r(v['unmet_share_mean'], 3), unmet_pct_gdp_years=r(v['unmet_pct_gdp_years_mean'], 1), cost_paid_bn=round(v['cost_paid_bn_mean']), cost_over_opening_assets_bp=r(v['cost_over_opening_assets_bp'], 1),
                          cost_over_receipts_pct=r(v['cost_over_receipts_pct'], 2), L_draws_total_bn=round(v['L_draws_total_bn_mean']), cost_share_of_L_drawdown_pct=r(v['cost_share_of_L_drawdown_pct'], 1), L_bn_median_y40=round(v['L_bn_median']['40']), L_bn_median_y60=round(v['L_bn_median']['60']), unpaid_cost_share=v['cost_unpaid_share']) for v in d['item5'].values()])
w('L_series_x5.csv', [dict(year=t + 1, case=v['case'], **{k: round(v['series'][k][t], 2) for k in ('L_bn_median', 'L_bn_mean', 'L_pct_gdp_median', 'L_pct_gdp_mean')}) for k, v in d['item1'].items() if k.startswith('x5') for t in range(100)])

# figures (reference palette, light surface; direct labels and line styles carry identity as well as colour)
C = {'base': '#257de0', 'spread-1': '#f47230', 'spread0': '#00b894', 'spread+1': '#6a4ce2'}
yrs = list(range(1, 101))
plt.rcParams.update({'font.size': 9, 'axes.spines.top': False, 'axes.spines.right': False, 'axes.edgecolor': '#999999', 'axes.labelcolor': '#666666', 'xtick.color': '#666666', 'ytick.color': '#666666', 'text.color': '#191919'})
fig, ax = plt.subplots(1, 2, figsize=(10, 3.8))
b = d['item1']['x5/base']['series']
for a, k, u in ((ax[0], 'L_bn', 'L, £bn real'), (ax[1], 'L_pct_gdp', 'L, percent of GDP')):
    a.plot(yrs, b[f'{k}_median'], color=C['base'], lw=2, label='median path'); a.plot(yrs, b[f'{k}_mean'], color=C['base'], lw=2, ls='--', label='mean path')
    a.set_xlabel('year'); a.set_ylabel(u); a.grid(axis='y', color='#e6e6e6', lw=0.6); a.legend(frameon=False)
fig.suptitle('L at x = 5%, E0 (200 paths): the median path reaches zero in pounds, not only against GDP', fontsize=10, x=0.01, ha='left')
fig.tight_layout(); fig.savefig(f'{O}/fig1_L_base_x5.png', dpi=150); plt.close(fig)
fig, ax = plt.subplots(1, 2, figsize=(10, 3.8))
lab = {'base': 'base (fund = taxpayer market path, +3.1 pp over GDP growth)', 'spread-1': 'spread -1 pp', 'spread0': 'spread 0', 'spread+1': 'spread +1 pp'}
ls = {'base': '-', 'spread-1': ':', 'spread0': '-.', 'spread+1': '--'}
for a, k, u in ((ax[0], 'L_bn_median', 'median L, £bn real'), (ax[1], 'L_pct_gdp_median', 'median L, percent of GDP')):
    for c in C:
        a.plot(yrs, d['item1'][f'x5/{c}']['series'][k], color=C[c], lw=2, ls=ls[c], label=lab[c])
    a.set_xlabel('year'); a.set_ylabel(u); a.grid(axis='y', color='#e6e6e6', lw=0.6)
ax[0].legend(frameon=False, fontsize=8, loc='upper right')
fig.suptitle('Median L at x = 5% with the fund return set to GDP growth plus a spread (taxpayer paths unchanged)', fontsize=10, x=0.01, ha='left')
fig.tight_layout(); fig.savefig(f'{O}/fig2_L_spread_x5.png', dpi=150); plt.close(fig)
print('written')
