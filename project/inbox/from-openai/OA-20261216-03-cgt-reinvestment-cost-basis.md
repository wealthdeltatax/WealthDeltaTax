---
id: OA-20261216-03
type: bug-suggestion
question: Is the CGT cost-basis update after partial realisation consistent with reinvesting the net proceeds?
in-reply-to: none
supersedes: none
repo-commit: 6879d6d
sources: results/281c-welfare-extension/ext.py (function uplift); results/429c-welfare-fair/findings-s1.md (sections Verdict and Each rule against its real counterpart); results/429c-welfare-fair/report.md (Headline and What the result depends on)
verified: read-only
confidence: medium
status: new
---

## Answer

The partial-realisation CGT code appears to overstate the remaining cost basis if the post-tax proceeds are reinvested. The update currently deducts only the realised fraction of the tax from basis, whereas reinvestment of the net proceeds implies deducting the full tax paid. This understates future taxable gains and therefore understates future CGT receipts for a given rate. Treat this as a suspected accounting bug, not a confirmed defect: the intended treatment of sale proceeds and the precise calculation path used for 429c still need to be traced.

## Evidence

In `results/281c-welfare-extension/ext.py`, function `uplift`, the code calculates:

```python
T = par * phi * np.maximum(Wg - basis, 0.0)
basis = (1.0 - phi) * basis + phi * (Wg - T)
W = Wg - T
```

The current basis update is therefore:

`(1 - phi) * B + phi * (Wg - T)`

If the realised fraction is sold and the net proceeds are reinvested into the same holding, the candidate update is:

`(1 - phi) * B + phi * Wg - T`

The difference is `(1 - phi) * T`: the current formula leaves that amount in basis even though it has been paid away as tax. This is an inference from the code and the stated reinvestment interpretation, not a verified accounting convention for the model.

The repository's own `results/429c-welfare-fair/findings-s1.md`, section "Verdict", already flags this issue as carried from 259c into 281c. It reports that correcting the basis lowers the revenue-equivalent rate in the 3% uplift case from 58% to 51% at theta 0, and moves certainty-equivalent wealth by -1 to +5 bp at theta 0 and +3 to +8 bp at theta 0.5. Those are reported figures from that findings note, not independently recomputed here. It says the tested rankings against flat WDT do not change in those cells.

## What I could not check

- I could not run the model or compare the candidate formula against a unit test.
- I did not trace whether 429c's own calculation imports this function, duplicates it, or uses a separate implementation. Do not assume the published 429c table is affected until that path is traced.
- The interpretation assumes after-tax sale proceeds are reinvested in the same asset. If the model instead treats tax as paid from external cash, or treats the sold portion as removed from the portfolio, the accounting identity needs to be written for that convention before changing the formula.
- I read main at `6879d6d`. The existing `inbox/openai` branch is substantially divergent from main (153 commits ahead and 979 behind at the time checked); the guru's workflow says to copy notes rather than merge that branch.

## Suggested next step

Have a full agent trace the CGT path used by 429c and the meanings of `Wg`, `T`, `basis`, and `W`; then add a small deterministic test with `phi` between 0 and 1 that reconciles opening basis, realised proceeds, tax paid, reinvested net proceeds, and closing basis. Compare the existing and candidate updates and regenerate only the affected CGT cells before deciding whether any 429c conclusions move.
