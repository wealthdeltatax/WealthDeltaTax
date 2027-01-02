# Parameter provenance: a source, a date and a status for every number the model reads

Brief 375c (K. Ogata with the guru, 2026-12-11), stages S1 to S3. A critic's "here is the right number" should be a one-line change: this table says, for each numeric input, what the value is, where the repo says it comes from, when, how wide the evidence is and what kind of evidence it is. **No value is changed by this table, and no model run was made.**
**Generated (394c):** `python3 -I project/tools/build_parameter_provenance.py` rewrites this file and the csv from the register, `levers.json`, the pack manifest and the source tables of `model-specs/inputs.md`; the hand-kept columns (evidence kind, ledger and lever-register links, notes, the lever rows) are in `parameter-provenance-curated.csv`; a test fails when the committed files differ from the output.
The sibling `parameter-provenance.csv` has the same rows with the full source text and a note column. A test (`tests/model/data/test_parameter_provenance.py`) fails if a parameter in a parameter file has no row, if a row has no parameter, if a value drifted from its file, or if a status is not one of the four.

## What this table is, and is not

- **Sources are the repo's own record.** Every source below is copied from the input register (`model-specs/inputs.md` and `inputs-added/`), the lever register, the assumptions ledger or the pack manifest, with the date and URL that record gives. **I did not re-read any source for this table**: "date" is the access date the register records, not a date this table was checked. Where the record names no source, the row says so.
- **Status** is a rule applied to what the repo records, not a new judgement (rules below). "Not evidenced" is a valid status: it marks an input with no recorded source, which the swept range stands in for.
- **Range** is the register's own Low and High (the spread across studies where they disagree; no study is preferred, and the swept range is that spread). Levers carry their grid or default instead.

Parameter files covered (the brief named `WDT_Params.toml`, which no longer exists; these are what the model reads now):
1. `data/input-register/inputs.json`: the input register, one row per input (376).
2. `model/model_v3/levers.json`: the levers' defaults and grids, one row per numeric or choice lever, the `axes` grids and `threshold_path` entries one row each (154); the `*_note` fields and `pack_mappings` are text and mappings, not values.
3. `data/country-packs/GBR/`: the country pack's data files, one row per file, with the manifest's source, date and licence (11 files). The numbers inside the CSVs are published data; they are not listed one by one.
**Not covered:** numbers fixed in code (tolerances, phase counts, the `N_PHASE` 10, solver bounds) are in `model-specs/assumptions-ledger.md` where they scale or normalise something, and are otherwise not inventoried; `results/292c-headline/` holds a driver, no parameter file; `model-specs/hand-picked-point-draft.md` is a draft of a point, not an input file.

## Status rules

| Status | Rule (mechanical, from the repo's records) |
|---|---|
| data | register row not marked (J), citing only sources whose record names a held file, a dataset, a table or an official statistics series; a pack file the manifest names; an environment lever whose lever-register row names an input row or says sourced |
| literature | register row not marked (J), citing at least one source that is a paper, report or web page |
| assumption | register row marked (J) (judgement), whether or not it also cites sources; a policy lever (a design choice, lever-register section 2); an environment lever with no evidence named |
| not evidenced | register row with no source and not marked (J); an effect lever (assumed, default zero), a judgement constant or a lever with no lever-register row; a pack file the manifest does not name |

Because "assumption" takes every (J) row, a (J) row that rests on a dataset (for example I-D4a, the wealth-to-GDP ratio from the ONS survey) is "assumption" here; its `sources` column still lists the data it rests on. The note column in the csv says so.

## Counts (S1)

| Kind | Rows | data | literature | assumption | not evidenced |
|---|---|---|---|---|---|
| register inputs | 376 | 133 | 75 | 156 | 12 |
| levers | 154 | 0 | 0 | 53 | 101 |
| pack files | 11 | 10 | 0 | 0 | 1 |
| all | 541 | 143 | 75 | 209 | 114 |

Of the 376 register inputs, 78 cite no source: 66 are marked (J) (judgement, "assumption") and 12 are "not evidenced". 19 register rows have no single central value (text or list rows); their value cell is empty.

## The rows with no source (394c)

165 rows cite no source. Each has a tag from the register's own text: **J** (judgement, with the register's stated reason), **refers to** (the row cites another row's sources), **computed in the register**, **repo document or note only** (no source id), a **lever with no register row**, or a **pack file the manifest does not name**. A row that rests on a repo note and could take a source id has a one-line research question.

| Row | Kind | Status | Tag | Research question |
|---|---|---|---|---|
| I-D4i | register | assumption | J: Central 1.5 is v2's tier_alpha, which its own comment calls "stylised, not sourced" |  |
| I-D4k | register | assumption | J: The named tier is split into three cells by two cuts and an end at 100% |  |
| I-D4l | register | assumption | J: The second cut of v2 tier_cuts |  |
| I-D9b | register | assumption | J, as I-D9a |  |
| I-D9c | register | assumption | J, as I-D9a |  |
| I-D9d | register | assumption | J, as I-D9a |  |
| I-D9f | register | not evidenced | refers to I-D9e (its sources) |  |
| I-D9g | register | not evidenced | refers to I-D9e (its sources) |  |
| I-D9h | register | not evidenced | refers to I-D9e (its sources) |  |
| I-D9j | register | assumption | J, as I-D9i |  |
| I-D9k | register | assumption | J, as I-D9i |  |
| I-D9m | register | not evidenced | refers to I-D9l (its sources) |  |
| I-D9n | register | not evidenced | refers to I-D9l (its sources) |  |
| I-D1g | register | not evidenced | computed in the register, no outside source | Is the 0.30 lag-1 autocorrelation in 117 x (1-0.30)/(1+0.30) measured on the JST series, and which test reads the 63? |
| I-D1h | register | assumption | J: Low is the 1947 to 1979 mean of the JST real total return on wealth (33 years, 3.4396), high the 1980 to 2019… |  |
| I-D1i | register | assumption | J: Same regime means as I-D1h (1947 to 1979, 3.4396, 33 years |  |
| I-D1j | register | assumption | J: Held at 0% real return in low, central and high |  |
| I-D1k | register | assumption | J: Low and high are the 1998 to 2025 minimum (0.030089, 2020) and maximum (0.097363, 2010) of D8_share_of_B6g in… |  |
| I-D1l | register | assumption | J: A labelled scenario, not a measurement |  |
| I-D1m | register | assumption | J: throughout, a scenario range, not an estimate |  |
| I-D1n | register | assumption | J: A labelled scenario of the valuation convention, not a measurement of any household's pension |  |
| I-D1o | register | assumption | J: , a regime range, not an estimate |  |
| I-D1p | register | assumption | J: The row records the switch merged in brief 138c (name and values checked against switches.py, brief 139c bloc… |  |
| I-D7a | register | assumption | J: v2 rates_core output, UK windows |  |
| I-D7c | register | not evidenced | computed in the register, no outside source |  |
| I-D7e | register | not evidenced | repo document or note only, no source id | Which ONS or OECD table gives the end-2024 market capitalisation (£2.54tn) and the 1999 to 2024 series, to be entered as a source id? |
| I-D7f | register | assumption | J: Judgement |  |
| I-D7g | register | assumption | J: Judgement |  |
| I-D7h | register | assumption | J: Judgement |  |
| I-D7i | register | assumption | J: Judgement |  |
| I-D7j | register | not evidenced | repo document or note only, no source id | Which ONS table gives the 2014 to 2024 overseas share of UK quoted shares, to be entered as a source id? |
| I-D8a | register | not evidenced | repo document or note only, no source id | Does the RATES §6.1 multiple of 3 rest on any data, or only on the papers' own choice? |
| I-D8b | register | not evidenced | repo document or note only, no source id | Does the 6 to 10 year P10 to P90 in the v2 synthesis describe the long reserve alone? |
| I-D8c | register | not evidenced | refers to I-D8b (its sources) |  |
| I-D8d | register | assumption | J: Central 2 is A2, the Proposed option of swf-redesign.md section 2 and what fund() does today |  |
| I-D8e | register | assumption | J: Grid {3, 5, 10}, Proposed 5 (swf-redesign.md section 2) |  |
| I-D8f | register | assumption | J: Grid {0.5, 1, 3, 6} |  |
| I-D8g | register | assumption | J: Grid {1, 1.5, 2} (swf-redesign.md section 3, the unemployment-insurance 1.5 standard) |  |
| I-D8h | register | assumption | J: Rule, 3 (2026-11-25, swf-redesign.md section 4) |  |
| I-D8i | register | assumption | J: Grid {1, 3, 5}, Proposed 3 (swf-redesign.md section 4) |  |
| I-D8j | register | assumption | J: Grid {1, 0.05} |  |
| I-D8k | register | assumption | J: Off is central |  |
| I-D8l | register | assumption | J: Grid {1, 2, 3, 5} (swf-redesign.md section 4) |  |
| I-D8m | register | assumption | J: The year's cost is o/10,000 times S + L at the start of the year, after the year's return and before refunds… |  |
| I-D8n | register | assumption | J: 1 is the central modelled case E1 of swf-redesign.md section 5 |  |
| I-D8o | register | assumption | J: Author's rule, 2026-11-30 |  |
| I-D8p | register | assumption | J: Phase one (the six taxes) has m = 1 |  |
| I-D8q | register | assumption | J: Author's rule, 2026-11-30 |  |
| I-D8r | register | assumption | J: Proposed 1.0 (the six first) |  |
| I-D8s | register | assumption | J: E1 (all revenue above L cuts further taxes) is a limit case, not a central case |  |
| I-D8t | register | assumption | J: Council options of swf-redesign.md section 6 |  |
| I-D13a | register | assumption | J: Framing value (J), not an estimate |  |
| I-D13b | register | assumption | J: Framing value (J), not an estimate |  |
| I-D13c | register | assumption | J: Framing value (J), not an estimate |  |
| I-D13d | register | assumption | J: Framing value (J), not an estimate |  |
| I-D13e | register | assumption | J: Framing choice (J), not an estimate |  |
| I-D14a | register | assumption | J: Central 5 chosen by the author on 2026-11-19 |  |
| I-D14b | register | assumption | J: Same values as I-D14a, as a separate row |  |
| I-D14c | register | assumption | J: Central 3.5 is v2's c (valgen D16, c_mode fixed) |  |
| I-D14d | register | assumption | J: Central 5 is v2's a_window |  |
| I-D14e | register | assumption | J: Central 10 is v2's horizon |  |
| I-D14f | register | assumption | J: Central 0 is v2's safe_share |  |
| I-D14g | register | assumption | J: Held at 2019, v2's exp_ref_year and exp_ref = "uk_2019" |  |
| I-D14h | register | assumption | J: v2 [val] V0_m = 20.0, "a round number chosen for illustration", not a bracket mean and not a population figure |  |
| I-D15a | register | assumption | J: throughout, a judgement grid, not an estimate |  |
| I-D15b | register | assumption | J: throughout, a judgement grid, not an estimate |  |
| I-D15c | register | assumption | J: throughout, a judgement grid, not an estimate |  |
| I-D15d | register | assumption | J: throughout, a judgement grid, not an estimate |  |
| I-D15e | register | assumption | J: throughout, a judgement grid, not an estimate |  |
| I-C1a | register | assumption | J: throughout, a judgement, not an estimate |  |
| I-C1b | register | assumption | J: throughout, a judgement, not an estimate |  |
| I-C1c | register | assumption | J: throughout, a judgement, not an estimate |  |
| I-C1d | register | assumption | J: throughout, a judgement, not an estimate |  |
| I-C1e | register | assumption | J: throughout, a judgement, not an estimate |  |
| I-C1f | register | assumption | J: throughout, a judgement, not an estimate |  |
| I-C1g | register | assumption | J: throughout, a judgement, not an estimate |  |
| I-C2a | register | assumption | J: throughout, a judgement, not an estimate |  |
| I-C2b | register | assumption | J: throughout, a judgement, not an estimate |  |
| levers.axes.threshold_ratio | lever | not evidenced | lever with no register row |  |
| levers.corporate_levy | lever | not evidenced | lever with no register row |  |
| levers.effect_base_pts | lever | not evidenced | lever with no register row |  |
| levers.effect_efficiency_pct | lever | not evidenced | lever with no register row |  |
| levers.effect_growth_pts | lever | not evidenced | lever with no register row |  |
| levers.effect_inflow_pct | lever | not evidenced | lever with no register row |  |
| levers.effect_level_pct | lever | not evidenced | lever with no register row |  |
| levers.effect_productivity_pct | lever | not evidenced | lever with no register row |  |
| levers.effect_shock_absorb | lever | not evidenced | lever with no register row |  |
| levers.effect_spend_elast | lever | not evidenced | lever with no register row |  |
| levers.fund_cost | lever | not evidenced | lever with no register row |  |
| levers.horizon_years | lever | not evidenced | lever with no register row | Does any register row or paper fix 100 years as the political horizon (the council's 75% line is a 100-year line, 295c)? |
| levers.incidence | lever | not evidenced | lever with no register row |  |
| levers.incidence_scope | lever | not evidenced | lever with no register row |  |
| levers.threshold_path.path | lever | not evidenced | lever with no register row |  |
| levers.auction_fall | lever | not evidenced | lever with no register row |  |
| levers.commit_basis | lever | not evidenced | lever with no register row |  |
| levers.commit_share | lever | not evidenced | lever with no register row |  |
| levers.death_gift_share | lever | not evidenced | lever with no register row |  |
| levers.death_waiver | lever | not evidenced | lever with no register row |  |
| levers.debt_paydown_fund | lever | not evidenced | lever with no register row |  |
| levers.debt_paydown_share | lever | not evidenced | lever with no register row |  |
| levers.debt_real_rate_pct | lever | not evidenced | lever with no register row |  |
| levers.debt_stock_gdp_pct | lever | not evidenced | lever with no register row |  |
| levers.declaration | lever | not evidenced | lever with no register row |  |
| levers.declaration_check | lever | not evidenced | lever with no register row |  |
| levers.estate_refund | lever | not evidenced | lever with no register row |  |
| levers.forced_reset_lien | lever | not evidenced | lever with no register row |  |
| levers.fund_base_elasticity | lever | not evidenced | lever with no register row |  |
| levers.fund_base_gdp | lever | not evidenced | lever with no register row |  |
| levers.fund_base_growth | lever | not evidenced | lever with no register row |  |
| levers.fund_cap_gap | lever | not evidenced | lever with no register row |  |
| levers.fund_cap_gap_ahead | lever | not evidenced | lever with no register row |  |
| levers.fund_cap_gap_from | lever | not evidenced | lever with no register row |  |
| levers.fund_cap_gdp | lever | not evidenced | lever with no register row |  |
| levers.fund_cap_k | lever | not evidenced | lever with no register row |  |
| levers.fund_cap_margin | lever | not evidenced | lever with no register row |  |
| levers.fund_cap_p | lever | not evidenced | lever with no register row |  |
| levers.fund_size_confidence | lever | not evidenced | lever with no register row |  |
| levers.fund_size_horizon | lever | not evidenced | lever with no register row |  |
| levers.fund_size_rule | lever | not evidenced | lever with no register row |  |
| levers.fund_units | lever | not evidenced | lever with no register row |  |
| levers.gate_basis | lever | not evidenced | lever with no register row |  |
| levers.gate_commitment | lever | not evidenced | lever with no register row |  |
| levers.gate_cover | lever | not evidenced | lever with no register row |  |
| levers.gate_k | lever | not evidenced | lever with no register row |  |
| levers.gate_retention | lever | not evidenced | lever with no register row |  |
| levers.gate_return_pct | lever | not evidenced | lever with no register row |  |
| levers.gate_tolerance | lever | not evidenced | lever with no register row |  |
| levers.gate_years | lever | not evidenced | lever with no register row |  |
| levers.inflation_tax | lever | not evidenced | lever with no register row |  |
| levers.levy_phase_lines | lever | not evidenced | lever with no register row |  |
| levers.levy_top_up | lever | not evidenced | lever with no register row |  |
| levers.lien_falls_pension | lever | not evidenced | lever with no register row |  |
| levers.lien_netting | lever | not evidenced | lever with no register row |  |
| levers.lien_rate_fund | lever | not evidenced | lever with no register row |  |
| levers.lien_refunds | lever | not evidenced | lever with no register row |  |
| levers.lien_refunds_routes | lever | not evidenced | lever with no register row |  |
| levers.pension_gain_lien | lever | not evidenced | lever with no register row |  |
| levers.rate_control | lever | not evidenced | lever with no register row |  |
| levers.repay_rate_pct | lever | not evidenced | lever with no register row |  |
| levers.repay_share | lever | not evidenced | lever with no register row |  |
| levers.retired_share | lever | not evidenced | lever with no register row |  |
| levers.return_size_base | lever | not evidenced | lever with no register row |  |
| levers.return_size_effect | lever | not evidenced | lever with no register row |  |
| levers.return_size_floor | lever | not evidenced | lever with no register row |  |
| levers.return_size_q | lever | not evidenced | lever with no register row |  |
| levers.ringfence | lever | not evidenced | lever with no register row |  |
| levers.ringfence_confidence | lever | not evidenced | lever with no register row |  |
| levers.ringfence_horizon | lever | not evidenced | lever with no register row |  |
| levers.route_b_payment | lever | not evidenced | lever with no register row |  |
| levers.route_b_to_d_share | lever | not evidenced | lever with no register row |  |
| levers.route_d_auctions | lever | not evidenced | lever with no register row |  |
| levers.route_d_resets | lever | not evidenced | lever with no register row |  |
| levers.route_d_sale_share | lever | not evidenced | lever with no register row |  |
| levers.route_d_timing | lever | not evidenced | lever with no register row |  |
| levers.settlement_floor | lever | not evidenced | lever with no register row |  |
| levers.sustain_gate | lever | not evidenced | lever with no register row |  |
| levers.threshold_path.index | lever | not evidenced | lever with no register row |  |
| levers.unit_bill_premium | lever | not evidenced | lever with no register row |  |
| levers.unit_dividend | lever | not evidenced | lever with no register row |  |
| levers.unit_holders | lever | not evidenced | lever with no register row |  |
| levers.unit_price_rule | lever | not evidenced | lever with no register row |  |
| levers.unit_redemption_cap | lever | not evidenced | lever with no register row |  |
| levers.units_in_base | lever | not evidenced | lever with no register row |  |
| levers.waiver_years | lever | not evidenced | lever with no register row |  |
| pack.GBR.source/jst_r6.json | pack | not evidenced | pack file the manifest does not name |  |

## Ranking of the not-evidenced rows (394c)

Ranked by how far the failure axes move across the row's own range, **from the reads that already exist**; no run was made for this section. A ranking within one read is an order, not a value: the reads sit on different bases (311c on the pre-389c pack at the old pace, run 8 on the 31.46% pack, 385c on 3,000 paths), and the rerun of run 8 on the rebased pack (389c) moves its numbers by about a point. Effect levers have no range of their own (assumed, default 0), so their move is read at the largest size 311c ran. The summary counts above are regenerated with the table; OA-20261212-14 found the old hand-kept counts stale.

114 not-evidenced rows: 26 ranked from an existing read, 8 read as not moving the axes, 80 unranked with the cheapest run that would rank them.

### Ranked (largest move of political failure first; moves not in percentage points come after the ones that are)

| Row | Move (points) | What the read shows | Read |
|---|---|---|---|
| levers.fund_cap_gap | 100.0 | 450c: political failure, a x 34, 4.74: 100.0% with the cap on (margin 0 to 1.0, k 3) against 0.0% off (cap 5: 0.9%); 100% in all 18 cells (lowest 99.8% by year 100) | results/450c-fund-gap-cap/report.md (run 50543448779, Tables 1 and 4) |
| levers.effect_spend_elast | -39.1 | S1 0.5 (spending response): political failure a 50.3 to 11.2%, nine never 19.5 to 1.2%, six median unchanged; b 25.7 to 0.0%. 311c basis (x 23.7 a, 49.4 b; pre-389c pack): a base political failure 50.3%; the row has no range of its own (assumed, default 0), so the move is at the largest size 311c ran | results/311c-effects-stage-one/report.md (per-lever table) |
| levers.effect_base_pts | -24.0 | B1 2.0: political failure a 50.3 to 26.3%, six median 40 to 34, nine never 19.5 to 0.0%. 311c basis (x 23.7 a, 49.4 b; pre-389c pack): a base political failure 50.3%; the row has no range of its own (assumed, default 0), so the move is at the largest size 311c ran | results/311c-effects-stage-one/report.md |
| levers.horizon_years | 23.0 | 100 against 300 years, a: political failure 25.5 to 48.5%, fund failure 0 to 11%; six unchanged (295c, 268c council, constant levy) | results/295c-horizon/report.md |
| levers.effect_shock_absorb | -19.8 | T1 1.0: political failure a 50.3 to 30.5%, six median 40 to 34, fund failure 8.8 to 0.0%. 311c basis (x 23.7 a, 49.4 b; pre-389c pack): a base political failure 50.3%; the row has no range of its own (assumed, default 0), so the move is at the largest size 311c ran | results/311c-effects-stage-one/report.md |
| levers.effect_growth_pts | 15.7 | E2 1.0: political failure a 50.3 to 66.0% (worse), six median 40 to 45, b 25.7 to 74.0%. 311c basis (x 23.7 a, 49.4 b; pre-389c pack): a base political failure 50.3%; the row has no range of its own (assumed, default 0), so the move is at the largest size 311c ran | results/311c-effects-stage-one/report.md |
| levers.debt_paydown_share | -11.0 | 410c, held reading, share 0.5: political failure a 48.8 to 37.8%, nine never 17.7 to 12.8%; the moved reading raises it to 67.2% (the sign depends on the fund's return); b 23.0 to 16.2% held, 33.7% moved; six unchanged; assumed, default 0 | results/410c-required-tax-sweep/report.md |
| levers.effect_level_pct | 4.9 | E1 10: political failure a 50.3 to 55.2% (worse), six median 40 to 39. 311c basis (x 23.7 a, 49.4 b; pre-389c pack): a base political failure 50.3%; the row has no range of its own (assumed, default 0), so the move is at the largest size 311c ran | results/311c-effects-stage-one/report.md |
| levers.effect_inflow_pct | -4.0 | M1 2.0: political failure a 50.3 to 46.3%, six median 40 to 38. 311c basis (x 23.7 a, 49.4 b; pre-389c pack): a base political failure 50.3%; the row has no range of its own (assumed, default 0), so the move is at the largest size 311c ran | results/311c-effects-stage-one/report.md |
| levers.effect_productivity_pct | 3.5 | E3 10: political failure a 50.3 to 53.8% (worse), six median 40 to 41. 311c basis (x 23.7 a, 49.4 b; pre-389c pack): a base political failure 50.3%; the row has no range of its own (assumed, default 0), so the move is at the largest size 311c ran | results/311c-effects-stage-one/report.md |
| levers.effect_efficiency_pct | 2.4 | E4 10: political failure a 50.3 to 52.7% (worse), six median unchanged. 311c basis (x 23.7 a, 49.4 b; pre-389c pack): a base political failure 50.3%; the row has no range of its own (assumed, default 0), so the move is at the largest size 311c ran | results/311c-effects-stage-one/report.md |
| I-D7c | not in pp | derived (levy over corporate tax retired); moves with the levy rows above, not on its own | run 8 tables.md section 4 |
| I-D7e | not in pp | crediting the levy against market capitalisation slows the pace: boundary x 23.3 to 16.7 (a) and 48.9 to 36.4 (b), about 28% and 26% (285c, old basis) | results/285c-corporate-levy-credited/report.md |
| I-D7j | not in pp | native share of the listed market capitalisation sets the tranche levy net K; pace and boundary by K (293c); no one-line size is given here | results/293c-corporate-levy-tranche/report.md |
| levers.axes.threshold_ratio | not in pp | end threshold £75,000 to £600,000 (ratios 0.25 to 1.0), a: nine never 7.3 to 33.2%, six median 102 to 90; 385c reads breach share by end threshold | run 8 tables.md section 4; results/385c-threshold-grid/report.md |
| levers.corporate_levy | not in pp | tranche N1 against constant 2.82%, a: nine never 14.7 to 3.9% (N2 7.6, N3 4.6); six median 96 to 95 (run 8 on the 31.46% pack; 389c reruns it) | run 8 tables.md section 4; results/293c-corporate-levy-tranche/report.md |
| levers.fund_cap_gap_ahead | 0.0 | 450c: no move at h 5 and 10 (margins 0, 0.5, 1.0, a x 34, 4.74): political failure 100.0% in all six; never-nine falls to 12.0 to 19.1% (no cap 39.4) | results/450c-fund-gap-cap/report.md (run 50543448779, Tables 1 and 4) |
| levers.fund_cap_gap_from | 0.0 | 450c: no move at start year 10 and 20 (margins 0, 0.5, 1.0, a x 34, 4.74): political failure 100.0% in all six; from 20 releases the fund into the nine at year 20 (nine median 20.0) | results/450c-fund-gap-cap/report.md (run 50543448779, Tables 1 and 4) |
| levers.fund_cap_gdp | large | political failure, a: 100% with the cap on (any multiple from 1) against 16.5% at the reference with it off; the six done in 2 years (349c, 361c; different bases, so no single pp is quoted) | results/207c-fund-cap/report.md; run 8 levers.csv "Fund cap" |
| levers.fund_cap_k | 0.0 | 450c: no move over k 1, 3, 5 (margin 0.5, a x 34, 4.74): political failure 100.0% at each; F* at year 100 is 65, 16, 4 | results/450c-fund-gap-cap/report.md (run 50543448779, Tables 1 and 4) |
| levers.fund_cap_margin | 0.0 | 450c: no move over the sweep 0, 0.25, 0.5, 1.0: political failure 100.0% at every margin (a x 34, 4.74); the 18-cell range is 99.8 to 100% | results/450c-fund-gap-cap/report.md (run 50543448779, Tables 1 and 4) |
| levers.fund_cap_p | 0.0 | 450c: no move, r_minus_g against r (margin 0.5, a x 34, 4.74): political failure 100.0% in both; F* at year 100 is 16 and 11 | results/450c-fund-gap-cap/report.md (run 50543448779, Tables 1 and 4) |
| levers.gov_cost_floor | not in pp | moves the late claim, not the six or the nine: only a floor of 1 removes it, lower floors leave it nearly as it was (316c) | results/316c-grant-floor/report.md |
| levers.incidence | not in pp | proportional is the fallback for income tax, NICs and VAT; decile incidence changes 13 of 1,600 household verdicts (315c); the failure axes were not read | results/315c-decile-incidence/report.md |
| levers.incidence_scope | not in pp | nine against six: the nine retired by year 100 on 55% of paths (a) and 96% (b); incidence moved 13 of 1,600 household verdicts (315c, 354c) | results/354c-incidence-nine/report.md; results/315c-decile-incidence/report.md |
| levers.threshold_path.path | 11 to 26 | descents against fixed at (a, N1, x 10, end £150,000): breach share 15.4% fixed against 26.7, 41.5, 40.5, 32.9% for 20, 50, 100, 200 years (385c, 3,000 paths); run 8 nine never 14.7% fixed to 30.8 to 38.0% | results/385c-threshold-grid/report.md; run 8 tables.md section 4 |

### No movement

| Row | Move (points) | What the read shows | Read |
|---|---|---|---|
| I-D8a | 0 | no setting of n, p, s or A moves the pace (320c); opening short reserve 0 to 2% of GDP leaves the six median at 96 and the nine never at 14.7 to 14.8% (run 8); unpaid refunds do move (22 to 8%, 349c) | run 8 tables.md section 4; results/349c-fund-calibration/report.md |
| I-D8b | 0 | as I-D8a (fill time of the long reserve); not read on its own | as I-D8a |
| I-D8c | 0 | as I-D8a (fill time of the short reserve); not read on its own | as I-D8a |
| levers.fund_cost | 0 | own against government grant g50 for 20 years and g100 for 10 years, a: six median 96, nine never 14.7% in every row (run 8 section 4) | run 8 tables.md section 4; results/304c-fund-cost-government/report.md |
| levers.gov_cooperates | 0 | as levers.fund_cost (cooperation on in both grant rows) | run 8 tables.md section 4 |
| levers.gov_cost_share | 0 | as levers.fund_cost: no movement on the six median or the nine never share; only a floor of 1 removes the late claim (316c) | run 8 tables.md section 4; results/316c-grant-floor/report.md |
| levers.gov_cost_years | 0 | as levers.fund_cost (10 and 20 years read) | run 8 tables.md section 4 |
| levers.levy_top_up | 0 | default step 0.22 ceiling 0.9 against off, a: breach 22.7% both, severity at 20% or more 6.1 both, borrowing -20.6% from 0.03% of GDP summed (412c run 49480785313) | results/412c-levy-top-up/report.md |

### Unranked

| Row | Why no read covers it | Cheapest run that would rank it |
|---|---|---|
| I-D1g | sets the width of a sampling interval, not a path; no read | no run: read the code that consumes it |
| I-D9f | the income and liquid-assets bands of the household arm; 335c reads I-D9a only | one-at-a-time at the row's low and high for the whole I-D9 group on the household arm, a and b: about 12 cells of 200 paths |
| I-D9g | as I-D9f | as I-D9f (the same cells) |
| I-D9h | as I-D9f; the top decile is the weakest figure (I-D9d) | as I-D9f (the same cells) |
| I-D9m | as I-D9f; unstable across the ONS rounds (£127 to £1,200 per household) | as I-D9f (the same cells) |
| I-D9n | as I-D9f | as I-D9f (the same cells) |
| levers.auction_fall | 534c: a model completion (WDT.md 4.7, 5.1, 7.6), off by default; not evidenced | 534c: the rerun of the affected 508c cells runs it on; that would rank it (the author decides) |
| levers.commit_basis | 426c: a scenario value for the fund-size rule (full, incremental or as_built), off by default; to be swept in 426c S3 | model-specs/fund-size-rule.md |
| levers.commit_share | 426c: a scenario value for the fund-size rule, off by default; to be swept in 426c S3 | model-specs/fund-size-rule.md |
| levers.death_gift_share | 561c: a behaviour input, 0 (off) by default; not evidenced | 561c: the sweep results/561c-gifting/ (the author decides) |
| levers.death_waiver | 500c: a council option or labelled behaviour case, off by default; not evidenced | 500c: results/500c-deferred-bills/; a run of the council design with the lever would rank it (the author decides) |
| levers.debt_paydown_fund | 410c: moved or held, both reported in the same study, not ranked | results/410c-required-tax-sweep/report.md |
| levers.debt_real_rate_pct | 410c: JST R6 GBR bond return less CPI, 1.75% fixed, not swept | results/410c-required-tax-sweep/report.md |
| levers.debt_stock_gdp_pct | 410c: JST R6 GBR debtgdp 2019, 85.2% fixed, not swept | results/410c-required-tax-sweep/report.md |
| levers.declaration | 428c: a labelled behaviour arm, off by default (every adult declares true value); run in 428c as fixed strategies, not ranked on the two political axes; not evidenced | 428c: results/428c-declaration-thorough/; a run 10 stress arm would rank it (the author decides) |
| levers.declaration_check | 543c: off by default; a study arm whose sigma is judgement from proxies and whose look rate has no source; not evidenced | 543c: results/543c-declaration-envelope/model-tables.md |
| levers.effect_asset_pass | 311c held it at 0.5; no read varies it | 311c cells E1 10 and B1 2 at 0.25 and 0.75, a and b: 8 cells of 600 paths, about 8 weight |
| levers.effect_capital_share | 311c held it at 0.4; no read varies it | the same cells at 0.2 and 0.6: about 8 weight |
| levers.effect_erosion_household | 564c: new; a switch for what a lost base leaves; 564c varies it | 564c S2 (rate-off and migration-off arms) |
| levers.effect_erosion_mean_years | 496c: new; run 13 varies or holds it | run 13 (496c) stage 1 |
| levers.effect_erosion_pct | 496c: new; run 13 varies or holds it | run 13 (496c) stage 1 |
| levers.effect_erosion_ramp_years | 496c: new; run 13 varies or holds it | run 13 (496c) stage 1 |
| levers.effect_exit_pct | 564c: new; a size 564c pushes | 564c S2 (exit ladder) |
| levers.effect_growth_start | 496c: new; run 13 varies or holds it | run 13 (496c) stage 1 |
| levers.effect_inflow_years | 311c held it at 10 years; no read varies it | M1 2 in a and b at 5 and 20 years: 4 cells, about 4 weight |
| levers.effect_migration_pct | 496c: new; run 13 varies or holds it | run 13 (496c) stage 1 |
| levers.effect_ramp_years | 311c held it at 20 years; no read varies it | the same cells at 10 and 40 years: about 8 weight |
| levers.estate_refund | 518c: a model completion, off by default for byte-neutrality; 508c runs it on; not evidenced | 518c: the 508c runs would rank it (the author decides) |
| levers.forced_reset_lien | 500c: a council option or labelled behaviour case, off by default; not evidenced | 500c: results/500c-deferred-bills/; a run of the council design with the lever would rank it (the author decides) |
| levers.fund_base_elasticity | 413c: a scenario value for the fund's share of an external asset base, off by default; to be swept in 413c S3 | model-specs/returns-method.md |
| levers.fund_base_gdp | 413c: a scenario value for the fund's share of an external asset base, off by default; to be swept in 413c S3 | model-specs/returns-method.md |
| levers.fund_base_growth | 413c: a scenario value for the fund's share of an external asset base, off by default; to be swept in 413c S3 | model-specs/returns-method.md |
| levers.fund_size_confidence | 426c: a scenario value for the fund-size rule, off by default; to be swept in 426c S3 | model-specs/fund-size-rule.md |
| levers.fund_size_horizon | 426c: a scenario value for the fund-size rule, off by default; to be swept in 426c S3 | model-specs/fund-size-rule.md |
| levers.fund_size_rule | 426c: a scenario value for the fund-size rule, off by default; to be swept in 426c S3 | model-specs/fund-size-rule.md |
| levers.fund_units | 507c: the start-up loan behind the fund units, off by default; size swept in 507c S3 | results/507c-fund-units/report.md |
| levers.gate_basis | 456c: a labelled switch, off by default; to be run in 456c S3 | model-specs/refund-architecture.md |
| levers.gate_commitment | 431c: a labelled architecture switch, off by default; to be run in 431c S3 | model-specs/refund-architecture.md |
| levers.gate_cover | 456c: a labelled switch, off by default; to be run in 456c S3 | model-specs/refund-architecture.md |
| levers.gate_k | 456c: a labelled switch, off by default; to be run in 456c S3 | model-specs/refund-architecture.md |
| levers.gate_retention | 431c: a labelled architecture switch, off by default; to be run in 431c S3 | model-specs/refund-architecture.md |
| levers.gate_return_pct | 431c: a labelled architecture switch, off by default; to be run in 431c S3 | model-specs/refund-architecture.md |
| levers.gate_tolerance | 431c: a labelled architecture switch, off by default; to be run in 431c S3 | model-specs/refund-architecture.md |
| levers.gate_years | 431c: a labelled architecture switch, off by default; to be run in 431c S3 | model-specs/refund-architecture.md |
| levers.inflation_tax | 549c: a sensitivity, 0 (off) by default, a council decision; not evidenced | 549c: the runs at 2% and 4% would rank it |
| levers.levy_phase_lines | 411c held it at corporation tax and business rates; no read varies it | 411c cells with the lines set to corporation tax alone and to business rates alone, a and b: 4 cells of 1000 paths, about 4 weight |
| levers.lien_falls_pension | 554c: a model completion (WDT.md 5.1), off by default; not evidenced | 554c: results/554c-lien-as-ruled/ reruns 508c's central cells with it on; the author decides whether that ranks it |
| levers.lien_netting | 433c: a labelled arm, net by default (a council decision, author 2026-12-16); gross collects the lien but the assessment reads the gross pension (an upper bound on receipts); reported for both settings in results/433c-pension-lien-default/; not evidenced | 433c: results/433c-pension-lien-default/ |
| levers.lien_rate_fund | 554c: a model completion (WDT.md 4.10), off by default; not evidenced | 554c: results/554c-lien-as-ruled/ reruns 508c's central cells with it on; the author decides whether that ranks it |
| levers.lien_refunds | 500c: a council option or labelled behaviour case, off by default; not evidenced | 500c: results/500c-deferred-bills/; a run of the council design with the lever would rank it (the author decides) |
| levers.lien_refunds_routes | 534c: a model completion (WDT.md 4.7, 5.1, 7.6), off by default; not evidenced | 534c: the rerun of the affected 508c cells runs it on; that would rank it (the author decides) |
| levers.pension_gain_lien | 425c, 433c: a labelled switch, on by default since 433c (author ruling 2026-12-16; off is 421c's world); the lien is netted from the pension, so the assessed tax of a unit-free line falls (results/433c-pension-lien-default/); not evidenced | 425c S3 cells: results/425c-pension-lien/; 433c: results/433c-pension-lien-default/ |
| levers.rate_control | 399c built it; its study (results/399c-multi-instrument-council) reads the council with the rate multiplier as a scenario, not a move of one lever; no single pp quoted | results/399c-multi-instrument-council/report.md |
| levers.repay_rate_pct | 431c: a labelled architecture switch, off by default; to be run in 431c S3 | model-specs/refund-architecture.md |
| levers.repay_share | 431c: a labelled architecture switch, off by default; to be run in 431c S3 | model-specs/refund-architecture.md |
| levers.retired_share | 443c: a labelled scenario lever, the cap rho on the retired share of the last three taxes (off = 1, today); rho is the council's own parameter, not an estimate; not evidenced | 443c: results/443c-beneficiary-envelope/ |
| levers.return_size_base | 401c varied it as a stress (a size-dependent return): a breach share 15.8% at the fixed return to 19-85% by M and q at the safe floor; no single pp quoted | results/401c-return-size/report.md |
| levers.return_size_effect | 401c varied it as a stress (a size-dependent return): a breach share 15.8% at the fixed return to 19-85% by M and q at the safe floor; no single pp quoted | results/401c-return-size/report.md |
| levers.return_size_floor | 401c varied it as a stress (a size-dependent return): a breach share 15.8% at the fixed return to 19-85% by M and q at the safe floor; no single pp quoted | results/401c-return-size/report.md |
| levers.return_size_q | 401c varied it as a stress (a size-dependent return): a breach share 15.8% at the fixed return to 19-85% by M and q at the safe floor; no single pp quoted | results/401c-return-size/report.md |
| levers.ringfence | 431c: a labelled architecture switch, off by default; to be run in 431c S3 | model-specs/refund-architecture.md |
| levers.ringfence_confidence | 431c: a labelled architecture switch, off by default; to be run in 431c S3 | model-specs/refund-architecture.md |
| levers.ringfence_horizon | 431c: a labelled architecture switch, off by default; to be run in 431c S3 | model-specs/refund-architecture.md |
| levers.route_b_payment | 500c: a council option or labelled behaviour case, off by default; not evidenced | 500c: results/500c-deferred-bills/; a run of the council design with the lever would rank it (the author decides) |
| levers.route_b_to_d_share | 536c: a behaviour input, 0 (off) by default; not evidenced | 536c: a study of the route moves would rank it (the author decides) |
| levers.route_d_auctions | 518c: a model completion, off by default for byte-neutrality; 508c runs it on; not evidenced | 518c: the 508c runs would rank it (the author decides) |
| levers.route_d_resets | 500c: a council option or labelled behaviour case, off by default; not evidenced | 500c: results/500c-deferred-bills/; a run of the council design with the lever would rank it (the author decides) |
| levers.route_d_sale_share | 536c: a behaviour input, 0 (off) by default; not evidenced | 536c: a study of the route moves would rank it (the author decides) |
| levers.route_d_timing | 500c: a council option or labelled behaviour case, off by default; not evidenced | 500c: results/500c-deferred-bills/; a run of the council design with the lever would rank it (the author decides) |
| levers.settlement_floor | 500c: a council option or labelled behaviour case, off by default; not evidenced | 500c: results/500c-deferred-bills/; a run of the council design with the lever would rank it (the author decides) |
| levers.sustain_gate | 431c: a labelled architecture switch, off by default; to be run in 431c S3 | model-specs/refund-architecture.md |
| levers.threshold_path.index | 424c: the labelled switch gdp_pc/asset/none; no read varies it outside results/424c-threshold-index | 424c comparison cells of results/424c-threshold-index: a and the 419c cells, none and p10, three indexes: 6 cells of 1000 paths, about 6 weight |
| levers.unit_bill_premium | 514c: a candidate rule or study arm, off by default; not evidenced | 514c: the take-up study (S2) would rank it (the author decides) |
| levers.unit_dividend | 514c: a candidate rule or study arm, off by default; not evidenced | 514c: the take-up study (S2) would rank it (the author decides) |
| levers.unit_holders | 507c: holder behaviour with fund units, off by default; swept in 507c S3 | results/507c-fund-units/report.md |
| levers.unit_price_rule | 514c: a candidate rule or study arm, off by default; not evidenced | 514c: the take-up study (S2) would rank it (the author decides) |
| levers.unit_redemption_cap | 514c: a candidate rule or study arm, off by default; not evidenced | 514c: the take-up study (S2) would rank it (the author decides) |
| levers.units_in_base | 534c: a model completion (WDT.md 4.7, 5.1, 7.6), off by default; not evidenced | 534c: the rerun of the affected 508c cells runs it on; that would rank it (the author decides) |
| levers.waiver_years | 500c: a council option or labelled behaviour case, off by default; not evidenced | 500c: results/500c-deferred-bills/; a run of the council design with the lever would rank it (the author decides) |
| pack.GBR.source/jst_r6.json | a file in the pack the manifest does not name; whether the model reads it is not known here | no run: search the loader code and the pack tests for the file name |

## Sources (from the register's source tables)

Codes used by the rows below. Citation, date and licence as the register records them; "-" where it records none. URLs are the register's; they were not re-fetched for this table.

| Code | Source | Date recorded | Licence |
|---|---|---|---|
| S1 | ONS, Household total wealth in Great Britain, Round 8 tables (Tables 2.1, 2.2, 2.5, 2.6, 2.9), published 24 Jan 2025 <https://www.ons.gov.uk/peoplepopulationandcommunity/personalandhouseholdfinances/incomeandwealth/datasets/totalwealthwealthingreatbritain> | - | Open Government Licence v3 (standard ONS terms, not re-read… |
| S2 | ONS, Household financial wealth tables (Tables 5.1, 5.6, 5.12), Round 8 | - | as S1 |
| S3 | OECD, UK GDP current prices, annual, via FRED series GBRGDPNADSMEI (2020 £2,104bn; 2021 £2,284bn; 2022 £2,506bn); last updated 12 Jan 2024 <https://fred.stlouisfed.org/series/GBRGDPNADSMEI> | - | OECD/FRED terms, not checked; treat as cite only |
| S4 | Resolution Foundation, "Before the fall" (Oct 2025), pp. 11, 16, Box 1 pp. 14-15 <https://www.resolutionfoundation.org/app/uploads/2025/10/Before-the-fall.pdf> | - | Licence not checked; cite only |
| S5 | Advani, Bangham, Leslie (2021), Warwick CAGE Working Paper 576, pp. 28-34 (the held copy is the published version, Fiscal Studies 2021, 42(3-4); its printed pages are PDF + 395, so WP pages are superseded: figures at PDF pp. 4, 24, 29 = printed 399, 419, 424) <https://warwick.ac.uk/fac/soc/economics/research/centres/cage/manage/publications/wp576.2021.pdf> | - | Licence not stated on the pages read; cite only |
| S6 | Advani, Summers, Tarrant (2025), Measuring top wealth shares in the UK, European Economic Review 178, doi 10.1016/j.euroecorev.2025.105076 <https://eprints.lse.ac.uk/128795> | - | CC BY; redistributable with attribution |
| S7 | Sunday Times Rich List 2026 (News UK), read via High Pay Centre summary <https://highpaycentre.org/sunday-times-rich-list-2026-our-reflections/> | - | News UK terms not retrieved (URL not on allowlist); assume… |
| S8 | ONS, Housing affordability in England and Wales 2025: median house price, England, £300,000, year ending Sep 2025 <https://www.ons.gov.uk/peoplepopulationandcommunity/housing/bulletins/housingaffordabilityinenglandandwales/2025> | - | OGL v3 (not re-read) |
| S9 | ONS, Household disposable income and inequality, FYE 2024 (2 May 2025): mean gross income £55,200; poorest fifth £18,100; richest fifth £120,000 <https://www.ons.gov.uk/peoplepopulationandcommunity/personalandhouseholdfinances/incomeandwealth/bulletins/householddisposableincomeandinequality/financialyearending2024> | - | OGL v3 (not re-read) |
| S10 | Jordà, Schularick, Taylor, Macrohistory Database R6 (held, 1870-2020); Jordà et al. (2019) QJE 134(3) 1225-1298, doi 10.1093/qje/qjy032 | - | Licence not verified (page fetch failed); treat as cite onl… |
| S12 | ONS, National balance sheet and capital stock, preliminary estimates, 2026 (household net worth £10.8tn, 2025) <https://www.ons.gov.uk/economy/nationalaccounts/uksectoraccounts/bulletins/thenationalbalancesheetandcapitalstockspreliminaryestimatesuk/2026> | - | OGL v3; unreconciled, not used |
| S13 | Advani and Tarrant (2021), Behavioural responses to a wealth tax, Fiscal Studies 42(3-4) 509-537, doi 10.1111/1475-5890.12283; pp. 5, 8, 16-31 in the working-paper numbering; the held copy is the published version, whose printed pages are PDF + 508 (figures c… <https://warwick.ac.uk/fac/soc/economics/research/workingpapers/2021/twerp_1368_-_advani.pdf> | - | (c) The Authors; no open licence seen; cite only. Page 30 o… |
| S14 | Advani, Burgherr, Summers (2024), non-dom reform and emigration, Warwick CAGE news item, 6 Nov 2024 (HMRC Datalab data); secondary summary, paper not read <https://warwick.ac.uk/fac/soc/economics/research/centres/cage/news/09-10-24-non_doms_the_end_of_an_era/> | - | Cite only |
| S15 | Wealth Tax Commission, Final report (Dec 2020), executive summary and Section on non-compliance (no page numbers in the text read) <https://www.lse.ac.uk/asset-library/information/wealthtaxcommission-final-report.pdf> | - | Licence not stated; cite only |
| S16 | Koster and Pinchbeck (2018), council tax capitalisation in English house prices (repeat sales 1998-2016), City, University of London Economics Discussion Paper 18/06 (the held file is the CEP discussion paper, author version of September 2018, not City DP 18/… <https://openaccess.city.ac.uk/id/eprint/21346/1/Pinchbeck%20-%20Economics-DP-18-06.pdf> | - | Licence not stated; cite only |
| S17 | Besley, Meads, Surico (2014), The incidence of transaction taxes: evidence from a stamp duty holiday, Journal of Public Economics 119, 61-70 <https://researchonline.lse.ac.uk/id/eprint/59637> | - | Abstract page read only; cite only |
| S18 | Best and Kleven (2018), Housing market responses to transaction taxes: evidence from notches and stimulus in the UK, Review of Economic Studies 85(1) 157-193 <https://researchonline.lse.ac.uk/id/eprint/88186> | - | Abstract page read only; cite only |
| S20 | HMRC, Capital Gains Tax statistics commentary (27 Aug 2026): distribution by income and gain size, 2024-25 <https://www.gov.uk/government/statistics/capital-gains-tax-statistics/capital-gains-tax-commentary--2> | - | OGL v3 |
| S21 | HMRC, Inheritance Tax liabilities statistics commentary, 2023-24 (estates by size band) <https://www.gov.uk/government/statistics/inheritance-tax-liabilities-statistics/inheritance-tax-liabilities-statistics-commentary> | - | OGL v3 |
| S22 | Fuest, Peichl, Siegloch (2017), Do higher corporate taxes reduce wages? Micro evidence from Germany, ifo Working Paper 241, held version (workers bear approximately 51% of the tax, PDF pp. 5, 6, 19); the 2015 IZA Discussion Paper 9606 was not read | - | Licence not stated; cite only |
| S23 | ONS, Effects of taxes and benefits on household income, FYE 2024 (bulletin and reference tables, 25 Sep 2025). Bulletin read; the reference tables are held (SH11) and the shares recompute from the cells <https://www.ons.gov.uk/peoplepopulationandcommunity/personalandhouseholdfinances/incomeandwealth/bulletins/theeffectsoftaxesandbenefitsonhouseholdincome/2024> | - | OGL v3 |
| S24 | Zucman, A blueprint for a coordinated minimum effective taxation standard for ultra-high-net-worth individuals, report to the Brazilian G20 presidency (EU Tax Observatory, 25 June 2024); held full report `literature/report-g20.pdf`, whose executive summary is… <https://www.taxobservatory.eu//www-site/uploads/2024/06/Zucman-Report-Executive-Summary-EN.pdf> | - | Licence not seen; cite only |
| S25 | Tippet and Zucman (2026), Taxing Extreme Wealth in the United Kingdom: Revenue Estimates for a 2% Minimum Tax on Ultra-High-Net-Worth Households, Working Paper 46, International Tax Observatory, July 2026; pp. 3-23 read through the fetch tool's extract <https://taxobservatory.world//www-site/uploads/2026/07/Taxing-Extreme-Wealth-in-the-United-Kingdom-Revenue-Estimates-for-a-2-Minimum-Tax-on-Ultra-High-Net-Worth-Households.pdf> | - | Working paper; licence not seen; cite only |
| S26 | King's College London news, "Two percent minimum tax on richest households could raise £10 billion", 21 July 2026 <https://www.kcl.ac.uk/news/2-minimum-tax-on-richest-households-could-raise-10-billion-a-year> | - | University news item; cite only |
| S27 | Tax Justice UK, posts of 8 July 2025 (net wealth tax within "ten tax reforms") and 25 July 2025 ("Debunking 5 common myths about wealth taxes"); the March 2025 full publication not read <https://taxjustice.uk/blog/government-could-raise-60bn-from-10-tax-reforms-including-a-net-wealth-tax/ ; https://taxjustice.uk/?p=4884> | - | Campaign publication; cite only |
| S28 | Economics Observatory, "What are the Green Party's economic plans?", 13 May 2026 (last 10,409 characters not read); GB News, 28 April 2026. Secondary reports of the Green Party proposal; manifesto not read <https://www.economicsobservatory.com/what-are-the-green-partys-economic-plans ; https://www.gbnews.com/money/green-party-wealth-tax-plan> | - | Cite only |
| S29 | Advani, Chamberlain, Summers, LSE Business Review post reporting the Wealth Tax Commission Final Report (Dec 2020); proposal figures only <https://blogs.lse.ac.uk/businessreview/?p=35236> | - | Cite only |
| S30 | Institute for Fiscal Studies, Options for tax increases, Green Budget 2025 (Oct 2025), pp. 5, 19-20, 25, 29 (first 100,000 characters read) <https://ifs.org.uk/sites/default/files/2025-10/Options_for_tax_increases_IFS_Green_Biudget_2025_0.pdf> | - | Cite only; licence not seen |
| S31 | Resolution Foundation, Revenue and Reform: what tax changes could raise money (Sept 2024), pp. 5, 19-25 <https://www.resolutionfoundation.org/app/uploads/2024/09/Revenue-and-Reform.pdf> | - | Licence not checked; cite only |
| S32 | Advani, Hughson, Summers, submission to the OTS Capital Gains Tax Review, 10 Aug 2020, Recommendations 39 and 41, paras 12-36 <https://arunadvani.com/papers/AdvaniHughsonSummers2020_CapitalGainsTaxReviewSubmission.pdf> | - | Cite only |
| S34 | Evelyn Partners press release, "Capital gains tax liabilities soar by 89% ... in 2024/25", citing HMRC (27 Aug 2026 release): liabilities £24.2bn, gains £127.3bn, 584,000 payers; corroborated by Professional Adviser, 27 Aug 2026. HMRC page not on the fetch al… <https://www.evelyn.com/press-centre/all-press-releases/capital-gains-tax-liabilities-soar-by-89-to-record-amount-in-202425/> | - | Press summaries; cite only. HMRC data is OGL v3 |
| S35 | Hollands (Evelyn Partners), Professional Paraplanner, 29 July 2025, citing HMRC 2023-24: liabilities £12.1bn, 378,000 payers, gains £65.9bn <https://professionalparaplanner.co.uk/technicalzone/what-the-latest-cgt-revenue-data-reveals/> | - | Press summary; cite only |
| S36 | Spear's, "Wealthy investors drive record £24.2bn capital gains tax bill", 27 Aug 2026 <https://spearswms.com/wealth/wealthy-investors-drive-record-24-2bn-capital-gains-tax-bill/> | - | Press summary; cite only |
| S37 | Advani, Hughson, Summers (2023), How much tax do the rich really pay? Evidence from the UK, Oxford Review of Economic Policy 39(3) 406-437, doi 10.1093/oxrep/grad032 (the register earlier wrote "Summers (2023)" and read the LSE summary only; the held publishe… <https://doi.org/10.1093/oxrep/grad032> | - | CC BY 4.0 |
| S38 | Adam, Hodge, Phillips, Xu (IFS), Revaluation and reform: bringing council tax in England into the 21st century, summary (c. 2020), pp. 2, 4; the held file is the full report (R168), PDF p. 24 used, printed offset not checked <https://ifs.org.uk/sites/default/files/output_url_files/Summary-Revaluation-and-reform-bringing-council-tax-in-England-into-the-21st-century.pdf> | - | Cite only |
| S39 | Onward, Leunig (2024), proposal for a proportional property tax with Fairer Share (17 Aug 2024, modified 11 June 2025); web page read, report not <https://ukonward.com/?p=35267> | - | Cite only |
| S40 | Neidle, Tax Policy Associates, "What would a land value tax actually do?", 12 July 2026 (modified 20 Sept 2026); first 100,000 of 233,787 characters read. A mirror at progress.org was also read <https://taxpolicy.org.uk/2026/07/12/what-would-a-land-value-tax-actually-do/> | - | Site terms not checked; cite only |
| S41 | HM Treasury, Green Book Discount Rate Review 2026: HM Treasury response, Box 1.A p. 7, para 2.36 p. 15, para 2.46 p. 17, para 1.5 p. 6 (new Green Book version due October 2026). The Green Book text itself was not on the fetch allowlist <https://assets.publishing.service.gov.uk/media/6ae0b3a97cf9b2248904678e/Green_Book_Discount_Rate_Review_2026_-_HM_Treasury_response.pdf> | - | Crown copyright, OGL v3 |
| S42 | Green Book Discount Rate Review, Findings and Recommendations, Table 1, paras 7, 8, 55, 60 (the independent review's recommended schedule) <https://assets.publishing.service.gov.uk/media/6a43915e7ac6fd9c6a94abbe/Findings_and_Recommendations_-_Green_Book_Discount_Rate_Review.pdf> | - | Crown copyright, OGL v3 |
| S43 | HMRC, Tax receipts and National Insurance contributions for the UK, Business Taxes, Figure 4 commentary: "receipts in 2025 to 2026 are £101.5 billion" (latest bulletin; read through a reader note, 19 Dec 2026). Earlier vintage: BDO press release, 24 Sept 2026… <https://www.gov.uk/government/statistics/hmrc-tax-and-nics-receipts-for-the-uk/hmrc-tax-receipts-and-national-insurance-contributions-for-the-uk-new-annual-bulletin> | - | HMRC data is OGL v3 |
| SH1 | Civitas (Feb 2025), Balancing taxes and benefits: the net recipience puzzle, Table 4.1, Figures 3.1 to 3.3 (ONS ETB FYE 2023 data), https://www.civitas.org.uk/content/files/Balancing-taxes-and-benefits.pdf | 2026-11-17 | Free to read; cite only |
| SH2 | ONS, The effects of taxes and benefits on household income, FYE 2024 (released 25 Sep 2025), bulletin and dataset page (correction notices) | 2026-11-17 | Open Government Licence v3.0 |
| SH4 | ONS, Average household income, UK: FYE 2025 | 2026-11-17 | Open Government Licence v3.0 |
| SH5 | Care England, Pay in the adult social care sector in England (Skills for Care, Dec 2025 median), https://www.careengland.org.uk/briefing-pay-in-the-adult-social-care-sector-in-england/ | 2026-11-17 | Free to read; cite only |
| SH6 | Weightmans, ASHE 2026: care earnings (Table 26.5a, 26.7a centiles), Oct 2026 | 2026-11-17 | Free to read; cite only |
| SH7 | HMRC, Personal Incomes Statistics 2023 to 2024: commentary (additional-rate income tax £103.0bn) | 2026-11-17 | Open Government Licence v3.0 |
| SH8 | ONS (22 Oct 2020), Household income, spending and wealth, Great Britain: April 2016 to March 2018 | 2026-11-17 | Open Government Licence v3.0 |
| SH9 | Groom and Maddison, Non-identical quadruplets: four new estimates of the elasticity of marginal utility for the UK, Grantham/CCCEP WP121, https://www.cccep.ac.uk/wp-content/uploads/2015/10/WP121-Non-identical-quadruplets.pdf (pp. 1, 8-9, 11, 19-20, 24-28; las… | 2026-11-17 | Open access; cite only |
| SH10 | Jorda, Schularick, Taylor, Macrohistory database Release 6 (held `data/rates/JSTdatasetR6.xlsx`) | - | Free for research with citation |
| SH11 | ONS, The Effects of Taxes and Benefits on Household Income, UK, 2023/24: reference tables (`etbreferencetablesfye202324final.xlsx`, Tables 2b, 2c, 13 and 16), attached by the author and held in `data/uk-source-workbooks/` | 2026-11-17 | Open Government Licence v3.0 |
| SN1 | ONS, Household total wealth in Great Britain: April 2020 to March 2022, Table 2.6 (published 24 Jan 2025), held as `data/rates/totalwealthtables.xlsx` | 2026-11-17 | Open Government Licence v3.0 |
| SN3 | `model-specs/inputs.md` rows I-D4b (W_min £150,000; adult share 52.4%) and I-D4c (household threshold 1.78 times W_min, 91.5% of wealth; refitted 2026-11-21, brief 107c) | 2026-11-17 | repository |
| ST1 | Deloitte, UK tax rates and allowances 2026-27, https://taxscape.deloitte.com/taxtables/deloitte-uk-tax-rates-2026-27.pdf | 2026-11-17 | Free to read; cite only |
| ST2 | gov.uk, Income Tax rates and Personal Allowances, https://www.gov.uk/income-tax-rates | 2026-11-17 | Open Government Licence v3.0 |
| ST3 | gov.uk, Capital Gains Tax rates and allowances, https://www.gov.uk/capital-gains-tax/rates | 2026-11-17 | Open Government Licence v3.0 |
| ST4 | ONS, Employee earnings in the UK: 2026 (ASHE), released 22 Oct 2026 | 2026-11-17 | Open Government Licence v3.0 |
| ST6 | HMRC, Capital Gains Tax statistics commentary, 2024 to 2025 (holding periods 2023-24) | 2026-11-17 | Open Government Licence v3.0 |
| ST7 | Advani, Lonsdale, Summers (2024), CAGE Policy Briefing 40, Warwick, https://warwick.ac.uk/fac/soc/economics/research/centres/cage/manage/publications/bn40.2024.pdf (pp. 5, 10, 13, 18) | 2026-11-17 | Free to read; cite only |
| ST8 | HMRC, Annual savings statistics commentary, September 2026 | 2026-11-17 | Open Government Licence v3.0 |
| ST9 | HMRC, Personal Incomes Statistics 2023 to 2024: commentary | 2026-11-17 | Open Government Licence v3.0 |
| ST10 | ONS, Wealth and Assets Survey Round 8, Table 2.2 (held `data/rates/totalwealthtables.xlsx`) | - | Open Government Licence v3.0 |
| ST11 | gov.uk, VAT rates, https://www.gov.uk/vat-rates | 2026-11-20 | Open Government Licence v3.0 |
| ST12 | OBR, Economic and fiscal outlook October 2026, Tables A.3 (GDP) and A.5 (receipts), read through `results/308c-current-system-comparator/inputs-real.csv` (378c, note OA-20261212-03), not opened directly in this repo | 2026-12-12 | Open Government Licence v3.0 |
| SW1 | Fagereng, Guiso, Malacrino, Pistaferri (2020), Heterogeneity and persistence in returns to wealth, Econometrica 88(1) 115-170; Stanford PDF https://web.stanford.edu/%7Epista/FGMP.pdf (pp. 118-119, 132, 139, 141, 146-147, 153-156, 160-165; the last 43,000 char… | 2026-11-17 | Cite only; licence not seen |
| SW2 | Fagereng, Holm, Moll, Natvik (2019), Saving behavior across the wealth distribution: the importance of capital gains, NBER WP 26588, https://www.nber.org/papers/w26588.pdf (pp. 2, 23-25, 32; Section 5 onward not read) | 2026-11-17 | Cite only; licence not seen |
| SW3 | Advani, Bangham, Leslie (2021), The UK's wealth distribution and characteristics of high-wealth households, CAGE WP 576 (the register's S5), https://warwick.ac.uk/fac/soc/economics/research/centres/cage/manage/publications/wp576.2021.pdf (pp. 5, 18-19, 22, 26… | 2026-11-17 | Cite only; licence not seen |
| SW4 | Resolution Foundation (Oct 2025), Before the fall, https://www.resolutionfoundation.org/app/uploads/2025/10/Before-the-fall.pdf (pp. 4-5, 9, 16-17, 21-24, 45; last 37,000 characters not read) | 2026-11-17 | Cite only; licence not seen |
| SW5 | Advani, Summers, Tarrant (2025), Measuring top wealth shares in the UK, https://arunadvani.com/papers/AdvaniSummersTarrant2025_MeasuringTopWealthShares.pdf (pp. 3-4, 24-28, 31; Appendix F not read) | 2026-11-17 | Cite only; licence not seen |
| SW6 | WID.world GB series shweal_p99p100_992_j and shweal_p90p100_992_j (equal-split adults, net personal wealth), held in `data/wid/wid_long.csv` (moved from `model_v2/wid_out/`), vintage 2026-10-16 | 2026-11-17 | WID terms not checked; cite only |
| SW7 | ONS, Household total wealth in Great Britain, Round 8 tables (the register's S1), held `data/rates/totalwealthtables.xlsx`: Tables 2.2, 2.4, 2.5 | 2026-11-17 | OGL v3 (ONS data); held in repo |
| SW8 | Londono-Velez, Avila (2018), Can wealth taxation work in developing countries? Quasi-experimental evidence from Colombia, https://eml.berkeley.edu/~saez/course/londono-wealth2018.pdf (pp. 2, 4, 11, 15-17, 19-20, 22-23, 26-28; last 143,000 characters not read) | 2026-11-17 | Cite only; licence not seen |
| SW9 | Brulhart, Gruber, Krapf, Schmidheiny (2022), Behavioral responses to wealth taxes: evidence from Switzerland, AEJ: Economic Policy 14(4) 111-150, https://edoc.unibas.ch/90165/1/pol.20200258.pdf (abstract and metadata only; the body was not returned) | 2026-11-17 | Cite only; licence not seen |
| SW10 | Gregg, Kanabar (2021), Intergenerational wealth transmission in Great Britain, ISER WP 2021-04, https://www.iser.essex.ac.uk/wp-content/uploads/files/working-papers/iser/2021-04.pdf (Tables 2, 5, 6; pp. 21-28) | 2026-11-17 | Cite only; licence not seen |

## Table

Columns: **Parameter** (register id, `levers.<name>` or `pack.GBR.<file>`); **Value** (the central value or default); **Unit**; **Low / High** (the register's range, empty for levers and pack files); **Sources** (codes above, or the file the row comes from); **Date** (access or retrieval date the record gives); **Status**; **Ledger** (the assumptions-ledger rows that name the parameter); **Lever row** (the lever-register row that names it, i.e. where it is swept or set).

| Parameter | What | Value | Unit | Low | High | Sources | Date | Status | Ledger | Lever row |
|---|---|---|---|---|---|---|---|---|---|---|
| I-D4a | Household wealth to GDP, total wealth incl. private pensions (ω numerator; M1a, M2) | 6.14 | ratio, nominal GDP of wave midpoint year | 5.8 | 7.5 | S1, S3, S4 |  | assumption | N2, N3, N10 | Wealth stock, distribution |
| I-D4b | Share of adults at or above W_min = £150,000 (half of £300,000 median house price; M2b, ω) | 52.4 | % of adults | 49.3 | 64.3 | S1, S8 |  | assumption |  | Threshold ratio;Wealth stock, distribution |
| I-D4c | Share of total wealth held by those adults (ω; M1a, M2) | 91.5 | % of total wealth | 89.7 | 96.4 | S1 |  | assumption |  | Wealth stock, distribution |
| I-D4d | Top 1% wealth share, 2016-18 (tail check; M2) | 18 | % of personal wealth | 14.4 | 23 | S5, S6 |  | literature |  | Wealth stock, distribution |
| I-D4e | Wealth missing from WAS at the top, as % of WAS total (ω, tail add-on) | 5 | % of total wealth | 0 | 5.6 | S5 |  | assumption |  | Wealth stock, distribution |
| I-D4f | Sunday Times Rich List 2026, combined wealth of 350 entries (tail dataset; M2) | 784 | £bn, 2026 | 784 | 784 | S7 |  | data |  | Wealth stock, distribution |
| I-D4g | Household net worth over GDP, national balance sheet basis (cross-check on I-D4a; M2) | 3.6 | ratio | 3.6 | 3.6 | S12 |  | literature |  | Wealth stock, distribution |
| I-D4h | Adults per household, all households, Great Britain (converts household wealth bands to a… | 1.93 | adults per household | 1.86 | 1.93 | S1 |  | assumption |  | Wealth stock, distribution |
| I-D4i | Pareto alpha splitting the named Rich List tier (tail construction; M1a, M2) | 1.5 | coefficient | 1.2 | 2 |  |  | assumption |  | Wealth stock, distribution |
| I-D4j | Number of entries in the Rich List used for the named tier (tail construction; M1a) | 350 | count | 350 | 350 | S7 |  | assumption |  | Wealth stock, distribution |
| I-D4k | First cut of the named tier, as a share of its members (tail construction; M1a) | 1 | % of Rich List members | 1 | 1 |  |  | assumption |  | Wealth stock, distribution |
| I-D4l | Second cut of the named tier, as a share of its members (tail construction; M1a) | 10 | % of Rich List members | 10 | 10 |  |  | assumption |  |  |
| I-D9a | Mean gross household income, wealth D4 to 5 (M2b, M2c) | 50300 | £ per year, FYE 2024 level | 40200 | 60400 | S1, S9 |  | assumption |  | Income and liquid assets by wealth band |
| I-D9b | Mean gross household income, wealth D6 to 7 | 63000 | £ per year | 50400 | 75600 |  |  | assumption |  | Income and liquid assets by wealth band |
| I-D9c | Mean gross household income, wealth D8 to 9 | 71500 | £ per year | 57200 | 85800 |  |  | assumption |  | Income and liquid assets by wealth band |
| I-D9d | Mean gross household income, wealth D10 | 71400 | £ per year | 57100 | 85700 |  |  | assumption |  | Income and liquid assets by wealth band |
| I-D9e | Net financial wealth as share of total wealth, wealth D4 to 5 (M2c, M4b; upper-side proxy… | 6.6 | % of total wealth | 5.6 | 6.6 | S1, S2 |  | data |  | Income and liquid assets by wealth band |
| I-D9f | Same, wealth D6 to 7 | 9.3 | % of total wealth | 8.4 | 9.3 |  |  | not evidenced |  | Income and liquid assets by wealth band |
| I-D9g | Same, wealth D8 to 9 | 12.8 | % of total wealth | 10.4 | 12.8 |  |  | not evidenced |  | Income and liquid assets by wealth band |
| I-D9h | Same, wealth D10 | 19.3 | % of total wealth | 17.1 | 21.5 |  |  | not evidenced |  | Income and liquid assets by wealth band |
| I-D9i | Mean gross household income, wealth D1 (lowest decile, below about £17,100) | 25500 | £ per year, FYE 2024 level | 20400 | 41600 | S1 |  | assumption |  | Income and liquid assets by wealth band |
| I-D9j | Same, wealth D2 (about £17,100 to £45,800) | 31000 | £ per year | 24800 | 44100 |  |  | assumption |  | Income and liquid assets by wealth band |
| I-D9k | Same, wealth D3 (about £45,800 to £104,300) | 37500 | £ per year | 30000 | 47100 |  |  | assumption |  | Income and liquid assets by wealth band |
| I-D9l | Net financial wealth as share of total wealth, wealth D1 (net debt; liquid assets cannot… | -104.9 | % of total wealth | -132 | -93.4 | S1 |  | data |  | Income and liquid assets by wealth band |
| I-D9m | Same, wealth D2 | 4.2 | % of total wealth | 0.5 | 4.2 |  |  | not evidenced |  | Income and liquid assets by wealth band |
| I-D9n | Same, wealth D3 | 5.8 | % of total wealth | 4.1 | 5.8 |  |  | not evidenced |  | Income and liquid assets by wealth band |
| I-D1a | Mean real total return on wealth, **arithmetic**, level 2 (g; M1a identity, P3) | 4.74 | % per year | 3.41 | 6.07 | S10 |  | assumption |  | Real asset returns |
| I-D1b | Standard deviation of annual real total return, marginal, level 2 | 8.22 | % per year | 7.47 | 8.96 | S10 |  | assumption |  | Real asset returns |
| I-D1c | Loss-year frequency: **output of the generator, not an input** |  | % of years |  |  | S10 |  | data |  | Real asset returns |
| I-D1d | Longest loss run: **output of the generator, not an input** |  | years |  |  | S10 |  | data |  | Real asset returns |
| I-D1a2 | Mean real total return, **geometric** (wealth path compounding; M3) | 4.42 | % per year | 3.07 | 5.73 | S10 |  | data |  | Real asset returns |
| I-D1b2 | Lag-1 autocorrelation of the annual real return, level 2 | 0.3 | correlation | 0.19 | 0.42 | S10 |  | assumption |  | Real asset returns |
| I-D1a0 | Spread of 30-year geometric means (level 1 display, **not a level 2 range**) | 3.73 | % per year | 2.18 | 7.47 | S10 |  | data |  | Real asset returns |
| I-D1f | Named scenario: UK 1950-2019 arithmetic mean and SD (only if the author runs the break) |  | % per year |  |  | S10 |  | data |  | Crash scenario;Real asset returns |
| I-D1g | Effective independent annual observations | 63 | count |  |  |  |  | not evidenced |  | Real asset returns |
| I-D1e | Gap between the end of the return history and the last full year | 6 | years to 2025 | 5 | 6 | S10 |  | data |  |  |
| I-D1h | Scenario range, real return on pension wealth, `r_pension` (household step; no held serie… | 5.2 | % per year | 3.44 | 6.96 |  |  | assumption |  | Pension and account rates |
| I-D1i | Scenario range, real return on net financial wealth, `r_financial` (household step; no he… | 5.2 | % per year | 3.44 | 6.96 |  |  | assumption |  | Pension and account rates |
| I-D1j | Scenario assumption, real return on physical wealth (contents and vehicles), `r_physical`… | 0 | % per year | 0 | 0 |  |  | assumption |  | Pension and account rates |
| I-D1k | Scenario range, pension accrual, aggregate, ONS basis: pension adjustment D.8 over househ… | 4.83 | % of B.6g per year | 3.01 | 9.74 |  |  | assumption |  | Pension and account rates |
| I-D1l | Scenario ceiling, pension wealth held by a tail line (D10a, D10b, RL3, RL2, RL1), an abso… | 0.386 | £m per adult |  |  |  |  | assumption | N22 | Pension and account rates |
| I-D1m | Scenario range, real annual interest rate on deferred WDT lien balances, `r_def` (househo… | 2 | % real per year | 0 | 3 |  |  | assumption |  | Pension and account rates;Route shares, lien rate |
| I-D1n | Scenario switch, pension valuation basis: multiplier on the opening pension stock, IFS gi… | 1.96 | ratio of IFS-basis to ONS-basis pension… | 1 | 2.02 |  |  | assumption |  | Pension and account rates |
| I-D1o | Scenario range, real holding gain on property (housing), `PROPERTY_GAIN` (household arm;… | 1.6455 | % per year | -0.0995 | 3.2454 |  |  | assumption |  | Pension and account rates |
| I-D1p | Scenario axis, the fund's return setting, `fund_return` (household arm; the switch of bri… |  | setting |  |  |  |  | assumption |  |  |
| I-D5a | Loss of taxable base to all behavioural responses at a 1% annual wealth tax, after 4 to 8… | 12 | % of base | 7 | 17 | S13, S15 |  | assumption | N10 | M1 net inflow |
| I-D5b | Part of the response that is avoidance or under-reporting (D5; shifts declared alpha, M1a) | 6 | % of base | 3.5 | 8.5 | S13 |  | assumption |  |  |
| I-D5c | Share of affected people leaving UK tax residence after a targeted tax rise (D5; ω, M7) | 6 | % of affected group | 0 | 11 | S14, S13 |  | assumption |  |  |
| I-D5d | Understatement of assessed value for assets with discretionary valuation, such as private… | 11 | % of true value | 0 | 22 | S13 |  | assumption |  |  |
| I-D6a | Share of council tax receipts borne by the top income decile (D6; M1d, M4) | 13.5 | % of the tax | 13.5 | 14 | S23, SH11 | 2026-11-17 | data |  |  |
| I-D6b | Share of business rates receipts borne by the top income decile (D6; M1d, M4) | 23.7 | % of the tax | 23.2 | 23.7 | S22, S1, S9 |  | assumption |  |  |
| I-D6c | Share of corporation tax receipts borne by the top income decile (D6; M1d, M4) | 25.2 | % of the tax | 22.7 | 25.7 | S22, S1, S9 |  | assumption |  |  |
| I-D6d | Share of capital gains tax receipts borne by the top income decile (D6; M1d, M4) | 55 | % of the tax | 52 | 55 | S20, S1, S9 |  | assumption |  |  |
| I-D6e | Share of inheritance tax receipts borne by the top income decile (D6; M1d, M4) | 28.5 | % of the tax | 25 | 30.4 | S1, S21 |  | assumption |  |  |
| I-D6f | Share of stamp duties on property receipts borne by the top income decile (D6; M1d, M4) | 21.8 | % of the tax | 21.8 | 28.2 | S1, S23 |  | assumption |  |  |
| I-D6g | Share of stamp taxes on shares receipts borne by the top income decile (D6; M1d, M4) | 25 | % of the tax | 21.8 | 28.5 | S1, S23 |  | assumption |  |  |
| I-D6h | Share of council tax receipts borne by the bottom five income deciles (D6; M1d, M4) | 45.8 | % of the tax | 44.8 | 47.1 | S23, SH11 | 2026-11-17 | data |  |  |
| I-D6i | Share of business rates receipts borne by the bottom five income deciles (D6; M1d, M4) | 30.6 | % of the tax | 29.8 | 32.4 | S22, S1, S9 |  | assumption |  |  |
| I-D6j | Share of corporation tax receipts borne by the bottom five income deciles (D6; M1d, M4) | 29.5 | % of the tax | 28.5 | 33.9 | S22, S1, S9 |  | assumption |  |  |
| I-D6k | Share of capital gains tax receipts borne by the bottom five income deciles (D6; M1d, M4) | 3.3 | % of the tax | 2.5 | 4.9 | S20, S1, S9 |  | assumption |  |  |
| I-D6l | Share of inheritance tax receipts borne by the bottom five income deciles (D6; M1d, M4) | 34.5 | % of the tax | 33.3 | 40.4 | S1, S21 |  | assumption |  |  |
| I-D6m | Share of stamp duties on property receipts borne by the bottom five income deciles (D6; M… | 36 | % of the tax | 24.5 | 36 | S1, S23 |  | assumption |  |  |
| I-D6n | Share of stamp taxes on shares receipts borne by the bottom five income deciles (D6; M1d,… | 33.3 | % of the tax | 33.3 | 36 | S1, S23 |  | assumption |  |  |
| I-D6o | Share of business rates receipts borne by the top income decile, ONS allocation (D6 cross… | 15.7 | % of the tax | 15.7 | 18.6 | S23, SH11 | 2026-11-17 | data |  |  |
| I-D6p | Share of business rates receipts borne by the bottom five income deciles, ONS allocation… | 42.7 | % of the tax | 37.7 | 42.7 | S23, SH11 | 2026-11-17 | data |  |  |
| I-D6q | Share of stamp duty on house purchase borne by the top original-income decile (D6 cross-c… | 55.9 | % of the tax | 55.9 | 55.9 | S23, SH11 | 2026-11-17 | data |  |  |
| I-D10a | Fall in house price per £1 of annual council tax (retiring council tax raises price by th… | 30.4 | £ of price per £1 a year | 24.4 | 33.6 | S16 |  | data |  |  |
| I-D10b | Rise in dwelling and land value if council tax is retired, full capitalisation (metric S1… | 24.2 | % of gross dwelling and land value | 19.4 | 26.7 | S16, S12 |  | assumption |  |  |
| I-D10c | Share of a cut in stamp duty that ends up in the pre-tax house price (metric S1; M2, M4) | 40 | % of the tax cut | 0 | 100 | S17, S18 |  | assumption |  |  |
| I-M5a | Zucman global minimum tax, rate (M5; the base case for `zucman_floor`) | 2 | % of total wealth per year | 2 | 2 | S24 |  | data |  |  |
| I-M5b | Zucman global minimum tax, threshold (M5) | 1 | US$ bn of net wealth | 0.1 | 1 | S24 |  | data |  |  |
| I-M5c | Zucman global minimum tax, revenue at the US$1bn threshold (M5) | 225 | US$ bn per year | 200 | 250 | S24 |  | assumption |  |  |
| I-M5d | UK 2% minimum tax (Tippet and Zucman), threshold (M5) | 100 | £m of net wealth | 50 | 250 | S25, S26 |  | literature |  |  |
| I-M5e | UK 2% minimum tax, revenue in 2026 net of avoidance (M5) | 10.41 | £bn per year, 2026 | 9.86 | 12.53 | S25, S26 |  | literature |  |  |
| I-M5f | UK 2% minimum tax, households above £100m (M5; payer count) | 946 | households | 946 | 1086 | S25 |  | literature |  |  |
| I-M5g | UK 2% minimum tax, income tax already paid as a share of wealth, the credit (M5, M6 compa… | 0.2 | % of wealth per year | 0.1 | 0.5 | S25 |  | assumption |  |  |
| I-M5h | Tax Justice UK and Patriotic Millionaires UK net wealth tax, rate (M5) | 2 | % per year | 2 | 2 | S27 |  | literature |  |  |
| I-M5i | Same, threshold (M5) | 10 | £m of net assets | 10 | 10 | S27 |  | literature |  |  |
| I-M5j | Same, revenue and payers (M5) | 24 | £bn per year | 24 | 24 | S27 |  | literature |  |  |
| I-M5k | Green Party proposal, marginal rate (M5) | 1 | % per year | 1 | 2 | S28 |  | literature |  |  |
| I-M5l | Green Party proposal, thresholds (M5) | 10 | £m of assets | 10 | 1000 | S28 |  | literature |  |  |
| I-M5m | Green Party proposal, claimed revenue (M5) | 15 | £bn per year | 15 | 16 | S28 |  | literature |  |  |
| I-M5n | Independent yield of a 1% annual wealth tax, before behavioural response (cross-check on… | 10 | £bn per year | 10 | 33 | S30 |  | assumption |  |  |
| I-M5o | Wealth Tax Commission one-off tax, rate (M5) | 5 | % of wealth, total over five years | 5 | 5 | S29 |  | literature |  |  |
| I-M5p | Same, threshold (M5) | 500 | £k of net wealth | 500 | 2000 | S29 |  | literature |  |  |
| I-M5q | Same, revenue over the five years (M5) | 260 | £bn in total | 80 | 260 | S29 |  | literature |  |  |
| I-M6a | IHT liability over the wealth of adults at or above W_min (M6) | 0.057 | % of wealth per year | 0.051 | 0.058 | S21, S1 |  | assumption |  |  |
| I-M6b | IHT liability over wealth decile D10 (M6) | 0.112 | % of wealth per year | 0.098 | 0.127 | S21, S1 |  | assumption |  |  |
| I-M6c | IHT liability over wealth deciles D8 to 9 (M6) | 0.019 | % of wealth per year | 0 | 0.036 | S21, S1 |  | assumption |  |  |
| I-M6d | IHT liability over wealth deciles D4 to 7 (M6) | 0 | % of wealth per year | 0 | 0 | S21 |  | assumption |  |  |
| I-M6e | IHT effective rate on estates of £1m to £2m (M6) | 14.4 | % of estate value | 12 | 19 | S21 |  | literature |  |  |
| I-M6f | IHT effective rate on estates of £2m to £7.5m (M6) | 25 | % of estate value | 25 | 25 | S21 |  | literature |  |  |
| I-M6g | IHT effective rate on estates above £7.5m (M6) | 18.9 | % of estate value | 18 | 23 | S21 |  | literature |  |  |
| I-M6h | CGT liability over the wealth of adults at or above W_min (M6) | 0.146 | % of wealth per year | 0.093 | 0.199 | S34, S35, S1 |  | assumption |  |  |
| I-M6i | CGT liability over wealth decile D10 (M6) | 0.238 | % of wealth per year | 0.099 | 0.438 | S34, S35, S36, S1 |  | assumption |  |  |
| I-M6j | Share of CGT from the largest gains, those of £5m or more (M6) | 45 | % of total | 45 | 45 | S36 |  | literature |  |  |
| I-M6k | CGT liability, UK, all payers (M6, M8 base) | 18.2 | £bn per year | 12.1 | 24.2 | S34, S35 |  | assumption |  |  |
| I-M6l | Income tax and NICs, mean effective average tax rate on taxpayers with £3m or more of tax… | 42 | % of taxable income | 37 | 47 | S37 |  | data |  |  |
| I-M6m | Income tax receipts over total household wealth, all GB households (M6; context) | 2.16 | % of total wealth per year | 2.08 | 2.26 | S1 |  | data |  |  |
| I-M8a | CGT aligned with income tax, static revenue (M8) | 10 | £bn per year, about 2029-30 | 8 | 12 | S31, S32 |  | literature |  |  |
| I-M8b | Ending the CGT uplift at death, static revenue (M8) | 2.3 | £bn per year, 2029-30 | 2 | 2.3 | S31, S30 |  | literature |  |  |
| I-M8c | CGT reform in full: aligned rates plus no uplift (M8 specification) | 12.3 | £bn per year | 10 | 14.3 | S30, S31, S32 |  | assumption |  |  |
| I-M8d | Proportional property tax, rate on property value, replacing council tax and stamp duty (… | 0.71 | % of value per year | 0.44 | 0.81 | S39, S38, S40 |  | assumption |  |  |
| I-M8e | Revenue the property tax and LVT reforms replace: residential council tax plus stamp duty… | 56.7 | £bn per year, about 2025-26 | 45.2 | 56.7 | S40, S39, S30 |  | literature |  |  |
| I-M8f | Land value tax, revenue-neutral rate on land value, replacing council tax and stamp duty… | 1.28 | % of land value per year | 1.1 | 1.7 | S40 |  | literature |  |  |
| I-M8g | Land value tax replacing business rates, static revenue change (M8) | -4 | £bn per year (negative is a loss) | -10 | -4 | S31 |  | literature |  |  |
| I-D7a | Corporate levy yield, v2 (M1b) | 2.82 | % of GDP | 2.77 | 2.88 |  |  | assumption |  |  |
| I-D7b | Corporation tax receipts retired by WDT, 2025-26 outturn (M1e) | 3.202 | % of GDP | 3.202 | 3.202 | ST12 | 2026-12-12 | data |  |  |
| I-D7c | Levy yield as a share of corporation tax retired (M1b against M1e) | 0.881 | ratio | 0.865 | 0.899 |  |  | not evidenced |  |  |
| I-D7d | Corporation tax receipts, 2025-26 (cross-check on I-D7b) | 101.5 | £bn | 96.6 | 101.5 | S43 |  | literature |  |  |
| I-D7e | Market capitalisation of UK-incorporated LSE-listed companies over GDP, start of path (co… | 84.1 | % of GDP | 63.6 | 175.3 |  |  | not evidenced | N14 | Corporate levy |
| I-D7f | Share of the listed companies' market-cap gain that is held inside the UK household base,… | 30 | share of listed equity | 11.6 | 41.2 |  |  | assumption |  | Corporate levy |
| I-D7g | Rate on the foreign holders whose beneficial owner is attributed, a final charge on the m… | 15 | % of the market-cap gain | 4 | 70 |  |  | assumption |  | Corporate levy |
| I-D7h | Ratio of the final charge on unattributed foreign holders to the attributed foreign rate… | 2 | ratio | 1 | 6 |  |  | assumption |  | Corporate levy |
| I-D7i | Share of the foreign holders' gain whose beneficial owner is attributed (`a`; corporate l… | 50 | share of foreign holdings | 0 | 100 |  |  | assumption |  | Corporate levy |
| I-D7j | Native share of the listed companies' market capitalisation, all treated as attributed (`… | 41.2 | share of listed equity | 41.2 | 46.3 |  |  | not evidenced |  | Corporate levy |
| I-D8a | Reserve target as a multiple of the trailing mean annual refund, each of the short and th… | 3 | multiple | 3 | 3 |  |  | not evidenced |  |  |
| I-D8b | Long reserve fill time (P1) | 7 | years | 6 | 10 |  |  | not evidenced |  |  |
| I-D8c | Short reserve fill time (P1) | 3 | years | 3 | 3 |  |  | not evidenced |  |  |
| I-D8d | Reserve unit option: which `A` the fund targets (D8; fund design 207c: 1 = A1 positive ne… | 2 | option (1, 2, 3) | 1 | 3 |  |  | assumption |  |  |
| I-D8e | Window `w` of the reserve unit `A`, A2 and A3 (D8; fund design 207c) | 5 | years | 3 | 10 |  |  | assumption |  |  |
| I-D8f | Short reserve multiple `s`: S* = s A (D8; fund design 207c) | 3 | multiple | 0.5 | 6 |  |  | assumption |  | Fund reserves |
| I-D8g | Short reserve as a multiple `s_b` of the largest refund of the last 10 years (D8; fund de… | 1.5 | multiple | 1 | 2 |  |  | assumption |  |  |
| I-D8h | Long reserve multiple `l`: L* = l A (D8; fund design 207c) | 3 | multiple | 3 | 3 |  |  | assumption |  |  |
| I-D8i | Smoothing window `q` of the long-reserve level `Lbar` (D8; fund design 207c, read by 208c) | 3 | years | 1 | 5 |  |  | assumption |  |  |
| I-D8j | Cap ratchet `delta`: the cap falls by at most this share a year (D8; fund design 207c) | 1 | share a year | 0.05 | 1 |  |  | assumption |  |  |
| I-D8k | Fund waterfall switch (D8; fund waterfall 213c: 0 = off, the 207c capped fund or `fund()`… | 0 | switch (0, 1) | 0 | 1 |  |  | assumption |  |  |
| I-D8l | L multiple `n` of the revenue already replaced in the long-reserve target L* = max(l A, n… | 0 | years of replaced revenue | 0 | 5 |  |  | assumption |  | Fund reserves |
| I-D8m | Fund running cost `o`, basis points of fund assets a year (D8; fund waterfall 213c, 219c) | 20 | basis points of fund assets a year | 5 | 55 |  |  | assumption |  | Fund running cost `o` |
| I-D8n | Cap flag: the cap S* + L* binds and the surplus is released (D8; fund waterfall 213c: 1 =… | 1 | switch (0, 1) | 0 | 1 |  |  | assumption |  | Fund cap `fund_cap`, `cap_release` |
| I-D8o | Replacement step `x`: share of the original receipts of each eligible tax cut a year (D8;… | 0.05 | share a year | 0.01 | 0.1 |  |  | assumption |  | Pace `x` (a driver setting or I-D8o, no key in `levers.json… |
| I-D8p | Council multiplier `m` of the phase-two taxes (income tax, NI, VAT): the step is `m x` (D… | 0.1 | multiple | 0 | 1 |  |  | assumption |  |  |
| I-D8q | Pause level `p`: the cut is paused in a year when L at year end is below `p L*` (D8; repl… | 0.75 | share of L* | 0.5 | 1 |  |  | assumption |  |  |
| I-D8r | Phase threshold `theta`: phase two (income tax, NI, VAT) opens when the share of the six… | 1 | share | 0.9 | 1 |  |  | assumption |  |  |
| I-D8s | Extra-cut case: 0 = E0 none, 1 = E1 all surplus, 2 = E2 five-year mean surplus, 3 = E3 on… | 1 | option (0 to 3) | 0 | 3 |  |  | assumption |  |  |
| I-D8t | Phase rule: 1 = sequential (the six, then phase two), 2 = simultaneous (all nine from the… | 1 | option (1, 2) | 1 | 2 |  |  | assumption |  |  |
| I-D11a | Discount rate, years 1 to 30 (M3) | 3 | % real per year | 3 | 3.5 | S41, S42 |  | literature |  |  |
| I-D11b | Discount rate, years 31 to 75 (M3; unused at G = 30) | 2.5 | % real per year | 2.5 | 3 | S41, S42 |  | literature |  |  |
| I-D11c | Discount rate, years 76 to 125 (M3; unused at G = 30) | 2.25 | % real per year | 2.25 | 2.5 | S41, S42 |  | literature |  |  |
| I-D11d | Discount rate beyond year 125 (M3; unused) |  | n/a |  |  | S41, S42 |  | literature |  |  |
| I-D13a | Share of initial wealth value held on Route A, no declaration (D13; kernel route mix, M1a… | 50 | % of initial value | 48 | 53 |  |  | assumption |  | Route shares, lien rate |
| I-D13b | Share of initial wealth value held on Route B, payment from the asset (D13; kernel route… | 25 | % of initial value | 25 | 25 |  |  | assumption |  |  |
| I-D13c | Share of initial wealth value held on Route C, self-declared and verified later (D13; ker… | 8 | % of initial value | 5 | 10 |  |  | assumption |  |  |
| I-D13d | Share of initial wealth value held on Route D, auction on the declared value (D13; kernel… | 17 | % of initial value | 17 | 17 |  |  | assumption |  |  |
| I-D13e | Route B payment mode (D13; kernel, M2b, M2c) |  | mode |  |  |  |  | assumption |  |  |
| I-D14a | Verification hazard, Route C: yearly chance a self-declared Route C asset is verified (D1… | 5 | % per year | 0 | 10 |  |  | assumption |  |  |
| I-D14b | Corrective-auction hazard, Route D: yearly chance a Route D asset is re-auctioned at the… | 5 | % per year | 0 | 10 |  |  | assumption |  |  |
| I-D14c | Consumption share of net worth each year, `c` (D14; kernel `grow_and_consume`, M1a, M2, M… | 3.5 | % of net worth per year | 0.5 | 5 |  |  | assumption |  |  |
| I-D14d | Trailing years in the mean refund `A`, `a_window` (D14; reserve rule, P1, P3) | 5 | years | 3 | 10 |  |  | assumption |  |  |
| I-D14e | Years after the long reserve fills over which coverage is measured, `horizon` (D14; reser… | 10 | years | 5 | 15 |  |  | assumption |  |  |
| I-D14f | Share of the fund held in the safe asset, `safe_share` (D14; fund, M1c) | 0 | % of fund | 0 | 100 |  |  | assumption |  |  |
| I-D14g | Reference year of the expenditure-to-GDP ratio used for reserve coverage, `exp_ref_year`… | 2019 | year | 2019 | 2019 |  |  | assumption |  |  |
| I-D14h | Reference entry wealth of a declaring holder, `V0` (D14; M7, O7, OD1: one Route C line; s… | 20 | £ m | 20 | 20 |  |  | assumption |  |  |
| I-D15a | Elasticity `eta` of capital gains tax receipts (share of GDP) to household wealth over GD… | 0.5 | elasticity | 0 | 1 |  |  | assumption |  |  |
| I-D15b | Elasticity `eta` of inheritance tax receipts (share of GDP) to household wealth over GDP… | 0.5 | elasticity | 0 | 1 |  |  | assumption |  |  |
| I-D15c | Elasticity `eta` of stamp duties (property and share lines summed) receipts (share of GDP… | 0.5 | elasticity | 0 | 1 |  |  | assumption |  |  |
| I-D15d | Elasticity `eta` of income tax receipts (share of GDP) to household wealth over GDP (D15;… | 0.5 | elasticity | 0 | 1 |  |  | assumption |  |  |
| I-D15e | Elasticity `eta` of National Insurance receipts (share of GDP) to household wealth over G… | 0.5 | elasticity | 0 | 1 |  |  | assumption |  |  |
| I-C1a | Elasticity `eps` of income tax receipts to GDP, around the trend (C1; comparator, `model-… | 1.2 | elasticity | 1 | 1.5 |  |  | assumption |  | prose in 4. Judgement constants |
| I-C1b | Elasticity `eps` of National Insurance receipts to GDP, around the trend (C1; comparator) | 1 | elasticity | 0.9 | 1.1 |  |  | assumption |  | prose in 4. Judgement constants |
| I-C1c | Elasticity `eps` of VAT receipts to GDP, around the trend (C1; comparator) | 1 | elasticity | 0.9 | 1.1 |  |  | assumption |  | prose in 4. Judgement constants |
| I-C1d | Elasticity `eps` of corporation tax receipts to GDP, around the trend (C1; comparator) | 1.5 | elasticity | 1 | 2 |  |  | assumption |  | prose in 4. Judgement constants |
| I-C1e | Elasticity `eps` of business rates receipts to GDP, around the trend (C1; comparator) | 0.3 | elasticity | 0 | 0.6 |  |  | assumption |  | prose in 4. Judgement constants |
| I-C1f | Elasticity `eps` of council tax receipts to GDP, around the trend (C1; comparator) | 0.2 | elasticity | 0 | 0.5 |  |  | assumption |  | prose in 4. Judgement constants |
| I-C1g | Response window `L` of the GDP elasticities: years over which GDP growth is compared with… | 5 | years | 3 | 10 |  |  | assumption |  | prose in 4. Judgement constants |
| I-C2a | Ageing drift of public spending in the comparator (C2; swept, never a forecast) | 1.5 | pp of GDP per decade | 0 | 3 |  |  | assumption |  | ageing drift (I-C2a);prose in 4. Judgement constants |
| I-C2b | Fall of the labour share, eroding income tax and National Insurance receipts in the compa… | 2.5 | percent per decade | 0 | 5 |  |  | assumption |  | labour-share drift (I-C2b);prose in 4. Judgement constants |
| I-W1a | Gap in the average return to net worth between the 90th and 10th percentile of net worth… | 11 | percentage points per year | 11 | 18 | SW1 | 2026-11-17 | literature |  |  |
| I-W1b | Return to net worth, top 0.1% against the 75th percentile, 2004 to 2015 (014g 1) | 4.5 | percentage points per year | 4.5 | 4.5 | SW1 | 2026-11-17 | assumption |  |  |
| I-W1c | UK portfolio-implied financial return, top wealth decile minus the bottom deciles (014g 1) | 1.9 | percentage points per year | 1.8 | 2 | SW3 | 2026-11-17 | assumption |  |  |
| I-W1d | Standard deviation of the persistent individual component of the return to net worth (015… | 5.5 | percentage points | 5 | 6 | SW1 | 2026-11-17 | assumption |  |  |
| I-W2a | P10 to P90 range of the individual fixed effect in the return to net worth (015g) | 7.7 | percentage points | 7.7 | 7.7 | SW1 | 2026-11-17 | literature |  |  |
| I-W2b | Slope of a child's return fixed effect on the parent's (015g; persistence across generati… | 0.13 | coefficient | 0.127 | 0.136 | SW1 | 2026-11-17 | assumption |  |  |
| I-W2c | Slope of the return percentile of children on fathers', net worth and financial wealth (0… | 0.14 | coefficient | 0.12 | 0.16 | SW1 | 2026-11-17 | assumption |  |  |
| I-W3a | Net (active) saving rate by wealth, flat from about the 20th percentile upward (014g 2; O… | 7 | % of disposable income per year | 6 | 8 | SW2 | 2026-11-17 | assumption |  |  |
| I-W3b | Gross saving rate of the top 1% (saving including capital gains held, not sold) (014g 2) | 35 | % of disposable income per year | 35 | 35 | SW2 | 2026-11-17 | literature |  |  |
| I-W3c | UK: share of the change in family financial wealth that is net saving, the rest being ass… | 15 | % of the change | 7 | 24 | SW3 | 2026-11-17 | assumption |  |  |
| I-W3d | UK: active saving as a share of total wealth gains, 2018-20 to 2020-22 (014g 2) | 40 | % of the change | 40 | 40 | SW4 | 2026-11-17 | literature |  |  |
| I-W4a | UK: share of top-decile families still in the top decile two years later (014g 2; 016g M-… | 80 | % of families | 80 | 80 | SW3 | 2026-11-17 | literature |  |  |
| I-W4b | UK: share of new top-decile entrants who came from the ninth decile (014g 2) | 90 | % of entrants | 90 | 90 | SW3 | 2026-11-17 | literature |  |  |
| I-W4c | UK: four-year rank correlation of wealth, 2016-18 to 2020-22 (014g 2) | 75.5 | % (correlation x 100) | 74 | 77 | SW4 | 2026-11-17 | assumption |  |  |
| I-W4d | Norway: chance of moving from the bottom 99% to the top 1% of net worth over 11 years, 20… | 0.57 | % over 11 years | 0.57 | 0.57 | SW1 | 2026-11-17 | literature |  |  |
| I-W4e | Norway: share of the bottom net-worth decile reaching the top decile over 11 years, 2004… | 7 | % over 11 years | 7 | 21 | SW1 | 2026-11-17 | literature |  |  |
| I-W4f | UK: intergenerational wealth rank-rank slope (016g M-2; 014g 2) | 0.31 | coefficient | 0.27 | 0.37 | SW10 | 2026-11-17 | data |  |  |
| I-W5a | Top 10% share of household total wealth, Round 8, households basis (014g 3; OH1a start) | 40.7 | % of total wealth | 40.1 | 43.9 | SW7 | 2026-11-17 | assumption |  |  |
| I-W5b | Top 1% share of total wealth, Round 8, Pareto-implied on a household basis (014g 3; OH1a… | 13 | % of total wealth | 10.5 | 13.3 | SW7 | 2026-11-17 | assumption |  |  |
| I-W5c | Top 1% share of adult net personal wealth, the nearest published per-adult figure, 2016-1… | 16.5 | % of adult wealth | 16.5 | 18 | SW5, SW4 | 2026-11-17 | literature |  |  |
| I-W5d | Top 10% share of adult net personal wealth, 2016-18 (014g 3) | 52.5 | % of adult wealth | 52.4 | 52.5 | SW5 | 2026-11-17 | literature |  |  |
| I-W5e | Private pension wealth as a share of total household wealth, Round 8, and the basis note… | 35.4 | % of total wealth | 35.4 | 35.4 | SW7 | 2026-11-17 | data |  |  |
| I-W6a1 | Share of households with wealth of at least £150,000, Round 8 (016g M-1; OB1) | 63.7 | % of households | 62.9 | 63.7 | SW7 | 2026-11-17 | assumption |  |  |
| I-W6a2 | Share of total wealth held by households with at least £150,000, Round 8 (016g M-1; OB1) | 95.2 | % of total wealth | 95.2 | 95.2 | SW7 | 2026-11-17 | assumption |  |  |
| I-W6b1 | Share of households with wealth of at least £250,000, Round 8 (016g M-1; OB1) | 53.8 | % of households | 53.1 | 53.8 | SW7 | 2026-11-17 | assumption |  |  |
| I-W6b2 | Share of total wealth held by households with at least £250,000, Round 8 (016g M-1; OB1) | 91.4 | % of total wealth | 91.4 | 91.4 | SW7 | 2026-11-17 | assumption |  |  |
| I-W6c1 | Share of households with wealth of at least £500,000, Round 8 (016g M-1; OB1) | 34.2 | % of households | 33.8 | 34.2 | SW7 | 2026-11-17 | assumption |  |  |
| I-W6c2 | Share of total wealth held by households with at least £500,000, Round 8 (016g M-1; OB1) | 76.6 | % of total wealth | 76.6 | 76.6 | SW7 | 2026-11-17 | assumption |  |  |
| I-W6d1 | Share of households with wealth of at least £1,000,000, Round 8 (016g M-1; OB1) | 14.1 | % of households | 14.1 | 15 | SW7 | 2026-11-17 | assumption |  |  |
| I-W6d2 | Share of total wealth held by households with at least £1,000,000, Round 8 (016g M-1; OB1) | 48.9 | % of total wealth | 48.9 | 48.9 | SW7 | 2026-11-17 | assumption |  |  |
| I-W6e1 | Share of households with wealth of at least £2,000,000, Round 8 (016g M-1; OB1) | 3.45 | % of households | 2.92 | 3.51 | SW7 | 2026-11-17 | assumption |  |  |
| I-W6e2 | Share of total wealth held by households with at least £2,000,000, Round 8 (016g M-1; OB1) | 24.9 | % of total wealth | 19.7 | 25.5 | SW7 | 2026-11-17 | assumption |  |  |
| I-W6f1 | Share of households with wealth of at least £5,000,000, Round 8 (016g M-1; OB1) | 0.5 | % of households | 0.31 | 0.52 | SW7 | 2026-11-17 | assumption |  |  |
| I-W6f2 | Share of total wealth held by households with at least £5,000,000, Round 8 (016g M-1; OB1) | 9 | % of total wealth | 5.3 | 9.5 | SW7 | 2026-11-17 | assumption |  |  |
| I-W6g1 | Share of households with wealth of at least £10,000,000, Round 8 (016g M-1; OB1) | 0.12 | % of households | 0.06 | 0.12 | SW7 | 2026-11-17 | assumption |  |  |
| I-W6g2 | Share of total wealth held by households with at least £10,000,000, Round 8 (016g M-1; OB… | 4.2 | % of total wealth | 1.9 | 4.5 | SW7 | 2026-11-17 | assumption |  |  |
| I-W7a | UK top 1% share of net personal wealth, WID, equal-split adults, level and range since 19… | 21.3 | % of wealth | 18.3 | 22.6 | SW6 | 2026-11-17 | data |  |  |
| I-W7b | UK top 10% share of net personal wealth, WID, level and range since 1990 (014g 9) | 57.1 | % of wealth | 51.6 | 57.8 | SW6 | 2026-11-17 | data |  |  |
| I-W8a | UK: annual probability that a top-decile adult falls out of the top decile (016g M-2) | 10.6 | % per year | 7.8 | 13.4 | SW3 | 2026-11-17 | assumption |  |  |
| I-W8b | UK: annual probability that a family in the bottom half moves into the top half (016g M-2) | 3.6 | % per year | 3.3 | 3.8 | SW3 | 2026-11-17 | assumption |  |  |
| I-W9a | Excess mass of reported wealth just below the wealth tax notch, as a multiple of the coun… | 4.6 | multiple | 4.3 | 4.9 | SW8 | 2026-11-17 | assumption |  |  |
| I-W9b | Elasticity of reported wealth with respect to the net-of-tax rate (016g M-3; OD1, I-D5a c… | 1.3 | elasticity | 0.6 | 2 | SW8 | 2026-11-17 | assumption |  |  |
| I-W9c | Understatement of inventories (no third-party reporting) by those who bunch (016g M-3) | 22 | % of the item | 22 | 22 | SW8 | 2026-11-17 | literature |  |  |
| I-W9d | Undisclosed wealth as a share of the wealth of the top 0.01% (016g M-3) | 15.3 | % of wealth | 15.3 | 15.3 | SW8 | 2026-11-17 | literature |  |  |
| I-W9e | Switzerland: share of the rise in reported taxable wealth after a one point cut in the ca… | 55 | % of the response | 55 | 55 | SW9 | 2026-11-17 | assumption |  |  |
| I-T1a | Income tax bands, rates and personal allowance for a worker, 2026-27 (014g 4) |  | £ and % |  |  | ST1, ST2 | 2026-11-17 | literature |  |  |
| I-T1b | Employee NICs, Class 1 primary, 2026-27 (014g 4) |  | % |  |  | ST1 | 2026-11-17 | data |  |  |
| I-T1c | Median gross annual earnings, full-time employees, April 2026 (014g 4, 016g M-5) | 40911 | £ a year | 40580 | 42182 | ST4 | 2026-11-17 | literature |  |  |
| I-T1d | Income tax plus employee NICs at the median full-time wage, as % of gross pay (014g 4, M-… | 19.66 | % of gross earnings | 19.3 | 19.7 | ST1, ST2, ST4 | 2026-11-17 | literature |  |  |
| I-T1e | Tax rates on investment income for a taxpayer, 2026-27 (014g 5) |  | % |  |  | ST1, ST2 | 2026-11-17 | literature |  |  |
| I-T2a | Dividend income of UK taxpayers, tax year 2023-24 (014g 5) | 71.8 | £ bn | 71.8 | 71.8 | ST9 | 2026-11-17 | literature |  |  |
| I-T2b | Savings (bank and building society interest) income of UK taxpayers, 2023-24 (014g 5) | 18.3 | £ bn | 18.3 | 18.3 | ST9 | 2026-11-17 | literature |  |  |
| I-T2c | Taxable dividends plus interest over aggregate net financial wealth, 2023-24 income over… | 4.7 | % a year | 4.7 | 4.7 | ST9, ST10 | 2026-11-17 | assumption |  |  |
| I-T2d | Share of taxable investment income received by wealth decile 10 (014g 5) | 70 | % of total | 56 | 90 | ST10, ST8, ST9 | 2026-11-17 | assumption |  |  |
| I-T2e | Income tax on investment income in wealth decile 10 as % of its net financial wealth (014… | 2.36 | % a year | 1.68 | 3.42 | ST9, ST10, ST1 | 2026-11-17 | assumption |  |  |
| I-T2f | Concentration of dividends in very high incomes (014g 5, nearest evidence) | 76.2 | % of property, interest, dividend and o… | 76.2 | 76.2 | ST9 | 2026-11-17 | literature |  |  |
| I-T3a | Receipts, Income tax (gross of tax credits), 2025-26 outturn (389c; 014g 10 before) | 10.726 | % of GDP | 10.726 | 10.726 | ST12 | 2026-12-12 | data |  |  |
| I-T3b | Receipts, of which pay as you earn, 2025-26 outturn (404c; 8.83 the March 2023 cash forec… | 9.137 | % of GDP | 9.137 | 9.137 | ST12 | 2026-12-12 | data |  |  |
| I-T3c | Receipts, of which self assessment, 2025-26 outturn (404c; 1.97 the March 2023 cash forec… | 1.762 | % of GDP | 1.762 | 1.762 | ST12 | 2026-12-12 | data |  |  |
| I-T3d | Receipts, National insurance contributions, 2025-26 outturn (389c; 014g 10 before) | 6.658 | % of GDP | 6.658 | 6.658 | ST12 | 2026-12-12 | data |  |  |
| I-T3e | Receipts, Value added tax, 2025-26 outturn (389c; 014g 10 before) | 5.873 | % of GDP | 5.873 | 5.873 | ST12 | 2026-12-12 | data |  |  |
| I-T3f | Receipts, Corporation tax, 2025-26 outturn (389c; 014g 10 before) | 3.202 | % of GDP | 3.202 | 3.202 | ST12 | 2026-12-12 | data |  |  |
| I-T3g | Receipts, Fuel duties, 2025-26 outturn (404c; 0.95 the March 2023 cash forecast before) | 0.801 | % of GDP | 0.801 | 0.801 | ST12 | 2026-12-12 | data |  |  |
| I-T3h | Receipts, Capital gains tax, 2025-26 outturn (389c; 014g 10 before) | 0.792 | % of GDP | 0.792 | 0.792 | ST12 | 2026-12-12 | data |  |  |
| I-T3i | Receipts, Inheritance tax, 2025-26 outturn (389c; 014g 10 before) | 0.277 | % of GDP | 0.277 | 0.277 | ST12 | 2026-12-12 | data |  |  |
| I-T3j | Receipts, Stamp duties (all), 2025-26 outturn (389c; 014g 10 before) | 0.694 | % of GDP | 0.694 | 0.694 | ST12 | 2026-12-12 | data |  |  |
| I-T3k | Receipts, of which property transactions, 2025-26 outturn (389c; 014g 10 before) | 0.541 | % of GDP | 0.541 | 0.541 | ST12 | 2026-12-12 | data |  |  |
| I-T3l | Receipts, of which stamp taxes on shares, 2025-26 outturn (389c; 014g 10 before) | 0.153 | % of GDP | 0.153 | 0.153 | ST12 | 2026-12-12 | data |  |  |
| I-T3m | Receipts, Business rates, 2025-26 outturn (389c; 014g 10 before) | 1.094 | % of GDP | 1.094 | 1.094 | ST12 | 2026-12-12 | data |  |  |
| I-T3n | Receipts, Council tax, 2025-26 outturn (389c; 014g 10 before) | 1.642 | % of GDP | 1.642 | 1.642 | ST12 | 2026-12-12 | data |  |  |
| I-T3o | Receipts, Total HMRC receipts in the pack's own terms: income tax, NICs, VAT, corporation… | 29.023 | % of GDP | 29.023 | 29.023 | ST12 | 2026-12-12 | data |  |  |
| I-T3p | Receipts, Total current receipts in the pack's own terms: total HMRC plus business rates… | 31.759 | % of GDP | 31.759 | 31.759 | ST12 | 2026-12-12 | data |  |  |
| I-T3q | VAT standard rate, 2026-27 (M9, OM1: VAT lost when payers leave) | 20 | % | 20 | 20 | ST11 | 2026-11-20 | literature |  |  |
| I-T4a | Gain-bearing wealth (net property plus net financial) in wealth D4-5, April 2020 to March… | 460 | £ bn | 460 | 460 | ST10 |  | data |  |  |
| I-T4b | Gain-bearing wealth (net property plus net financial) in wealth D6-7, April 2020 to March… | 1251 | £ bn | 1251 | 1251 | ST10 |  | data |  |  |
| I-T4c | Gain-bearing wealth (net property plus net financial) in wealth D8-9, April 2020 to March… | 2460 | £ bn | 2460 | 2460 | ST10 |  | data |  |  |
| I-T4d | Gain-bearing wealth (net property plus net financial) in wealth D10, April 2020 to March… | 3181 | £ bn | 3181 | 3181 | ST10 |  | data |  |  |
| I-T4e | Accrued (unrealised) gain as a share of the market value of gain-bearing assets (014g 6) | 35 | % of value | 20 | 50 | ST6, ST10 | 2026-11-17 | assumption |  |  |
| I-T4f | Accrued gains in wealth decile 10 (014g 6) | 1113 | £ bn | 636 | 1591 | ST10 |  | assumption |  |  |
| I-T4g | Realised capital gains of UK individuals and trusts, 2024-25 (014g 6, nearest evidence) | 127 | £ bn | 69.8 | 127 | ST6 | 2026-11-17 | literature |  |  |
| I-T5a | Median holding period of disposed assets by class, 2023-24 (014g 7) |  | years |  |  | ST6 | 2026-11-17 | literature |  |  |
| I-T5b | Share of disposed assets held 5 years or less, 2023-24 (014g 7) |  | % |  |  | ST6 | 2026-11-17 | literature |  |  |
| I-T5c | Share of people paying CGT in 2020 who had no gain in the previous ten years (014g 7) | 50 | % | 50 | 50 | ST7 | 2026-11-17 | literature |  |  |
| I-T5d | Share of gains received by the 5,000 largest gainers in 2020 (014g 7) | 52.2 | % of gains | 52.2 | 52.2 | ST7 | 2026-11-17 | literature |  |  |
| I-T5e | Annual realised gains over total gain-bearing wealth, all households (014g 7) | 1.7 | % a year | 0.9 | 1.7 | ST6, ST10 | 2026-11-17 | assumption |  |  |
| I-T5f | Annual realised gains over D10 gain-bearing wealth (014g 7) | 2.1 | % a year | 1.1 | 2.2 | ST6, ST10 | 2026-11-17 | assumption |  |  |
| I-T6b | Private pension wealth as % of total wealth, wealth D6-7 (014g 8: exempt class) | 32.5 | % of total wealth | 32.5 | 35 | ST10 |  | data |  |  |
| I-T6e | Net property wealth as % of total wealth, wealth D6-7 (014g 8: home plus other property) | 45.6 | % of total wealth | 44.4 | 45.6 | ST10 |  | data |  |  |
| I-T6h | Net financial wealth as % of total wealth, wealth D6-7 (014g 8: holds ISAs and shares) | 9.3 | % of total wealth | 8.4 | 9.3 | ST10 |  | data |  |  |
| I-T6c | Private pension wealth as % of total wealth, wealth D8-9 (014g 8: exempt class) | 35.4 | % of total wealth | 35.4 | 43.1 | ST10 |  | data |  |  |
| I-T6f | Net property wealth as % of total wealth, wealth D8-9 (014g 8: home plus other property) | 42.7 | % of total wealth | 37.9 | 42.7 | ST10 |  | data |  |  |
| I-T6i | Net financial wealth as % of total wealth, wealth D8-9 (014g 8: holds ISAs and shares) | 12.8 | % of total wealth | 10.8 | 12.8 | ST10 |  | data |  |  |
| I-T6d | Private pension wealth as % of total wealth, wealth D10 (014g 8: exempt class) | 36.4 | % of total wealth | 36.4 | 46.5 | ST10 |  | data |  |  |
| I-T6g | Net property wealth as % of total wealth, wealth D10 (014g 8: home plus other property) | 38.3 | % of total wealth | 31.4 | 38.3 | ST10 |  | data |  |  |
| I-T6j | Net financial wealth as % of total wealth, wealth D10 (014g 8: holds ISAs and shares) | 19.3 | % of total wealth | 17.1 | 19.3 | ST10 |  | data |  |  |
| I-T6m | Adult ISA holdings as % of total household wealth (014g 8: ISA exempt class) | 7 | % of total wealth | 6.7 | 7.7 | ST8, ST10 | 2026-11-17 | assumption |  |  |
| I-T6k | Average ISA holding by earner, income £150,000 or more, 2023-24 (014g 8, nearest evidence… |  | £ |  | 103315 | ST8 | 2026-11-17 | literature |  |  |
| I-T6l | Share of accrued gains sheltered by business relief at death (014g 8) |  | % of gains |  |  | ST6 | 2026-11-17 | literature |  |  |
| I-T7a | CGT rate, higher and additional rate taxpayers, all asset classes, 2026-27 (015g) | 24 | % | 24 | 24 | ST3 | 2026-11-17 | literature |  |  |
| I-T7b | CGT rate, basic rate taxpayers, all asset classes, 2026-27 (015g) | 18 | % | 18 | 18 | ST3 | 2026-11-17 | literature |  |  |
| I-T7c | Business Asset Disposal Relief rate from 6 April 2026 (015g) | 18 | % | 18 | 18 | ST3 | 2026-11-17 | literature |  |  |
| I-T7d | CGT annual exempt amount, 2026-27 (015g) | 3000 | £ per person | 3000 | 3000 | ST3 | 2026-11-17 | literature |  |  |
| I-T7e | Main home exempt from CGT (private residence relief) (015g) |  | rule |  |  | ST3 | 2026-11-17 | literature |  |  |
| I-T7f | Uplift at death: unrealised gains forgiven, heir inherits at market value (015g) |  | rule |  |  | ST7 | 2026-11-17 | literature |  |  |
| I-H1a | Average total tax paid, equivalised disposable income quintile: bottom, FYE 2023 (014g 11) | 8829 | £ per household a year | 8829 | 8829 | SH1 | 2026-11-17 | data |  |  |
| I-H1f | Total tax as % of gross income, quintile bottom, FYE 2023 (014g 11) | 37.9 | % of gross income | 37.85 | 37.95 | SH1 | 2026-11-17 | data |  |  |
| I-H1b | Average total tax paid, equivalised disposable income quintile: 2nd, FYE 2023 (014g 11) | 11251 | £ per household a year | 11251 | 11251 | SH1 | 2026-11-17 | data |  |  |
| I-H1g | Total tax as % of gross income, quintile 2nd, FYE 2023 (014g 11) | 29.1 | % of gross income | 29.05 | 29.15 | SH1 | 2026-11-17 | data |  |  |
| I-H1c | Average total tax paid, equivalised disposable income quintile: 3rd, FYE 2023 (014g 11) | 16011 | £ per household a year | 16011 | 16011 | SH1 | 2026-11-17 | data |  |  |
| I-H1h | Total tax as % of gross income, quintile 3rd, FYE 2023 (014g 11) | 30.1 | % of gross income | 30.05 | 30.15 | SH1 | 2026-11-17 | data |  |  |
| I-H1d | Average total tax paid, equivalised disposable income quintile: 4th, FYE 2023 (014g 11) | 23436 | £ per household a year | 23436 | 23436 | SH1 | 2026-11-17 | data |  |  |
| I-H1i | Total tax as % of gross income, quintile 4th, FYE 2023 (014g 11) | 31.8 | % of gross income | 31.75 | 31.85 | SH1 | 2026-11-17 | data |  |  |
| I-H1e | Average total tax paid, equivalised disposable income quintile: top, FYE 2023 (014g 11) | 52441 | £ per household a year | 52441 | 52441 | SH1 | 2026-11-17 | data |  |  |
| I-H1j | Total tax as % of gross income, quintile top, FYE 2023 (014g 11) | 37.1 | % of gross income | 37.05 | 37.15 | SH1 | 2026-11-17 | data |  |  |
| I-H1k | Total tax paid per household, equivalised disposable income decile bottom, FYE 2024: dire… | 8494 | £ per household a year | 4700 | 8494 | SH11 | 2026-11-17 | data |  |  |
| I-H1l | Total tax paid per household, equivalised disposable income decile 2nd, FYE 2024: direct… | 8757 | £ per household a year | 7222 | 8757 | SH11 | 2026-11-17 | data |  |  |
| I-H1m | Total tax paid per household, equivalised disposable income decile 3rd, FYE 2024: direct… | 11923 | £ per household a year | 9086 | 11923 | SH11 | 2026-11-17 | data |  |  |
| I-H1n | Total tax paid per household, equivalised disposable income decile 4th, FYE 2024: direct… | 12837 | £ per household a year | 11995 | 13695 | SH11 | 2026-11-17 | data |  |  |
| I-H1o | Total tax paid per household, equivalised disposable income decile 5th, FYE 2024: direct… | 16242 | £ per household a year | 15031 | 16242 | SH11 | 2026-11-17 | data |  |  |
| I-H1p | Total tax paid per household, equivalised disposable income decile 6th, FYE 2024: direct… | 18435 | £ per household a year | 18435 | 20025 | SH11 | 2026-11-17 | data |  |  |
| I-H1q | Total tax paid per household, equivalised disposable income decile 7th, FYE 2024: direct… | 22132 | £ per household a year | 22132 | 22759 | SH11 | 2026-11-17 | data |  |  |
| I-H1r | Total tax paid per household, equivalised disposable income decile 8th, FYE 2024: direct… | 28430 | £ per household a year | 27466 | 28430 | SH11 | 2026-11-17 | data |  |  |
| I-H1s | Total tax paid per household, equivalised disposable income decile 9th, FYE 2024: direct… | 33009 | £ per household a year | 33009 | 35756 | SH11 | 2026-11-17 | data |  |  |
| I-H1t | Total tax paid per household, equivalised disposable income decile top, FYE 2024: direct… | 70797 | £ per household a year | 70797 | 74885 | SH11 | 2026-11-17 | data |  |  |
| I-H2b | Share of individuals in households receiving more in benefits than they pay in taxes, FYE… | 53.3 | % of individuals | 45.8 | 90.1 | SH11 | 2026-11-17 | data |  |  |
| I-H3a | Average gross income, equivalised disposable income quintile bottom, FYE 2023 (016g M-5) | 23296 | £ per household a year | 23179 | 23412 | SH1 | 2026-11-17 | assumption |  |  |
| I-H3b | Average gross income, equivalised disposable income quintile 2nd, FYE 2023 (016g M-5) | 38663 | £ per household a year | 38470 | 38857 | SH1 | 2026-11-17 | assumption |  |  |
| I-H3c | Average gross income, equivalised disposable income quintile 3rd, FYE 2023 (016g M-5) | 53193 | £ per household a year | 52927 | 53459 | SH1 | 2026-11-17 | assumption |  |  |
| I-H3d | Average gross income, equivalised disposable income quintile 4th, FYE 2023 (016g M-5) | 73698 | £ per household a year | 73330 | 74067 | SH1 | 2026-11-17 | assumption |  |  |
| I-H3e | Average gross income, equivalised disposable income quintile top, FYE 2023 (016g M-5) | 141350 | £ per household a year | 140644 | 142057 | SH1 | 2026-11-17 | assumption |  |  |
| I-H3f1 | Equivalised household income, poorest fifth, FYE 2024: original, disposable and final (01… | 15200 | £ a year | 9600 | 25700 | SH2 | 2026-11-17 | data |  |  |
| I-H3f2 | Equivalised household income, richest fifth, FYE 2024: original, disposable and final (01… | 85600 | £ a year | 85100 | 116600 | SH2 | 2026-11-17 | data |  |  |
| I-H3g | Median household disposable income, FYE 2025 (016g M-5) |  | £ a year |  |  | SH4 | 2026-11-17 | literature |  |  |
| I-H3h | Median earnings, full-time employee, UK, April 2026 (016g M-5) | 40911 | £ a year | 40580 | 42182 | ST4 | 2026-11-17 | literature |  |  |
| I-H3i | Median hourly pay, care workers, England independent sector, Dec 2025 (016g M-5) | 12.71 | £ per hour | 12.6 | 16.11 | SH5, SH6 | 2026-11-17 | assumption |  |  |
| I-H3j | Annual gross pay, care worker at the hourly medians above, full time (016g M-5) | 24785 | £ a year | 24570 | 31415 | SH5, SH6 | 2026-11-17 | assumption |  |  |
| I-H3k | Average gross income per household, equivalised disposable income decile bottom, FYE 2024… | 17938 | £ per household a year | 14439 | 19580 | SH11 | 2026-11-17 | data |  |  |
| I-H3l | Average gross income per household, equivalised disposable income decile 2nd, FYE 2024 (0… | 29053 | £ per household a year | 24278 | 29053 | SH11 | 2026-11-17 | data |  |  |
| I-H3m | Average gross income per household, equivalised disposable income decile 3rd, FYE 2024 (0… | 36591 | £ per household a year | 32752 | 36591 | SH11 | 2026-11-17 | data |  |  |
| I-H3n | Average gross income per household, equivalised disposable income decile 4th, FYE 2024 (0… | 43991 | £ per household a year | 40812 | 43991 | SH11 | 2026-11-17 | data |  |  |
| I-H3o | Average gross income per household, equivalised disposable income decile 5th, FYE 2024 (0… | 53140 | £ per household a year | 50952 | 53294 | SH11 | 2026-11-17 | data |  |  |
| I-H3p | Average gross income per household, equivalised disposable income decile 6th, FYE 2024 (0… | 61786 | £ per household a year | 60758 | 63202 | SH11 | 2026-11-17 | data |  |  |
| I-H3q | Average gross income per household, equivalised disposable income decile 7th, FYE 2024 (0… | 72812 | £ per household a year | 71894 | 72812 | SH11 | 2026-11-17 | data |  |  |
| I-H3r | Average gross income per household, equivalised disposable income decile 8th, FYE 2024 (0… | 86662 | £ per household a year | 85780 | 87041 | SH11 | 2026-11-17 | data |  |  |
| I-H3s | Average gross income per household, equivalised disposable income decile 9th, FYE 2024 (0… | 101710 | £ per household a year | 101710 | 108199 | SH11 | 2026-11-17 | data |  |  |
| I-H3t | Average gross income per household, equivalised disposable income decile top, FYE 2024 (0… | 184980 | £ per household a year | 184980 | 198359 | SH11 | 2026-11-17 | data |  |  |
| I-H4a | Income tax paid by additional-rate taxpayers per £ of wealth, D10 and wider (016g M-4) | 1.87 | % of wealth a year | 1.26 | 2.93 | SH7, ST10 | 2026-11-17 | assumption |  |  |
| I-H4b | Employee NICs paid by those most likely to leave, per £ of wealth (016g M-4) |  | % of wealth a year |  |  | ST1 | 2026-11-17 | data |  |  |
| I-H4c | VAT paid by the top income quintile as % of gross income, FYE 2023 (016g M-4) | 3.6 | % of gross income | 3.55 | 3.65 | SH1 | 2026-11-17 | data |  |  |
| I-H4d | VAT paid by the top income quintile per £ of top-quintile household wealth (016g M-4) | 0.24 | % of wealth a year | 0.2 | 0.3 | SH1, SH8 | 2026-11-17 | assumption |  |  |
| I-H5a | Relative risk aversion: elasticity of marginal utility of consumption, UK (015g) | 1.5 | coefficient | 1 | 1.99 | SH9 | 2026-11-17 | literature |  |  |
| I-H5b | Elasticity of marginal utility, equal-sacrifice income tax method (015g) | 1.515 | coefficient | 1.42 | 1.61 | SH9 | 2026-11-17 | literature |  |  |
| I-H5c | Elasticity of marginal utility, Euler equation, IV bootstrap (015g) | 1.584 | coefficient | 1.181 | 1.987 | SH9 | 2026-11-17 | literature |  |  |
| I-H5d | Elasticity of marginal utility, subjective well-being (015g) | 1.32 | coefficient | 0.99 | 1.65 | SH9 | 2026-11-17 | literature |  |  |
| I-H5e | Elasticity of marginal utility, additive preferences (food demand) (015g) | 1.553 | coefficient | 0 | 2.9 | SH9 | 2026-11-17 | literature |  |  |
| I-H6a | UK real total return, equities: mean a year (015g) | 8.7 | % a year | 3.1 | 8.7 | SH10 |  | data |  |  |
| I-H6b | UK real total return, equities: standard deviation (015g) | 22.2 | % a year | 14.5 | 22.2 | SH10 |  | data |  |  |
| I-H6c | UK real total return, housing: mean a year (015g) | 6.4 | % a year | 5.4 | 6.6 | SH10 |  | data |  |  |
| I-H6d | UK real total return, housing: standard deviation (015g) | 8.3 | % a year | 7.9 | 9 | SH10 |  | data |  |  |
| I-H6e | UK real total return, government bonds: mean a year (015g) | 2.7 | % a year | 2.3 | 6.2 | SH10 |  | data |  |  |
| I-H6f | UK real total return, government bonds: standard deviation (015g) | 11.1 | % a year | 5.7 | 11.1 | SH10 |  | data |  |  |
| I-H6g | Cross-correlation of UK annual real returns, equities and housing (015g) | -0.14 | correlation | -0.14 | 0.05 | SH10 |  | data |  |  |
| I-H6h | Cross-correlation of UK annual real returns, equities and government bonds (015g) | 0.37 | correlation | -0.53 | 0.47 | SH10 |  | data |  |  |
| I-H6i | Cross-correlation of UK annual real returns, housing and government bonds (015g) | -0.17 | correlation | -0.17 | 0.15 | SH10 |  | data |  |  |
| I-H7a | Spending to net wealth, bottom wealth fifth, GB April 2016 to March 2018 (015g, comparato… | 0.84 | ratio a year | 0.84 | 0.84 | SH8 | 2026-11-17 | data |  |  |
| I-H7b | Spending to net wealth, top wealth fifth, GB April 2016 to March 2018 (015g, comparator) | 0.027 | ratio a year | 0.027 | 0.027 | SH8 | 2026-11-17 | data |  |  |
| I-H7c | Spending to income, bottom and top wealth fifth, same article (015g) |  | ratio |  |  | SH8 | 2026-11-17 | data |  |  |
| I-H7d | Spending to wealth in the middle wealth bands (015g, comparator) |  | ratio a year |  |  | SH8 | 2026-11-17 | data |  |  |
| I-H7e | Share of households spending more than their income (015g, nearest) | 40 | % |  | 40 | SH8 | 2026-11-17 | data |  |  |
| I-H9a | Share of Income tax borne by the bottom equivalised-disposable-income decile of household… | 1.73 | % of the tax | 0.12 | 1.73 | SH11 | 2026-11-17 | data |  |  |
| I-H9b | Share of Income tax borne by the 2nd equivalised-disposable-income decile of households,… | 1.49 | % of the tax | 0.61 | 1.49 | SH11 | 2026-11-17 | data |  |  |
| I-H9c | Share of Income tax borne by the 3rd equivalised-disposable-income decile of households,… | 2.54 | % of the tax | 1.68 | 2.54 | SH11 | 2026-11-17 | data |  |  |
| I-H9d | Share of Income tax borne by the 4th equivalised-disposable-income decile of households,… | 3.56 | % of the tax | 2.95 | 3.56 | SH11 | 2026-11-17 | data |  |  |
| I-H9e | Share of Income tax borne by the 5th equivalised-disposable-income decile of households,… | 4.83 | % of the tax | 4.43 | 4.83 | SH11 | 2026-11-17 | data |  |  |
| I-H9f | Share of Income tax borne by the 6th equivalised-disposable-income decile of households,… | 5.82 | % of the tax | 5.51 | 5.82 | SH11 | 2026-11-17 | data |  |  |
| I-H9g | Share of Income tax borne by the 7th equivalised-disposable-income decile of households,… | 7.77 | % of the tax | 7.69 | 7.93 | SH11 | 2026-11-17 | data |  |  |
| I-H9h | Share of Income tax borne by the 8th equivalised-disposable-income decile of households,… | 10.15 | % of the tax | 9.97 | 10.15 | SH11 | 2026-11-17 | data |  |  |
| I-H9i | Share of Income tax borne by the 9th equivalised-disposable-income decile of households,… | 14.18 | % of the tax | 14.18 | 15.42 | SH11 | 2026-11-17 | data |  |  |
| I-H9j | Share of Income tax borne by the top equivalised-disposable-income decile of households,… | 47.93 | % of the tax | 47.93 | 51.35 | SH11 | 2026-11-17 | data |  |  |
| I-H10a | Share of National Insurance contributions (employee and employer) borne by the bottom equ… | 1.52 | % of the tax | 0.01 | 1.52 | SH11 | 2026-11-17 | data |  |  |
| I-H10b | Share of National Insurance contributions (employee and employer) borne by the 2nd equiva… | 2.57 | % of the tax | 0.25 | 2.57 | SH11 | 2026-11-17 | data |  |  |
| I-H10c | Share of National Insurance contributions (employee and employer) borne by the 3rd equiva… | 4.42 | % of the tax | 2.52 | 4.42 | SH11 | 2026-11-17 | data |  |  |
| I-H10d | Share of National Insurance contributions (employee and employer) borne by the 4th equiva… | 5.64 | % of the tax | 4.57 | 5.64 | SH11 | 2026-11-17 | data |  |  |
| I-H10e | Share of National Insurance contributions (employee and employer) borne by the 5th equiva… | 7.79 | % of the tax | 7.04 | 7.79 | SH11 | 2026-11-17 | data |  |  |
| I-H10f | Share of National Insurance contributions (employee and employer) borne by the 6th equiva… | 9.17 | % of the tax | 9.17 | 9.45 | SH11 | 2026-11-17 | data |  |  |
| I-H10g | Share of National Insurance contributions (employee and employer) borne by the 7th equiva… | 11.07 | % of the tax | 11.07 | 12.12 | SH11 | 2026-11-17 | data |  |  |
| I-H10h | Share of National Insurance contributions (employee and employer) borne by the 8th equiva… | 14.64 | % of the tax | 13.23 | 15.19 | SH11 | 2026-11-17 | data |  |  |
| I-H10i | Share of National Insurance contributions (employee and employer) borne by the 9th equiva… | 16.7 | % of the tax | 16.7 | 19.33 | SH11 | 2026-11-17 | data |  |  |
| I-H10j | Share of National Insurance contributions (employee and employer) borne by the top equiva… | 26.47 | % of the tax | 26.47 | 29.46 | SH11 | 2026-11-17 | data |  |  |
| I-H11a | Share of VAT borne by the bottom equivalised-disposable-income decile of households, FYE… | 6.53 | % of the tax | 5.16 | 6.53 | SH11 | 2026-11-17 | data |  |  |
| I-H11b | Share of VAT borne by the 2nd equivalised-disposable-income decile of households, FYE 202… | 6.54 | % of the tax | 5.72 | 7.78 | SH11 | 2026-11-17 | data |  |  |
| I-H11c | Share of VAT borne by the 3rd equivalised-disposable-income decile of households, FYE 202… | 9.07 | % of the tax | 6.56 | 9.07 | SH11 | 2026-11-17 | data |  |  |
| I-H11d | Share of VAT borne by the 4th equivalised-disposable-income decile of households, FYE 202… | 7.7 | % of the tax | 7.7 | 9.89 | SH11 | 2026-11-17 | data |  |  |
| I-H11e | Share of VAT borne by the 5th equivalised-disposable-income decile of households, FYE 202… | 8.32 | % of the tax | 7.53 | 8.32 | SH11 | 2026-11-17 | data |  |  |
| I-H11f | Share of VAT borne by the 6th equivalised-disposable-income decile of households, FYE 202… | 9.37 | % of the tax | 9.37 | 10.31 | SH11 | 2026-11-17 | data |  |  |
| I-H11g | Share of VAT borne by the 7th equivalised-disposable-income decile of households, FYE 202… | 9.53 | % of the tax | 9.22 | 9.96 | SH11 | 2026-11-17 | data |  |  |
| I-H11h | Share of VAT borne by the 8th equivalised-disposable-income decile of households, FYE 202… | 12.17 | % of the tax | 11.7 | 12.17 | SH11 | 2026-11-17 | data |  |  |
| I-H11i | Share of VAT borne by the 9th equivalised-disposable-income decile of households, FYE 202… | 13.06 | % of the tax | 12.49 | 14.6 | SH11 | 2026-11-17 | data |  |  |
| I-H11j | Share of VAT borne by the top equivalised-disposable-income decile of households, FYE 202… | 17.7 | % of the tax | 17.7 | 20.56 | SH11 | 2026-11-17 | data |  |  |
| I-H2a1 | Share of households in income decile 1 (lowest) with total wealth below W_min = £150,000,… | 63.8 | % of households in the decile | 51.8 | 67.2 | SN1, SN3 | 2026-11-17 | literature |  |  |
| I-H2a2 | Share of households in income decile 2 with total wealth below W_min = £150,000, the non-… | 67.7 | % of households in the decile | 54.5 | 71.4 | SN1, SN3 | 2026-11-17 | literature |  |  |
| I-H2a3 | Share of households in income decile 3 with total wealth below W_min = £150,000, the non-… | 65.1 | % of households in the decile | 52.8 | 68.5 | SN1, SN3 | 2026-11-17 | literature |  |  |
| I-H2a4 | Share of households in income decile 4 with total wealth below W_min = £150,000, the non-… | 61.3 | % of households in the decile | 48.8 | 64.6 | SN1, SN3 | 2026-11-17 | literature |  |  |
| I-H2a5 | Share of households in income decile 5 with total wealth below W_min = £150,000, the non-… | 52.7 | % of households in the decile | 38.3 | 55.5 | SN1, SN3 | 2026-11-17 | literature |  |  |
| I-H2a6 | Share of households in income decile 6 with total wealth below W_min = £150,000, the non-… | 50.9 | % of households in the decile | 35.5 | 53.6 | SN1, SN3 | 2026-11-17 | literature |  |  |
| I-H2a7 | Share of households in income decile 7 with total wealth below W_min = £150,000, the non-… | 38.7 | % of households in the decile | 26.9 | 42 | SN1, SN3 | 2026-11-17 | literature |  |  |
| I-H2a8 | Share of households in income decile 8 with total wealth below W_min = £150,000, the non-… | 29.8 | % of households in the decile | 0 | 32.8 | SN1, SN3 | 2026-11-17 | assumption |  |  |
| I-H2a9 | Share of households in income decile 9 with total wealth below W_min = £150,000, the non-… | 22.6 | % of households in the decile | 0 | 25.7 | SN1, SN3 | 2026-11-17 | assumption |  |  |
| I-H2a10 | Share of households in income decile 10 (highest) with total wealth below W_min = £150,00… | 11.7 | % of households in the decile | 0 | 25 | SN1, SN3 | 2026-11-17 | assumption |  |  |
| levers.assessment_rule | Assessment rule `assessment_rule` | endpoint |  |  |  | model-specs/lever-register.md |  | assumption |  | Assessment rule `assessment_rule` |
| levers.assessment_window | Assessment window `assessment_window`, `window_base`, `window_stagger`, `window_deferral`… | off |  |  |  | model-specs/lever-register.md |  | assumption |  | Assessment window `assessment_window`, `window_base`, `wind… |
| levers.axes.k_ln |  | [0.5, 1, 2] |  |  |  | model-specs/lever-register.md |  | assumption |  | Steepness `k_ln` |
| levers.axes.tau_0 |  | [0.04] |  |  |  | model-specs/lever-register.md |  | assumption |  | Anchor `tau_0` |
| levers.axes.tau_m |  | [0.5, 0.7, 0.9] |  |  |  | model-specs/lever-register.md |  | assumption |  | Rate ceiling `tau_m` |
| levers.axes.threshold_ratio |  | [0.25, 0.5, 1.0] |  |  |  |  |  | not evidenced |  |  |
| levers.cap_release | Fund cap `fund_cap`, `cap_release` | replace |  |  |  | model-specs/lever-register.md |  | assumption |  | Fund cap `fund_cap`, `cap_release` |
| levers.corporate_levy |  | constant |  |  |  |  |  | not evidenced |  |  |
| levers.council_control | Proactive council control | off |  |  |  | model-specs/lever-register.md |  | assumption |  | Proactive council `council_control` |
| levers.council_policy | Proactive council priority rule | off |  |  |  | model-specs/lever-register.md |  | assumption |  | Proactive council priority rule `council_policy` |
| levers.council_stepping | Council levels set year by year in one walk | on |  |  |  | model-specs/lever-register.md |  | assumption |  | Council stepping `council_stepping` |
| levers.council_target | Proactive council funding target | off |  |  |  | model-specs/lever-register.md |  | assumption |  | Proactive council target `council_target` |
| levers.effect_asset_pass | prose in 4. Judgement constants | 0.5 |  |  |  | model-specs/lever-register.md |  | not evidenced |  | prose in 4. Judgement constants |
| levers.effect_base_pts |  | 0 |  |  |  |  |  | not evidenced |  |  |
| levers.effect_capital_share | prose in 4. Judgement constants | 0.4 |  |  |  | model-specs/lever-register.md |  | not evidenced |  | prose in 4. Judgement constants |
| levers.effect_debt_pct | `effect_debt_pct` (S1d) | 0 |  |  |  | model-specs/lever-register.md |  | assumption |  | `effect_debt_pct` (S1d) |
| levers.effect_efficiency_pct |  | 0 |  |  |  |  |  | not evidenced |  |  |
| levers.effect_erosion_household | prose in 4. Judgement constants | off |  |  |  | model-specs/lever-register.md |  | not evidenced |  | prose in 4. Judgement constants |
| levers.effect_erosion_mean_years | prose in 4. Judgement constants | 5 |  |  |  | model-specs/lever-register.md |  | not evidenced |  | prose in 4. Judgement constants |
| levers.effect_erosion_pct | prose in 4. Judgement constants | 0 |  |  |  | model-specs/lever-register.md |  | not evidenced |  | prose in 4. Judgement constants |
| levers.effect_erosion_ramp_years | prose in 4. Judgement constants | 5 |  |  |  | model-specs/lever-register.md |  | not evidenced |  | prose in 4. Judgement constants |
| levers.effect_exit_pct | prose in 4. Judgement constants | 0 |  |  |  | model-specs/lever-register.md |  | not evidenced |  | prose in 4. Judgement constants |
| levers.effect_growth_pts |  | 0 |  |  |  |  |  | not evidenced |  |  |
| levers.effect_growth_start | prose in 4. Judgement constants | 1 |  |  |  | model-specs/lever-register.md |  | not evidenced |  | prose in 4. Judgement constants |
| levers.effect_inflow_pct |  | 0 |  |  |  |  |  | not evidenced |  |  |
| levers.effect_inflow_years | prose in 4. Judgement constants | 10 |  |  |  | model-specs/lever-register.md |  | not evidenced |  | prose in 4. Judgement constants |
| levers.effect_level_pct |  | 0 |  |  |  |  |  | not evidenced |  |  |
| levers.effect_migration_pct | prose in 4. Judgement constants | 0 |  |  |  | model-specs/lever-register.md |  | not evidenced |  | prose in 4. Judgement constants |
| levers.effect_productivity_pct |  | 0 |  |  |  |  |  | not evidenced |  |  |
| levers.effect_ramp_years | prose in 4. Judgement constants | 20 |  |  |  | model-specs/lever-register.md |  | not evidenced |  | prose in 4. Judgement constants |
| levers.effect_shock_absorb |  | 0 |  |  |  |  |  | not evidenced |  |  |
| levers.effect_spend_elast |  | 1 |  |  |  |  |  | not evidenced |  |  |
| levers.effect_spend_share | `effect_spend_share` (S1) | 0 |  |  |  | model-specs/lever-register.md |  | assumption |  | `effect_spend_share` (S1) |
| levers.flow_cap | Flow ceiling `flow_cap`, `flow_cap_level`, `flow_cap_k` (396c) | off |  |  |  | model-specs/lever-register.md |  | assumption | N24 | Flow ceiling `flow_cap`, `flow_cap_level`, `flow_cap_k` (39… |
| levers.flow_cap_k | Flow ceiling `flow_cap`, `flow_cap_level`, `flow_cap_k` (396c) | 5 |  |  |  | model-specs/lever-register.md |  | assumption | N24 | Flow ceiling `flow_cap`, `flow_cap_level`, `flow_cap_k` (39… |
| levers.flow_cap_level | Flow ceiling `flow_cap`, `flow_cap_level`, `flow_cap_k` (396c) | off |  |  |  | model-specs/lever-register.md |  | assumption | N24 | Flow ceiling `flow_cap`, `flow_cap_level`, `flow_cap_k` (39… |
| levers.fund_cap | Fund cap `fund_cap`, `cap_release` | off |  |  |  | model-specs/lever-register.md |  | assumption | N24 | Fund cap `fund_cap`, `cap_release` |
| levers.fund_cost |  | own |  |  |  |  |  | not evidenced |  |  |
| levers.fund_release | Share of the excess above the target released a year | 0 |  |  |  | model-specs/lever-register.md |  | assumption |  | Proactive council fund release `fund_release` |
| levers.fund_return_shift | Fund return shift `fund_return_shift` | off |  |  |  | model-specs/lever-register.md |  | assumption |  | Fund return shift `fund_return_shift` |
| levers.gov_cooperates | prose in 4. Judgement constants | True |  |  |  | model-specs/lever-register.md |  | not evidenced |  | prose in 4. Judgement constants |
| levers.gov_cost_floor | prose in 4. Judgement constants | 0 |  |  |  | model-specs/lever-register.md |  | not evidenced |  | prose in 4. Judgement constants |
| levers.gov_cost_share | prose in 4. Judgement constants | 1 |  |  |  | model-specs/lever-register.md |  | not evidenced |  | prose in 4. Judgement constants |
| levers.gov_cost_years | prose in 4. Judgement constants | 10 |  |  |  | model-specs/lever-register.md |  | not evidenced |  | prose in 4. Judgement constants |
| levers.horizon_years |  | 100 |  |  |  |  |  | not evidenced |  |  |
| levers.incidence |  | proportional |  |  |  |  |  | not evidenced | N1 |  |
| levers.incidence_scope |  | six |  |  |  |  |  | not evidenced |  |  |
| levers.l_bound | Fund reserves | off |  |  |  | model-specs/lever-register.md |  | assumption |  | Fund reserves |
| levers.l_target_less | Fund reserves | off |  |  |  | model-specs/lever-register.md |  | assumption |  | Fund reserves |
| levers.levy_phase | Corporate levy phase `levy_phase`, `levy_phase_years` | fixed |  |  |  | model-specs/lever-register.md |  | assumption |  | Corporate levy phase `levy_phase`, `levy_phase_years` |
| levers.levy_phase_years | Corporate levy phase `levy_phase`, `levy_phase_years` | 0 |  |  |  | model-specs/lever-register.md |  | assumption |  | Corporate levy phase `levy_phase`, `levy_phase_years` |
| levers.line_anchor | Line anchor `line_anchor`, `line_anchor_pct` | arm |  |  |  | model-specs/lever-register.md |  | assumption | N4 | Line anchor `line_anchor`, `line_anchor_pct` |
| levers.line_anchor_pct | Line anchor `line_anchor`, `line_anchor_pct` | 1.1 |  |  |  | model-specs/lever-register.md |  | assumption |  | Line anchor `line_anchor`, `line_anchor_pct` |
| levers.line_growth | Line growth `line_growth` | persons |  |  |  | model-specs/lever-register.md |  | assumption |  | Line growth `line_growth` |
| levers.pace_carry | Retirement order `retirement_order` (and `retirement_pace`), scope, horizon | off |  |  |  | model-specs/lever-register.md |  | assumption |  | Retirement order `retirement_order` (and `retirement_pace`)… |
| levers.path_resampling | Resampled history `path_resampling` | off |  |  |  | model-specs/lever-register.md |  | assumption |  | Resampled history `path_resampling` |
| levers.promise_cap_form | Promise regime `promise_regime` (with `promise_ceiling`, `promise_q`, `promise_cap_form`,… | levy |  |  |  | model-specs/lever-register.md |  | assumption |  | Promise regime `promise_regime` (with `promise_ceiling`, `p… |
| levers.promise_ceiling | Promise regime `promise_regime` (with `promise_ceiling`, `promise_q`, `promise_cap_form`,… | unlimited |  |  |  | model-specs/lever-register.md |  | assumption |  | Promise regime `promise_regime` (with `promise_ceiling`, `p… |
| levers.promise_cover | Refund promise floor `promise_cover` (with `promise_fall`, `promise_k`) | 0 |  |  |  | model-specs/lever-register.md |  | assumption |  | Refund promise floor `promise_cover` (with `promise_fall`,… |
| levers.promise_defer | Promise regime `promise_regime` (with `promise_ceiling`, `promise_q`, `promise_cap_form`,… | True |  |  |  | model-specs/lever-register.md |  | assumption |  | Promise regime `promise_regime` (with `promise_ceiling`, `p… |
| levers.promise_fall | Refund promise floor `promise_cover` (with `promise_fall`, `promise_k`) | 0.3 |  |  |  | model-specs/lever-register.md |  | assumption |  | Refund promise floor `promise_cover` (with `promise_fall`,… |
| levers.promise_k | Refund promise floor `promise_cover` (with `promise_fall`, `promise_k`) | 1 |  |  |  | model-specs/lever-register.md |  | assumption |  | Refund promise floor `promise_cover` (with `promise_fall`,… |
| levers.promise_q | Promise regime `promise_regime` (with `promise_ceiling`, `promise_q`, `promise_cap_form`,… | 1 |  |  |  | model-specs/lever-register.md |  | assumption |  | Promise regime `promise_regime` (with `promise_ceiling`, `p… |
| levers.promise_regime | Promise regime `promise_regime` (with `promise_ceiling`, `promise_q`, `promise_cap_form`,… | rule |  |  |  | model-specs/lever-register.md |  | assumption |  | Promise regime `promise_regime` (with `promise_ceiling`, `p… |
| levers.refund_cap_shares | Refund cap on shares `refund_cap_shares` | lower |  |  |  | model-specs/lever-register.md |  | assumption |  | Refund cap on shares `refund_cap_shares` |
| levers.refund_form | Refund form `refund_form` | units |  |  |  | model-specs/lever-register.md |  | assumption |  | Refund form `refund_form` |
| levers.refund_share_sale | Refund cap on shares `refund_share_sale` | never |  |  |  | model-specs/lever-register.md |  | assumption |  | Refund cap on shares `refund_share_sale` |
| levers.refund_start | Refund form `refund_form` | low |  |  |  | model-specs/lever-register.md |  | assumption |  | Refund form `refund_form` |
| levers.refund_unit_share | Refund form `refund_form` | 0.5 |  |  |  | model-specs/lever-register.md |  | assumption |  | Refund form `refund_form` |
| levers.reserve_unit_gdp | Fund reserves | off |  |  |  | model-specs/lever-register.md |  | assumption |  | Fund reserves |
| levers.retirement_order | Retirement order `retirement_order` (and `retirement_pace`), scope, horizon | parallel |  |  |  | model-specs/lever-register.md |  | assumption |  | Retirement order `retirement_order` (and `retirement_pace`)… |
| levers.retirement_pace | Retirement order `retirement_order` (and `retirement_pace`), scope, horizon | pounds |  |  |  | model-specs/lever-register.md |  | assumption |  | Retirement order `retirement_order` (and `retirement_pace`)… |
| levers.short_reserve_return | Short reserve return `short_reserve_return` | 1.46 |  |  |  | model-specs/inputs.md |  | assumption |  | Short reserve return `short_reserve_return` |
| levers.stress_scenario | Stress scenario `stress_scenario` | off |  |  |  | model-specs/lever-register.md |  | assumption |  | Stress scenario `stress_scenario` |
| levers.threshold_path.path |  | fixed |  |  |  |  |  | not evidenced |  |  |
| levers.top_gift | Top gift `top_gift` | off |  |  |  | model-specs/lever-register.md |  | assumption |  | Top gift `top_gift` |
| levers.top_spending | Top spending `top_spending` | off |  |  |  | model-specs/lever-register.md |  | assumption |  | Top spending `top_spending` |
| levers.window_base | Assessment window `assessment_window`, `window_base`, `window_stagger`, `window_deferral`… | off |  |  |  | model-specs/lever-register.md |  | assumption |  | Assessment window `assessment_window`, `window_base`, `wind… |
| levers.window_deferral | Assessment window `assessment_window`, `window_base`, `window_stagger`, `window_deferral`… | off |  |  |  | model-specs/lever-register.md |  | assumption |  | Assessment window `assessment_window`, `window_base`, `wind… |
| levers.window_levy | Assessment window `assessment_window`, `window_base`, `window_stagger`, `window_deferral`… | off |  |  |  | model-specs/lever-register.md |  | assumption |  | Assessment window `assessment_window`, `window_base`, `wind… |
| levers.window_select | Assessment window `assessment_window`, `window_base`, `window_stagger`, `window_deferral`… | even |  |  |  | model-specs/lever-register.md |  | assumption |  | Assessment window `assessment_window`, `window_base`, `wind… |
| levers.window_shares | Assessment window shares `window_shares` | off |  |  |  | model-specs/lever-register.md |  | assumption |  | Assessment window shares `window_shares` |
| levers.window_stagger | Assessment window `assessment_window`, `window_base`, `window_stagger`, `window_deferral`… | off |  |  |  | model-specs/lever-register.md |  | assumption |  | Assessment window `assessment_window`, `window_base`, `wind… |
| levers.auction_fall |  | off |  |  |  |  |  | not evidenced |  |  |
| levers.commit_basis |  | off |  |  |  |  |  | not evidenced |  |  |
| levers.commit_share |  | off |  |  |  |  |  | not evidenced |  |  |
| levers.death_gift_share |  | 0 |  |  |  |  |  | not evidenced |  |  |
| levers.death_waiver |  | any |  |  |  |  |  | not evidenced |  |  |
| levers.debt_paydown_fund |  | moved |  |  |  |  |  | not evidenced |  |  |
| levers.debt_paydown_share |  | 0 |  |  |  |  |  | not evidenced |  |  |
| levers.debt_real_rate_pct |  | 1.75 |  |  |  |  |  | not evidenced |  |  |
| levers.debt_stock_gdp_pct |  | 85.2 |  |  |  |  |  | not evidenced |  |  |
| levers.declaration |  | off |  |  |  |  |  | not evidenced |  |  |
| levers.declaration_check |  | off |  |  |  |  |  | not evidenced |  |  |
| levers.estate_refund |  | on |  |  |  |  |  | not evidenced |  |  |
| levers.forced_reset_lien |  | off |  |  |  |  |  | not evidenced |  |  |
| levers.fund_base_elasticity |  | off |  |  |  |  |  | not evidenced |  |  |
| levers.fund_base_gdp |  | off |  |  |  |  |  | not evidenced |  |  |
| levers.fund_base_growth |  | off |  |  |  |  |  | not evidenced |  |  |
| levers.fund_cap_gap |  | off |  |  |  |  |  | not evidenced |  |  |
| levers.fund_cap_gap_ahead |  | off |  |  |  |  |  | not evidenced |  |  |
| levers.fund_cap_gap_from |  | off |  |  |  |  |  | not evidenced |  |  |
| levers.fund_cap_gdp |  | off |  |  |  |  |  | not evidenced |  |  |
| levers.fund_cap_k |  | off |  |  |  |  |  | not evidenced |  |  |
| levers.fund_cap_margin |  | off |  |  |  |  |  | not evidenced |  |  |
| levers.fund_cap_p |  | off |  |  |  |  |  | not evidenced |  |  |
| levers.fund_size_confidence |  | off |  |  |  |  |  | not evidenced |  |  |
| levers.fund_size_horizon |  | off |  |  |  |  |  | not evidenced |  |  |
| levers.fund_size_rule |  | off |  |  |  |  |  | not evidenced |  |  |
| levers.fund_units |  | off |  |  |  |  |  | not evidenced |  |  |
| levers.gate_basis |  | off |  |  |  |  |  | not evidenced |  |  |
| levers.gate_commitment |  | off |  |  |  |  |  | not evidenced |  |  |
| levers.gate_cover |  | off |  |  |  |  |  | not evidenced |  |  |
| levers.gate_k |  | off |  |  |  |  |  | not evidenced |  |  |
| levers.gate_retention |  | off |  |  |  |  |  | not evidenced |  |  |
| levers.gate_return_pct |  | off |  |  |  |  |  | not evidenced |  |  |
| levers.gate_tolerance |  | off |  |  |  |  |  | not evidenced |  |  |
| levers.gate_years |  | off |  |  |  |  |  | not evidenced |  |  |
| levers.inflation_tax |  | 0 |  |  |  |  |  | not evidenced |  |  |
| levers.levy_phase_lines |  | ["corporation_tax", "business_rates"] |  |  |  |  |  | not evidenced |  |  |
| levers.levy_top_up |  | off |  |  |  |  |  | not evidenced |  |  |
| levers.lien_falls_pension |  | on |  |  |  |  |  | not evidenced |  |  |
| levers.lien_netting |  | net |  |  |  |  |  | not evidenced |  |  |
| levers.lien_rate_fund |  | on |  |  |  |  |  | not evidenced |  |  |
| levers.lien_refunds |  | on |  |  |  |  |  | not evidenced |  |  |
| levers.lien_refunds_routes |  | on |  |  |  |  |  | not evidenced |  |  |
| levers.pension_gain_lien |  | on |  |  |  |  |  | not evidenced |  |  |
| levers.rate_control |  | off |  |  |  |  |  | not evidenced |  |  |
| levers.repay_rate_pct |  | off |  |  |  |  |  | not evidenced |  |  |
| levers.repay_share |  | off |  |  |  |  |  | not evidenced |  |  |
| levers.retired_share |  | off |  |  |  |  |  | not evidenced |  |  |
| levers.return_size_base |  | off |  |  |  |  |  | not evidenced |  |  |
| levers.return_size_effect |  | off |  |  |  |  |  | not evidenced |  |  |
| levers.return_size_floor |  | off |  |  |  |  |  | not evidenced |  |  |
| levers.return_size_q |  | off |  |  |  |  |  | not evidenced |  |  |
| levers.ringfence |  | off |  |  |  |  |  | not evidenced |  |  |
| levers.ringfence_confidence |  | off |  |  |  |  |  | not evidenced |  |  |
| levers.ringfence_horizon |  | off |  |  |  |  |  | not evidenced |  |  |
| levers.route_b_payment |  | sale |  |  |  |  |  | not evidenced |  |  |
| levers.route_b_to_d_share |  | 0 |  |  |  |  |  | not evidenced |  |  |
| levers.route_d_auctions |  | off |  |  |  |  |  | not evidenced |  |  |
| levers.route_d_resets |  | soft5 |  |  |  |  |  | not evidenced |  |  |
| levers.route_d_sale_share |  | 0 |  |  |  |  |  | not evidenced |  |  |
| levers.route_d_timing |  | reset |  |  |  |  |  | not evidenced |  |  |
| levers.settlement_floor |  | on |  |  |  |  |  | not evidenced |  |  |
| levers.sustain_gate |  | off |  |  |  |  |  | not evidenced |  |  |
| levers.threshold_path.index |  | gdp_pc |  |  |  |  |  | not evidenced |  |  |
| levers.unit_bill_premium |  | 0 |  |  |  |  |  | not evidenced |  |  |
| levers.unit_dividend |  | 0 |  |  |  |  |  | not evidenced |  |  |
| levers.unit_holders |  | off |  |  |  |  |  | not evidenced |  |  |
| levers.unit_price_rule |  | fund |  |  |  |  |  | not evidenced |  |  |
| levers.unit_redemption_cap |  | off |  |  |  |  |  | not evidenced |  |  |
| levers.units_in_base |  | off |  |  |  |  |  | not evidenced |  |  |
| levers.waiver_years |  | 5 |  |  |  |  |  | not evidenced |  |  |
| pack.GBR.band_composition.csv | dataset `band_composition`, 20 rows, licence cite-only, vintage WAS Round 8 | 20 | rows |  |  | data/country-packs/GBR/manifest.json | 2026-11-21 | data |  |  |
| pack.GBR.cell_weights.csv | dataset `cell_weights`, 10 rows, licence cite-only, vintage WAS Round 8 | 10 | rows |  |  | data/country-packs/GBR/manifest.json | 2026-11-21 | data |  |  |
| pack.GBR.decile_composition.csv | dataset `decile_composition`, 40 rows, licence cite-only, vintage WAS Round 8 | 40 | rows |  |  | data/country-packs/GBR/manifest.json | 2026-11-22 | data |  |  |
| pack.GBR.household_incidence.csv | dataset `household_incidence`, 56 rows, licence ogl-v3, vintage ETB FYE 2024 | 56 | rows |  |  | data/country-packs/GBR/manifest.json | 2026-11-17 | data |  |  |
| pack.GBR.public_expenditure.csv | dataset `public_expenditure`, 1 rows, licence cite-only, vintage JST R6 | 1 | rows |  |  | data/country-packs/GBR/manifest.json | 2026-09-30 | data |  |  |
| pack.GBR.receipts.csv | dataset `receipts`, 16 rows, licence cite-only, vintage OBR EFO October 2026 (outturn); E… | 16 | rows |  |  | data/country-packs/GBR/manifest.json | 2026-12-12 | data |  |  |
| pack.GBR.returns.csv | dataset `returns`, 150 rows, licence cite-only, vintage JST R6 | 150 | rows |  |  | data/country-packs/GBR/manifest.json | 2026-09-30 | data |  |  |
| pack.GBR.source/jst_r6.json | file in the pack not listed in manifest.json |  |  |  |  |  |  | not evidenced |  |  |
| pack.GBR.tax_rules.csv | dataset `tax_rules`, 0 rows, licence unverified, vintage none | 0 | rows |  |  | data/country-packs/GBR/manifest.json | 2026-11-21 | data |  |  |
| pack.GBR.wealth_distribution.csv | dataset `wealth_distribution`, 39 rows, licence cite-only, vintage WAS Round 8 | 39 | rows |  |  | data/country-packs/GBR/manifest.json | 2026-11-15 | data |  |  |
| pack.GBR.wealth_tail.csv | dataset `wealth_tail`, 6 rows, licence cite-only, vintage WID 2026-10-16 | 6 | rows |  |  | data/country-packs/GBR/manifest.json | 2026-11-15 | data |  |  |

## How to propose a correction (for outside readers)

1. Find the parameter in the table (search the id, or the name in the "What" column). The row says what the model uses now, where that came from and how wide the evidence is.
2. Open an issue or a pull request that names the parameter, **the number you propose, its unit, and a source we can read** (a URL or a file, with the table or page). A number without a source is recorded as an assumption, not as evidence.
3. If a study you cite disagrees with the one the row cites, say so: the register keeps the spread as the range and sweeps it; it does not prefer one study. Your figure becomes the Low or High of the row, or a second source, not a replacement.
4. A change to a value is made in the input register (`model-specs/inputs.md`, then `model/tools/build_inputs.py`), in `model/model_v3/levers.json` or in the pack, by the code agent under a brief, and this table is regenerated; the test fails if the table and the files disagree. Nothing in the model runs on a proposal until it is merged.
5. "Not evidenced" rows are where a better number is most useful: they mark a lever swept wide because nothing pins it.
