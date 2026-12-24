# 479c S2: the design of the whole WDT as one experiment

A design only: no run, no model change. It builds on `wiring.md` and `gaps.md` and on the author's answers of 2026-12-21. Items marked **proposed** are the agent's, not yet ruled.

## 0. The author's answers

- The council moves the fund target, the approach speed, x, the rates (both ways), the threshold (start high, come down), and s, n, p. The retirement order is fixed.
- Two extreme councils are shown: fastest cuts and lighter tax.
- A tax not retired by year 300 is not a breach; strategies that take that long are noted.
- Refunds are the strict rule. A retired tax the fund cannot replace is recorded apart and set against speed.
- GDP and returns are resampled from historical years, with named stress cases.

## 1. What is recorded as failure

| name | meaning | rule | code |
|---|---|---|---|
| tier 1 | L pays a refund, nothing left unpaid | design failure | `l_backstop` and not `refund_unpaid` (`core/waterfall.py:320-321`) |
| tier 2 | S and L cannot pay | the breach | `refund_unpaid`, plus `gov_draw` under `backstop`, `deferred` and `claim_lost` under `capped` |
| replacement shortfall | a retired tax the fund cannot replace | reported, not strict | `unmet`, at above 0.01% and above 1% of GDP |
| unfinished | not retired by year 300 | reported | share of paths; a median of "over 300" is printed as such |

The default promise regime `rule` (no backstop) is used, so tier 2 is not hidden by the Treasury.

## 2. The council

### 2.1 What it sees

Past and present only: cash, S, L, D, receipts, its own published steps, last year's events. Never the future. Lag 1, 2 and 3 years; 0 is a labelled comparison.

One new signal, the **funding level** `z = F / F_target`, F = S + L, trailing 3-year mean. **Proposed** target forms, compared as part of the policy:

| form | F_target | note |
|---|---|---|
| T0 | none: the runway only | today's council, the baseline |
| T1 | m years of (D + the next steps), never below s x A | a cover target; m in {10, 20, 30} |
| T2 | k x F*, F* = max(D_full - T, 0) / p, never below T1 at m = 10 | break-even on the completed plan; k in {1.0, 1.5} |

F* is built on the **completed** plan. On the current D it is near zero early, the cause of 450c's 100% breach (`core/fund_gap.py:58-71`). 456c's late cap on the completed plan still broke replacement by year 300 on about a third of paths, so T2 is a candidate, not a safe choice.

### 2.2 What it moves

| lever | range (**proposed**) | how |
|---|---|---|
| retirement step | -x_max to +x_max, x_max in {5, 10, 20}% of a tax a year | today's f times x, with a larger menu |
| rate multiplier | floor to the 100%-of-gain cap | exists (`core/threshold.py:149-161`), floor 1.0 by default |
| threshold | starts at w_start times the end value and falls on a calendar; the council can slow or hurry it | `core/threshold.py` `descending` and `controlled`; combining them is new |
| levy tau_h, tau_f | base to tau_m | `core/levy.py:71-91`, made to read `z` |
| release above the target | share of the excess a year | existing release hook (`core/replacement.py:362-386`) |
| s | {3, 6} x A as a floor | per scenario; n and p fold into the target |

Start of the threshold: w_start 4 (386c's top) and 67 (about 10 million pounds, `core/threshold.py:10`), 30 years down, `slow_late` and `log_linear`. Indexation stays GDP per head; `asset` is a labelled sensitivity. Verification is shown at 0, 5 and 10%, never one value.

### 2.3 Policy classes

One priority order each, one instrument acting at a time. A dead band of ±20% on `z` and a 3-year dwell after a reversal of direction stop oscillation.

| condition | **Fast** (fastest cuts) | **Light** (lighter tax) |
|---|---|---|
| tier-1 event last year | pause at once | pause at once |
| strain: z < 0.8 or runway < r_low | pause; then hurry the threshold down and raise rates and levy; then reinstate | the same |
| surplus: z > 1.2 | step up; release above target; after all are retired, lower rates, then slow the threshold's fall | lower rates to the floor; slow the threshold's fall; then retire |

Light's rate floor: 0.75 and 0.5. Fast is also bounded by 0.75 after completion. That gives **Fast, Light-75, Light-50**, each with T0, T1 or T2: nine policies, plus the baseline (today's pace-only council).

Parameters swept per policy: x_max, the target's m or k, lag. Fixed: the band, the dwell.

## 3. Scenarios (unknown, never chosen by the council)

### 3.1 Windows

Three axes: mean length, share synchronised, share staggered; annual lines are the remainder. Six points:

| point | mean length | synchronised | staggered | why |
|---|---|---|---|---|
| W0 annual | 1 | 0 | 0 | today's default |
| W1 short stagger | 2.2 | 0 | 0.4 | likely mild |
| W2 even stagger | 3.6 | 0 | 0.8 | middle |
| W3 long stagger | 5.2 | 0 | 0.9 | long end |
| W4 long sync | 5.2 | 0.9 | 0 | bad timing |
| W5 n2 sync | 2 | 1 | 0 | raised the peak refund in all 30 cells of run 11 |

W0 to W5 are named mixes the lever already takes (`core/window.py:12`). Points between them need a share vector (gap G9). Run 11's premium arms stay out: the premium is not calibrated.

### 3.2 Economy

- **Composition and wealth growth:** situations a and b, never pooled. They bundle both; separating them needs a new lever and is left out.
- **GDP and returns:** resample blocks of historical years, the same years for both, mean block 3 and 10 years. New code: `block_bootstrap` covers returns only (`core/returns.py:66-75`). The series lacks 1940 to 1946.
- **Fund return level:** 3.5, 4.74, 5.5% as a shift on the fund only (run 10's patch, made a lever). Households keep the drawn path: a stated limit.
- **Lag:** 1, 2, 3.

Full grid: 6 windows x 2 situations x 3 returns x 3 lags = 108 cells.

### 3.3 Named stresses

| | stress |
|---|---|
| X1 | the 1929 to 1933 or 2007 to 2009 years replayed at year 5, 30 or 100 |
| X2 | 20 years of low growth and low return |
| X3 | wealth growth 0.5% for 40 years (308c's A3) |
| X4 | W5 with X1 |
| X5 | W4, fund return 3.5, lag 3, X2 |

A replay year is a scenario the council does not see coming.

### 3.4 How many paths "no breach" needs

With 0 breaching paths in N independent paths the 95% upper bound is about 3 / N: 0.3% at 1,000, 0.1% at 3,000 (three seeds), 0.03% at 10,000. A report prints "0 of N (at most 3/N)", never "no breach". The policies recommended are run at 10,000 paths on their five worst scenarios. The bound is about this model's paths, not the world.

## 4. The stacked arm and the interactions

Instruments: P pace with x, R rate two-way, H threshold, L levy, C release, G target signal. Baseline: P only. Full: all six. **Add one** to the baseline (5 arms), **leave one out** of the full (5 arms; P is never left out), plus baseline and full: 12 arms, run for Fast and Light-75.

| expected interaction | why | how it is read |
|---|---|---|
| synchronised windows x large x | lumpy refunds meet a fast commitment | tier 1 on W4, W5 by x_max |
| release x reserve floor s | release drains what the floor holds | tier 1 by s with C on |
| release x lag | a late reversal after a released fund | shortfall by lag |
| lower rates x target | less revenue raises the fund needed | completion year and z |
| threshold x rates | both change receipts from one signal | action counts, reversals |
| levy x foreign share | the levy's yield rests on uncalibrated rows | ribbon on I-D7j |

The gate (431c) stays outside the stack and runs as one extra comparison arm: it does the job of the strain rule another way.

## 5. Outputs

### 5.1 Headline: speed against breach

For each policy and scenario: across, the year all nine are retired (P50, P90, "over 300"); up, the share of paths with tier 1, tier 2 and replacement shortfall, each apart. The median is shown **beside the worst**: the worst scenario and the P99 path. Fast and Light frontiers on one figure, a and b apart.

### 5.2 Against what run 12 already lists

| need | in run 12 (461c)? | add |
|---|---|---|
| burden pair, block, fund size, funding mix (R6), stability (R7), payability (R8), equity (R9) | yes | read them for each policy |
| action count (R10b) | rate changes only | count and size per instrument; reversals |
| realised over legislated receipts (R10a) | yes | |
| tolerant zone and declaration haircut | arm R12b and 478c | the recommended policies only |
| tier 1 and tier 2 apart | no | section 1 |
| years to the fund target; years with z outside the band | no | new |
| share unfinished at 300 | as never-nine | print "over 300" |
| rate multiplier, threshold and levy paths | no | P10, P50, P90 by year |
| revenue given up by lower rates, and years added | no | Light against Fast on the same paths |

## 6. Build, cost and run plan

### 6.1 What must be built first

| step | gaps | size |
|---|---|---|
| B1 record tier 1, per-instrument actions, paths of levers | G1, G11 | S |
| B2 historical blocks for GDP and returns; fund return lever | G8 | M |
| B3 funding level, targets, release share | G2, G3, G4 | M |
| B4 priority rule over the instruments | G5, G7 | M |
| B5 threshold calendar plus council adjustment | | S to M |
| B6 window share vector (only for points beyond W0 to W5) | G9 | M, optional |
| B7 year-by-year stepping of rates and threshold, in place of passes | | L, a choice below |

Each lever is off by default with a neutrality test and a smoke file.

### 6.2 Cost

Units as run 11's "about 40 to 45 runner-hours": seconds per cell of 1,000 paths and 300 years, summed. A pace-only cell takes about 45 to 55 s. With rates or threshold on, 399c took 230 to 1,300 s (median near 600) because the walk repeats until the council's levels settle (`results/399c-multi-instrument-council/cells_core.csv`, `wall_s`). Windows, blocks and combined rules are **not timed**; R0 does that.

| run | what | cells x seeds | hours at 600 s | decides |
|---|---|---|---|---|
| R0 pilot | one of each kind, timed; unsettled paths counted | about 12 x 1 | 2 | the budget, and B7 |
| R1 scenarios | baseline council over the full grid and X1 to X5 | 118 x 3 | 6 (pace only, 55 s) | which scenarios bite |
| R2 policies | 9 policies x 8 scenarios | 72 x 3 | 36 | 2 or 3 policies |
| R3 stack | 12 arms x 2 policies x 8 scenarios | 192 x 1 | 32 | what each instrument adds |
| R4 confirm | 3 policies x 36 scenarios | 108 x 3 | 54 | the frontier |
| R5 tails | 3 policies x 5 worst, 10,000 paths | 15 x 10 | 25 | the breach bound |
| **total** | | | **about 155** | |

The eight scenarios of R2 and R3 are picked from R1: two central, four worst, two stresses. The brief's figure of about 2,000 runs matches this plan's cell-seeds in order of size.

155 hours is over three times run 11. Ways down: **B7** (if a walk-side cell then costs near a pace-only one, the total falls to about 20 hours, an estimate that R0 must test); drop R3 to Fast only (-16); R4 on two policies (-18). **Proposed:** build B1 to B5, run R0 and R1, then decide B7 and the rest.

### 6.3 Where it lives

Its own briefs, after run 12, not inside it: run 12 confirms sources on the unchanged model and should stay comparable with run 11. Order: build (B1 to B5), R0 and R1, then R2 to R5. Run 13 (475c) then adds behaviour to the chosen policies.

**Where 475c's responses plug in:** base erosion on receipts before the fund (`core/revenue.py:540`); saving and risk on household returns (`core/effects.py:82-89`); price impact on the fund return (`core/asset_base.py`, `return_size`); growth feedback on the GDP path (`core/effects.py:92-97`). Each changes what the council sees, never how it decides.

## 7. For the freeze (438c)

Freeze: the failure definitions of section 1; the information rule (past and present, stated lag); the lever list and which are the council's; the fixed retirement order; the scenario axes and their points; the outputs of section 5; 30 death-calendar phases.

Do not freeze: any policy, target form or floor before R2 to R4 are read; the window premium; behavioural responses.

Exclude from any council arm, or make causal first: `fund_size_rule`, `ringfence`, the runway gate's whole-run growth and `promise_k` above 1 (`wiring.md`, point 4).

## 8. Limits

- One price for a pound of fund: no market response unless the size effect is on.
- The wealth path inside a window does not feel the deferral (`core/window.py:3-4`).
- Situations a and b bundle composition with growth.
- A resampled past holds no shock worse than its own years; the stresses cover only those named.
- Ranges marked proposed are starting points for R0 and R1, not findings.
