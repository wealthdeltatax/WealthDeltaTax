# 304c: government funds the fund's running cost

Study run 47817158520 (brief 304c, commit `8adb9194`; 268c council, scenario none, seed 20261118, 200 paths a case; `tables.md` sha256 `aad695e9307d3f6906dce83abc07698a56113f9a30c603c27ebc29f0b3de47bb`). Every figure is from that `tables.md`. 200 paths: one path is 0.5 percentage points. Later commits touch documents only: no effect on the run.

## The rule as built

`fund_cost: government` (lever file; default `own`, unchanged by construction): government grants the share g of the year's running cost for the first Y years and the floor (0) after, a step; the fund pays the rest from cash, then L; what they cannot meet is claimed from government's receipts that year (`gov_claim`), a transfer and not a fund failure. `gov_cooperates: false` is a grant of 0. The grant and the claim are recorded (`gov_grant`, `gov_claim`, `cost_due`) and not netted from M1. g 0 and Y 0 are the same rule, so the 3 x 3 grid is five government rules (grant 0, g 0.5 and 1 for Y 10 and 20).

## Checks

- Under `government` no running cost is ever unpaid, in all 20 government cases (largest unpaid 0). Under `own` the tranche levy leaves up to £14.2bn (a) and £17.2bn (b) unpaid in a year, so the rule changes something there.
- Grant + claim + the part the fund paid equals the cost in every government case: largest gap 9.1e-13 (£bn).
- `own` unchanged: by construction (the key is absent, `cost - 0.0`), and by the tripwire, the legacy digest and the smoke in `standard-checks` on the pull request, started, not read. Not compared with a stored run of the same cases.

## Fund failure, old and new definition (percent of paths)

| levy, situation | own, old | own, new (refund only) | government, any rule |
|---|---:|---:|---:|
| constant 2.82%, a | 0.0 | 0.0 | 0.0 |
| constant 2.82%, b | 0.0 | 0.0 | 0.0 |
| tranche K 0, a | 39.5 | 11.5 | 11.5 |
| tranche K 0, b | 13.5 | 1.0 | 1.0 |

Under the constant levy there is no failure of either kind and never a claim: the rule changes nothing there but who pays the first decade's cost. Under the tranche levy 28.0 points (a) and 12.5 points (b) of the old failure are an unpaid running cost; they stop being failures. What remains is the refunds unpaid: 11.5% (a) and 1.0% (b), the same under every government rule (the grant does not reach refunds; the early refund question stays out of scope, 301c). The political failure share moves by at most 0.5 points (one path) between rules.

## The claim (tranche levy, K 0; none under the constant levy)

| situation | rule | paths with a claim % | first claim year (median) | years of claim, median / most |
|---|---|---:|---:|---|
| a | grant 0 | 37.5 | 74 | 3 / 10 |
| a | g 0.5, Y 10 or 20 | 37.0 to 37.5 | 74 to 75 | 3 / 10 |
| a | g 1, Y 10 or 20 | 26.5 | 83 | 3 / 9 |
| b | grant 0 | 13.0 | 74 | 1 / 5 |
| b | g 0.5 | 13.0 to 13.5 | 73 to 74 | 1 / 5 |
| b | g 1 | 11.5 | 77 | 1 / 5 |

The claim is late in the median path (years 73 to 83), not early. By decade: with a grant of 0 the claim is made in 31 paths in years 1 to 10 in (a) (15.5%) and in 5 in (b), none in years 11 to 60, then 3 to 47 paths a decade from year 61. A grant of 1 for 10 or 20 years removes the early claims entirely and the later claims fall from 37.5% to 26.5% of paths (a) and 13.0% to 11.5% (b). A grant of 0.5 does almost nothing; Y 10 against 20 makes no difference once the grant ends in the early decades. In the median path the claim is zero in every decade (most paths never claim).

## Reliance by decade (situation a; all rules and both situations are in `tables.md`)

Constant levy, g 1, Y 10: support is 100% of the running cost in years 1 to 10 (£17.9bn, 1.6% of the decade's net WDT take of £1,102bn) and 0 from year 11 (the grant has ended and the fund pays from cash and L; no claim). Tranche levy, K 0, g 1, Y 10: the same shape, £11.0bn, 1.0% of the take, then 0 until the claims of years 61 on (paths with a claim: 4, 19, 37, 46 in the four last decades; the median path claims nothing). Tranche levy with a grant of 0: 31 of 200 paths claim in years 1 to 10, none in 11 to 60, then 3, 19, 37 and 47 paths in the decades from year 61 (1.5% to 23.5%). The running cost itself grows from £11bn a decade (years 1 to 10) to £1,206bn (years 91 to 100, about 12% of that decade's net WDT take of £10,230bn) because it is a share of the fund's assets.

## What the numbers say

- Government funding the early running cost is cheap: the whole first-decade cost is 1 to 2% of the net WDT take, and a grant of 1 removes every early claim (31 of 200 paths in (a), 5 in (b), with no grant).
- The larger exposure is late: the claims that remain come from year 61 on and reach 23.5% of paths in years 91 to 100 under the tranche levy in (a) (grant 0). A grant that ends at Y 10 or 20 does not reach them (Y 10 and Y 20 give the same result); a floor above 0 is the lever to try next, not run here (the brief's sweep had the floor at 0). A grant of 1 does lower the share of paths that ever claim, from 37.5% to 26.5% (a); why is not tested here.
- A grant of 0.5 does almost nothing (37.0 to 37.5% of paths still claim).
- The new definition of fund failure (refunds unpaid only) is 11.5% (a) and 1.0% (b) under the tranche levy: refunds, which this brief does not touch.

## Limits

200 paths and one seed; the grant and the claim are not netted from M1; the claim is made only for what the year's cash and L cannot meet; two levy cases at one pace each; the floor and the early refund backstop are not swept.
