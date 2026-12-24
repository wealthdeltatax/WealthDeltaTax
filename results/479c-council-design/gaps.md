# 479c S1: the action set, the gaps and the tier-1 flag

Read `wiring.md` first. Sizes are estimates from reading the code, not measured: **S** a lever or driver change of under about 50 lines with its neutrality test; **M** 50 to 150 lines, one module; **L** more, or a change to the household walk or kernel.

A change on the waterfall side (pace, levy, cap, targets) reads only the past by construction and costs one pass. A change on the walk side (threshold, rate, anything a household's assessment reads) needs the fixed point over passes (`runner/runner.py:325-364`), so it costs several runs of the walk.

## The question for the author: which levers does the council move?

**Answered 2026-12-21; `design.md` section 0 holds the ruling.** Below is the split as proposed before the answer: the author also moved the target, approach speed, x, rates both ways and s, n, p to the council.

Proposed split (the guru's and author's to change):

| group | levers | reason |
|---|---|---|
| **A. Council moves every year** | pace, pause and reversal; threshold ladder; rate ladder (up only); levy top-up; the release above a fund target | all named by the author; all but a target rule exist |
| **B. Set once per scenario cell, compared as policy classes** | the fund target and its approach speed; x; reserve s, n, p; retirement order; rho; indexation; schedule shape; levy base rates; backstop regime; safe share | design choices that nothing shows need yearly movement |
| **C. Unknown, swept** | window mix; asset and route mix; GDP growth; fund return; control lag; verification rates; size effect on the return | not the council's to choose |

Three decisions are needed:

1. **Is the split above right?** In particular: threshold and rate in A, although 386c and 399c found they add nothing beside the pace and cost payers or revenue when they loosen; and verification in C, although the author may see it as a council action.
2. **What counts as a breach?** The author's two tiers are about refunds. The studies' "breach" is something else: replaced revenue not raised, above 0.01% of GDP in run 10, run 11 and 364c (`results/364c-proactive-council/run.py:37`) and above 1% in 450c and 456c. Proposal: record three things and never merge them: tier 1 (L pays a refund), tier 2 (S and L cannot), and the replacement shortfall at both thresholds. Is the replacement shortfall also a promise that must hold strictly, or an outcome to trade against speed?
3. **Is tier 1 "L pays a refund"?** S pays every refund first, so "S is drawn on" happens in any refund year. The reading here: tier 1 is L paying because S ran out, with nothing left unpaid.

## The action set

| lever | today: who sets it | moves, when, signal | could the council move it? |
|---|---|---|---|
| pace and reversal | council | the step, yearly, runway | it does |
| threshold | ladder, off | base, yearly, runway to t-1 | yes, built. S to stack |
| rates | ladder, off; schedule per cell | receipts | multiplier built. Schedule shape (k, tau_m) by year: L |
| levy rates, unattributable and foreign | per cell (tau_h = ratio x tau_f); top-up off | M1b, yearly, last shortfall | partly built. A two-way rule on the runway: M |
| fund target size | a cap form per cell, off | release at year end | M: a causal target rule on an existing release hook |
| approach to the target | 409c phase two, off | caps f | exists; a smooth share-of-excess release: S to M |
| release to the Treasury | **none**; `rebate` goes to payers, `debt_paydown_share` retires debt from the opening fund | | S: a third `cap_release` use |
| retired-tax order | per cell | which tax is cut | M; only matters under the `share` pace |
| indexation | per cell (`threshold_path.index`) | W_min | L to move by year |
| rho, the kept part of the last three | per cell | the cap on phi | S to M: the cap is already a column per year (`repl:210`) |
| verification rate | register rows I-D14a, b (exogenous) | receipts, understating | L: the walk would need a yearly rate and the fixed point |
| fund risk allocation | register row I-D14f, `safe_share` (`runner/runner.py:406`) | the fund's return and spread | M: the return is mixed once before the year loop (`wf:163`) |
| backstop or Treasury draw | `promise_regime` per cell; the default `rule` has none | pays what S and L cannot | a regime, not a yearly action. Exists (`wf:116-124,221-223`); output `gov_draw` |
| opening fund or seed | **none** as a lever; `S0`, `L0` are function arguments for tests (`wf:147`, `core/revenue.py:540` does not pass them) | | S: one lever. A scenario, not an action |
| market response to fund size | per cell (`return_size_effect` on or share, 401c, 413c), off | the fund's mean return | exists as an unknown to sweep. No new code |
| route mix | register rows I-D14 | what can be misdeclared, windows | not a council action |
| step gate | rule, off | blocks and reinstates | exists; 456c: no breach above 1% of GDP at its reference cell, at the cost of never-nine paths. A candidate policy class |

## Gap list

| # | missing | what to build | size |
|---|---|---|---|
| G1 | tier 1 in the study outputs | export the flags (below) | S |
| G2 | the council reads S and shortfalls | a reaction on a tier-1 event or S below a share of S*: hold or step down | S to M (`council.observe` and `repl.observe`) |
| G3 | a fund target the council steers to | a causal target (years of D, or share of GDP) with a signal in the pace rule | M |
| G4 | returns funding faster retirement | release a share of the excess above the target into cuts, with a stop on breach (named as next study in 456c, not built) | S to M |
| G5 | one stacked "full design" arm | the instruments together. Threshold, rate and pace already combine (399c). Gate, cap and top-up with the ladders: I found no study running them together; the cap is refused in its L* form with the council (`repl:266-267`) | M, mostly checks |
| G6 | causal versions of the size rule and ring-fence, or their exclusion | replace whole-run stress with trailing windows | M, or zero if excluded |
| G7 | levy rule in both directions | tau_h and tau_f on the runway, with a floor at the base | M |
| G8 | fund return as a lever | the sweep is a driver patch (`results/415c-run10/run.py:139`, `r + shift`). The return shares its draws with household wealth | S for a lever; L for an independent return process |
| G9 | window mix as three axes | `assessment_window` takes named mixes only (`core/window.py:12,18-32`); a share vector and a synchronised share are needed | M |
| G10 | windows with the legacy arm and an annual kernel | windows settle cash only (household arm); the wealth path does not feel the deferral | L; state as a limit instead |
| G11 | the action count | level changes are kept for pace (`council.result`) and the ladders (`raw.thr`); top-up, gate and release counts need summing in the driver | S |

## The tier-1 flag

**Recorded in the model.** Each year and path (`wf:320-327`):

- tier 1: `l_backstop_flag`, `_n`, `_year` (L paid a refund, `pL > 0`), with the amount `dL_refund`. It also fires in a tier-2 year, so tier 1 alone is `l_backstop` and not `refund_unpaid`.
- tier 2: `refund_unpaid_flag`, `_n`, `_year` (unpaid after S and L, **before** the year's receipts). A claim the same year's receipts then pay still counts.
- near tier 1: `s_zero_after_refunds` (S emptied), and `l_tops_s` (L restores S, not a refund draw).

Two regimes change the meaning, and a design must say which it uses:

- `backstop`: the government pays before a refund counts as unpaid (`wf:221-223`), so tier 2 should count `gov_draw` too.
- `capped`: a deferred claim is not in `due`, so it is not flagged (`wf:213-217`); count `deferred` and `claim_lost`.

**Not in the outputs that matter.** The run 10 cell rows keep `unpaid_refund_paths_pct` and `backstop_paths_pct` (that one is the Treasury draw, not tier 1) (`results/415c-run10/run.py:260-261`). The runner reports the draw on L as a percent of GDP (P13, `runner/out_revenue.py:87`), not a path share. **Cost: S**, a few lines in the next study driver; no model change. No frequency of tier 1 in the council arm can be quoted from run 10 or 11.
