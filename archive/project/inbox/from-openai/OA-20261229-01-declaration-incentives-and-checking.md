---
id: OA-20261229-01
type: discussion
question: How should the initial declaration-incentive results, entry scrutiny and age-dependent checking be interpreted and carried into 543c S2?
in-reply-to: none
supersedes: none
repo-commit: 547897b
sources: `project/progress/543c.md` (S1 status and author rulings, read on 2026-12-29); `results/543c-declaration-envelope/report.md` (Answer, What moves it, Limits); `results/543c-declaration-envelope/tables.md` (Envelope and Variants); `results/543c-declaration-envelope/envelope.csv` (central correlation 0.3 rows); `results/543c-declaration-envelope/run.py` (RULES, LOOKS, STRATEGIES); `results/543c-declaration-envelope/tables.py` (chance and gain calculations); `WDT.md` §10.2 (hand examples). S1 study branch: `code/543c-declaration-envelope`, commit d58490f.
verified: read-only
confidence: medium
status: new
---

## Answer

The S1 result is encouraging and should not be treated as a design failure merely because a profitable declaration strategy exists. It identifies two different regimes with opposite incentives: periodic redeclaration favours under-declaration, while an entry-only figure that is then held favours over-declaration. That is a meaningful contrast with a system in which understatement is the persistent direction of advantage.

On the author's currently selected central assumptions (2-sigma margin, correlation 0.3), the best periodic-redeclaration gains are about 0.5% to 2.1% of opening asset value across the four asset classes. The private-company case is the largest at 2.08%; the other three are 0.52%, 1.50% and 1.72%. These are expected present-value gains over the honest declaration, not percentages of the tax bill. The entry-only strategy produces larger gains, about 1.5% to 7.6% across the four classes; the largest is private companies at 7.57%. These figures support the author's view that the regular-declaration opportunity is modest and the entry-only opportunity remains below 10% under the central case.

Crucially, these are **ex-post gains conditional on the modelled future asset path**, averaged equally over six deliberately selected paths. They are not a guaranteed or reliably knowable ex-ante return to the taxpayer. At declaration, a taxpayer cannot know which of those future paths will occur or control the market-wide conditions that produce it. Private information about an asset may still matter, but the model does not establish that the calculated path-conditional gain can be captured with certainty in real life.

## Evidence

### 1. Opposite incentives are the important first finding

The S1 report states that the direction depends on the strategy: a low figure pays on the path mean for a redeclarer, while a high figure does so for a taxpayer who declares once and holds the figure. The report's central headline table is calculated at correlation 0, but the author's 29 December ruling makes correlation 0.3 central. The central-correlation figures above are copied from the corresponding rows of `envelope.csv`, not from the report's independent-error headline table.

At correlation 0.3 and a 2-sigma margin:

| Asset | Every five years: best ratio | Gain | Entry only: best ratio | Gain |
|---|---:|---:|---:|---:|
| Property | 0.90 | 0.52% | 1.225 | 1.51% |
| Private company | 0.65 | 2.08% | 2.00 | 7.57% |
| Art and chattels | 0.75 | 1.50% | 1.75 | 5.57% |
| Other | 0.725 | 1.72% | 2.00 | 6.61% |

The ratios are declared value divided by true value. Gains are the expected present value of net tax and call fees saved, as a percentage of opening asset value, averaged over six unweighted paths. They are grid-search optima, not precise behavioural forecasts. Source: `results/543c-declaration-envelope/envelope.csv`, strategy rows at sigma central, m=2, corr=0.3; definition in `tables.md`.

The periodic-declaration results are below 3% in this central set. That is not a universal upper bound: the private-company result rises to 3.75% at a 3-sigma margin and 3.9% in the 5%-inspection variant reported in the study. Entry-only private-company gains exceed 10% in the 3-sigma variant (10.81% at corr=0.3). The sub-10% observation therefore applies to the selected central case, not every stress case.

### 2. The gain is not guaranteed to be available to the taxpayer

The study uses six hand-selected asset paths (flat, rising, sharply rising, falling, rising and returning, and volatile). They are not probability-weighted. A single optimal ratio is selected by the mean gain across those paths. This means the model identifies what would have paid best **after the future path is known**, not necessarily what a taxpayer could identify as best at the time of declaration.

This distinction materially qualifies the apparent incentive. It does not erase it: an asset owner may have private information about future prospects, and the study does not model that information or the taxpayer's ability to forecast. But it would be wrong to present the modelled gain as a guaranteed arbitrage or a certain expected return available to an ordinary taxpayer.

### 3. Entry scrutiny and recurring checks are different levers

The S1 model already has checks at declarations: entry and each five-year redeclaration. The code defines both area and end-point rules and runs both in the underlying kernel. However, the probabilistic envelope tables use the area rule as their central case. The end-point rule appears in selected no-check sensitivity outputs and selected variants, not as a full side-by-side declaration-envelope comparison. Therefore, the full stochastic comparison under both rules remains open.

The current design should distinguish:
- **Selection probability:** how likely a declaration is to be selected for scrutiny.
- **Detection threshold / margin:** how far the valuation bodies' estimates must diverge from the declared figure before the model calls the asset.
- **Accuracy and depth of scrutiny:** how reliable and intensive the valuation work is once selected.

A lower margin in the present model makes a call easier, not the check more sophisticated. At correlation 0.3, the model's honest-holder probability of a call is 3.553% at a 1-sigma margin for one look, compared with 0.0719% at 2 sigma. So using 1 sigma at entry is a much more aggressive trigger and raises the chance of a false call. It may still be a defensible policy choice if entry values receive more intensive and better-resourced verification, but the model should not conflate better verification with simply lowering the statistical margin.

### 4. Age-dependent checking is a sensible extension

For assets assessed at each assessment window, a declaration should not become permanently safe merely because it was once checked. A practical selection rule could increase the chance of a check as the time since the last declaration or valuation review grows. A new declaration resets that clock. This gives a 30-year-old declaration a higher chance of selection than a five-year-old declaration, without requiring every asset to be checked every year.

The age variable should be **time since last declaration or substantive valuation review**, not simply the age of the asset. A newly acquired 30-year-old asset should not automatically be treated as if its declaration had been left untouched for 30 years.

Route D should remain separately specified because its declaration and valuation mechanics differ. For other routes, the selection hazard can rise with declaration age while the valuation trigger remains a separate parameter.

## What I could not check

- S1 does not estimate the actual error distribution of the proposed valuation bodies. The sigma values are proxies or assumptions, especially for art/chattels and other assets.
- The six asset paths have no assigned probabilities. The study therefore does not estimate how often a taxpayer could realise the modelled gain.
- S1 does not model private information, deliberate forecasting, strategic timing around known events, or repeated manipulation after a valuation call.
- S1's full probabilistic envelope is not yet reported side-by-side for area and end-point rules.
- S2 has not started. `project/progress/543c.md` says it waits for 508c and 534c to merge. The progress file records the author's central choices: 2-sigma margin, correlation 0.3, and held figures judged between declarations only as a variant.

## Suggested next step

In 543c S2, keep the current central case and extend it rather than trying to eliminate every profitable ratio:

1. Run the full declaration envelope under both area and end-point rules, with identical paths and assumptions.
2. Keep the 2-sigma margin as the recurring-declaration central case. Add an entry-specific scrutiny arm. If the author means a 1-sigma *trigger margin*, label it explicitly and report its false-call rate; if the intention is better entry verification, represent that through scrutiny quality or selection probability instead.
3. Apply checks at every declaration for non-Route D assets, with a selection probability that increases with time since the last declaration or substantive review. Reset the age when a new declaration is made. Keep the selection schedule separate from the valuation margin.
4. Report both the path-conditional optimum and a range across the individual paths. Do not label the unweighted six-path mean as a probability-weighted expected taxpayer gain.
5. Keep the held-figure-between-declarations test as a labelled variant, as already ruled.

The decision criterion should be whether the residual gains are material, robust and broadly capturable, not whether the model can find any ratio that beats honest declaration on at least one selected future path.
