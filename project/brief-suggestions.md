# Brief suggestions

Any agent appends here when it finds a problem that needs its own brief and is outside its current brief. Do not fix it. The guru reads this file, writes briefs for the worth-doing entries, and marks each `briefed NNN` or `dropped (reason)`. Only the guru changes an entry's status. Finished entries to 2026-12-26: `archive/project/2026-12-26/brief-suggestions-finished.md`; the sweep of 2026-12-27 (526g): `archive/project/2026-12-27/`.

Entry format, newest at the bottom:
```

### <short title>
- Found by: <role / brief>, <date>
- Where: <files or area>
- Problem: <what is wrong, with a number or an error message>
- Suggested lane: g | w | c | r | s
- Status: open
```

### Revenue calculator fetches a file that no longer exists
- Found by: brief 010s, 2026-11-15
- Where: `website/site/tools/revenue_calc.html`, `website/site/_quarto.yml` (resources)
- Problem: both name `model/rates_model.py` (now `rates_core1.py`, and not published), so the calculator probably fails. Needs the author's decision (fix, replace or remove); architecture doc Issue 16.
- Suggested lane: s
- Status: parked (after the model and papers settle; author, 2026-11-16)

### Rich List total and count do not scale with the economy
- Found by: code / 227c, 2026-12-02
- Where: `model/model_v3/core/base.py` `build_base` (register I-D4f, I-D4j read as fixed GBP bn and count)
- Problem: scaling households, wealth and GDP by f (uniform population growth) changes the 217c measures by up to 3.6% (political failure +0.5 to +1.0 pp at x 2%, f = 2) because the named list stays at GBP 784 bn and 350 members; scaling the two register rows too restores invariance to 1e-6. Any future population or GDP-level setting must scale them or say they are held. `results/227c-population/report.md`
- Suggested lane: c (with any population setting, if the author builds one)
- Status: parked (a population or GDP-level setting is wanted)

### Household arm is not exactly neutral to added zero-wealth adults in decile 1
- Found by: code / 227c, 2026-12-02
- Where: `model/model_v3/runner/arm.py` (household hook: per-adult saving and pension accrual by line), `results/227c-population/driver.py`
- Problem: adding adults to decile 1 with no wealth and no GDP leaves the legacy arm unchanged to 1e-13 but moves the household arm's mean L backstop draw by up to 14% (9.13 to 10.45 GBP bn at +41% adults) and some path-level event years; T, fill year and failure shares do not move. The route (saving and accrual on the added adults) is likely but not traced.
- Suggested lane: c
- Status: parked (population work)

### 2026-12-04 · from 259c
- Price the state's risk in the welfare comparison: equal expected revenue gives risk-sharing to the taxpayer for free, and at market-price valuation the ranking reverses (results/259c-welfare-check/report.md section 2). Candidate brief: state risk premium or revenue stabilisation cost for the six systems.
- LDW says roughly 99% never cross the threshold; I-D4b says 52.4% of adults do (non-payers 47.6%). Check against the W_min of £2m the old paper used; author decision on the paper side.
- Model non-payer wealth and saving paths by age (WAS shares) in the household arm, to test how many cross W_min over 30 years.
- Paper-side corrections the author may want briefed: 1.74 and 13.31 bp not 17.4 and 133.1; the input series label (nominal capital total return, not equity capital gains); stock-tax concentration equal to no tax.
- Status: parked (the papers are rebuilt, 529w)

### The bloc and `maj50` shares of the headline carry no duration
- Found by: code / 370c, 2026-12-12
- Where: `results/181c-final-run/2026-12-11-run8/tables.md` section 3 (payers, net WDT, bloc, half and maj50 by decade, mean over paths); `core/support.py` (`bloc`, `half`, `maj50`)
- Problem: the headline reader meets `bloc`, `half` and `maj50` as a mean over paths per decade (for example 0.058 at year 100 and 0.556 at year 150 in situation (a), the share of households with a net gain of at least half the old bill); the yes or no of the visible majority has no paired size or duration (how many years a path holds it, how far it falls back), which G38 of the gates inventory names and which `limitations.md` section 6 says the proxies need
- Suggested lane: c
- Status: parked (508c is read)

### The base moved between 321c and 407c; and a productivity gain lowers the fund
- Found by: 410c (the base) and 411c (the productivity effect), 2026-12-15
- Problem 1: main no longer reproduces 268c's stored counts (a political 212, fund 2 against 236 and 2; b 184 against 193; 413c's fixed-return cell also differs from 401c's, 15.1 against 15.8%). Something between 321c and 407c moved the base; 404c's five pack lines are one candidate, not tested. Needs a bisect over the merged PRs to name the change, and a ruling on whether each is intended.
- Problem 2: in 411c an assumed productivity gain (2, 5, 10%) raises the breach and lowers the fund at year 100; not traced. A trace of one path would say whether it is a real channel (GDP growth lifts the replaced taxes as well) or a defect.
- Suggested lane: c
- Status: parked (effects are reported again; only the productivity trace is left, the 268c bisect is superseded)

### Valuation paper: the incentive result and the launch-scrutiny argument (author, 2026-12-16)
- Found by: the 428c S2 report (`results/428c-declaration-thorough/measure.md` on `code/428c-declaration-thorough`) and the author's reading of it
- Note for the valuation paper, not a brief: the model measures the incentive with no scrutiny at all. Understating costs the taxpayer more the larger it is (the richest keep 0.43 of honest final wealth at a declaration of 0.1 and 0.68 at 0.5); inside a narrow zone final wealth and revenue barely move; the state's present value stays within a few percent of honest. Overstating gains only through a grandfathered opening value (refunds when the true price later shows a loss); with an honest opening value it is about neutral and the state gets slightly more (tax paid to death 1.001 at a declaration of 1.25).
- The author's point: at launch, valuation declarations will be closely scrutinised in public, given the novelty of the system, so extreme declarations are not expected to get through. The model's figures are therefore the case with no scrutiny, a worst case for that part. Say it in that form: the incentive alone keeps extremes small; scrutiny at launch only tightens it.
- Keep separate in the paper: the incentive result (the model's) and the launch-scrutiny argument (political and practical implementation, outside the model). "No enforcement needed" is a conclusion from the incentive, not a simulated outcome, and holds for understating only.
- Suggested lane: w (the valuation paper, after 428c S3 and S4)
- Status: parked (the valuation paper is rebuilt, 529w)

### Governing Council chambers: what the model should measure for DR and TP (author, 2026-12-18)
- Modelling note (author, 2026-12-18): 445c idealises TP as a chamber only net payers join. The real world is messier: beneficiaries may take or fund seats to defend the WDT, third parties fund bonds, motives are not a cost test. FS is the Fiscal Sovereign Chamber (25% of the vote at baseline, tied to constitutional office, supersedes TP; GOV.B A.2), so it is not drawn from the household arm.
- Found by: the author's reading of 434c (`results/434c-ldw-household/report.md`) and discussion
- Note, not a brief; brainstorming only, nothing fixed. **After run 10**, because the fund returns and the schedule must be calibrated first (no redistributive schedules). Building fresh: the old papers are not updated.
- **What the block is for.** Not a political 50% target. It measures who materially benefits from the WDT: households whose bill is below their share of the retired taxes, who would feel abolition at once (tax bill up or services down). It keeps a diffuse constituency focused and matters for the DR chamber. The dividend is the tax replacement, not a separate payment, so the block already counts it. "Below the threshold" matters little.
- **DR arithmetic is not tied to the population.** DR's vote share is fixed (50%, or the council's choice) and the nay threshold equals it. The block cannot enter that arithmetic; it can only inform how motivated drawn members are.
- **Measures worth producing (on the household arm, from run 10's schedule):** time to majority and its duration, not a level (the block is 10 to 47% in years 1 to 30 and 68 to 97% by years 71 to 100 in 434c); benefit size beside the sign (£7,800 to £72,800 a household a year against £150,000 to £2bn for the top payers); a materiality cut, whose level should come from acceptance of drawn service (citizens' assembly and jury evidence: a possible OpenAI research brief), not an invented number; per individual (split a household's net position over its adults).
- **DR** is a random draw of adults who are neither TP nor FS; being in the draw is mandatory, serving once drawn is not. Real membership therefore selects on motivation; model acceptance as a function of the stake.
- **TP as a bond (idea).** Membership is a bond whose size (a council parameter) separates those who can afford it from those who cannot. Uninterested wealthy members withdraw; poorer motivated people can raise the bond. Each member holds an equal share of the chamber's vote. Candidate rules, undecided: the bond refundable, held if illegal or inappropriate action by a TP member is proven (a behaviour bond, not an income stream); a fixed sum or a percentage of stated net worth (a flat sum punishes poor members more; net worths are already public); a third party may fund a bond, and a TP member who submits a proposal has their last annual statement (or the last x years) released publicly, with all transactions and material benefit, including a bond paid by a third party. The aim is to make who holds a stake and what they stand to gain legible and recorded, not to stop malice.
- **Measures a bond rule would need:** TP size and its share of WDT revenue by bond size; TP's mean net bill; the share of TP who are net beneficiaries; the net-beneficiary share of the DR pool (non-TP, non-FS); join incentive (the present value of the loss they would defend against, against the bond's cost).
- **TP bond: rulings in discussion (author, 2026-12-18).** Shape: bond = max(floor, b x stated net worth); the floor and b are council parameters. Not a tax: refunded at par plus the safe return on exit, at any time, in a fixed window; held in an index-linked government-backed instrument (the state's borrowing, not an income stream); the member's real cost is the carry (what the wealth would earn less the safe rate). **Cash, not a pledge**: those with assets can borrow or raise liquidity in the ordinary way; the aim is to discourage poorer people from joining TP, not to ease entry. **Cooling-off**: voting and proposing rights start after at least a year of holding (a council parameter); exit stays free at any time. **Forfeiture** is not a mechanism of the WDT's own kind. It is a conventional enforcement lever: the existing watchdogs and enforcement agencies decide, not the chambers (TP and FS cannot forfeit a rival's bond). It is not there to make members declare correctly or vote a certain way; it is for harassment, intimidation, bribery, corruption and espionage, one more lever for a criminal investigation, capped at the bond. Flooding deterrents: the floor against the median adult's wealth; equal weights, so each entrant dilutes every member; the cooling-off; the proposing-time release of statements (including a third-party-paid bond); one seat a person, and TP excludes DR eligibility. Model outputs later (after run 10): a grid over floor and percentage; TP size, its share of WDT revenue, its share of net beneficiaries; carry against each wealth line's net position; net-beneficiary share of the DR pool; a flood test (for whom is the bond cheap against their stake?).
- Suggested lane: c (after run 10), with a research brief (acceptance rates) and a GOV rewrite in the fresh papers
- Status: parked (the governance paper is rebuilt, 529w)

### Lien interest enters the change in net worth
- Found by: guru / 527g, 2026-12-27
- Where: `core/kernel.py` (`step_year` accrues `LB` before `assess`)
- Problem: with a lien rate above 0 the year's interest is a fall and is partly refunded. Whether it should be is question A3 of `model-specs/route-moves.md`; no effect at the central rate 0.
- Suggested lane: c
- Status: briefed as 563c (added notes)

### 508c's auction cells hold a lower bid's value high
- Found by: guru / 527g, 2026-12-27
- Where: `core/kernel.py` (`declare`, 518c "up only"), brief 508c
- Problem: the author ruled that a corrective auction's lower bid moves the basis down with no refund. The model never moves a high value down with auctions on, so 508c's high-declarer cells differ from the design. Label them; the fix is in 534c.
- Suggested lane: g (label when 508c is read)
- Status: dropped (2027-01-02: fixed by 534c, off by default)

### Does a giver gain from a high agreed figure on a Route D gift?
- Found by: author and guru / 527g, 2026-12-27 (author: investigate)
- Where: `model-specs/route-moves.md` 3.6, ruling A14
- Question: the author expects a giver of a Route D item of unknown value to want it valued high, to lower their marginal rate. The hand case says not: with 10 of other wealth and basis 10, giving at 10 or at 14 nets a refund of 7.366 under the area rule (the reset bill cancels the larger fall) and 6.805 against 6.354 under end-point; net worth after is 10 either way. Study schedule, cap not binding, one assessment each for reset and gift; hand figures, not a run.
- To check: reset and gift netted in one window; cap or floor binding; other wealth below the threshold or very large; the recipient taking it on another route or later resetting it down (refunds, cap); giver and recipient as one family choosing the figure together.
- Suggested lane: g (hand cases; c if a study is wanted)
- Status: briefed 565c (hand cases in S1)


### 508c: I1 check trips on rounding, and lien and units grow without bound on an extreme path
- Found by: code / 508c, 2026-12-27
- Where: `model/model_v3/runner/arm.py` `_check`; unit ledger under the 508c new-design arms
- Problem: "I1 fails: the book's family value is not the class total, or its pension is not the pension balance" at 1,000 paths; the family tolerance ignores rounding in PL - PK. On the failing path PL is 1e10 to 1e13, unit price 1e11 to 2e12 and route values up to 1e31, which is worth a ruling apart from the check.
- Suggested lane: c
- Status: dropped (2027-01-02: fixed by 508c, merged; earlier studies are replaced by 560c)

### 508c: the class floor's restart revalues a wiped line's stale verified-tranche units
- Found by: code / 508c, 2026-12-27
- Where: `model/model_v3/runner/arm.py` `_restart` (137c), the `Cv` route
- Problem: a dead line can hold up to 1e28 `Cv` units at a price of about 0. The restart restores the price, so they are revalued and offset by equal negative units on routes A to D; lien and positions reach 1e22. Trips I1 in some 508c cells and changes cells that pass. In one 250-path chunk (X3-a area, seed 20261125, paths 500 to 749), dropping the stale units (diagnosis only) removes the trip and moves paths with a shortfall from 3.6% to 2.8%. A res3-b chunk also stops tripping. Whether control arms or earlier studies are affected is not checked.
- Suggested lane: c
- Status: dropped (2027-01-02: fixed by 508c, merged; earlier studies are replaced by 560c)
### 533r: `source_check_453.py` recipe text still says the share is I-T5d
- Where: `project/tools/source_check_453.py`, the I-T5f recipe string ("share to income over 125,140, I-T5d; not held").
- Problem: since 533r, I-T5d holds only the top-5,000 share; the 52% is HMRC 2024-25 (ST6). Text only; no number changes.
- Status: briefed 568c

### The council's T2 target reads the other paths of its run
- Found by: code / 538c S1, 2026-12-28
- Where: `core/council_policy.py` `see` (the median return and median GDP growth of year t over the run's paths); `core/fund_gap.py` `rates` takes the same kind of median
- Problem: one path's council acts on what happens in the other simulated paths, which no council could see. A path's record therefore depends on the number and choice of paths in its run (8 paths against 4 and 4: 14 and 15 of 30 per-path columns differ; 0 with the medians held, `results/538c-coarse-to-fine/additive.py`), so runs below a seed's 1,000 paths cannot be added up. The effect at 1,000 paths was not measured.
- To check: what the council should read (the path's own history, or a fixed reference), and how far published T2 figures move.
- Suggested lane: c
- Status: briefed 539c
- 2026-12-28, code (537c), for the guru: the batched walk (`revenue._walk_batched`, default up to 150 paths when the fund does not step the walk) drops every change to the share tranches: `_putv` returns a 2-D array unchanged. So under `refund_cap_shares=lower` it gives other numbers than the phase-by-phase walk (20 paths, the 510c smoke entry, main `db0bd8d`: `WDT_PHASE_BATCH=0` and `1` outputs differ; with `received` they are identical). 537c leaves it as it is. The 508c study cell walks unbatched. A fix: write per-line 2-D arrays back, with a batched-equals-unbatched test.

### 508c: Route B and D liens are capped at the threshold only when collected
- Found by: code / 508c, 2026-12-28
- Where: `core/kernel.py` `LB`, `LD`; `runner/arm.py` `settle`
- Problem: 508c caps the pension lien at the threshold each year (WDT 3.6). Route B and forced Route D liens still grow until a death or the horizon, where collection stops at the threshold. `settle`'s room also leaves out fund units, which the yearly cap counts.
- Suggested lane: c
- Status: open (cap fixed on code/508-new-design, 2026-12-29, the author's ruling; `settle`'s room still leaves out fund units)

### 508c: a unit redemption can scale a line's prices without limit
- Found by: code / 508c, 2026-12-29
- Where: `model/model_v3/runner/arm.py` `redeem` (507c)
- Problem: when redeemed cash joins a line whose family value is next to nothing (4e-6 against 1.7e6), the route prices are multiplied by about 4e11; 60 years later the line is assessed 5e28 and the run stops. Studies with unit refunds before 508c are not checked.
- Suggested lane: c
- Status: dropped (2027-01-02: fixed by 508c, merged; earlier studies are replaced by 560c)

### 546c: unit refunds with lien refunds and Route D reset timing stop on identity I1
- Found by: code / 546c, 2026-12-29
- Where: the household walk, seen on `main` 69a73d5f and `code/508-new-design`; cause not traced
- Problem: `--lever refund_form=units --lever route_d_timing=reset --lever lien_refunds=on` (rough, 20 paths) stops with "I1 fails: the book's family value is not the class total, or its pension is not", batched and phase by phase. It runs with `lien_refunds` off, with the 508c arm levers added (`estate_refund`, `death_waiver`, `refund_start`, `refund_cap_shares`, `route_d_resets`) and under `--fund waterfall`.
- 2026-12-28, code (537c), for the guru: the batched walk (`revenue._walk_batched`, default up to 150 paths when the fund does not step the walk) drops every change to the share tranches: `_putv` returns a 2-D array unchanged. So under `refund_cap_shares=lower` it gives other numbers than the phase-by-phase walk (20 paths, the 510c smoke entry, main `db0bd8d`: `WDT_PHASE_BATCH=0` and `1` outputs differ; with `received` they are identical). 537c leaves it as it is. The 508c study cell walks unbatched. A fix: write per-line 2-D arrays back, with a batched-equals-unbatched test. **Dropped (guru, 2026-12-29): already fixed by 540c (546c, 547c).**

### 508c: unit refunds could issue many times the fund's whole supply
- Found by: code / 508c, 2026-12-30
- Where: `model/model_v3/core/kernel.py` `_refund_units`; `core/units.py`
- Problem: with the fund nearly empty the unit price was about 1e-6 of its usual level and refunds in units issued about 12,000 supplies; a recovery then valued them at many times GDP, taxed as gains. 507c's and earlier 508c rows with `fund_units` carry this on the paths that passed the supply.
- Suggested lane: c
- Status: dropped (2027-01-02: fixed by 508c; the management-failure ruling is in `project/decisions.md`)


### 551g: legacy auction text conflicts with the ruled auction rules
- Found by: guru (551g), 2026-12-30
- Where: `papers/legacy/11_Position_Closure.md` (1.4, 4.2: declared value as bid floor, third parties only), 5 §11, 7b §G; for the paper rewrite.
- Problem: `project/WDT-auctions.md` has no floor (bids may be negative), one notice for all auctions and one lien for the liquidity facility (`WDT.md` 4.10). Author: rewrite (2026-12-30).
- Suggested lane: w
- Status: briefed 529w (legacy papers are not edited)

### 508c: the unit-issued columns are named GDP-years but hold percent of GDP summed
- Found by: code / 508c, 2026-12-30
- Where: `results/508c-new-design/run.py` `unit_issued_gdpyears_p50`, `_y1_30_p50` (from 505c's pattern of `pct` sums)
- Problem: the values sum 100 x issued / GDP, so they are 100 times GDP-years. `tables.md` labels them as percent; 525c and any reader of the rows should too.
- Suggested lane: c
- Status: briefed 566c

### 552c: the pension lien is not reduced as WDT 5.1 says
- Found by: code / 552c, 2026-12-30
- Where: `core/kernel.py`, `runner/arm.py`; `results/552c-rules-against-code/report.md`
- Problem: lines with no route units have no fall set against the pension lien; other cancellations stop at the cap and floor.
- Suggested lane: c
- Status: briefed as 554c

### 552c: `forced_reset_lien on` carries a death bill to the next death
- Found by: code / 552c, 2026-12-30
- Where: `core/kernel.py` `_route_tax`
- Problem: `project/WDT.md` 4.10 repays a lien on a change of owner, death included. Affects 508c's `forced-lien` cell.
- Suggested lane: c
- Status: briefed as 563c (added notes)

### 550c: Route D balance left unpaid on market paths
- Found by: code / 550c, 2026-12-29
- Where: `core/kernel.py` (`settle_D`, `settle_forced`), household arm
- Problem: the representative ends years 31 to 100 with about GBP 2,000bn unpaid; see `results/550c-spread/tables.md`.
- Suggested lane: c
- Status: briefed as 559c

### The household step's account check is tighter than rounding at a large balance
- Found by: code / 556c, 2027-01-01
- Where: `model/model_v3/core/household.py` (`household_step`)
- Problem: a 300-year walk with households inside a line stopped with gap 1.8e-8 against net worth 7.8e7 and a year's change of 1.7 (run 53133448018). The limit is 1e-8 of the change; one rounding step of the balance exceeds it. 556c widens it in its driver only.
- Suggested lane: c
- Status: briefed 568c

### 561c: 508c's engine drops a lever set back to its first value
- Found by: code / 561c, 2027-01-01
- Where: `results/508c-new-design/run.py` (`core`), `runner/switches.py` (`settlement`)
- Problem: since 554c switched the defaults, cells such as `waiver-none`, `floor-off` and `d-annual` run as the default, with no error. 560c reruns these cells: check before its S2.
- Suggested lane: c
- Status: briefed as 560c (added notes)

### Other workflows still download artifacts by pattern with download-artifact@v4
- Found by: code / 566c, 2027-01-02
- Where: `.github/workflows/` headline*.yml, council-*.yml, model-checks.yml, robustness.yml, pace-map-tranche.yml, 554c-*.yml
- Problem: `@v4` stops at 100 artifacts with no error (run 53268759182: 100 of 134, token passed); any of these that fetches by pattern from a run with more would take a part of it. Not checked which can exceed 100.
- Suggested lane: w
- Status: briefed 568c

- **565c's follow-ups (guru, 2027-01-02):** research to read IFS R243 in full and add it to the references (565c cites a search extract). Found by: guru / 565c review. Status: open
