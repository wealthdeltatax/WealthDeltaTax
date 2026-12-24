# A flow-limited fund rule: design note (brief 396c, stage 1)

Written by `code`, 2026-12-13, for the author and the guru. No model change in this stage; nothing was run. Everything marked **assumption** is a choice the brief left to code and is open to the author's word; none changes the brief's design. The note stops here for the author's reading (S2 does not start).

## 0. What the rule is for

383c: L grows because its own return compounds, and in the cells that fail the failure is the slow late drain, not an early shortage. 391c: a stock cap that releases the excess as faster replacement turns a stock into a permanent gap. Every cap broke the unreactive council (99.7 to 100% of paths breach) and the proactive council kept failure far above its uncapped level (0.0 to 0.5%), except 5 x GDP at x 20 (2.7%, about a third of the retirement given back). A flow rule asks the other question: not how big the fund may get but how fast it may be spent. The cell that needs it is the **unreactive** council (ever-breach 15.8, 60.5, 0.6 and 41.7% in a x10, a x20, b x10, b x20): does a ceiling on the year's draw slow its drain into a smaller failure, or just move the gap to earlier years?

## 1. What the rule limits

The year's draw from L **toward the replaced taxes**: the replacement of revenue already cut (waterfall step 5, `rL`), the planned cut's draw from L (step 7, `pl`), and the 391c release (`replace` use) when the stock cap is on. Taken in that order, each from the room left. **Not limited**: refunds, the short reserve's top-up, the running cost (an unpaid refund or cost is a fund failure, and a rule about replacement must not create one), and cash. Cash pays first, as today; the flow cap bites on the L part only (**assumption**: cash is the year's receipts, not the fund). With the rule off, no step changes.

`room_t` = the year's flow ceiling F_t (below) minus the L draws already made for these purposes this year. `rL = min(L, D - cash, room)`; `pl = min(L, planned - cash, room_after_rL)`; release likewise.

## 2. The three forms (lever `flow_cap`, a dict, one form per cell)

All use the L in hand at the start of step 5 (after the year's return, refunds, S top-up and cost), so no form reads the future.

| form | F_t | parameter | reading |
|---|---|---|---|
| `share` (endowment rule) | `s` x L at the start of step 5 | s = 2, 4, 6% | Norway-like: a share of what the fund holds. Self-limiting: a small L pays little. |
| `gdp` | `g` x GDP_t | g (levels below) | A fixed claim on the economy, independent of L. Pays the same from a large or a small fund until L is empty. |
| `smooth` | `s` x mean of the last `k` closing L (years t-k .. t-1) | s = 2, 4, 6%, k = 3 or 5 | Alaska-like (5% of a five-of-six-year average). The drawdown note's rule: one bad year moves it slowly. Year 1: the opening L. |

**Levels.** `share` and `smooth`: 2, 4 and 6% (the brief's 2 to 6%; the note's 5% ceiling sits inside). `gdp`: **assumption** 0.5, 1 and 2% of GDP a year; the brief names no number and I have no reading of the draw the cuts need as a share of GDP in these cells, so these are placeholders for the author's word. A one-part run can read the uncapped cells' replacement draw first and move the three levels to its P50, P90 and P99 if the author prefers levels set from the data. `smooth` runs k = 5 at the three levels and k = 3 at 4% only (one-at-a-time). Units: `share` and `smooth` as a fraction, `gdp` as a fraction of the year's GDP, matching `fund_cap_gdp`'s multiple.

## 3. What a capped year does to the gap

The refused part of the year's replacement draw is **unmet**: `unmet = D - cash - rL` (the quantity the waterfall already carries as `political`, event "unmet"). Three things follow, stated plainly because they decide how the cells read.

1. **The revenue of the cut taxes stays lost.** The taxes are already cut (D is the revenue of taxes already cut); a capped year does not bring them back. The unmet part is simply unfunded: the model has no other payer. It is not carried forward as a claim (**assumption**; a deferral that carries unmet into next year's D is the alternative, listed in section 8, and is not built).
2. **It counts as a gap on the failure axes.** The three axes (382c) call a path-year a breach when the gap exceeds 0.01% of GDP. A flow cap therefore **creates breach years by construction** whenever it binds: the rule trades a later, deeper failure (L empty) for earlier, shallower ones. The study cannot show a flow cap "ends" failure; it shows whether the failure moves to a shape the author prefers (lower severity tier, fewer path-years, longer runway). The report says this in its first paragraph.
3. **L keeps what is not drawn.** The undrawn amount stays in L (earning the return), so a capped year raises the next year's L and F_t for `share` and `smooth`.

## 4. Interaction with the stock cap (391c)

The release of the excess above the stock ceiling is a draw toward replacement, so it is inside the flow ceiling (section 1). Where the flow ceiling is below the excess, the rest stays in L above the stock ceiling and is released next year: the stock cap becomes a target the fund may exceed for a few years, never a cliff. The two limits are independent levers: cells cover the flow rule alone, the stock cap alone (391c's own cells, as the check) and both. The identity (section 7) covers each pairing. The 391c finding bounds the useful range of the stock cap here: only a large cap (5 x GDP, and perhaps 3) kept most of the uncapped council's benefit, so **assumption**: the stock-cap values are `none` and 5 x GDP unless the author names others.

## 5. Interaction with the council

**The unreactive council** (268c) does not see the cap: the cuts run to their schedule, the unmet part is the failure. This is the baseline the rule is read against.

**The proactive council** (364c) reads, before the replaced revenue is paid, the cash `c_t`, L and its own D: `gap_t = D_t - mean(c)`, runway `R_t = L_t / gap_t`. A flow cap breaks the meaning of R: L may be large while only `F_t` of it can be paid, so the council sees runway it cannot use. Two readings, both in the study (**assumption**):

- **R0, as built.** The council is untouched: it reads L and D. It sees the cap only through its own cash and the next year's L. This is the brief's "reads it as it already reads D" taken literally: the unmet part is visible to it only as a persistent gap in `c`.
- **R1, flow-aware.** The council's runway is scaled by the share of the gap the year's flow can fund: `R_t' = R_t x min(1, F_t / gap_t)`, so a flow that covers the whole gap leaves the runway as is, and a flow that covers half halves it (a capped year looks like lost runway). F_t is known when the observation is taken (it depends on L, GDP or past L only). One setting; needs `observe` to take F_t as a fourth argument (S2 touches `Replacement.observe`; `NoHook` and every hook without `observe` are unchanged by the `hasattr` test already in place).

The proactive council's reversals (giving retired taxes back) reduce D, so they shrink the unmet part in later years: this is the route by which a council could turn the flow cap from a failure into a slow correction. R0 against R1 shows how much of that the council finds by itself.

## 6. Cells and axes

288c grid: situations a and b; x 10, 20, 30 at N1 (6 grid cells); 1,000 paths, seed 20261118, 300 years (as 391c).

| dimension | values | count |
|---|---|---|
| flow rule | off; `share` 2/4/6%; `gdp` 0.5/1/2%; `smooth` k5 2/4/6% (and k3 4%) | 1 + 9 (+1) = 10 (11) |
| stock cap | none; 5 x GDP (the author may change) | 2 |
| control | unreactive; proactive base lag 1, R0; proactive base lag 1, R1 | 3 (R1 only with a flow rule on) |

Per grid cell: 11 flow settings x 2 stock caps x 2 controls (unreactive, proactive R0) = 44, plus the proactive R1 rows where a flow rule is on (10 x 2 = 20): 64 settings. For 391c a four-cell, 12-settings-a-cell run took 257 s a one-part job at a peak of 2.4 GB, so one job a grid cell (64 settings, about 6 jobs) is about 20 minutes each, matrix of 6. The cells are read on the three failure axes (382c, the headline driver's `axes`) and the usual rows (L at years 100 and 200, the six and nine retired, binding frequency, unmet size) beside the unreactive baseline and the 391c cells for the same paths. The flow-off rows are the check: they equal 364c's cells (stock cap none) and 391c's (5 x GDP).

New records: `flow_capped` (the year the rule bound), `flow_unmet` (the part refused, % of GDP), and the share of started path-years capped. The study reads: ever-breach, severity tiers, persistence tiers, lowest runway, the share of years capped, the cumulative unmet as a share of the cumulative D, and the retired shares.

## 7. Plan for S2 (not started)

- `model/model_v3/core/flow_rule.py`: `flow_setting(levers)` (validates; refuses an unknown form, a level at or below 0, `smooth` k below 1) and `ceiling(form, t, L, gdp, hist)`; waterfall gets the `room` argument in `replace()`, the planned draw and the release. Budget: a new file with its row in `architecture.md`; the waterfall gets a few lines (its budget is 295 now; it may need a raise, with totals).
- Lever `flow_cap` in `levers.json`, `lever-register.md`, `parameter-provenance.md` **and** `.csv`, `lever_smoke.json`; `pace.md` gets a short section.
- Tests: (a) **identity**: rule off equals today bit for bit, for the plain waterfall, with the 391c stock cap, with each council hook and the watching control; (b) **a ceiling above every draw** (a huge `share`/`gdp` level) equals off; (c) **by hand**: one path, one year, each form's F_t, the split between rL, pl and release, and `unmet`; (d) the undrawn part stays in L; (e) R1's scaled runway by hand, R0's equals 364c's with the rule off; (f) refunds, S top-up and cost are never limited (an unpaid refund cannot be created by the rule).
- Tripwire: expect only `levers_sha256` to move; re-pin. Provenance CSV row first (the 391c lesson).
- S3: a driver `results/396c-flow-limited-fund/run.py` on the headline driver's cells, a workflow `flow-limited-fund.yml` (dispatch/`[smoke]`/`[run]`), a one-part run first, then the full matrix; report `results/396c-flow-limited-fund/report.md` choosing no setting.

## 8. Questions for the author

1. **Levels of the `gdp` form** (0.5, 1, 2% a year are placeholders): set from the data (a one-part read of the uncapped draw first) or fixed as written?
2. **Does the unmet part stay lost** (as written), or should it be carried into the next year as a claim (a deferral)? The deferral makes the rule a smoother rather than a cap and changes what a "gap" is; I have not built it.
3. **R0 only, or R0 and R1** (the flow-aware runway)? R1 changes the council's `observe` signature; R0 alone needs no council change.
4. **Stock-cap values to cross with:** `none` and 5 x GDP, or others from the 391c reading?
5. **Is the release inside the flow ceiling** (section 4)? The alternative is that the release is exempt (the stock cap pays out whatever it frees, the flow ceiling limits only the council's own replacement and the planned cut).
6. **Replace or sit beside the runway signal** (the brief's Ask): here it sits beside it, and R1 is the only place the two meet. A rule that replaces the signal (the council turned off, the flow cap the only control) is the unreactive column and is in every grid cell.

## 9. The author's rulings (2026-12-13) and what they change

1. **`gdp` levels are set from the data.** A one-part Actions read of the uncapped unreactive and proactive cells (the draw toward replacement as a share of GDP: P50, P90, P99 of the path-year maxima) comes first; the three `gdp` levels are then chosen from it and written into the driver before the matrix. The `share` and `smooth` levels stay 2, 4, 6%.
2. **The unmet part is carried into next year** (a deferral, not a loss). It changes section 3: a carried amount `U_c` is added to the next year's replacement target (`D + U_c`), paid by the same order (cash, then L, inside that year's room). It is **not** added to D itself (D, the council's record of revenue already replaced, is unchanged; adding the carry to D would count the same pound twice). A year's gap on the failure axes is still the year's unmet part (carry paid late does not erase the earlier breach year). Records: `flow_unmet` (the year's refused part) and `flow_carry` (the balance carried at the year's end).
3. **R0 and R1** both run (section 5).
4. **Stock cap values:** none and 5 x GDP, as suggested.
5. **The release is exempt from the flow ceiling** (the option that does not count a pound twice: a pound above the stock ceiling is released by the stock cap's own rule and is not also charged to the flow room). The ceiling limits the replacement draw and the planned draw only. Section 1 and 4 read accordingly.
6. The flow rule sits beside the runway signal.
