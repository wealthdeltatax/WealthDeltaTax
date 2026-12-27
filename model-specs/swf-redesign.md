# The redesigned sovereign wealth fund: specification

Brief 188g, ruled by the author on 2026-11-30; **revised 2026-11-30 (evening) after the author's discussion with the second guru** (transcript in `project/inbox/from-openai/` notes 03, 04 and the author's answers recorded in `project/decisions.md`): L backstops S, the failure events are split, the cut is planned and drawn from L, L is sized by what it protects, cuts wait for a fill period. No model change by this document. Briefs 213c (waterfall and events), 214c (household refunds), 208c (replacement, rewritten), 215c (switch-conditional output ids), 216c (runner wiring) and 217c (screening sweep) implement it, each behind switches that are off by default. Evidence: `research/notes/` (OA-20261127-01 to 03, OA-20261129-01, 02, 07, 09, OA-20261130-03 to 06, 08, 174r, 206r, 210r). Web figures in the OpenAI notes are unverified unless marked; the FDIC and Botswana figures were spot-checked on 2026-11-27 (`project/decisions.md`).

Labels. **Rule**: the author has ruled. **Proposed**: the guru's default, the author may overrule. **Grid**: tested, not chosen. Each choice names its precedent or says none exists.

## 1. The redesign in one paragraph
The fund is first a refund guarantee and only second a tax-replacement stabiliser (author, 2026-11-30). Short reserve S: refunds only, never diverted. Long reserve L: the second line; it backs S when S is empty and it absorbs the cost of tax cuts already made. Each year the fund pays refunds first (S, then L), receives revenue, pays operating costs, restores S (from L if revenue falls short), replaces the revenue of taxes already cut (from L if needed), refills L, then makes the planned cut and any extra cut. Cuts wait for a fill period, are planned at a fixed share of the original tax a year, and pause while L is below a threshold. The headline outcome is replacement time. Two failures are kept apart: a **fund failure** (a refund or operating cost left unpaid after S and L) and a **political failure** (tax already cut is not replaced because L is empty). The fund is not meant to fail by running down; it fails by taking longer to replace taxes. Everything else is a recorded warning or event (Rule, 2026-11-25, 2026-11-29 and 2026-11-30).

## 2. A, the reserve unit
A is a pound amount, real, per year. The targets are S* = s A and L* = l A; the cap is C = (s + l) A. A is arbitrary in pounds; the policy lever is the multiple.

| Option | A_t is | Status | Evidence |
|---|---|---|---|
| A1 | the positive part of this year's net receipts (M1a) | Grid | Author's preference: tie A to receipts. |
| A2 | the mean of A1 over the last w years, w in {3, 5, 10} | Proposed, w = 5; the only option that works in 207c (legacy arm, one schedule: breaches in 1, 129 and 180 of 200 paths for A2, A1 and A3) | Alaska averages market value over five of the six preceding years for its draw (an averaging precedent, not for a reserve unit). |
| A3 | the mean annual refund over the last w years | Grid | What `metrics.md` P1 says. The `fund()` code uses A1-style positive net receipts (decisions, 2026-11-25): code and text disagree; 207c reads the code first and reports before building. |

Why not A1 alone: receipts fall as a share of GDP (M1a 10.1 to 7.06 over 100 years at `median_mid`), and refunds rise when wealth falls, so the cap shrinks when the fund is most needed. A2 damps this. Section 5 adds a cap ratchet as a second test.

What the evidence says about the author's view that A follows receipts (205r, unverified): Norway's net wealth tax receipts had sd 0.025 to 0.026 points of mainland GDP (sample SD of four annual changes, 2016 to 2020: descriptive only; 210r) against 0.105 to 0.360 for VAT, social contributions and income tax; France's ISF sd 0.022 (2006 to 2017), yet receipts fell 14.3% in 2009 against a 4.1% fall in taxable wealth; OECD buoyancy: corporate tax 2.1 to 2.5, VAT 1.1, income tax 1.0, property 0.8 to 1.0, social contributions 0.9. The WDT taxes the annual change in a stock, so its net receipts should be more volatile than these stock taxes: their evidence is a lower bound. A no-code study of M1a across paths and years can size w; not briefed (the author asks).

## 3. Short reserve and the failure events
S is paid out only as refunds. Refund timing correlates with downturns: Canada's corporate loss carry-back refunds reached $6.8bn in 2008, 14.2% of that year's corporate income tax (205r, unverified).

| Sizing | S* is | Status | Analogue (no tax-refund precedent exists) |
|---|---|---|---|
| (a) multiple of A | s A, s in {0.5, 1, 3, 6}; s = 3 is the Rule (2026-11-25: 3 times A today) | Rule central | OASDI reserve 151% of next-year cost at end-2025; the CPP ratio (9.7 to 10.4 times next-year expenditure) is a funding ratio, not a buffer, and is not used. |
| (b) multiple of a stress-year refund | s_b times the largest annual refund in the last 10 years, s_b in {1, 1.5, 2} | Grid; weakest in 207c: at s_b = 1.5, 164 of 200 legacy paths breach (cause not investigated; a hypothesis is that early years have no refund, so the target is near zero) | US unemployment insurance: adequacy standard of 1.5 times a historically high benefit-cost ratio (GAO 1988, old). |
| (c) months of outflow | m months of annual refunds, m in {3, 6, 12} | Grid, equal to (a) with s = m/12 | Botswana: six months of import cover for the liquid tranche; the excess goes to the Pula Fund. |

Months of outflow is option (a) rescaled, so it needs no code of its own; s = 0.5 is the Botswana reading.

- Rule (author, 2026-11-30): S is for refunds only; this is written into the accounting identities, code comments and reports. Refunds are paid gross and first in the year, before that year's tax arrives: S has to hold the year's refunds, not refunds net of tax. The existing code nets them within the year; that was optimistic about cash and is labelled so until 213c replaces it. S is restored to target before L is refilled and before any cut; if revenue falls short, L tops S up, so S is always at target while L lasts. Cuts are not paused on S (L refills S), only on L.
- Proposed precedent: FDIC publishes a restoration mechanism (the ratio fell below the 1.35% minimum as of 30 June 2020; a plan with eight years, to 30 September 2028; the 2022 rule raised initial base rates by 2 basis points; 210r).
- The papers: RATES.A A.4 already counts a short reserve breach covered by the long reserve as a success (the long reserve fills, and the short reserve never breaches zero or the long reserve covers the deficit in full). The 2026-11-25 ruling that a breach is a hard failure is withdrawn: the specification had departed from the paper without a check. Open for the writing role, not the model: GOV's protected clause 4 says the fund's sole capitalisation purpose is pre-funding refunds, and RATES sizes L at three years of government expenditure; both differ from L here (second line for S, stabiliser sized by replaced revenue).

Events, recorded per path with the year and the amount of each (the measures are exploratory and may change; the events let any new measure be computed without rerunning):

| Event | Treatment |
|---|---|
| S below target after the year's restoration | warning (serious: L has run out) |
| Refunds exceed S, L pays | dated flag; amount recorded as the L backstop draw |
| L tops S up for the target | amount recorded |
| L below the pause threshold at year end | new cuts pause |
| L below its target | warning to the council |
| Refund unpaid after S and L, or (`fund_cost: own`, the default) operating cost unpaid after cash and L | **fund failure**; refunds carried and paid first |
| Operating cost the fund cannot meet after the grant, cash and L (`fund_cost: government`, 304c) | **government claim** (`gov_claim`): a transfer from government to the fund, recorded; not a fund failure |
| Committed replacement not met after L is exhausted | **political failure**; size and years recorded; not fund debt |

Fund units and the council adjusting A are not modelled: refunds are paid in cash, and S is not shrunk for unit take-up (units are claims on fund assets and would have to be netted out of S and L; deferred, notes 05, 06 and 08). Operating costs are a setting `o`. Rule (author, 2026-12-01, on the 218r evidence): `o` is all recurring running costs, investment managers' fees included, as a share of fund assets a year: 20 basis points, tested from 5 to 55. The three figures are guesses anchored on comparator funds (`archive/project/inbox/from-openai/OA-20261130-09-operating-cost.md`). In the code (219c) the cost is charged on S plus L at the start of the year, after revaluation and before refunds (the guru's placement, Proposed); it is paid from cash, then L, and any unpaid part is a fund failure that is carried. The code default is zero until 216c passes the register value.

## 4. Long reserve, its target and the pause level
Rule (author, 2026-11-30): L is the second-line backstop for refunds and the buffer that lets the planned cut go ahead when revenue is short. L is sized by what it protects; L sizing is a variable under test.

L* = max(3 A, n (D_t + Delta_t)): D_t the revenue already replaced a year (sum over taxes of phi_k b_k(t), section 6), Delta_t the cost of the next planned step; n in {1, 2, 3, 5} years of that revenue. Plain 3 A (the 2026-11-25 Rule, l = 3) is the comparator, equal to n = 0. 3 A is the floor because nothing is replaced at the start; each cut raises the target by n times its yearly cost. At full replacement of the nine taxes (31.5% of GDP, 2025-26) n = 3 is about 94% of GDP; the author accepted the rule as the first to test.

Pause (Rule, author 2026-11-30): when L is below a fraction p of L* at year end, new cuts pause until it rises above p; existing cuts continue and may still drain L. p in {0.5, 0.75, 0.9, 1.0} (Proposed 0.75); one threshold, no separate resume level and no maximum pause. The test is on L at year end (a smoothed Lbar over q years stays available: q in {1, 3}, Proposed 1). Chile's lesson (OA-20261127-03), that emergency flexibility needs an explicit route back, is met by the single threshold.

Fill period (the author's "phase 1", renamed: the papers use Phase One for a political stage and section 6 uses phase one for the first six taxes): no cut until S and L have both reached 100% of target, once; falling below p afterwards does not restart it. The first cut may be made in the year both fill. Report when each reserve first fills, the spread over paths and the share that never fill; a long fill period delays replacement without any failure.

### 4a. Bounding L* (349c)
340c found L* bounded by n (D + Delta) until about year 250 and then, through the l A part, 15 to 160 times GDP at year 300, because A (the receipts' mean) inherits the arm's base growth. The lever `l_bound` (default `off`: today's L*, byte for byte) bounds only that part: `a3` takes it as l x A3 (the mean annual refund over the last w years, the refunds S is for), a number g takes it as at most g x GDP (g a multiple of GDP: 1 is 100 percent). L* = max(bounded l A, n (D + Delta)); n (D + Delta) is never bounded, so the replacement's own need is always funded. S* is unchanged by the lever: S is sized by the rows `I-D8d` (A1, A2, A3) and `I-D8g` (s_b times the largest refund of ten years). Needs the waterfall fund and, for g, GDP (the runner passes it). Study: `results/349c-fund-calibration/`.

## 5. Cap and excess release
Cap: S + L <= C = S* + L* ((s + l) A with the plain L target) at the end of every year, after release. Rule (2026-11-25; for the modelled case E1 of section 6, 2026-11-30): the fund holds S plus L and no more; all revenue above L cuts further taxes. With the other extra-cut cases (E0, E2, E3) unspent surplus stays in L above target and the cap does not bind; it is reported as L above target. At the central s = l = 3 the capped stock is 6 A. The 2026-11-25 decision gave about 23 to 31% of GDP at `median_mid` without naming a year; 207c measured 41, 31, 23 and 16.5% at years 10, 25, 50 and 100 on the legacy arm (one fixed schedule), so the band holds only from about year 25 to year 50.

Release: after the year's steps 1 to 6 (section 6), the excess X_t = max(0, S + L - C) is the surplus available for the extra cut. The released fraction is all of it in case E1 (author, 2026-11-30: for modelling, all revenue above L cuts taxes); a fixed pre-announced percentage rule is a later variant, E2 and E3 being its prudent forms.

Precedent: make no novelty claim for the cap or the release. Among the seven funds surveyed (a convenience set, not a systematic survey; 185r, 210r) we found no rule that automatically moves an existing stock above a maximum out of the fund; the nearest are Botswana (residual allocation above a liquidity floor) and the FDIC (2% designated ratio, 1.35% statutory minimum, dividends above 1.5%, no upper cap). Rules that redirect new deposits once a cap is reached exist in US state rainy-day funds (some send the excess to tax relief), Ghana and Chile's Pension Reserve Fund: cite these as precedents for the destination, not as a gap.

Procyclicality. When A falls, C falls, the stock above it is released, and extra cuts are funded in a weak year. Two tests: the window w of A2, and a cap ratchet C_t = max(C_{t-1}(1 - delta), (s + l) A_t) with delta in {1 (no ratchet), 0.05} (Grid).

Not specified: a window n over which released cash is used (n here is the L multiple of section 4).

## 6. Replacement rule
Taxes. Phase one, the six double-counting taxes: corporation tax, council tax, business rates, capital gains tax, inheritance tax, stamp duties (two receipt lines summed). Phase two: income tax, NI, VAT (Rule). b_k(t) is the base receipts of tax k, % of GDP (section 8). phi_k in [0, 1] is the share of tax k already replaced; the forgone receipts are D_t = sum_k phi_k b_k(t) (M1d, M1e) and equals D_t below.

The author's rule (2026-11-29, restated 2026-11-30): cut x% a year; pause if L falls below a threshold; resume when it recovers. The planned cut goes ahead while not paused and is drawn from L if the year's revenue is short; the council may add an extra cut from surplus. It is not bounded by the cash of the year (this replaces the cash bound of 2026-11-30 morning, `Delta_max = max(0, X - D)`: with L as the buffer the planned cut needs no release).

Step (Rule, author 2026-11-30: a fixed percentage of the original). Wanted step for tax k, with council multiplier m_k (default 1): phi_k += m_k x, capped at 1. Tax k is fully replaced in 1/(m_k x) years if never held back; 50% takes 0.5/(m_k x) years. A step as a share of the remaining tax is not modelled (it never reaches zero); it would be a later labelled alternative only if the author asks.

x grid (Grid): 1, 2, 5, 10% of the original a year (100, 50, 20, 10 years). The author's figures for x are guesses and carry no weight: the grid, not the example, sets the range. Precedent (204r): staged cuts are fixed percentage-point steps on a legislated schedule (Ireland corporation tax 32 to 12.5% in five annual steps; UK 30 to 19% over nine years; Canada GST 7 to 5% in two; UK employee NIC 12 to 8% in 2024). As a share of the remaining rate a step ran from 0.8% to 22%, UK corporation tax mostly 4 to 9%. The author's example, income tax halved over 50 years, is 1% of the original a year, or about 1.4% of the remaining tax, below every precedent step as a share of the remaining rate; the author calls it a guess.

The year, in order (Rule 2026-11-30; step 5 before 6 is the guru's placement, Proposed). Gross figures; refunds are paid before the year's tax arrives.
1. Pay refunds due: from S, then L; any remainder is unpaid (fund failure), carried and paid first.
2. Receive tax, levy and fund income.
3. Pay operating costs `o`. `fund_cost: own` (default): cash, then L; unpaid is a fund failure, carried. `fund_cost: government` (304c, author 2026-12-07): government grants the share `gov_cost_share` of the year's cost for the first `gov_cost_years` years and `gov_cost_floor` after (a step; 0 after by default); the fund pays the rest from cash, then L; what they cannot meet is claimed from government's receipts that year (`gov_claim`), so no cost is unpaid. `gov_cooperates: false` makes the grant 0 and the claim everything cash and L cannot meet. The grant and the claim are recorded beside the cost paid (`cost_due = gov_grant + gov_claim + cost_paid`); they are not netted from M1.
4. Restore S to S*, from L if revenue falls short.
5. Replace the revenue of taxes already cut, D_t = sum_k phi_k b_k(t): from the residual, then L; what L cannot cover is a political failure.
6. Refill L to L*.
7. Cut more, if started and not paused: the planned step (phi_k += m_k x for the eligible taxes), its yearly cost added to the next year's D, drawn from L when the residual is short; plus the extra cut of the case below.

Extra cut. The surplus X_t (section 5) is turned into a permanent extra step by pro rata share of the eligible bases: Delta_phi = X_t / sum_k b_k(t). Cases (Grid, compared with rules and measures held fixed between comparisons): E0 none; E1 all of X_t (the author's modelling rule of 2026-11-30; shown as a limit case and not central: author, 2026-12-01. No case is central until the sweep, 217c); E2 the five-year trailing mean of X_t; E3 X_t only if L would still meet its new target after the cut. Unspent surplus stays in L. A permanent cut funded by a one-off surplus is paid for later by L; the cost shows in the pauses and in the political failure events. It is measured, not forbidden.
Coverage floor (313c, lever `promise_cover` c, default 0 = off, nothing built; `model-specs/promise-floor.md`). Step 7's planned step, and the extra step with it, is made only if S + L after the step is paid is at least c x Lambda_t, the refund owed if every payer line fell by `promise_fall` (0.30) at the start of year t (`kernel.refund_claim`); a failing step waits, as a paused year (`PAUSED`), and is not cut.

Start, pause and resume: sections 4 (the fill period, the threshold p). Precedent: schedules are suspended under stress (Estonia 2009, Kansas 2015 to 2017, Australia 2014; 204r also lists a Sweden half-step); the nearest automatic trigger is North Carolina (a 0.50-point step when General Fund revenue passes a threshold, floor 2.49%). No precedent gives the threshold values: they are tested, not sourced.

Order and control (204r). No general order rule exists (not smallest or least popular first), and no case where taxpayers chose the order among several taxes; Alaska's dividend gives a constituency, not an order. A council of WDT taxpayers choosing the order is novel: state it as such. The model has no council agent; the council is a fixed input, the vector m_k and the phase rule:

| Council option | m_k and phases | Status |
|---|---|---|
| Equal percentage | m_k = 1 for the eligible taxes | Proposed |
| Author's example | m = 1 for the six; m = 0.1 for income tax, 0.1 or 0 for NI and VAT (author to give); phase two opens when the six are replaced | Rule (example) |
| Smallest first | one tax at a time, ascending by receipts: the current M1e trigger as a comparator | Grid |
| Simultaneous | all nine eligible from the start | Grid |

Order within the six (276c; levers `retirement_order`, `retirement_pace`). Default `parallel`: every eligible tax steps at once by m_k x of its own original receipts (the table's equal percentage). Option `ascending`: the six one at a time, smallest base receipts first; phase two stays parallel. Pace `pounds` (the lever's value): the planned and extra cuts are the parallel rule's pounds, handed over in the order, so D is unchanged and the order matters only to which tax goes when. Pace `share`: only the current tax steps, by x of its own original receipts, so the six take about six times as long at the same x (266c's `S-asc`; its comparison with `parallel` is confounded by the phase-two pace). The M1e trigger used without the rule is smallest first whatever the lever says.

Phase two opens when Phi_six >= theta, theta = 1.0 (Proposed; 0.9 as a Grid alternative). Phi_G(t) = sum_{k in G} phi_k b_k(0) / sum_{k in G} b_k(0), weighted by base-year receipts.

The four separable design variables, as the model sets them: the source of each cut (the planned step from L and revenue, the extra step from the surplus by case); the formula that authorises a step (the fill period and the pause level); the authority that picks the next tax (the council vector and phase rule); the route for pausing or reversing (p). Reversal (re-imposing a tax) is not modelled; it appears as the political failure events. Governance of the escape clause (who declares a pause, publication, duration, return procedure; whether the release is automatic or suspendable by a budget vote) is for the RATES paper, not the model. Evidence: Alberta's fund had inflows stopped and income diverted; Chile's rule was revised and suspended in 2010; Alaska's principal is constitutionally protected, its earnings reserve is not.

## 7. The author's example as a test case
The author's numbers are illustrative guesses (2026-11-30): the example tests that the council inputs can express a staged path, not what the path should be, and no figure in it is a target. Six taxes replaced over 10 years (x = 10%), then income tax halved over 50 years (m = 0.1, so 1% a year, 50 steps). Arithmetic check: the seven receipt lines of the six total 8.11% of GDP at 2025-26 (`metrics.md` M1e), so 10% of the original is a cut of 0.81 points of GDP a year for ten years, against net receipts M1a that start near 10 points and fall toward 7 (`median_mid`, decisions 2026-11-25). Under the new rule the planned cut is drawn from L, so the example may produce pauses and political failure events. 208c reproduces the shape with the council inputs and reports the replacement time it actually gets.

## 8. Retired-tax switch (209c)
Default (Rule, 2026-11-26): every retired tax stays at a fixed share of GDP, b_k(t) = b_k(0) GDP_t / GDP_0. Switch, per tax: b_k(t) = b_k(0) (GDP_t / GDP_0) (w_t / w_0)^eta_k, where w = household wealth over GDP on the same path. eta_k = 0 is the default.

From 206r no single rule fits the nine taxes: eight moved by more than 0.15 points of GDP between 1978-81 and 2018-21; the six together moved from 5.60 to 6.85 and income tax, NI and VAT together from 17.79 to 20.96% of GDP.

| Group | Taxes | eta grid | Status |
|---|---|---|---|
| Co-move with a wealth measure (sign only) | capital gains tax, inheritance tax, stamp duties, income tax, NI | {0, 0.5, 1} | Grid |
| Neither | corporation tax, business rates, council tax, VAT | 0 only | Proposed: fixed GDP share |

The evidence is about sign, not size: 14 of 81 tests were significant, about 4 expected by chance, n = 21, a 24-year wealth series. So the eta grid is a judgement range. Nominal GDP growth alone explains the four "neither" taxes' moves, so they are not clean wealth evidence. OECD buoyancies (section 2) are elasticities to GDP, not to wealth, and are not used for eta. Level check: 174r puts the six at 6.8% of GDP in 2018-21 and `metrics.md` puts seven lines at 8.11% in 2025-26; 209c uses the M1e level as the base and the 174r and 206r bands only as changes.

## 9. Outcomes
New ids and names are for 215c to assign in `outputs.yml`; these are the definitions. The grid is run in stages (217c); a measure is added only with its reason written beside it, the 75% figure is always reported beside any new measure, and the rules and the measures are not changed in the same comparison. The measures are fixed before the first official run.
- **Replacement time** T_G(q): first year with Phi_G >= q, for q in {0.5, 0.9, 1.0} and G in {the six, all nine, each tax}. Per path; median, P10, P90 over paths and the share of paths that do not reach q by year 100 (a stated marker). P5 (retirement year) is T(1.0) for each tax. The headline.
- **Fill period**: the year S first reaches target, the year L first reaches target and the year both have (cuts may start), each with the spread over paths and the share that never fill.
- **Fund failure share**: the share of paths with no refund or operating cost left unpaid (under `fund_cost: government` the cost is never unpaid, so it is refunds only; the study of 304c gives both definitions side by side, and the reliance on government: support as a share of the running cost and of the year's net WDT take, by decade, and the years of any claim). The 75% closure test applies here (the author, 2026-11-30). Reported beside it: paths with an S-empty year, the L backstop draw, the size and year of any unpaid amount.
- **Political failure share**: the share of paths with P3 = 0, that is no committed replacement left unmet after L is exhausted. This is F1 under its confirmed thresholds (section 11). The size and years of the shortfall are recorded; it is not fund debt.
- **Pause**: paused years per path and the longest pause; L below target; S below target years.
- **Waterfall record** per path and year (for reports, not necessarily a manifest output): refunds due and paid, S and L closing and target, L draws for refunds, for S restoration and for replacement, operating costs paid, surplus and release, the extra cut.
- **Fund**: the cap invariant for case E1 (zero violations), P7a and P7b, the release as % of GDP, P6 bounded by the cap in E1.

## 10. Realism check (report only, not a gate)
A stylised path must stay inside the historical bands (174r, 206r): typical year-to-year movement of 0.3 to 0.4 points of GDP for the six together and for income tax; trough-to-peak up to about 2.7 points for the six. It applies to the base paths b_k(t) under the section 8 switch, which can move with wealth; the policy cuts of section 6 are not history and are not held to it. Report the share of paths that leave the bands.

## 11. Failure measures and the feasibility rule
Fund failure and political failure are separate (section 3, author 2026-11-30). Failing to replace cut taxes is a serious political failure but not a mechanical one: the refund guarantee is still met and the fund still runs. The 75% closure test applies to the fund failure share. The existing F1 (the share of paths with P3 = 0, thresholds F1 at least 75%, M2 short at most 2.0, M4a short at least 0, confirmed 2026-11-30 as a secondary check) becomes the political measure, reported beside it with the same 75%; neither is a gate. The map `results/089c-feasibility-map/` stays the evidence that the old rule failed. The 75% level is a first screen for how fast replacement can go with a council that never reacts; it is not presented as an acceptable level for the refund guarantee itself: a quarter of paths leaving refunds unpaid is not acceptable as a guarantee, only as a boundary the sweep is drawn to find. Failing runs are included so the boundary shows.

## 12. Settled and open
Settled by the author (2026-11-30, with the specification's first draft and the transcript of the second guru's discussion): fixed-share step; feasibility thresholds; the example figures are guesses; L pays refunds when S is empty, S empty with L paying is not a failure; S below target is a warning; the unpaid refund or operating cost after S and L is the fund failure; failing to replace cut taxes is a political failure; the order refunds, restore S, restore L, surplus; all revenue above L cuts further taxes (modelling rule); cuts wait for a fill period with both reserves at 100%; pause on L only; L sized by what it protects with 3 A as comparator; all whole-percent steps 1 to 10 if run time allows; the failing runs are shown; measures may change as results come, with the safeguards of section 9.
Proposed by the guru, not yet overruled: step 5 before 6 in the year; unspent surplus stays in L above target for E0, E2, E3 (cap not applied); q = 1; p grid and n grid as written; planned step and extra cut share the same pro rata base.
Open for the author, not blocking: whether the council adjusts A (in the notes; not modelled); fund units (deferred).
Settled by the author on 2026-12-01: E1 is a limit case and no extra-cut case is central until 217c; the running cost is 20 basis points of fund assets (5 to 55), all costs; how it is measured within the year (219c) is the guru's placement.

## 13. First checks (stop and report if missed)
1. 213c: the waterfall invariants on a constant economy (refunds paid from S then L, S restored before L, no cap violation in E1, no unpaid amount) and, switch off, outputs byte-identical.
2. 208c: with the Proposed defaults at `median_mid` the year both reserves fill, the year Phi_six reaches 0.5, and no step made in 100 years is a stop.
3. All briefs: every switch off gives byte-identical outputs; the quick-size comparison is run once before the sweep.

## 14. What the code briefs take from here
213c: sections 3, 4, 5 and the year in section 6 steps 1 to 6, the event table, the gross refund input. 214c: the gross refund series on the household arm. 208c: section 6 steps 5 to 7, the extra cuts, the fill period, the pause, section 9. 215c: the id list and the switch-conditional rule. 216c: wiring only. 217c: the sweep. 218r: the operating-cost line. Each lists its register rows (the checklist in `project/agents/agent-guru.md`), its `Touches` and its checks.
