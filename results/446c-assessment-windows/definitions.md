# 446c S1: assessment windows, definitions and predictions (read only; nothing run)

Sources read: VAL §3.1, §3.2, §8 and the RATES exclusion (`papers/legacy/5_Valuing_Wealth.md`); VAL.A variable table and §E route tables, limitations note (`5a`); `5b` (windows appear only as a proxy); the OpenAI note OA-20261218-10; `model/model_v3/core/burden.py`, `core/revenue.py`, `core/waterfall.py`; `model-specs/comparator.md`, `limitations.md`, `assumptions-ledger.md`; the 440c and fund-rules reports (`results/440c-route-split`, `results/436c-fund-rules`).

## 1. The settlement equations the papers give, and where they are silent

**What is stated** (quoted or close to it):

| Item | Text | Source |
|---|---|---|
| Windows | n in {1, 2, 3, 5, 7}; one election for the whole portfolio, fixed for an election period; a change only at a cycle end after a minimum holding period | VAL §3.2; VAL.A variable table (line 126) |
| Settlement | "Formal assessment occurs at the end of the taxpayer's selected assessment window: the delta is calculated, the tax liability or refund is determined, and settlement occurs according to the rules of the applicable route." | VAL §3.1 |
| Equivalence | "So long as the assessment window premium compensates the state for timing, the total economic outcome is equivalent to annual formal assessment." | VAL §3.1 |
| Delta base | "The change in net worth across the assessment window, or the rolling average of that change. Positive deltas generate tax liabilities. Negative deltas generate refund entitlements." | VAL glossary |
| Premium | Two parts: a deferral charge (time value of delayed settlement, "accrues from the date each liability falls due") and a flexibility levy (the state's share of the valuation-cost saving; "scales with window length"). "The premium is symmetric: where delayed assessment produces a refund rather than a liability, the taxpayer receives an equivalent upward adjustment." | VAL §8 and glossary |
| Variables | r: "a government borrowing benchmark rate applied to unpaid tax liabilities under windows n > 1"; phi(n): flexibility levy rate, phi(1) = 0, increasing in n | VAL.A table (lines 127 to 128) |
| Routes | A and B: deferral charge accrues on any unpaid balance from the assessment date, flexibility levy at window end. C: flexibility levy; the deferral charge "does not arise in the same way" because it settles in kind. D: not applicable; the effective window is the holding period | VAL.A §E |
| Calibration | A Governing Council parameter "once Phase One election data exists"; "excluded from the RATES reference revenue model entirely; the mechanism functions without it"; "should remain modest" | VAL §8; RATES; VAL.A §C.2 pointer |
| Not modelled | "The assessment window premium, flexibility levy, deferral charge, and rolling average smoothing are not modelled; the simulation assumes annual formal assessment throughout." | VAL.A limitations (line 525) |

**Where they are silent** (each is a choice the study must make explicit):

1. **No formula for either premium part.** The base of the flexibility levy (the net delta, the gross liability, the assessed value, the tax) and its form (a rate per year of window, per assessment, or once) are not given. phi(n) has no functional form beyond phi(1) = 0 and increasing.
2. **The deferral charge's base and direction.** "Unpaid balance" is stated for liabilities. For a refund the text gives only "an equivalent upward adjustment". Whether that adjustment is at the same r, and whether it accrues from the date each refund falls due (each year inside the window) or from the window start, is not stated.
3. **"Delta base" has two readings** ("the change across the window, or the rolling average of that change"). The study takes the first; the rolling average is a separate smoothing that is not in scope.
4. **How the rate schedule meets the window.** The papers do not say whether the schedule is read on wealth at the window's end, its start, or each year. The 5a limitation says equivalence to annual assessment is conditional on the premium, and the OA note adds that it is not proved under progressive schedules and volatile paths.
5. **The window's effect on the taxpayer's own balance sheet** (the tax is not paid, so wealth stays higher inside the window) is not stated.
6. **Route C's in-kind settlement and the election mechanics** (start dates, cohort sizes, switching) are not specified, so a staggered population is a modelling choice, not a paper rule.
7. **Which route's lines the window governs.** Route D is excluded in the text; the model's route split sets how much of the base is that.

## 2. Where a window enters the model

- The household arm walks every line (class mix and route) each year through `kernel.step_year`, which yields the year's payment `pt` per line (positive tax, negative refund). `core/revenue.py` (lines about 340 to 360) then sorts it: `tax` is `pt` above zero, `refund` is `pt` below zero, both summed over lines and phases into (T, P) series.
- Those two series are exactly what the fund sees: `waterfall_fund(wdt + lev - run['refund'], -run['refund'], ...)` takes gross receipts and gross refunds (revenue.py around line 525), refunds first (`S`, then `L`; the unpaid part is carried and is a fund failure), then receipts, running cost, and replacement of cut taxes (`unmet` is the breach).
- A window therefore enters at the sort: per line, in place of the year's `pt`, the cash is zero inside the window and at the window's end is the settlement. The year's accrual per line is still computed by the kernel.
- Two readings of the settlement, which the brief's tests tell apart:
  - **Timing overlay (O1).** The window settles the sum of the line's yearly `pt` over the window at its end. By construction the total equals annual assessment (up to the premium), so it is the equivalence claim and tests the liquidity question.
  - **Window delta base (O2).** The window taxes the sum of the line's yearly deltas with the schedule read once, at the window's end wealth. On a flat schedule this equals O1. On a progressive schedule it differs, and it also changes what is a refund (a line that loses in one year and gains in another pays no refund). The brief's last test asks for this.
- **Proposal:** build O2 on the O1 machinery (the same per-line yearly delta, `line_flows` already returns it as `delta`), with a labelled switch `window_base` = `overlay` (O1) or `delta` (O2, the paper's reading), default off with the lever. The household wealth path inside a window keeps the kernel's year (tax is still booked each year in the wealth path); the cash and the fund see the window. This is a labelled approximation: it leaves the taxpayer's balance sheet unaffected by deferral, and it is silent point 5 above. I will report its size from the S2 equivalence check, and I do not know it yet.
- **Where the lever sits:** the sort in `core/revenue.py` (two series), fed to the existing waterfall, with the premium paid as a labelled receipt (and refund adjustment) in the same series. It needs per-line state (a running window sum and the window clock), so it is a new small module, not an edit of the kernel. The `kernel.py` file is not touched.

## 3. Arms

| Arm | Windows | Election |
|---|---|---|
| A0 | every line annual (n = 1) | today; the control, byte for byte |
| A1 | one length for everyone: n = 2, 3, 5, 7 | synchronised (all windows end together) |
| A2 | mix of lengths, three mixes: even over {1, 2, 3, 5, 7}; short-heavy (60% n = 1); long-heavy (60% n = 7) | each mix run synchronised (all start in year 1) and staggered (each window's cohorts spread evenly over the window's phases) |
| A3 | adverse selection, a labelled switch (not a behavioural model) | lines whose past yearly delta is volatile choose long windows: the longer-window share is loaded onto the most volatile quartile of lines at the same population mix as A2's even mix |

Route D is excluded in every arm (annual reporting; its realisation settlement is untouched). The election is per line group, not per asset class: the model's lines are households, and a household has one window (VAL §3.2), so a line's window applies to all its non-D classes. The window starts in year 1 for the synchronised arms; no switching during the run (the election period is the run).

## 4. The premium

The premium is not calibrated. It is a labelled switch with a range and no default:

- **Deferral charge** at a safe return of 0, 1 and 2% real a year (the user's grid), applied symmetrically: on a deferred liability it is a receipt for the state, on a deferred refund an extra refund, accruing on the running unpaid net balance of the line from the first year of the window (silent point 2: this is a choice).
- **Flexibility levy:** phi(n) = phi1 x (n - 1) per cent of the window's gross settled tax, phi1 in {0, 0.25, 0.5} per cent. The levy is paid by the taxpayer only on a positive settlement (silent point 1; a refund window pays no levy).
- Two notes the brief asks for:
  - The deferral rate is compared with the **fund's** return (4.74, 3.5 beside it), not only with the safe rate. If the state is charged at the fund's return, a deferred receipt costs the fund its return and the deferral charge at 0 to 2% does not repay it. The PV diagnostic measures this directly, so the premium range is read against the fund return, not chosen to make windows pay.
  - No premium setting is recommended; the result is how far the premium would have to go to make the windows cost the fund nothing, per length.

## 5. Measures (all per situation, pace and seed; a and b never pooled)

(a) cash refunds due by year; (b) the accrued but unpaid refund liability by year (the sum over lines of net window balances below zero); (c) tax receipts delayed (the window balances above zero); (d) the reserve the fund needs (the identity as `results/436c-fund-rules` reads it, from the fund's own `S*` and `L*`; I have not re-derived the 436c statement of it, and S2 starts by checking it); (e) breach and its duration (breach is unmet replacement above 0.01% of GDP in some year; reported by year 100 beside any year, as in 435c); (f) premium income and the refund adjustment; (g) election composition (shares by length, and the A3 loading).

**The separating diagnostic** (every table): the present value, at the safe rate (0, 1, 2%), of the fund's receipts less refunds to year 300 and to year 100, against the annual arm's (A0), with the difference as a share of the annual PV. A fall in the annual refund cash that is matched by a delayed receipt shows as no difference in PV; a breach that only moves past the horizon shows as the same PV gap at year 300 and a different one at year 100. The tables also carry the in-flight balance at the horizon (the unsettled net window balances), so a year-300 reading is not read as a saving.

## 6. Stresses

The named correlated adverse paths, each run on its own, as in the register: A1 (wealth growth zero in years 30 to 49), A2 (a 30% fall in year 40), A3 (growth 0.5% in years 20 to 59), A4 (20% falls in years 30 and 60), and the stalls ng5, ng10, ng20 (GDP growth zero for 10 years from year 5, 10, 20). The windows are tested on normal paths first, then on the stresses. The crash timing against the window ends matters for the synchronised arms, so a stress cell is run both at the window phase of the crash and at the worst phase shift; the stagger arm has no such dependence.

## 7. Cell grid and cost

- **Normal paths:** situations a and b; paces 10, 34, 70 (as 440c); proactive council at lag 1, lien default, tranche levy N1, fund return 4.74 with 3.5 beside it; three seeds, 1,000 paths. Arms: A0, A1 x 4, A2 x 6 (3 mixes x sync/stagger), A3 x 1 = 12. Premium: no premium and the deferral at 0, 1, 2% with phi1 at 0, 0.25 and 0.5 on A1 (n = 5) and the A2 even mix only; the other arms run at deferral 1%, phi1 0.25.
- **Count:** about 2 x 3 x (12 + 2 x 8 extra premium points) x 3 seeds, near 500 cell runs; at about 14 s a cell on 4 workers (the 435c measure) that is about 2 hours, inside the 350-minute limit.
- **Stresses:** 7 stresses x 2 situations x 3 paces x 7 arms (A0, A1 n = 3 and 7, A2 even sync and stagger, A3, A1 n = 5) x 3 seeds, near 900 cell runs, about 3.5 hours: a separate job, so each stays inside the limit.
- **Dry run first** (`[dry]`: the smallest cell per arm, plus an equivalence unit), then `[run]` for the normal paths, then the stresses as the second workflow input.

## 8. Predictions (written before any run; I score them in S4)

Stated for the proactive council, the tranche levy and the fund at 4.74. Magnitudes are guesses from first principles and the earlier reports, not model results.

1. **Equivalence.** At A1 with a flat schedule the windows change timing only: the PV difference at year 300 against A0 is below 0.5% of the annual PV, at every safe rate, **when the deferral charge equals the safe rate used to discount**. It is not zero because of the horizon cut-off (the in-flight balance), and it is larger for n = 7 than n = 2.
2. **Refund cash falls, less than the netting arithmetic suggests.** On normal paths most years' refunds are the draw of a down year; a window nets them against up years. Predicted: refunds due in cash fall by 30 to 70% at n = 3 to 5 against A0 (a larger share in b, where the base is wealthier and more volatile; I have no model figure), and the accrued unpaid liability (b) is smaller than that fall suggests because the netted amount is a real reduction, not a delay.
3. **Receipts are delayed and the fund pays for it.** The deferral of receipts is about (n - 1) / 2 years on average for a staggered mix. If the deferral charge is the safe rate (0 to 2%) and the fund returns 4.74, the fund loses (4.74 - r) x receipts x delay: about 0.3% of GDP a year at n = 5 in years 1 to 30 (a: receipts near 4 to 5% of GDP) and about 1% of GDP a year in years 101 to 300, an order-of-magnitude figure. The loss falls to zero only when the charge reaches the fund return.
4. **Synchronised windows hurt the early fund.** With all windows starting in year 1 there is no settlement until year n, so the first n years have no receipts: the replacement of cut taxes (which draws on receipts, then `L`) is short and breach rises at long n. Predicted: breach by year 100 rises with n for synchronised arms (A1 n = 5 and 7, a few points; the 440c base is at most 0.1% by year 100) and not for the staggered arms. Staggered mixes are close to A0 in breach.
5. **The reserve.** The staggered mix needs about the same reserve as A0 (the identity within 10%); the synchronised arms need more at the window ends in a stress than a normal path suggests, because the settled net refund of a crash at a window end is larger than a year's refund. On the stresses the peak annual refund at a window end is larger in A1 than in A0 for crashes that land late in a window, and smaller for crashes that land early (the crash is netted against the gains before it).
6. **Stalls.** The stalls (zero growth) produce no refunds in either arm; the windows delay receipts without a refund benefit, so they cost the fund and help nothing (predicted: the worst window result, mostly via prediction 3).
7. **Adverse selection (A3)** worsens the fund against the even mix: the long-window loading on the most volatile lines moves refunds, not receipts, but the volatile lines also owe the largest positive deltas in good years, so the net effect is small. Predicted: the A3 change from the even mix is within 5% of its refund series and does not change the sign of any A2 result.
8. **Progressive schedule (O2 against O1).** Netting across the window changes the settled tax by under 5% of the window's tax on normal paths and more on stresses; the sign is that O2 settles less tax than O1 on volatile paths (a netted gain-and-loss pair crosses fewer brackets).
9. **The headline.** Windows help liquidity (cash refunds due) more than solvency: after the PV diagnostic, the reserve the fund needs falls by little (under 10%) for the staggered mixes at a premium at the safe rate, and rises for the synchronised arms.

## 9. What S1 does not do, and the questions for the guru

No run, no model change, no register or ledger row. S2 builds the lever.

1. **O1 or O2.** Is the lever the paper's reading (O2: tax on the window's net delta, schedule read at the window end), built on the O1 timing overlay, with `window_base` as a labelled switch, as proposed in section 2?
2. **Household wealth inside a window.** Confirm the labelled approximation (the kernel keeps taxing the wealth path each year; only the cash and the fund see the window), or ask for the deferral to feed back into the household's balance sheet (a larger change, in the kernel's year).
3. **The flexibility levy's base and the deferral charge's refund side** (silent points 1 and 2): the section 4 choices, or others.
4. **The stress phase shift:** run each stress at the crash's own phase and at the worst phase, as proposed, or at the own phase only.
5. **Normal paths and stresses as two jobs** (about 2 and 3.5 hours), or a thinner stress grid in one job.
