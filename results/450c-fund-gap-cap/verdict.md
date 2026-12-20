# 450c S4: verdict for run 11 (442c)

One page. The author decides.

**Verdict: the fund cap that follows the residual replacement gap does not go into the base, and it is not a candidate arm for run 11.** In the form built (F* from the council's own D, T gross, p net of cost, margin 0 to 1.0, k 1 to 5, `from` and `ahead` switches) it fails the replacement promise on essentially every path.

- **Failure rate that remains:** breach by year 300 is 100.0% (99.9 to 100.0) in the reference cell at all four margins, and the lowest breach by year 100 over all 18 cells and all four margins is 99.8%. Uncapped 0.0%, cap 5 0.9%, gate 0.0%. A Treasury draw on 9.8 to 10.8% of paths at the reference cell (up to 19.3% in a cell), a peak claim at the 99th percentile of up to 7.6% GDP. No unpaid refund anywhere (0.0% in all 486 runs).
- **Why:** F* is near zero in the first years, before the tax retires much. The cap binds from year 8 on all paths and releases 25.1% GDP by year 20; the fund is 37 at year 20 against 130 uncapped; the council is in reversal on 120 of 300 years (22 uncapped). The year-100 fund (30) is 1.7 to 2.1 times F*: the cap's own break-even is met late, and the promise is lost early. A margin cannot fix a timing failure, and no margin was raised to chase zero failure (OA-20261219-25).
- **Speed it buys:** 91.5 to 100.5 years saved on the nine at the reference cell (cap 5: 89.3), because the fund is spent. It is not a benefit beside cap 5.
- **What the switches show:** `ahead` 10 brings never-nine down to 12.0% and the nine median to 76.5 years, and the breach stays 100.0%; `from` 20 releases the fund into the nine at year 20 and fails. Only `replace_safe` at margin 0.5 avoids breach on every path (71.4% by 300) and it makes the nine 76.7 years slower and never-nine 52.1%.
- **For run 11:** keep the uncapped fund and the gate as the reference arms; cap 5 `replace_safe` stays the size-limited comparator (breach 0.6%, 6 of 18 cells ok, never-nine 26.1%). If the author wants this cap seen once, it goes in as a labelled negative control beside 426c's rule, not as a candidate. The result changes no 436c finding.
- **Not tried, not recommended without a new brief:** a start year that follows D rather than a fixed year; a release that is limited to what the next steps do not need (that is `replace_safe`'s idea and it is measured above).

Source: `results/450c-fund-gap-cap/report.md`, run 50543448779, Tables 1 to 4 of `tables.md`.
