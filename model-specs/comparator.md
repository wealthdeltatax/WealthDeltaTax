# The current tax system as a comparator (brief 308c)

A failure mark of the WDT means little unless the system it replaces is held to the same test. This note fixes what is compared, how the current system's receipts are built from the draws the council already uses, and what is reported. It is written before the driver (`results/current-system-comparator/run.py`). Nothing under `model/` changes. It is a comparator, not a verdict and not a forecast.

## 1. The unit
- **The taxes.** The nine taxes the WDT replaces, in the pack's `receipts.csv` (2025-26, % of GDP): inheritance tax 0.27, stamp duties 0.66, capital gains tax 0.77, business rates 1.29, council tax 1.75, corporation tax 3.37 (the six of phase 1, sum 8.11), income tax 10.6, National Insurance 6.53, VAT 6.22 (the nine, sum 31.46). `b_k0` is a tax's share today.
- **Spending to be funded.** `s(t) = s0 + a t / 10` percent of GDP, `s0` the sum of `b_k0` of the unit (31.46 for the nine, 8.11 for the six) and `a` the ageing drift (pp of GDP per decade). The comparison is of the funding these taxes provide against the spending they provide for today, so the gap is zero in year 0 by construction. Spending outside the unit is not modelled.
- **Funding gap.** `gap_t = s(t) - revenue_t`, percent of GDP, positive when revenue falls short. A system "has a gap" in a year when `gap_t > 0.1` (percent of GDP; the threshold is a reporting choice, not a result).

## 2. The two systems on the same path
- **Current system.** `revenue_cur(t) = sum_k b_k(t)` over the unit, `b_k(t)` the receipts of tax k as a share of GDP (section 3).
- **WDT.** `revenue_W(t) = sum_k (1 - PHI_k(t)) b_k(t) + relief(t)`: the taxes not yet replaced keep paying, the replaced share of each tax (`PHI_k`, the council run's replacement fraction) is paid by the relief of the fund (`relief = M1a + M1b + M1c`: the WDT's net take, the corporate levy and the fund's own income). `PHI` and `relief` are read from the council run (`results/council-two`, `core/revenue.py`); nothing is recomputed. The six variant uses the first six taxes and `relief_six = relief - sum over taxes 7 to 9 of PHI_k b_k(t)`.
- **Identity checked in the driver.** With `b_k(t) = b_k0` (no response, no drift) `revenue_W - revenue_cur = M1` exactly, and `sum_k PHI_k b_k0 = M1d` (verified at 40 paths in the base cell, both 0.0). Zero drift and no response: `revenue_cur` is `sum b_k0` in every year and every path, 0 differences against the pack's shares.

## 3. Receipts of the current system
`b_k(t) = b_k0 (Y_t / Ybar_t)^(eps_k - 1) (w_t / w_0)^eta_k E_k(t)`.
- **Response to GDP.** `Y_t` is the path's GDP, `Ybar_t` the GDP of the draw's unshocked trend (the pack's real GDP per head growth, 1.57% a year). Only the **deviation** from trend enters: with no shock `Y = Ybar` and the share is `b_k0` whatever `eps_k` is. `eps_k` is the elasticity of the tax's receipts to GDP: rows I-C1a to I-C1f (judgement, unsourced; income tax above 1, VAT and NI near 1, corporation tax above 1, business rates and council tax well below 1). The taxes on assets (CGT, IHT, stamp duties) take `eps` 1.
- **Response to assets.** `eta_k` is the retired-tax elasticity to household wealth over GDP of the D15 rows (I-D15a to I-D15e, central 0.5 for CGT, IHT, stamp duties, income tax and NI), applied by the model's own `follow()` on the run's wealth path. Taxes without a D15 row (corporation tax, business rates, council tax, VAT) have `eta` 0.
- **Erosion.** `E_k(t) = (1 - d / 100)^(t / 10)` for income tax and NI (rows I-C2b: the fall of the labour share, percent per decade, applied to income tax and to NI alike); 1 for the other taxes. The WDT's relief is **not** eroded: its base is wealth. The unreplaced part of income tax and NI in the WDT arm is eroded like the current system's.
- **Three response cases.** `R0` fixed shares (`eps` 1, `eta` 0; the stored reference, the identity above), `R1` GDP response (`eps_k`, `eta` 0), `R2` GDP and asset response (`eps_k` and the D15 central `eta`). Low and high of each row are swept one at a time at `R2`.
- **What the draws contain (verified).** The council's draws vary the asset returns by path; **GDP growth is the same on every path** (standard deviation 3.5e-18, 1.57% a year), and there is no wage draw. So the current system's receipts move on the draws only through the asset channel (`R2`) and through the explicit no-growth shock below. This is a limit of the draws, stated in the report: a recession in GDP and wages is not in them.
- **Drift is not a forecast.** The ageing drift `a` (rows I-C2a) and the erosion `d` are swept, the zero case first, and presented as sensitivities.

## 4. Shocks (both systems, the same run)
- `A1` to `A4` of the council (wealth growth zero in years 30 to 49; a 30% fall in year 40; growth 0.5% in years 20 to 59; 20% falls in years 30 and 60): they act on household wealth and the fund's return (`council_two`), not on GDP. The current system sees them only at `R2`.
- `ng5`, `ng10`, `ng20`: real GDP growth 0 for 10 years from year 5, 10 and 20 (the draw's `gd` set to 0 in those years, passed to the council run, so the WDT arm's GDP is the same). Asset returns are as drawn: a stagnation in output, not a crash in prices.

## 5. What is run and what is reported
- **Cells.** The 268c council, tranche levy at net 1% of GDP (K = 1 / 6.09), the central schedule, end threshold 150,000 pounds, decoupled retirement, pace x of 299c (`x_solved`); situations a and b; two paths: `fixed` (the base cell) and the 10 million pound start over 100 years (`w10m_n100_log_linear`); scenarios none, A1 to A4, ng5, ng10, ng20; 200 paths by three seeds (20261118 to 20261120).
- **Per system, situation, path, scenario, response case and drift cell:** the funding gap's size per path (the largest gap, then its P10, median and P90 across paths, percent of GDP), its duration (the longest run of years with a gap; median and P90), the share of paths with a run longer than 3 and than 10 years, and the revenue volatility (the median across paths of the standard deviation of the annual change of the revenue share of GDP, pp).
- **The WDT's marks** of the same runs (political success, fund failure `insolvent_year > 0`, unpaid refund or cost in years 1 to 5, years to replace the six and the nine) beside the current system's equivalents.

## 6. What the table says and does not say
- It says how often, how deep and how long each system falls short of the funding it provides today, on the same draws. It does not say which system is better, does not forecast, does not model behaviour, and does not put a price on the welfare of a gap year.
- The WDT's base is asset values, which fall further than income in a crash; the refund guarantee and the fund are the damper. The report names where the WDT is worse and where better, and does not average the two.
- The current system's volatility here comes only from the asset channel and the no-growth shock (section 3); the comparator is therefore weak where the current system is strong (a deep fall in output or wages) and cannot be read as the current system's full risk.

## 7. Out of scope
Behavioural response, forecasting, any change to the WDT rules, welfare and health spending response (a later effects brief).
