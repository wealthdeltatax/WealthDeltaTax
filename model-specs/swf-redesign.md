# The redesigned sovereign wealth fund: specification

Brief 188g, draft 1 for the author's rulings (2026-11-30). No model change. Briefs 207c (fund, cap, release), 208c (replacement rule, replacement time) and 209c (retired-tax switch) implement it, each behind a switch that is off by default. Evidence: `research/notes/` (OA-20261127-01 to 03, OA-20261129-01, 02, 07, 09, 174r, 206r). Web figures in the OpenAI notes are unverified unless marked; the FDIC and Botswana figures were spot-checked on 2026-11-27 (`project/decisions.md`).

Labels. **Rule**: the author has ruled. **Proposed**: the guru's default, the author may overrule. **Grid**: tested, not chosen. Each choice names its precedent or says none exists.

## 1. The redesign in one paragraph
Short reserve S: the refund reserve, ring-fenced; breaching it is a hard failure. Long reserve L: the stabiliser; it may be drawn to hold the revenue lost to cuts already made. Cap: the fund holds S plus L and no more. Every pound above the cap is released to replace further taxes. Replacement is staged by one percentage rule for all taxes and paused while L is low. Headline outcome: replacement time. The fund is not meant to fail by running down; it fails by taking longer to replace taxes (Rule, 2026-11-25 and 2026-11-29). F1 is a secondary reversal check.

## 2. A, the reserve unit
A is a pound amount, real, per year. The targets are S* = s A and L* = l A; the cap is C = (s + l) A. A is arbitrary in pounds; the policy lever is the multiple.

| Option | A_t is | Status | Evidence |
|---|---|---|---|
| A1 | the positive part of this year's net receipts (M1a) | Grid | Author's preference: tie A to receipts. |
| A2 | the mean of A1 over the last w years, w in {3, 5, 10} | Proposed, w = 5 | Alaska averages market value over five of the six preceding years for its draw (an averaging precedent, not for a reserve unit). |
| A3 | the mean annual refund over the last w years | Grid | What `metrics.md` P1 says. The `fund()` code uses A1-style positive net receipts (decisions, 2026-11-25): code and text disagree; 207c reads the code first and reports before building. |

Why not A1 alone: receipts fall as a share of GDP (M1a 10.1 to 7.06 over 100 years at `median_mid`), and refunds rise when wealth falls, so the cap shrinks when the fund is most needed. A2 damps this. Section 5 adds a cap ratchet as a second test.

What the evidence says about the author's view that A follows receipts (205r, unverified): Norway's net wealth tax receipts had sd 0.026 points of mainland GDP (2016 to 2020) against 0.105 to 0.360 for VAT, social contributions and income tax; France's ISF sd 0.022 (2006 to 2017), yet receipts fell 14.3% in 2009 against a 4.1% fall in taxable wealth; OECD buoyancy: corporate tax 2.1 to 2.5, VAT 1.1, income tax 1.0, property 0.8 to 1.0, social contributions 0.9. The WDT taxes the annual change in a stock, so its net receipts should be more volatile than these stock taxes: their evidence is a lower bound. A no-code study of M1a across paths and years can size w; not briefed (the author asks).

## 3. Short reserve
S is paid out only as refunds. Refund timing correlates with downturns: Canada's corporate loss carry-back refunds reached $6.8bn in 2008, 14.2% of that year's corporate income tax (205r, unverified).

| Sizing | S* is | Status | Analogue (no tax-refund precedent exists) |
|---|---|---|---|
| (a) multiple of A | s A, s in {0.5, 1, 3, 6}; s = 3 is the Rule (2026-11-25: 3 times A today) | Rule central | OASDI reserve 151% of next-year cost at end-2025; the CPP ratio (9.7 to 10.4 times next-year expenditure) is a funding ratio, not a buffer, and is not used. |
| (b) multiple of a stress-year refund | s_b times the largest annual refund in the last 10 years, s_b in {1, 1.5, 2} | Grid | US unemployment insurance: adequacy standard of 1.5 times a historically high benefit-cost ratio (GAO 1988, old). |
| (c) months of outflow | m months of annual refunds, m in {3, 6, 12} | Grid, equal to (a) with s = m/12 | Botswana: six months of import cover for the liquid tranche; the excess goes to the Pula Fund. |

Months of outflow is option (a) rescaled, so it needs no code of its own; s = 0.5 is the Botswana reading.

- Rule: a refund that S cannot pay is a hard failure, recorded per path and not worked around.
- Proposed: S is refilled before L and before any release; cuts are allowed only while S >= S*. Reason: the ring-fence makes a breach terminal, so no cut is made against an underfilled S. FDIC is the precedent for a published restoration mechanism (1.30% in June 2020, a plan to reach 1.35% within eight years, higher assessments).

## 4. Long reserve and the smoothed level
L* = l A, l = 3 (Rule, 2026-11-25). L is the only reserve that may be drawn to cover revenue lost to cuts already made (Rule); S is never drawn for that.

The pause test uses the smoothed level Lbar_t = mean of L over the last q years, q in {1, 3, 5} (Grid, Proposed q = 3). Precedent: Alaska's five-year average, Norway's multi-year phasing of large changes in fund value. Chile's lesson (OA-20261127-03): emergency flexibility needs an explicit route back to the rule; here the route back is the resume level r (section 6).

## 5. Cap and excess release
Cap: S + L <= C = (s + l) A at the end of every year, after release (Rule: the fund holds S plus L and no more). At the central s = l = 3 the capped stock is 6 A, about 23 to 31% of GDP at `median_mid` (decisions, 2026-11-25).

Release: after refunds, draws, inflows, the fund's income and the refills of S then L, the excess X_t = max(0, S + L - C) leaves the fund and is available for replacement that year (Rule; reading 1 of 2026-11-25). Order of the year: refunds from S; revenue and fund income arrive; committed cuts met from revenue, any gap drawn from L; refill S, then L; release the excess; the replacement step (section 6).

Precedent: make no novelty claim for the cap or the release. In the seven funds surveyed (185r, narrowed by 210r) no rule moves an existing stock above a maximum out of the fund; the nearest are Botswana (residual allocation above a liquidity floor) and the FDIC (2% designated ratio, 1.35% statutory minimum, dividends above 1.5%, no upper cap). Rules that redirect new deposits once a cap is reached exist in US state rainy-day funds (some send the excess to tax relief), Ghana and Chile's Pension Reserve Fund: cite these as precedents for the destination, not as a gap.

Procyclicality. When A falls, C falls, the stock above it is released, and cuts are funded in a weak year. Two tests: the window w of A2, and a cap ratchet C_t = max(C_{t-1}(1 - delta), (s + l) A_t) with delta in {1 (no ratchet), 0.05} (Grid).

Not specified, to add only if the first runs show stop-start cuts: a window n over which the released cash is used. The cap invariant forbids holding it in the fund; it would sit in a release buffer counted in P6.

## 6. Replacement rule
Taxes. Phase one, the six double-counting taxes: corporation tax, council tax, business rates, capital gains tax, inheritance tax, stamp duties (two receipt lines summed). Phase two: income tax, NI, VAT (Rule). b_k(t) is the base receipts of tax k, % of GDP (section 8). phi_k in [0, 1] is the share of tax k already replaced; the forgone receipts are D_t = sum_k phi_k b_k(t) (M1d, M1e).

The author's rule (2026-11-29): cut x% a year; pause if the long reserve falls below a threshold; resume when it recovers; the cut is bounded by the cash from revenue and the fund release.

Step (Grid; the author's ask is open, section 12). Wanted step for tax k, with council multiplier m_k (default 1):

| Form | Update | Reaches 100% | Time to 50% / to 90% |
|---|---|---|---|
| D2, share of the original | phi_k += m_k x, capped at 1 | in 1/x years | 0.5/x, 0.9/x years |
| D1, share of the remaining | phi_k += m_k x (1 - phi_k) | never | ln 2 / -ln(1 - x), ln 10 / -ln(1 - x) years |

x grid. D1: 1.4, 4, 9, 22% (half-lives 49, 17, 7.3, 2.8 years; 90% in 163, 56, 24, 9.3 years). D2: 1, 2, 5, 10% (100, 50, 20, 10 years). Precedent (204r): staged cuts are fixed percentage-point steps on a legislated schedule (Ireland corporation tax 32 to 12.5% in five annual steps; UK 30 to 19% over nine years; Canada GST 7 to 5% in two; UK employee NIC 12 to 8% in 2024). As a share of the remaining rate a step ran from 0.8% to 22%, UK corporation tax mostly 4 to 9%. The author's example, income tax halved over 50 years, is 1% of the original a year (D2) or about 1.4% of the remaining (D1), below every precedent step.

Cash bound (Rule, 2026-11-29; mechanics Proposed). Recurring headroom H_t = R_t - sum_k phi_k(t-1) b_k(t), with R_t = M1a + M1b + M1c (P2). Affordable new cut: Delta_max = max(0, H_t) + X_t. Wanted new cut: N_t = sum_k (new phi_k) b_k(t). Made: every wanted step is scaled by min(1, Delta_max / N_t), pro rata across eligible taxes. If H_t < 0, the shortfall is drawn from L (section 4); P3 counts any year in which L cannot cover it. A cut is permanent while X_t is a stock excess or flow: a permanent cut funded by a one-off release is paid for later by L, and the cost shows in P7a, P7b and the pauses. It is measured, not forbidden.

Pause and resume. The state starts paused, so the initial fill is the first pause and replaces the fill-year trigger of M1e. Paused becomes false when Lbar >= r L* and S >= S*; true when Lbar < p L*. Grid: p in {0.5, 0.75}; r in {p, 0.9, 1.0} (r = p is one threshold; r > p avoids switching around one level); Proposed p = 0.75, r = 1.0. Both are fractions of L*, so equivalent to a multiple of A at fixed l. Optional maximum pause m in {none, 3, 5} years: after m paused years a half-size step is taken each year until Lbar >= r L* (Proposed: none). Precedent: schedules are suspended under stress (Estonia 2009, Kansas 2015 to 2017, Australia 2014; 204r also lists a Sweden half-step); the nearest automatic trigger is North Carolina (a 0.50-point step when General Fund revenue passes a threshold, floor 2.49%). No precedent gives the threshold values: they are tested, not sourced.

Order and control (204r). No general order rule exists (not smallest or least popular first), and no case where taxpayers chose the order among several taxes; Alaska's dividend gives a constituency, not an order. A council of WDT taxpayers choosing the order is novel: state it as such. The model has no council agent; the council is a fixed input, the vector m_k and the phase rule:

| Council option | m_k and phases | Status |
|---|---|---|
| Equal percentage | m_k = 1 for the eligible taxes | Proposed |
| Author's example | m = 1 for the six; m = 0.1 for income tax, 0.1 or 0 for NI and VAT (author to give); phase two opens when the six are replaced | Rule (example) |
| Smallest first | one tax at a time, ascending by receipts: the current M1e trigger as a comparator | Grid |
| Simultaneous | all nine eligible from the start | Grid |

Phase two opens when Phi_six >= theta, theta in {0.9, 1.0}; 1.0 is possible only under D2. Phi_G(t) = sum_{k in G} phi_k b_k(0) / sum_{k in G} b_k(0), weighted by base-year receipts.

The four separable design variables, as the model sets them: the source of each cut (revenue headroom H_t and release X_t); the formula that authorises a step (the cash bound and the gates: not paused, S >= S*); the authority that picks the next tax (the council vector and phase rule); the route for pausing or reversing (p, r, m). Reversal (re-imposing a tax) is not modelled; it appears as the share of paths where L reaches zero (P7a). Governance of the escape clause (who declares a pause, publication, duration, return procedure; whether the release is automatic or suspendable by a budget vote) is for the RATES paper, not the model. Evidence: Alberta's fund had inflows stopped and income diverted; Chile's rule was revised and suspended in 2010; Alaska's principal is constitutionally protected, its earnings reserve is not.

## 7. The author's example as a test case
Six taxes replaced over 10 years (D2, x = 10%), then income tax halved over 50 years (m = 0.1, so 1% a year, 50 steps). Arithmetic check: the seven receipt lines of the six total 8.11% of GDP at 2025-26 (`metrics.md` M1e), so 10% of the original is a cut of 0.81 points of GDP a year for ten years, against net receipts M1a that start near 10 points and fall toward 7 (`median_mid`, decisions 2026-11-25). The cash bound will bind, and the example may not be reachable at x = 10%. 208c reproduces it with the council inputs and reports the replacement time it actually gets.

## 8. Retired-tax switch (209c)
Default (Rule, 2026-11-26): every retired tax stays at a fixed share of GDP, b_k(t) = b_k(0) GDP_t / GDP_0. Switch, per tax: b_k(t) = b_k(0) (GDP_t / GDP_0) (w_t / w_0)^eta_k, where w = household wealth over GDP on the same path. eta_k = 0 is the default.

From 206r no single rule fits the nine taxes: eight moved by more than 0.15 points of GDP between 1978-81 and 2018-21; the six together moved from 5.60 to 6.85 and income tax, NI and VAT together from 17.79 to 20.96% of GDP.

| Group | Taxes | eta grid | Status |
|---|---|---|---|
| Co-move with a wealth measure (sign only) | capital gains tax, inheritance tax, stamp duties, income tax, NI | {0, 0.5, 1} | Grid |
| Neither | corporation tax, business rates, council tax, VAT | 0 only | Proposed: fixed GDP share |

The evidence is about sign, not size: 14 of 81 tests were significant, about 4 expected by chance, n = 21, a 24-year wealth series. So the eta grid is a judgement range. Nominal GDP growth alone explains the four "neither" taxes' moves, so they are not clean wealth evidence. OECD buoyancies (section 2) are elasticities to GDP, not to wealth, and are not used for eta. Level check: 174r puts the six at 6.8% of GDP in 2018-21 and `metrics.md` puts seven lines at 8.11% in 2025-26; 209c uses the M1e level as the base and the 174r and 206r bands only as changes.

## 9. Outcomes
New ids and names are for 208c to assign in `outputs.yml`; these are the definitions.
- Replacement time T_G(q): first year with Phi_G >= q, for q in {0.5, 0.9, 1.0} and G in {the six, all nine, each tax}. Per path; reported as median, P10, P90 over paths and the share of paths that do not reach q by year 100 (a stated marker, not a number). Under D1, T(1.0) does not exist: P5 (retirement year) is reported under D2 only and T(0.9) under both. This is the headline.
- Pause: paused years per path and the longest pause.
- Fund: the cap invariant (zero violations), short-reserve breaches (zero is required), P7a and P7b, the release as % of GDP, P6 now bounded by the cap.
- F1 and P3: secondary (section 11).

## 10. Realism check (report only, not a gate)
A stylised path must stay inside the historical bands (174r, 206r): typical year-to-year movement of 0.3 to 0.4 points of GDP for the six together and for income tax; trough-to-peak up to about 2.7 points for the six. It applies to the base paths b_k(t) under the section 8 switch, which can move with wealth; the policy cuts of section 6 are not history and are not held to it. Report the share of paths that leave the bands.

## 11. Feasibility rule
Open (section 12). View: F1, the share of paths with P3 = 0, changes meaning. Under the cash bound a cut never exceeds the cash of the year it is made, so P3 above zero arises only when revenue later falls below the committed cuts and L cannot cover the gap. F1 therefore measures long-reserve exhaustion, not the speed of cuts. Keep it as a secondary reversal check with the thresholds already proposed (F1 at least 75%, M2 short at most 2.0, M4a short at least 0), not as a gate; the map `results/feasibility-map/` stays the evidence that the old rule failed.

## 12. Open questions for the author
1. Confirm the feasibility rule: F1 at least 75%, M2 short at most 2.0, M4a short at least 0, as a secondary check under replacement time. View: yes, with F1 read as in section 11.
2. Is the council's step a percentage of the tax still remaining (D1) or a fixed share of the original (D2)? View: D2 as the central case. Every legislated precedent is a fixed percentage-point step; D2 gives a retirement year (P5) and a finite replacement time; D1 never reaches zero and needs a 90% convention. Test D1 as the labelled alternative.
3. Not asked, for the author's eye: the example in section 7 implies cuts of about 0.7 to 0.8 points of GDP a year for ten years; the cash bound may make it unreachable.

## 13. First checks (stop and report if missed)
1. 207c: with the switch on at `median_mid`, A, C and the fill year against the v2 fill years (3 and 7) and the 23 to 31% of GDP capped stock; the cap invariant holds in every year of every path.
2. 208c: with the Proposed defaults, the year Phi_six reaches 0.5; if no step is made in 100 years at `median_mid`, stop and report the numbers.
3. All three: switch off, outputs byte-identical (`cmp` against a before-file).

## 14. What the code briefs take from here
207c: sections 2 to 5 and the cap invariant, the A options, the order of the year. 208c: sections 6, 7 and 9, the outcome ids, the validator. 209c: sections 8 and 10. Each lists its register rows (the checklist in `project/agents/agent-guru.md`), its `Touches`, and the pytest paths when the guru revises the three placeholder briefs after the author rules.
