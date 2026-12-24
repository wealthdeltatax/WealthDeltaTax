# Line anchor: the arm's aggregate wealth growth anchored to the evidence rate (341c)

**Levers.** `line_anchor` and `line_anchor_pct` in `model/model_v3/levers.json`, read through `runner.context` into `Ctx.anchor` (`None`, or the anchor as a fraction a year over the index). Household arm only.

| Value | Meaning |
|---|---|
| `arm` (default) | The aggregate wealth growth of the lines is what the class returns, the 1% saving, the 5% pension accrual and 255c's reinvested yield make it. Byte for byte the behaviour before 341c: `hook` and `scenario` return what they were given. |
| `external` | Before tax, the aggregate growth of the lines equals the GDP index (`ctx.gdp_g`) plus `line_anchor_pct` points a year (default 1.1, situation a; 2.1 is situation b; admissible -5 to 10). |

**Why.** 341c S1 (`results/341c-line-anchor/report.md`): the arm's untaxed mean-path aggregate is 1.70 (a) and 3.31 (b) points a year over the index (log), against the situations' 1.10 and 2.10. 255c calibrated the situations on the taxed run's payer wealth (the 237c measure: 1.05 and 2.05 in the kernel run), so the arm's untaxed wealth outgrows the evidence rate by the tax the run takes (0.50 and 1.19 points) and by path volatility (0.27 and 0.16). `external` puts the evidence rate on the untaxed arm, where the evidence measures it (wealth with no wealth tax).

**Rule** (`runner/line_anchor.py`, layer 3.55, numpy only). Per path and phase, in every household year, with `N0 = sum(adults x W0)`, `A = sum(adults x CG)` the year's holding gains and `B = sum(adults x S)` the saving and accrual, all read at the scenario rates (the class gains without the path's market deviation, the debt rule applied) and the year's opening balances:
1. If `A + B <= G x N0`, `G = gdp_g + pct / 100`: nothing changes (the anchor is a ceiling; nothing is added).
2. Else if `A <= G x N0`: the saving and the pension accrual are scaled together by `lam = (G N0 - A) / B`, from 0 to 1.
3. Else: they are 0 and every class gain (255c's reinvested yield included) is scaled by `mu = G N0 / A`, below 1.
The year is then run once with the factors, which the innermost household year (`arm.py`, `self.scale`) applies to the saving, the accrual and every class gain after any wrapper of the year: 255c's reinvested yield is added by such a wrapper and is scaled with the gains (an anchor above the wrapper would not reach it: smoke 48481437442 read 1.57 points over the index in situation a, not 1.10). The account closes as before. The factors are the same for every path with the same balances, so a path's market deviation (scaled by `mu` in case 3) and its tax history stay.

**Placement.** Outside every other switch class (so 255c's reinvestment and the flow switches act first) and inside 338c's `cohort` cap, which then caps the lines at the anchored aggregate. A year in which an adverse scenario fixes the class gains (the year's property gain differs from the scenario's) is left as it is. The ledger's class returns and the fund's safe return are not scaled (as 254c and 255c).

**What the anchor holds.** On the untaxed mean path the aggregate equals `G` in every year in which the arm is above it (the test pins 1e-9). On a path with a market deviation the aggregate deviates with it. After the tax the realised wealth over GDP is below the anchor by the tax, as in the evidence's counterfactual.

**Cost.** One extra evaluation of the household year at the scenario rates, so the household year costs about twice under `external`; `arm` costs nothing.

**Rejected.** Anchoring the realised median of each path (it would remove the market risk); scaling only the class returns (the flows are the part 335c found too large for the lowest lines); raising the arm to the anchor where it is below (invents wealth; 435c later adds it as the labelled `raise` mode, below).

**`raise` (435c).** A labelled counterfactual, not evidence, to find the wealth growth the WDT needs (the author, 2026-12-17). The rule is `external`'s, plus a fourth case: if `A > 0` and `A + B < G x N0`, the saving and the accrual are kept (`lam = 1`) and every class gain (255c's yield included) is scaled by `mu = (G N0 - B) / A`, above 1, so the aggregate equals `G`. The fund's safe return and the ledger's class returns are not scaled, as before. It invents wealth growth: no credible cap is claimed, and a result that rests on it says so. `anchor_kinds` counts the groups in `raise`.

**Record.** Under `external` the run's `scenario` block carries `line_anchor` with the setting, the points, the index and the rule text. Under `arm` nothing is added, so existing records do not change.

**Tests and checks.** `tests/model/model_v3/test_line_anchor.py` (arm is the class itself; factors by hand; the hook in both layouts, account closed, path risk kept, a lower arm and an adverse year unchanged; the real lines equal the anchor every year in the flows and the returns cases). Lever smoke rows `341c line anchor external, saving and accrual scaled` and `..., class returns scaled`. `levers_sha256` re-pinned in `project/restructure/move-tripwire-baseline.json`; the tripwire's other hashes must not move.
