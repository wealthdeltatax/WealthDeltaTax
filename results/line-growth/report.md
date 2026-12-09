# 338c: what `line_growth: cohort` does

**Setting.** 268c council, household arm, fixed threshold, seed 20261118, 1,000 paths, the 268c solved x (a 23.7, b 49.4). One run (id 48284252316, commit 41fa5bfe, artifact `line_growth.json` sha256 fdc1f35bdc38f1d90fd1ef8c9c266ee01f9b74069d2614263330c9b2416c4b95). Full tables: `tables.md`. 319c is not merged, so the fixed threshold only. `persons` is the model's default; `cohort` is the new lever value (`model-specs/line-growth.md`).

## Result
`cohort` removes the lowest lines' outgrowth and with it the late payer share. It leaves the six where they were and makes the nine slower to finish, most in situation b.

| | a persons | a cohort | b persons | b cohort |
|---|---:|---:|---:|---:|
| payer share, median, year 50 | 70% | 60% | 100% | 80% |
| payer share, median, year 100 | 100% | 80% | 100% | 90% |
| six: median year (never) | 44 (0.1%) | 44 (0.3%) | 26 (0%) | 26 (0%) |
| nine: median year (never) | 90 (43.6%) | 90 (47.9%) | 47 (3.8%) | 48 (6.2%) |
| political failure, share of paths | 21.2% | 21.6% | 18.4% | 24.8% |
| fund failure, share of paths | 0.1% | 0.0% | 0% | 0% |
| `maj50` mean over paths, year 100 | 5.36% | 5.42% | 3.69% | 4.09% |

Payer share is a median over paths and moves in steps of 10 points. `maj50` is read as a value in each path and year, so the mean over paths is the figure; the "ever" row in `tables.md` is not informative (it counts any positive value).

**Growth.** On the mean-path walk the lowest lines no longer outgrow the others: D1 6.33% a year to 3.34% (a), 7.66% to 5.00% (b); D2 to D4 move to the aggregate; D6 to D9 do not change.

## Acceptance
- `persons` byte for byte and the tripwire: the code returns the class itself under `persons`; the tripwire re-pin covers only the new lever key. Not yet seen green on Actions (the PR's checks).
- Aggregate growth: **partly met.** The cap moves the aggregate by 0.20 (a) and 0.32 (b) points in year 1 and 0.07 and 0.06 points over 100 years, inside the stated 0.4 and 0.2. But the aggregate is the arm's own (a 3.24%, b 4.92% over 100 years against an index of 1.57%), not 1.1% or 2.1% over the index: it includes the saving and pension accrual flows and 255c's reinvested yield, and the cap holds lines to it, not to an external rate. I did not decompose the gap here; the guru should decide whether the brief means the arm's aggregate or an external rate.
- D1 to D5 at no more than the aggregate: **met within the tolerance.** The highest excess in any year is 0.20 (a) and 0.32 (b) points, from the cap's reference being the aggregate before the cap. Under `persons` it is 60 and 65 points (year 1, the smallest stocks).
- Report: both values, both situations, payer shares, six, nine, political failure, `maj50`: above.

## What it does to the headline
288c's headline point uses `cohort` (brief line 66). Against `persons` the late payer share is lower (80% in a and 90% in b at year 100 instead of 100%), the nine finish less often (never: 47.9% in a, 6.2% in b), and political failure in b rises by 6.4 points. The six are unaffected. Under `persons` the fixed threshold reaching 100% payers was an artefact of the lowest lines outgrowing the index.

## Limits
One seed, 1,000 paths, no sampling error stated. A scenario, not a forecast: a line that keeps its place is as much an assumption as a line that stays one person. Raising low lines to the aggregate was rejected because it invents returns.
