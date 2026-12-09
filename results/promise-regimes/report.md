# 339c: three promise regimes

Study run 48284502754 on commit f1056d9 (216 jobs, 0 skipped, 0 point errors, 11,241 s). 313c's 72 cells, 1,000 paths by 3 seeds, 300 years. Numbers are in `tables.md` (six tables); this report reads them. The data were read through `read.yml` run 48381853531 (`runs.jsonl` sha256 fef668f4f5d3..., `meta.json` 7f9500d9...). `tables.py` was run locally on that verified data, because the Actions tables step failed on a bug now fixed. Defaults are unchanged: with `promise_regime` unset the fund is bit-for-bit as before (test R2).

## Answer, per regime

**`rule`: a standing rule, no promise beyond the fund.** A multi-year liability floor (k = 3, 5) helps little where the fund fails. In situation a, the failing share falls from 15.0% (mean over the 36 a cells) to 12.2% at k = 5, i.e. to 66 to 94% of today's value. No a cell holds at k = 5. In situation b, 30 of 36 cells hold at k = 5, but 26 of them already fail in 0.0% of paths today. The floor costs pace: for a / N1 the six take 54 years instead of 47 and the reserve is 4.6 times larger (9,509 against 2,073 % of GDP, dominated by late-year wealth growth). `ahead` reads the walk's own claim series, so this is foresight; a real rule would see a forecast.

**`backstop`: the government pays what the fund cannot, and is repaid from surplus.** Refunds are paid in full at no ceiling, so households see no cut. The government draws in exactly the paths where the rule fails (a: 26.3% at N1, 8.9% at the constant levy; b: 0.1% or less). The median peak draw is about 3% of GDP at N1 (a), the maximum over paths 21.8%. Draws are rare in the first 50 years (mean draw 0.000% of GDP) and appear from year 100, peaking around year 200 (0.010% of GDP, 0.5% of paths at N1). The claim is not repaid by the horizon in about 12% of paths overall (378 of 1,000 paths per seed-cell at N1 a; 167 at the constant levy). A ceiling shifts the cost to households: at b = 2% of GDP, 17.1% of the refund is still unpaid in a / N1; at b = 5%, 7.0%; at b = 1%, 22.1%. The backstop leaves the pace unchanged (47.0 / 109.3 years, as at the rule), because it pays out of the government and not the fund.

**`capped`: the qualified promise.** The cap of q times levy receipts is far too tight to be a promise a household could use. It binds in every path (100% of paths cut). Deferred, all refunds are eventually paid but the deferral lasts 183 years (median, max 276) at N1 a, with a worst-year share of 0%. Lost (not deferred), 99.6 to 99.8% of claims are lost at N1 to N3, and 40.5% at the constant levy (a), 61.3% in b. Raising q to 2 shortens deferral (142 years) but raises the fund-failure share (27.8%), since the cap then pays more than the fund keeps. The share form (0.5 of the claim, deferred) is the household-legible version: worst-year share 50%, 90 years deferred (median), peak deferred 8.7% of GDP, but a fund failure share of 28.3% against 26.3% today (a / N1). Likely cause of the 0% worst year, **not verified**: the tranche levy is zero in loss years (`levy.py`: `gross = 100 tau m max(g,0)/(1+gdp_g)`), so q times levy is zero then. Tier 2 (q = 0.5 and 2, share 0.5, backstop b = 1 and 5) ran only for the representative cells in seed 1; read those rows as indications.

## What each costs, and who bears it

| | fund | government | households |
|---|---|---|---|
| rule (k = 5) | pace slower (54 against 47 years); reserve many times larger | nothing | fewer failures, many still (a); pays the slower pace |
| backstop, no ceiling | no change | peak ~3% of GDP in a failing path (max 21.8%); unrepaid in ~12% of paths at the horizon | refunds paid in full |
| backstop, ceiling b | no change | at most b of GDP a year | the rest unpaid: 17.1% at b = 2 (a / N1) |
| capped, deferred | fund failures up or flat (17.1 to 27.9% against 20.9 to 26.3%) | nothing | refunds arrive decades late; worst year 0% |
| capped, lost | reserve larger | nothing | nearly all claims lost under a levy cap |

## Which promise each is

- `rule` is a promise about the fund: the refund is paid if the reserve holds, and the multi-year floor shortens but does not close the gap.
- `backstop` is the only unconditional promise to households. Its price is a contingent liability of the government, large in a few paths, and a claim that the fund often does not repay by the horizon.
- `capped` as a q times levy cap is not a promise to households; it is a promise to the fund. The share form is a real qualified promise and the one to frame for households.

## What this does not say

- Tier 2 is seed 1 and representative cells only.
- The cap form q times levy is tighter than typical refund flows by construction; a cap indexed to something else (reserve, GDP) was not run.
- The foresight in `rule` and the levy-zero cause of the 0% worst year are labelled above.
- The reserve column is the median path mean and is dominated by late-year wealth growth.
- The choice among the three is the author's. NEEDS THE AUTHOR.
