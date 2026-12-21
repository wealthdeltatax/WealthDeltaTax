# 473c: Run 11, the top lines paying 160 percent of wealth: a denominator check

- **Status:** done; PR 284 merged and retired 2026-12-21 (the author merged; guru retired)
- **Agent:** 2
- **Needs:** none
- **Length:** 2
- **Asks:** none
- **Author/date:** K. Ogata with the guru, 2026-12-21
- **Depends on:** 472c (retired: the cumulative statistic and the R1 re-extraction path)
- **Read:** `results/442c-run11/report.md` addenda 472c; `measures.py` (`burden_stats`, `r1_rows`), `run.py --stage r1`, `tables.md` (the Rich List and D10b rows)

## Question (the author's)
The Rich List lines (RL1 to RL3) show a cumulative net payment of about 160% of their average wealth over years 1 to 30 (situation a, median), and 400 to 430% over years 31 to 100. Can someone pay 160% of their wealth? Is it a denominator artefact?

## What is known
The statistic is `100 * sum(net) / mean(w0)` over the window, so 160% is 30 years of about 5.4% a year on average wealth. The annual mean of the same lines is 3.5% (p50). The gap of 5.4 against 3.5 says the payments are larger in the years when wealth is larger, or the percentiles differ. Neither is traced; the household arrays are not kept. A fund return of 4.74% on a line's wealth is about 142% over 30 years with no tax, so a payment of 160% is the order of the line's whole real return over the window.

## The author's hypothesis (2026-12-21 12:31)
The mean wealth over the window is well below the final wealth, so most of the tax falls after the mean is struck, and the sum exceeds 100% of it. The fix is a lifetime comparison: total tax over a lifetime against the wealth at death (not the mean over a window). The brief tests exactly this and says what the line does at a death (the extract's `death` part is in the numerator: the author's rule is that a death is not a taxable event, so that part must be only the settlement of the outstanding liens on tax already owed, and the agent confirms that from the code and relabels it "lien settlement at death" if so; if it is anything else, stop and report. Heirs pay a separate tax on what they receive that year; it is the heir's, not the line's, and is reported apart and labelled, never added into the line's lifetime figure. The guru reads a line as one household over the window; whether it restarts after a death is for the agent to establish from `hl.extract`, first thing, and report).

## Standing rule: always a pair (author, 2026-12-21)
Every burden figure in this brief is given twice: as a **wealth-tax equivalent** (tax over wealth) and as an **income-tax equivalent** (tax over income), where **income is the change in net worth** (before this tax), not earned income. The existing R1 `income` denominator is a fixed per-line income from the income index (the ONS pairing), which is not that definition: the agent states which it is, and the pair here uses the change in net worth (pre-tax return plus saving, per line and path, the model's own flow). The fourth denominator below (the line's pre-tax return over the window) is the core of the income-tax equivalent. Where the change in net worth is zero or negative in a year or window, report the ratio missing and say so.

## Design
Re-extract the same base R1 jobs as 472c (arms U and C, paces 10, 30, 100, levy N1; reuse its path and its digit check) for the lines RL1, RL3, D10b, D10 and the median household, and add per line and path, pooled as R1:
0. **the lifetime form:** the payment sum (death part included) over the line's wealth at the death of the household (or the last year of the window if no death falls in it), and over its peak wealth; where deaths restart a line, one lifetime is the span between deaths and the ratio is per lifetime;
1. the same payment sum over four denominators: the start-of-window wealth, the mean wealth (as now), the end-of-window wealth, and the line's cumulative pre-tax return over the window (the growth the line would have had with no tax);
2. the wealth path itself: the ratio of end to start wealth and the mean annual growth of the line's wealth, so "wealth shrinks" and "wealth grows" are separated;
3. the annual burden by year (years 1, 5, 10, 20, 30, 60, 100) as a share of that year's wealth, beside the cumulative, so the 3.5 and 5.4 can be reconciled.
Write one short section in the run 11 report (labelled provisional) answering the question in plain terms: which of the four denominators makes 160% look large, and whether the line is paying out of its own return, out of its capital, or neither. No change under `model/`.

## Stages
S1: the change and a dry (R1 check on the old columns, the new columns on one cell); stop for the guru. S2: the re-extraction, the report section, tests, `standard-checks` green. Manual mode.

## Done when
The four denominators and the wealth path are in `export/r1.csv.gz` (or a new `r1-denominators.csv.gz` if the old file would change shape), the old columns reproduce to the digit, and the report section answers the question.

## Out of scope
Any model change; other arms; the 30-phase run (461c).

## Guru reply to S1 (2026-12-21)
Option 1 (split the death part in the walk) stands. Two additions. (1) Confirm from `kernel.py` what `tax_death` and `tax_death_C` assess: the author's rule is that death is not a taxable event, so these must be the final stub period's tax on the change in net worth up to the death date (priced at the death price), never a deemed disposal of the capital. If they are anything else, stop and report. Report the three parts apart in every table: the settlement of the liens (`death_B`, `death_D`), the final-period assessment (`tax_death`, `tax_death_C`), and the heir's tax (`tax_heir`, the heir's, reported apart). (2) One line is one dynasty with about one death in years 1 to 30 and two or three in years 31 to 100, so a lifetime is the span between deaths; where fewer than one complete lifetime falls in the window, report the lifetime ratio missing. Go on with the `r1dry` dispatch; stop for the guru after it, as planned.
