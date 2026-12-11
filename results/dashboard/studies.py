"""258c: the data of the study tabs and the full-run slot. Read by build.py (`studies(root)`); nothing here runs the model.
Every table is a csv of results/<study>/ copied as it stands (numbers as numbers, text as text, empty and nan as null, no rounding, no new statistic): {src, cols, rows}.
`verify(data, root)` rereads each csv with the csv module and fails unless every stored cell equals the file's (the check the brief asks for: numbers on the page equal the csv).
The full-run slot (`runs`) lists every results/final-run/*/outputs.json found, with the record of the run (README row, validation.md) and the cells of the headline tab (build.headline)."""
import csv, glob, hashlib, json, math, os, re

ROOT = os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..'))

# id: (csv under results/, the columns kept (None: all))
TABLES = {
    'hc_boundary': ('headline-corrected/boundary.csv', None),
    'hc_growth': ('headline-corrected/growth.csv', ('s', 'case', 'growth_median_pct', 'growth_mean_pct', 'growth_p10_pct', 'growth_p90_pct', 'target_pct')),
    'hc_by_x': ('headline-corrected/by_s_x.csv', None),
    'h247_boundary': ('headline-cases/boundary.csv', None),
    'h247_growth': ('headline-cases/growth.csv', ('s', 'growth_median_pct', 'growth_p10_pct', 'growth_p90_pct')),
    'h247_by_x': ('headline-cases/by_s_x.csv', ('s', 'x', 'success', 'success_lo', 'success_hi', 'fund_failure', 'fund_lo', 'fund_hi')),
    'wg': ('wealth-growth/boundary.csv', None),
    'ri': ('reinvest/summary.csv', None),
    'dc': ('double-count/mapping.csv', None),
    'gap': ('gap/summary.csv', None),
    'gap_shares': ('gap/gap_shares.csv', None),
    'gap_factors': ('gap/factor_gap_by_decade.csv', None),
    'ct': ('council-two/table_all.csv', ('case', 's', 'x', 'adverse', 'political_success', 'fund_failure', 'never_started', 'phi6_mean_y30', 'phi6_mean_y50', 'phi6_mean_y100', 'area_ratio_median',
                                           'years_to_complete_six_median', 'six_complete_share', 'deferral_years_median', 'deferral_size_median', 'reversals_per_path', 'reversal_share_paths',
                                           'L_over_Lstar_y50', 'L_over_Lstar_y100', 'L_zero_y100')),
    'cc': ('council-corrected/table_all.csv', ('case', 'code', 'reinvestment', 'x', 'scenario', 'paths', 'success', 'success_lo', 'success_hi', 'fund_failure', 'reversals_per_path', 'phi6_y30', 'phi6_y50', 'phi6_y100',
                                                'years_to_complete_six_med', 'growth_pct')),
    'cc_boundary': ('council-corrected/boundary.csv', None),
    'cr': ('council-rule/table_all.csv', ('case', 'x', 'political_success', 'fund_failure', 'T_six_0.9_p50', 'T_six_0.9_never', 'L_zero_year100', 'L_zero_ever')),
    'p2': ('phase-two/by_case_x.csv', ('case', 'label', 'x', 'political_success', 'fund_failure', 'unmet_share_pct_failing_med', 'T_six_0p5_med', 'T_six_0p5_never', 'T_six_0p9_med', 'T_six_0p9_never',
                                         'nine_replaced_end_pct', 'six_replaced_end_pct', 'phase_two_replaced_end_pct', 'L_zero_at_year100_share')),
    'p2_boundary': ('phase-two/boundary.csv', None),
    'p2_series': ('phase-two/series_by_case_x.csv', ('case', 'x', 'series', 'y10_med', 'y25_med', 'y50_med', 'y100_med')),
    'idx_boundary': ('index-sensitivity/boundary.csv', None),
    'idx_success': ('index-sensitivity/political_success.csv', None),
    'idx_fund': ('index-sensitivity/fund_by_decade.csv', None),
    'idx_rate': ('index-sensitivity/rate_distribution.csv', ('case', 'x', 'year', 'payers_m', 'head_mean_rate', 'wealth_wtd_rate')),
    'ld_L': ('l-diagnostics/L_series_x5.csv', None),
    'ld_cases': ('l-diagnostics/item1_cases.csv', None),
    'ld_bridge': ('l-diagnostics/item1_peak_to_zero_bridge.csv', None),
    'ld_return': ('l-diagnostics/item2_fund_return.csv', ('x', 'case', 'subset', 'political_failure', 'L_pct_gdp_median_y30', 'L_pct_gdp_median_y60')),
    'ld_target': ('l-diagnostics/item3_target_bridge.csv', ('x', 'n', 'paused_path_share', 'share_target_only', 'share_assets_only', 'share_either_alone', 'share_together_only', 'political_failure')),
    # 282c, block 1 (256c to 263c): the tables of the studies after 258c, each a csv of results/<study>/ as it stands (a column subset where the file is wide)
    'sr_boundary': ('council-stall/boundary.csv', None),
    'sr_all': ('council-stall/table_all.csv', ('case', 'code', 'reinvestment', 'x', 'scenario', 'paths', 'success', 'success_lo', 'success_hi', 'fund_failure_pct', 'held_share_paths', 'phi6_y30', 'phi6_y50', 'phi6_y100',
                                               'six_complete_share', 'years_to_complete_six_med', 'reversals_per_path')),
    'wc_head': ('welfare-check/headline.csv', None),
    'wc_sweep': ('welfare-check/sweep.csv', None),
    'nt_t': ('nine-taxes/t_217c.csv', ('growth', 'g', 'x', 'm', 'success', 'success_lo', 'success_hi', 'fund_failure', 'six_t50', 'six_t90', 'six_t100', 'six_never', 'nine_t50', 'nine_t90', 'nine_t100', 'nine_never_100', 'analytic_nine')),
    'nt_analytic': ('nine-taxes/analytic.csv', None),
    'nt_burden': ('nine-taxes/burden_217c.csv', None),
    'nt_caps': ('nine-taxes/sweep_caps.csv', None),
    'nt_sweep': ('nine-taxes/sweep.csv', ('g', 'tau0', 'ratio', 'x', 'm', 'success', 'fund_failure', 'M2_short', 'growth_pct', 'six_t100_med', 'nine_t100_med', 'nine_never')),
    'ef_tax': ('efficiency/per_tax.csv', None),
    'ef_scen': ('efficiency/scenario_grid.csv', None),
    'ef_wte': ('efficiency/wealth_tax_evidence.csv', None),
    'se_boundary': ('settlement/boundary.csv', ('label', 'design', 'boundary_x', 'ci_lo', 'ci_hi', 'seed1', 'seed2', 'seed3')),
    'se_designs': ('settlement/designs.csv', None),
    'se_stress': ('settlement/stress.csv', None),
    'fr_boundary': ('funding-ratio/boundary.csv', None),
    'fr_all': ('funding-ratio/table_all.csv', ('case', 'code', 'reinvestment', 'x', 'scenario', 'paths', 'success', 'success_lo', 'success_hi', 'fund_failure_pct', 'fr_held_share_paths', 'reversals_per_path', 'phi6_y30_mean', 'phi6_y50_mean',
                                               'phi6_y100_mean', 'six_complete_share', 'six_never_share', 'share_L_zero_from_year30', 'growth_pct')),
    # 282c, block 2 (265c to 270c)
    'rt_all': ('rate-trim/table_all.csv', ('rule', 'base', 'code', 'growth', 'x', 'scenario', 'success', 'fund_failure_pct', 'six_complete_year_median', 'ratio80_median', 'share_in_band_years91_100', 'share_above3_years91_100', 'band_reached_share', 'mu_end_median',
                                          'mu_share_at_floor_year100', 'wte_pct_y91_100_median', 'M1a_pct_gdp_y91_100_median')),
    'rt_cmp': ('rate-trim/compare.csv', None),
    'tz': ('tolerant-zone/zones.csv', None),
    'rv_all': ('reentry-valve/table_all.csv', ('case', 'desc', 'code', 'x', 'scenario', 'paths', 'success_A', 'success_A_lo', 'success_A_hi', 'success_B', 'fund_failure', 'fund_lo', 'fund_hi', 'fired_share', 'cannot_fire_share', 'reversals_model', 'reversals_incl_valve', 'six_final_never')),
    'rv_fa': ('reentry-valve/false_alarm.csv', None),
    'cl': ('corporate-levy/cases.csv', ('growth', 'form', 'L', 'eps', 'b', 'boundary_200', 'boundary_1000', 'ci_low', 'ci_high', 'success_x5', 'fund_failure_x5', 'realised_growth_pct', 'six_complete_share_x5', 'six_years_mean')),
    # 282c, block 3 (266c to 281c)
    'ro_boundary': ('retirement-order/boundary.csv', None),
    'ro_curves': ('retirement-order/success_curves.csv', None),
    'ro_break': ('retirement-order/breakeven.csv', None),
    'wr_flips': ('welfare-risk/flips.csv', None),
    'wr_sweep': ('welfare-risk/sweep.csv', ('case', 'revenue_multiple', 'price_of_risk', 'system', 'rate', 'cew_bp', 'total_bp_p95_o20')),
    'sd_det': ('stall-detector/detectors.csv', ('detector', 'family', 'false_alarm_share_ever_fired', 'false_alarm_active_path_year_share', 'fund_failure_pct_none', 'fund_failure_pct_stall_mean', 'success_none', 'success_stall_mean', 'years_to_complete_six_none', 'A1_missed_share', 'A2_missed_share', 'A3_missed_share', 'A4_missed_share')),
    'sd_trade': ('stall-detector/tradeoff.csv', None),
    'sd_s2': ('stall-detector/stage2.csv', ('case', 'code', 'x', 'scenario', 'paths', 'success', 'success_lo', 'success_hi', 'fund_failure_pct', 'active_path_year_share', 'missed_share', 'years_to_complete_six_med')),
    'np_x': ('non-payers/crossing.csv', ('case', 'reading', 'life_cycle_weight', 'year', 'cross_share_of_nonpayers', 'crossers_m', 'added_base_pct_of_payer_wealth', 'added_taxweight_pct')),
    'p2': ('phase-two-pace/success.csv', None),
    'we_flips': ('welfare-extension/flips.csv', None),
    'we_betas': ('welfare-extension/betas.csv', None),
    'we_sweep': ('welfare-extension/sweep.csv', ('case', 'revenue_multiple', 'pricing', 'theta', 'system', 'rate', 'cew_bp', 'cew_lo', 'cew_hi', 'gap_flat_bp')),
}
# 282c: what each new tab says about its study. Words, taken from the study's own report; the run id, brief and commit are the study's (the run's head commit on GitHub Actions, or the commit that added the files for a study that ran no workflow).
# Fields: study (tab name in the page), brief, run (id or the reason there is none), commit, says, caveats (a strip each), superseded (strips naming the later study), paths (a short statement of paths and seeds).
META = {
    'Stall rules': dict(brief='256c', folder='council-stall', run='47327672594 (read through 47332482575)', commit='26660cad', paths='200 paths, one seed (20261118); 1,000 paths for P0, G1 and S4 at the three x nearest each passive boundary',
        says='Rules that hold new tax cuts during a long stall in wealth growth (S1 to S5) show success near 100% because they also hold back the commitments that could be missed, so success has to be read beside how much replacement is delivered. The 5-year stall detector fires in about every path, so the six taxes complete 2 to 4 times later (1.1%, x 3: 75 years against 34 for the passive plan). No pace is recommended. S4 at 1,000 paths: fund failure 0.00% in none and A1 to A4 at both growths.',
        caveats=['Success is near 100% by construction for a rule that holds cuts: read it only beside delivered replacement (six taxes replaced by year 30 and 50, years to complete the six).',
                 'A 1,000-path interval is about 2.7 points at 75%; at 200 paths about 6 points. Only S4 was run at 1,000 paths.',
                 'S3 is partial: the waterfall change the brief asked for is outside the study, so S3 here is only "new cuts stop in a detected stall".']),
    'Welfare check': dict(brief='259c', folder='welfare-check', run='none: a stand-alone script run by hand (about 135 s) before the Actions rule; the report gives the command', commit='ea534389', paths='20,000 paths (10,000 in the revenue sweep), 200 bootstrap draws',
        says='At equal expected revenue, with receipts valued at a safe rate, the flat symmetric WDT costs the taxpayer less than the income tax and the stock wealth tax (and than the consumption tax, except at 2.1% growth), and more than capital gains tax with full deferral at 1.1% and 2.1% growth. The lead disappears when the state\'s risk is priced: valued at the market price the ranking reverses and the stock and consumption taxes are cheapest. The old paper\'s 2% of wealth a year is out of reach in the multi-year model.',
        caveats=['A stylised taxpayer: one risky asset, 30 years, no portfolio choice, no interim consumption. It is not a model v3 run.',
                 'Cost is certainty-equivalent wealth against no tax over 30 years; 100 basis points is one percentage point. The intervals are a path bootstrap and cover path sampling only, not parameter uncertainty.',
                 'A rate above 99% is "out of reach" (the system cannot raise the revenue). Read the high-revenue rows as direction, not size.']),
    'Nine taxes': dict(brief='260c', folder='nine-taxes', run='47327547359 (the first run, 47292378877, failed at stage B and produced no results)', commit='a65df28e', paths='1,000 paths by three seeds (3,000 per cell) for the 217c schedule; 200 paths, seed 1, for the sweep',
        says='At the 217c design (six taxes in 10 years at x 10, phase two at m 0.1) the nine taxes need 110 years if fully funded, beyond the model\'s 100 years; in the runs the nine are not fully replaced within 100 years in any growth case. The six are fully replaced in about 15 years in the median path at x 10. A faster phase two (m 1.0) takes 25 years but only 0.1% to 19% of paths pass the political test.',
        caveats=['Most cells are censored at 100 years: the mean over paths that finish leaves out the paths that stop, so read every time beside its never-share.',
                 'The 2% cap on the wealth-tax equivalent (M2) is below what the three phase-two taxes and the nine would need, so a schedule cannot raise them on its own base.',
                 'The brief\'s sweep ratio 0.1 could not be built; 0.15 replaces it.']),
    'Efficiency table': dict(brief='261c', folder='efficiency', run='none: research and arithmetic, no model run', commit='533305bb', paths='no paths: literature values and arithmetic',
        says='The literature does not support one number for the efficiency gain of replacing the nine taxes with the WDT. It supports a comparison per pound of revenue and a list of what would flip the sign. Sourced marginal excess burdens of the taxes to be replaced run from 0.24 (consumption) to 0.83 (company income) per £1; no number was found for council tax, business rates, capital gains tax and inheritance tax.',
        caveats=['No model run. Most sources were read at the abstract or search-snippet level; a number that could not be sourced is left blank, not guessed.',
                 'Several figures come from Australian or Scandinavian studies, not UK ones, and the cost side of a wealth tax is large and uncertain.']),
    'Settle in cash': dict(brief='262c', folder='settlement', run='47403846737 (read by 47408218258)', commit='1c27a3d6', paths='stage A 200 paths, seed 1; stage B 1,000 paths by three seeds (3,000 pooled)',
        says='Settling the whole pension lien in the year it arises (f = 1, drawn from the pension) does not move the 75% boundary beyond its interval: 3.272 against 3.272 at 1.1% and 5.338 against 5.356 at 2.1%. The 251c and 255c boundaries are not an artefact of deferring the settlement.',
        caveats=['The reinvestment share s is held fixed at the 255c corrected values; the 3,000-path boundary interval is about 0.2 x at 1.1% and 0.4 x at 2.1%.']),
    'Funding-ratio pace': dict(brief='263c', folder='funding-ratio', run='47405012226 (read by 47408349542)', commit='15e39afb', paths='stage 1 200 paths, seed 20261118; stage 2 1,000 paths for P0, G1, FR3 and FR4',
        says='A pace rule that holds a step when the fund\'s cover of committed replacement falls under a margin (FR3 and FR4) reaches zero fund failure at x 3 in A1 and A2 at both growths, and lifts the 75% boundary above x 8 at 1.1%. The cost is in the tail: at 1.1% the six take 41 and 39 years on average against 34 passive, 6% and 7% of paths never finish in 100 years, and stop-and-go reversals rise to 3.0 and 1.9 per path against 0.26.',
        caveats=['Success counts unmet commitments; a held step is a deferral, not an unmet commitment, so part of the gain in success is the plan not being made.',
                 'At 200 paths a zero fund failure means "below about 1%", not zero; at 1,000 paths below about 0.4%. A 1,000-path interval at 75% success is about 2.7 points.',
                 'Case names FR2_H10 to FR2_win3 are one-at-a-time variants of FR2; the definitions of FR1 to FR5 are the study\'s implementation choices.']),
    'Rate trim': dict(brief='265c', folder='rate-trim', run='47340781847 (read through 47404372239)', commit='ba3ac3f0', paths='200 paths, one seed (20261118), directional only',
        says='A council that trims the tax rate only once the six taxes are fully replaced does not settle the long reserve in 100 years at any x in range: the median reserve over its target after year 80 stays above 10 (10.9 to 46.1) in all 50 trimmed cells, the rate multiplier reaches its floor of 0.25 in most paths, and only 3.5 to 21% of paths spend 10 years in the 1.5 to 3 band. Without a stall success is 1.1 to 4.5 points lower than the same cell without a trim; in a late stall (A1L, A2L) a trim leaves the reserve lower, so more paths run dry and at 2.1% growth fund failure rises (A2L 3.0 to 4.2% against 1.75%). No pace is recommended.',
        caveats=['200 paths: a difference of 0.5% in fund failure is one path. Other seeds, 1,000 paths and a floor below 0.25 were not run.',
                 'The brief set the floor at 0.25 of today\'s rate; if an equilibrium rate exists it is below that floor. L/L* after year 80 is the study\'s reading; L by decade is in its results.json, not here.']),
    'Tolerant zone': dict(brief='267c', folder='tolerant-zone', run='none: the study took 20 seconds and ran in the session, not on Actions', commit='3a9e8788', paths='1,000 paths, seed 20261118',
        says='For a single £20m holding on Route C, with the model\'s run settings, misdeclaring by up to about 10% either way (0.90 to 1.13 of the true value) changes the net tax paid by less than 2 points of honest terminal wealth. Understating to 0.78 is punished through refunds forgone and terminal wealth, not through net tax. The v3 zone is far narrower than v1\'s (0.10 to 1.85); the study states that difference and could not explain it.',
        caveats=['The model has no enforcement probability, no penalty and no choice of alpha (it is a fixed strategy), and consumption is 0 in the settings as run: the sign of the net-tax effect depends on consumption.',
                 'The household arm and the 255c corrected growth never reach this line; g1 and g2 add the 255c extra gain to the line\'s growth by hand. An edge at the end of the alpha grid means the zone runs past it (shown as a share).']),
    'Re-entry valve': dict(brief='269c', folder='reentry-valve', run='47414218001 (read by 47423604744)', commit='6ba93418', paths='200 paths (stage 1); 1,000 paths at x 4 (1.1%) and x 6 (2.1%) (stage 2)',
        says='Verdict: no, not as specified. A re-entry valve cuts fund failure by about half in the stall scenarios but leaves it above zero in every valve and scenario cell at 1,000 paths, and it fires in 28 to 32% of paths with no stall (the brief\'s limit was 10%; 91 to 98% in A3). The trigger does not tell a stall from an ordinary path. The best cell is the pace governor G1 with the first valve at r 0.5.',
        caveats=['Success A counts a valve use as a restoration (the model\'s own convention); success B counts it as a failure. The gain from a valve depends on which is used; both are shown.',
                 'A 1,000-path interval is about 2.7 points at 75%; at 200 paths about 6. The artifact\'s sha256 was not compared with the log\'s.']),
    'Corporate levy': dict(brief='270c', folder='corporate-levy', run='47415419120 (read through 47488812119)', commit='d1fadc03', paths='one seed (20261118): 200 paths at x 2 to 8, then 1,000 paths at the three x nearest each boundary',
        says='The corporate levy is the largest single lever in the model after growth, and the register\'s 2.77 to 2.88% of GDP barely matters. At 1.1% growth the 75% boundary is 3.40 (3.20 to 3.61) at the register levy of 2.82% and below 2 with no levy; at 2.1% it is 5.52. A levy that starts only when corporation tax is retired removes the cash the fund needs early: the boundary falls below 2 at 1.1%. Shareholders bearing part of the levy lowers the boundary. The levy changes how many paths complete the six, not how fast.',
        caveats=['One seed: the boundaries carry single-seed intervals (about 0.2 x at 1.1% and 0.3 to 0.4 at 2.1%), unlike the three-seed 255c headline. The register point reproduces 255c within that interval (3.40 and 5.52 against 3.27 and 5.34).',
                 'The phased-in boundaries (form b) are approximate: 13 to 20% of paths still moved their retirement year in the last pass. Pass-through cost uses a fixed net financial wealth of 0.866 of GDP, which overstates the cut as wealth grows. The levy does not reach households in the base case.']),
    'Retirement order': dict(brief='266c', folder='retirement-order', run='47488855154 (read through 47491787892)', commit='1054189b', paths='200 paths, one seed (20261118); 1,000 paths for the extreme orders at the three x nearest each boundary',
        says='At equal pound pace the order in which the six taxes are retired does not matter, by construction: the six bases are fixed shares of GDP, so D depends on the pounds retired, not on which tax they came from (boundary 3.17, interval 2.8 to 3.5, at 1.1% growth; 4.94, 4.2 to 5.7, at 2.1%). One tax at a time at a fixed step does matter, through the shape of D. The model\'s own rule is parallel, equal percentage: the lever that says ascending is read by no code.',
        caveats=['The orders (property, business, transaction first) are the study\'s own definitions. The wealth-following switch is off, so a base that falls after its tax is cut is not carried; growth effects are in the study\'s section 4 and the break-even table.',
                 'Shown: the boundary, success curves and break-even csv. The study\'s table_all.csv (131 KB, 40 columns) and the six-only folder (276c) are not on the page; see the folder.']),
    'Welfare risk': dict(brief='271c', folder='welfare-risk', run='none: the study took 141 seconds and ran in the session, not on Actions', commit='469ab47d',
        paths='20,000 paths, 200 bootstrap draws, gamma 2, 30 years, lognormal returns',
        says='Once the state\'s risk is priced at any price the evidence supports, the flat WDT is not the cheapest system for the taxpayer, nor is the progressive one, unless there is no extra growth. At the model\'s revenue level the cheapest is CGT with full deferral up to a price of about 0.3 to 0.5 of the market price, then the consumption tax, then at the full market price the stock wealth tax. The ranking flips inside the supported range, so it depends on the price. theta is the share of the market price of the asset\'s risk charged to the state\'s receipts.',
        caveats=['The intervals cover path sampling only, not parameters. Ties: at the central price the flat WDT, the two income taxes, the progressive WDT and the stock tax are within 36 bp of each other.',
                 'The author is to judge the inference of theta (decisions, 2026-12-05). Superseded in part by 281c for CGT with the death uplift and risk priced per system (tab Welfare extension). The page shows the sweep as a column subset.']),
    'Stall detector': dict(brief='272c', folder='stall-detector', run='47414333803 (the sweep and its stage 2, one run)', commit='2e42c8ac', paths='200 paths for the 34-detector sweep; 1,000 paths for stage 2 (P0, G1, the 256c S1G1 and the best two)',
        says='Best detector D5_n10_m8: the hold is on in 13% of no-stall path-years; years to complete the six 33, against 56 for the 256c S1G1 and 30 for G1; fund failure 0.0 to 0.3% at 1,000 paths in all 20 cells. It is not free: it misses 30 to 49% of the one-off falls and reacts about 10 years late to the long stalls. On the strict reading (the hold ever fires in 100 years) no detector is under 20% (best 39%). No pace is recommended.',
        caveats=['The 75% line fails under a stall in A3 at 1.1% x4 and 2.1% x5 (65.8% and 51.6%) and in A1 (68.2% and 67.6%), where S1G1 holds about 99%.',
                 'The page shows a subset of the detector columns and of stage 2; the study\'s tables.md has the rest.']),
    'Non-payers': dict(brief='273c', folder='non-payers', run='none: ran in the session in about 10 seconds', commit='fb3e2c61', paths='a deterministic cohort calculation, no paths',
        says='Leaving non-payers out is not harmless for the tax base and is second order for the boundary. Net of turnover, the people who cross the threshold add 3.6 to 4.4% of payer wealth at 1.1% growth and 4.9 to 6.3% at 2.1% by year 30, and nothing at zero growth. On a revenue weight (a proxy) the addition is 0.6 to 0.8% and 0.9 to 1.2%. The household arm therefore understates the base a little, on the conservative side of the boundary.',
        caveats=['Data: ONS Wealth and Assets Survey Round 8, Table 2.11 (integer percentages as printed). The household equivalent of W_min (£150,000) is £267,412.',
                 'Net counts growth alone (ranks fixed); gross follows the age gradient and is an upper bound on crossers, not an addition to the base. Reading A puts the extra growth on all wealth, B on net financial and pension (254c).']),
    'Phase-two pace': dict(brief='277c', folder='phase-two-pace', run='47521753641 (read through 47526479658)', commit='3eef4186', paths='the first 1,000 of 10,000 paths, seed 20261118; the 268c council (G1, the D5_n10_m8 hold, levy 2.82% of GDP)',
        says='Phase-two pace accounts for all of 268c\'s one-at-a-time against parallel gap, and more. At equal phase-two pace the ascending order is better than parallel, not worse: by 5.9 points in situation (a) at 268c\'s step (n 4) and by 0 to 1.5 points in (b). The pace term is 31 points in (a) at n 4. The price of the slower phase two is that the nine taxes are not replaced within 100 years at the n that reach 75%. Which pace to take is a council decision.',
        caveats=['Success is no political failure in 100 years, not the 268c measure of no unmet committed replacement. The Wilson 95% interval is about 2.7 points at 75%.',
                 'asc-fast is the 268c rule; asc-matched has phase two at 0.1 of x_par; par is the parallel rule. The paired pace and order splits are in the study\'s tables.md, not in a csv.'],
        superseded=['Supersedes 268c in part. The one-at-a-time against parallel gap of 268c (the council tables in tab Full runs) is a phase-two pace effect, not an order effect: see this tab (277c).']),
    'Welfare extension': dict(brief='281c', folder='welfare-extension', run='47549474117 (started; its artifact was not downloaded, the figures are from the by-hand run)', commit='07189e0', paths='20,000 paths, 200 paired bootstrap draws, gamma 2, 30 years, cases g0, g11, g21; revenue 1, 2 and 3 times the model level',
        says='CGT with the death uplift is not the cheap comparator that 259c\'s and 271c\'s full-deferral CGT is: with nothing realised it raises nothing at any rate, and with 3% or 10% realised it needs a far higher rate (58% and 27% against 18%) and costs the taxpayer more in every reachable cell. Charging each system for its own market risk moves most flip prices against the flat WDT. At price 0 the flat WDT is still not the cheapest. The study chooses no price of risk.',
        caveats=['The file sha256 of the by-hand run and the Actions artifact were not compared (the agent network blocks the artifact store).',
                 'The page shows the sweep as a column subset; one price (one_price) and per-system prices (own_beta) are the two pricing rules.']),
}
# a study with no table to show: one line each, with its finding (words from its report)
NOTABLE = [
    dict(study='257c robustness set', folder='robustness', brief='257c', run='47293043610', commit='6d003be7', finding='G1 beats the passive plan in 54 of 54 pairs (gain 2.0 to 11.7 points); G2 (k 3) adds 1 to 1.5 points and G3 nothing; 10,000 paths (ten 1,000-path chunks) confirm both boundaries (3.29 at 1.1% and 5.29 at 2.1%); all classes at 2.1% cross 75% at x 16.3; the four-field difference at s = 0 is the 241c dead-line floor, one path.',
         why='its results are in tables.md and three small json files, not in a csv'),
    dict(study='274c declaration runs', folder='tolerant-zone', brief='274c', run='none: run by hand, driver compare_274c.py', commit='19833fa', finding='O7 and OD1 before and after the run settings (a hazard of 0.05 and c 0.035 on an all-Route-C line): in S_low the O7 zone edges move from 0.595 and 1.709 (old) to 0.700 and 2.044; with the 8% Route C share they are 0.500 and 4.994. 10,000 paths, seed 20261118.',
         why='its results are in 274c-comparison.md and a json, not in a csv'),
    dict(study='278c batch dependence', folder='batch-dependence', brief='278c', run='none: run by hand', commit='db4398ad', finding='A household-arm path depends on its batch through two things in the code: a batch-wide gate in the lien settlement (any lien in the call rescales every line, moving prices by an ulp) and an exact-zero test on dust in the assessment that enlarges it. Classification: a rounding-level difference that later grows; no value of one path flows into another.',
         why='its results are in json and a report, not in a csv'),
]
# what a case letter or code means, from the reports of the study (a label, not a number)
IDX_CASES = {'a': 'GDP per head (the model)', 'b': 'mean wealth per adult', 'c': 'median wealth per adult', 'd': 'fixed real pounds (no indexation)', 'f': 'GDP per head times wealth drift (one-sided)'}
P2_CASES = {'a': 'as now', 'b': 'six taxes only', 'c': 'half pace (m 0.05)', 'd': 'gated', 'e': 'double pace (m 0.2)'}
README_ROW = re.compile(r'^\|\s*`results/final-run/([^`/]+)/`\s*\|\s*([^|]*)\|\s*([^|]*)\|\s*([^|]*)\|\s*([^|]*)\|')


def cell(v):
    """A csv cell as the page keeps it: a number as a float, empty and nan as null, anything else as text."""
    if v is None or v.strip() == '' or v.strip().lower() == 'nan':
        return None
    try:
        f = float(v)
    except ValueError:
        return v
    return f if math.isfinite(f) else None


def table(rel, cols=None, root=ROOT):
    with open(os.path.join(root, 'results', rel), encoding='utf-8', newline='') as fh:
        rd = csv.reader(fh)
        head = next(rd)
        keep = [h for h in head if cols is None or h in cols]
        if cols is not None and set(cols) - set(head):
            raise ValueError(f'{rel}: no column {sorted(set(cols) - set(head))}')
        ix = [head.index(h) for h in keep]
        rows = [[cell(r[i]) for i in ix] for r in rd if r]
    return dict(src='results/' + rel, cols=keep, rows=rows)


def readme_rows(root=ROOT):
    """The README table of results/final-run: folder -> (brief, run id, sha, status). A folder the README does not list gets no row."""
    out = {}
    p = os.path.join(root, 'results', 'final-run', 'README.md')
    if os.path.exists(p):
        for line in open(p, encoding='utf-8'):
            m = README_ROW.match(line)
            if m:
                out[m.group(1)] = tuple(re.sub(r'[*`]', '', g).strip() for g in m.groups()[1:])
    return out


def run_record(folder, root=ROOT):
    """validation.md and run-record.md of one run folder: the validator result, and the sha256 the record states (the page also computes the file's own)."""
    d = os.path.join(root, 'results', 'final-run', folder)
    val = open(os.path.join(d, 'validation.md'), encoding='utf-8').read() if os.path.exists(os.path.join(d, 'validation.md')) else ''
    rec = open(os.path.join(d, 'run-record.md'), encoding='utf-8').read() if os.path.exists(os.path.join(d, 'run-record.md')) else ''
    m = re.search(r'\b(PASS|FAIL)\b[^.\n]*?(\d+) errors?(?:, (\d+) warnings?)?', val)
    sha = re.search(r'sha256[`:\s]*`?([0-9a-f]{64})', val) or re.search(r'sha256[`:\s]*`?([0-9a-f]{64})', rec)
    title = rec.splitlines()[0].lstrip('# ').strip() if rec else ''
    return dict(validator=(m.group(0) if m else None), errors=(int(m.group(2)) if m else None), warnings=(int(m.group(3)) if m and m.group(3) else None),
                sha_stated=(sha.group(1) if sha else None), has_validation=bool(val.strip()), title=title)


def runs(headline, root=ROOT):
    """Every results/final-run/*/outputs.json: record, README status, the five points and the headline cells. `headline` is build.headline (path, commit) -> dict."""
    rd, out = readme_rows(root), []
    for f in sorted(glob.glob(os.path.join(root, 'results', 'final-run', '*', 'outputs.json'))):
        folder = os.path.basename(os.path.dirname(f))
        raw = open(f, 'rb').read()
        doc = json.loads(raw.decode('utf-8')); arm = doc['run'].get('arm') or {}
        h = headline(f)
        brief, run_id, sha, status = rd.get(folder, (None, None, None, None))
        low = (status or '').lower()
        baseline = 'no' if ('not a baseline' in low or 'superseded' in low) else 'reproduces' if 'reproduces' in low else 'yes' if 'current' in low else 'unlisted'
        pts = [dict(point=t['point'], status=t.get('status'), shortfalls=sorted((t.get('shortfalls') or {}).keys())) for t in (arm.get('targets') or [])]
        out.append(dict(folder=folder, file=os.path.relpath(f, root).replace(os.sep, '/'), sha256=hashlib.sha256(raw).hexdigest(), bytes=len(raw), brief=brief, run_id=run_id, commit=sha, readme_status=status, baseline=baseline,
                        size=arm.get('size'), seed=doc['run'].get('seed'), paths=doc['run'].get('paths'), draws=doc['run'].get('level2_draws'), run_date=doc['run'].get('run_date'), status=doc['run'].get('status'),
                        gains=arm.get('gains'), met=arm.get('met'), failed=list(arm.get('failed') or []), points_in_file=arm.get('points') or [], targets=pts, record=run_record(folder, root),
                        cells=h['cells'], missing=h['missing'], schedules=h['schedules'], horizons=h['horizons'], bands=h['bands']))
    return out


COUNCIL_CASES = ('council', 'P0', 'G1', 'P0par')
COUNCIL_FIELDS = ('p10', 'median', 'mean', 'p90', 'never_share')


def council(root=ROOT):
    """268c: every results/final-run/*/council.json (a council-scenario record, not a model outputs file). Cells are the record's own numbers: success and fund failure shares for every case and scenario;
    p10, median, mean, p90 and never share of every measure for the four cases in the base scenario and for the council in the adverse ones."""
    rd, out = readme_rows(root), []
    for f in sorted(glob.glob(os.path.join(root, 'results', 'final-run', '*', 'council.json'))):
        folder = os.path.basename(os.path.dirname(f))
        raw = open(f, 'rb').read()
        doc = json.loads(raw.decode('utf-8'))
        brief, run_id, sha, status = rd.get(folder, (None, None, None, None))
        shares, rows = [], {}
        for r in doc['stats']:
            if r['measure'] in ('political_failure', 'fund_failure'):
                shares.append([r['case'], r['scenario'], r['measure'], r['share'], r['share_lo'], r['share_hi']])
            elif r['measure'] != 'started' and (r['scenario'] == 'none' or r['case'] == 'council'):
                rows.setdefault(r['case'] + '|' + r['scenario'], []).append([r['measure'], r['decade_end_year']] + [r.get(k) for k in COUNCIL_FIELDS])
        out.append(dict(folder=folder, file=os.path.relpath(f, root).replace(os.sep, '/'), sha256=hashlib.sha256(raw).hexdigest(), brief=brief, run_id=run_id, commit=sha, readme_status=status,
                        label=doc['label'], paths=doc['paths'], x=doc['x'], seed=doc['seed'], shares=shares, rows=rows))
    return out


def studies(headline, root=ROOT):
    t = {k: table(rel, cols, root) for k, (rel, cols) in TABLES.items()}
    return dict(tables=t, idx_cases=IDX_CASES, p2_cases=P2_CASES, runs=runs(headline, root), council=council(root), meta=META, notable=NOTABLE)


def verify(data, root=ROOT):
    """Fail unless every stored table cell equals the csv's (an independent reread), every stored table has all its rows, and every run's stored sha256 is the file's. Returns the number of cells compared."""
    n = 0
    for k, tb in data['tables'].items():
        with open(os.path.join(root, tb['src']), encoding='utf-8', newline='') as fh:
            rows = list(csv.reader(fh))
        head, body = rows[0], [r for r in rows[1:] if r]
        if len(body) != len(tb['rows']):
            raise ValueError(f'{k}: {len(tb["rows"])} rows stored, {len(body)} in {tb["src"]}')
        for i, (a, b) in enumerate(zip(tb['rows'], body)):
            for c, v in zip(tb['cols'], a):
                want = cell(b[head.index(c)])
                if want != v:
                    raise ValueError(f'{k} row {i} column {c}: stored {v!r}, csv {b[head.index(c)]!r}')
                n += 1
    for r in data.get('council', ()):
        raw = open(os.path.join(root, r['file']), 'rb').read()
        if hashlib.sha256(raw).hexdigest() != r['sha256']:
            raise ValueError(f'{r["folder"]}: sha256 differs from the file')
        got = {(q['case'], q['scenario'], q['measure'], q['decade_end_year']): q for q in json.loads(raw.decode('utf-8'))['stats']}
        for case, adv, m, *v in r['shares']:
            if v != [got[case, adv, m, None][k] for k in ('share', 'share_lo', 'share_hi')]:
                raise ValueError(f'{r["folder"]} {case} {adv} {m}: share differs from the file')
            n += 3
        for key, rows in r['rows'].items():
            case, adv = key.split('|')
            for m, dec, *v in rows:
                if v != [got[case, adv, m, dec].get(k) for k in COUNCIL_FIELDS]:
                    raise ValueError(f'{r["folder"]} {key} {m} {dec}: differs from the file')
                n += len(v)
    for tab, m in data.get('meta', {}).items():      # 282c: every new tab names its study's run id, brief and commit, says what the study says, and its folder exists
        miss = [k for k in ('brief', 'run', 'commit', 'says', 'folder', 'paths') if not m.get(k)]
        if miss or not m.get('caveats') or not os.path.isdir(os.path.join(root, 'results', m['folder'])):
            raise ValueError(f'tab {tab}: study record incomplete ({miss})')
    for r in data['runs']:
        if hashlib.sha256(open(os.path.join(root, r['file']), 'rb').read()).hexdigest() != r['sha256']:
            raise ValueError(f'{r["folder"]}: sha256 differs from the file')
    return n
