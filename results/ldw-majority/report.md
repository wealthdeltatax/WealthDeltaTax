# 430c: who pays less tax under the WDT (the majority block), steady state, threshold all adults

Brief 430c, branch `code/430-ldw-majority`. Study run **49779497671** (`430c ldw majority study`, 200 paths by 3 seeds, push with `[run]` at commit 3daf191; artifact `tables.md` sha256 `7b3f3bb0ba8e301d66e3e35f5913d3710c3edae6aaf0985d1efb991a3d3213d6`, `results.json` sha256 `342c7c57347da112eed83a9371919a0522076ed279650a1ab554cbcc2de7dffa`). The tables below are `tables.md` regenerated from that run's `results.json` by the same script after a cosmetic fix (duplicate rows of the capped cell in its section 4 removed; no number changed). Early check: run **49754896719** (354c's study on main, 9a589b0). The definition is in `definition.md` (S1).

## 1. The answer in one paragraph

With every adult a WDT taxpayer, the nine taxes retired and the fund in balance, **85 to 100% of households (and, to the digit, of adults) pay less tax in total than they pay now. The share is set by how much of the nine the fund's yield carries**: if the WDT must raise 15% of GDP (the most it can at the 0.9 rate cap) 85% are in the block; at 7 to 8% of GDP, 92 to 95%; at 3%, 98 to 99%; where the fund's yield covers the nine, 100%. **The block is the bottom five wealth deciles in full (they pay almost no WDT and lose their share of the nine) and a falling share of the next five; the complement is the top of the wealth distribution.** The members keep about **£23,000 to £25,000 a household a year (about £12,000 to £13,000 an adult), 33 to 35% of their income**: about all of the tax they pay now. **The WDT alone cannot replace the nine at any rate**: at the cap it raises 15.4% of GDP (proportional or low-anchored shape) or 13.8% (council shape) against the nine's 31.1%, so a fund yielding 15.8 to 17.4% of GDP is part of the steady state: a fund of **333 to 366% of GDP at a 4.74% return** (287 to 316% at 5.5%, 451 to 496% at 3.5%) is the least that closes the budget.

## 2. Definition (one page: `definition.md`)
A household is in the block if its WDT bill is below its share of the nine retired taxes (the other taxes cancel). Steady state: all nine retired, no transition, WDT at a constant schedule, the fund's retained yield plus the WDT's receipts equal the nine's receipts. Threshold: every adult (£1,500 an adult, below D1's wealth). Unit: the household first, the adult second (author, 2026-12-16).

## 3. Inputs and where each comes from
| Input | Value | Kind | Source |
|---|---|---|---|
| Nine taxes' receipts | 31.13% of GDP | measured (pack lines, October 2026 outturn, 404c) summed by the model's `parts` | `data/country-packs/GBR/receipts.csv`; run's `nine_receipts` |
| The nine's tax by income decile | £7,829 (D1) to £72,755 (D10) a household a year, mean £23,106 | derived: the ETB incidence of the nine, one rescale **0.9381** to the pack's total household bill | 354c method, `burden.incidence`; run 49754896719 |
| Wealth by line | 14 lines, D1 £2,348 an adult to the Rich List tiers | measured (ONS WAS R8; Rich List) | `wealth_distribution.csv`, `wealth_tail.csv` |
| Wealth and income independent | every income decile holds the same wealth lines | **assumed** (author's ruling; no joint table in the pack) | M16 |
| Returns | I-D1a, I-D1b, I-D1b2 | register (see `parameter-provenance.md`) | `returns.ar1_paths` |
| Gains tax mechanics | the legacy-arm `line_flows` (no household hook), in-life net of refunds | model | `burden.line_flows` |
| Schedule shape | three (below) | **design choice** (author, 2026-12-16) | `run.py` |
| Fund return | 3.5%, 4.74%, 5.5% a year | run 10's cases | brief |
| Fund size | grid 0 to 800% of GDP, and the walk's | the walk's: **derived** from a stored 319c table, interpolated, not credible as a steady state (341c: wealth over GDP unbounded there); 426c's replaces it via `--fund-file` | `fund_paths.json` |

Shapes: **proportional** (one rate on all gains); **low_logistic** (the logistic_ln curve tau_0 0.04, tau_m 0.7, k 1 anchored at the lowest line's wealth, so rising from near zero at £1,500); **council_logistic** (the same curve anchored at £150,000, the council's end threshold; parameters are the tests' grid point and I did not confirm they are the council's own). Rate = min(scale × shape, 0.9); the scale is solved so the WDT's receipts hit a target % of GDP.

## 4. The block and its saving (council shape unless stated; all three shapes in `tables.md`, section 2)
Median over 600 paths (p10 to p90). WDT receipts is what the fund leaves the WDT to raise: the nine less the fund's yield.

| WDT receipts, % GDP | Scale | Block: households = adults | Members' saving, £ a household a year | % of income | % of previous tax | Complement: share | Complement: extra tax, £ a household a year |
|---|---|---|---|---|---|---|---|
| 13.77 (cap) | cap | 86.7% (77.2 to 95.7) | 25,026 | 34.9 | 103.5 | 13.3% | 33,676 |
| 11.59 | 7.33 | 90.0% (81.8 to 97.4) | 24,337 | 34.4 | 102.2 | 10.0% | 37,972 |
| 7.68 | 3.29 | 94.5% (87.9 to 99.2) | 23,625 | 33.9 | 100.9 | 5.5% | 52,750 |
| 4.78 | 1.48 | 97.8% (94.1 to 99.7) | 23,325 | 33.7 | 100.5 | 2.2% | 88,499 |
| 2.86 | 0.82 | 99.1% (97.0 to 99.8) | 23,200 | 33.6 | 100.2 | 0.9% | 101,335 |
| 1.42 | 0.39 | 99.5% (99.0 to 99.8) | 23,124 | 33.5 | 100.0 | 0.5% | 97,018 |

The proportional and low-anchored shapes give the same block within 1.5 points at equal receipts (85.2%, 85.2% and 86.7% at the cap; 92.0%, 92.3% and 94.5% at 7.7%). **The shape barely matters for the share; it matters for the rate**, below.

**The steady-state rate** (council shape, % of a year's gain, by wealth line): at 13.8% of GDP the lines from D6 up pay the cap (90%), D1 to D5 pay about nothing; at 7.7% D6 14%, D8 25%, D10a 44%, D10b 90%; at 4.8% D6 6%, D10a 20%, D10b 64%, the Rich List 90%; at 2.9% D6 3.5%, D10b 35%, Rich List 57%. (Proportional shape: one rate on all gains, equal to its scale: 65% of gains at 11.6% of GDP, 42% at 7.7%, 25% at 4.8%, 15% at 2.9%, 7% at 1.4%. The low-anchored shape's per-line rates are not tabulated: `tables.md` gives its scale only.) These are rates on the year's gain, not on wealth; the legacy arm.

## 5. The complement
The households that pay more tax than now are the top of the wealth distribution: at 7.7% of GDP, 1% of D7, 6% of D8, 18% of D9, 27% of D10a, 50% of D10b and 60% of the Rich List tiers pay more than their share of the nine (the share of each wealth line's households, `tables.md` section 4; the lines D1 to D5 are never in the complement). Extra tax averages £50,000 a household a year at 7.7% of GDP (council shape; proportional £24,000) and is orders of magnitude larger for the Rich List lines (the mean is carried by them). By income decile at 7.7%: block share 89% in D1 rising to 100% in D10 (the saving is larger in the top deciles).

## 6. The fund the steady state presumes
Fund yield = return × size. The WDT's receipts are the nine (31.13% of GDP) less that yield, and the cap limits the WDT to 13.8 to 15.4% of GDP.
- **Least fund that closes the budget** (the WDT at its cap): council shape 496% / 366% / 316% of GDP at 3.5% / 4.74% / 5.5%; proportional 451% / 333% / 287%.
- **Fund that carries the whole nine** (the WDT zero): 889% / 657% / 566% of GDP.
- Council shape, 4.74%: fund 400% of GDP gives a block of 89.2%, 500% gives 94.8%, 600% gives 99.1%, 800% and above 100% (`tables.md` section 3; at 3.5% the same sizes give 86.9% at 500% and 98.9% at 800%; at 5.5% 98.6% at 500%). The table's 99.7% at no WDT is the lowest cell computed (0.47% of GDP) standing for zero; at zero the block is 100%.
- **426c (merged to main after this run, PR 242; S1 to S3) gives no steady-state fund size yet**: its rule as specified fails at all 18 settings (the fund sits at its floor), so `--fund-file` has nothing to read from it. Its measured fund of the proactive council at year 100 (median over 1,000 paths, no fund cap) is 234 to 659% of GDP in situation a and 403 to 1,314% in b at x 20 to x 70 (`results/fund-size-rule/report.md`): the same range as the break-even sizes above (566 to 889%), so whether the fund carries the nine or leaves a WDT of a few % of GDP depends on which of those cells is the steady state. Not rerun with them.
- **The model's own fund sizes (the walk's: 944 to 1,444% of GDP) are above the break-even at every return, so the WDT is zero and the block is everyone.** That is the 319c walk's late-year 100%: it is the oversize fund (341c), not the mechanism, which is why the block is computed here on a grid.

## 7. What the answer depends on
1. **The fund (size and return): the whole answer.** The block runs from 85% (the fund at its least) to 100% (the fund carries the nine); at a fund of 500% of GDP the block is 86.9%, 94.8% and 98.6% at returns of 3.5%, 4.74% and 5.5%. The block is a statement about the fund's size and return. 426c's figure replaces the grid's when it merges; the driver reads it with `--fund-file`.
2. **Independence of wealth and income.** Assumed. The block uses one WDT bill per wealth line for every income decile, so the bottom income deciles are as wealthy as the top. A correlation would change which income deciles carry the complement (the top wealth lines would sit in the top income deciles). I cannot size it: the pack has no joint table, and the sign for the whole block is not established here.
3. **The replacement completing.** The block is a statement about the end state with all nine retired. The 319c walk says the nine are retired by year 93 (situation a) and 45 (b) in the median path, and that `maj50` (a majority of households in the block) is first reached in year 41 (a) and 32 (b) and held for ten more years in 12% and 4% of paths (319c, as S1 read it); the steady-state table says nothing about the years in between or about the paths that do not complete.
4. **The schedule shape**: within 1.5 points on the share (section 4); large on the rate.
5. **The one rescale (0.9381, was 0.927).** The nine's pounds are scaled to the pack's total household bill; 354c's 0.927 is stale (404c's October 2026 receipts lowered the nine to 31.13% of GDP). A change in the saving moves the block by the share of households near the boundary; I did not run it.
6. **Annual against expected bill.** The block compares each year's position (the saving less that year's WDT net of refunds), as M16 does. A top-wealth household is in the block in a loss year (its refund exceeds the saving): the top lines (D10b and the Rich List) are 1.0% of households and show 50 to 60% in the complement, so the annual reading **overstates the block by at most half a point**; an expected (ten-year mean) bill would put them in the complement every year. Not run.
7. **Legacy-arm flows and the ten-year window.** The cross-section holds the pack's wealth at its base; the household hook, the pension lien (425c) and the 341c growth are not in it.
8. **The 99% and the 52.4%.** The LDW paper's 99% is "the roughly 99% of the adult population who will never cross the WDT exemption threshold" (the old £2m threshold, paper line 45; decisions 2026-12-04). The register's 52.4% (I-D4b, an assumption) is the share of adults **at or above** W_min = £150,000. Neither is the block: the block is the share who pay less in total, with the nine retired, whatever their wealth. With all adults liable and the nine retired the block is 85 to 100%, set by the fund; the count of adults below a threshold (99% in the paper; 47.6% below £150,000, the complement of 52.4%) no longer decides it.
9. **Age.** The pack has no age by income decile or wealth line: the age split the author may want is not computed.

## 8. Not done
No by-age split; no joint income-wealth table; the expected-bill and rescale variants (6 and 5) not run; the household-hook arm and the 426c fund size not run. The two `Needs the author` points: the council shape's parameters (3), the fund size (6).

## 9. Verification
Early check (354c reproduced as stale, not wrong): run 49754896719, see `project/progress/430c.md`. `check_agent_docs.py` and `build_lane_plan.py --check` run; `tests/model/model_v3/test_ldw_majority.py` 4 pass; smoke 3 s. The study: 49779497671, read; no checks beyond the driver's own asserts (every line a payer at the threshold; the numbers' sum identities are the test file's). Neutral check: no model change, so none needed.
