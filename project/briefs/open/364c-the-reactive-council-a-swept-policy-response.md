# 364: The reactive council: a swept policy response beside the unreactive baseline

- **Status:** hold; the author discusses the 288c results first (2026-12-12)
- **Agent:** 6
- **Needs:** none
- **Length:** 3
- **Asks:** none
- **Author/date:** K. Ogata with the guru, 2026-12-11
- **Depends on:** 288c (the unreactive baseline), 361c (done), 359c (done); `model-specs/pace.md`; OA-20261211-01
- **Read:** `model-specs/pace.md`; `model/model_v3/core/replacement.py`, `core/waterfall.py`, `core/threshold.py`; `results/fund-cap-trace/report.md`; `results/fund-cap-fix/report.md`; `project/inbox/from-openai/OA-20261211-01-reporting-severity-and-assumption-direction.md`; `model-specs/lever-register.md`

## Goal
Today the council does nothing but a fixed pace x on a fixed rate schedule, with the fund's pause rule (a step only if L >= p L*), the stall hold (256c) and `pace_carry`. It never re-tunes rates, never slows the pace smoothly, never reinstates a retired tax, never sets a new rate on a bad year. The author (2026-12-11) considers a policy response critical: real councils react, and an unreactive council overstates how often a shortfall persists. 288c is the labelled unreactive baseline. This brief adds a council that reacts, as a swept parameter, so the map shows what a response buys. Nothing is chosen: the gain is a council parameter and zero is the unreactive case.

## Design
Part 1, a reading (analysis, no model change): from 288c's first run and the 359c and 361c reports, where shortfalls start and how long they last (the severity outputs of 288c), so the response is designed against what actually fails: the fund's stock running out under a permanent flow (361c), the lag between a bad run of returns and the next step, and the payer share eroding.
Part 2, the levers (a model change, off by default, byte for byte when off). A reaction rule with three parts, each its own lever, each swept, each with a gain (0 is off), a lag in years and a bound:
- **Pace response:** the planned step scales with the fund's ratio L / (p L*) (a smooth ratio in place of the on or off pause), from full at a ratio of 1 or above down to zero at a lower bound; gain sets the slope.
- **Rate response:** the wealth-tax schedule's ceiling `tau_m` (or the take on payers) is raised, with a lag and a bound, when the relief falls short of the revenue replaced plus the running cost for a stated number of years; unwound when the fund recovers; a political cost is recorded (the rate rise as a share of the base).
- **Reversal:** a retired tax is reinstated (share phi reduced) when the shortfall persists beyond a stated number of years or amount of GDP; the reinstated revenue and the years are outputs.
Each rule reads only information the council would have (the fund, the year's receipts, the gap so far), never the path ahead.
Part 3, the study (Actions): the 288c grid (x 5, 10, 20, 30 by N1, N2, N3, both situations) with each response alone and all three, at three gains each (low, medium, high) and a lag of 1 and 3 years, against the unreactive baseline (288c's cells). Report with the 288c severity outputs (first-breach year, maximum gap, expected shortfall, gap-years, cumulative draw, completion curves), and say what each response costs (rate rise, reinstated revenue, slower completion). Do not choose a gain.

## Stages
- S1: Part 1 (the reading) and the design note for the author, read before any model change
- S2: the levers, spec, tests, tripwire re-pin; defaults byte for byte
- S3: the study on Actions, read, `results/reactive-council/report.md`, the change report

## Touches
`model/model_v3/core/replacement.py`, `core/waterfall.py`, `core/threshold.py` (or a new core file, budget in `architecture.md`), `levers.json`, `model-specs/lever-register.md`, `model-specs/pace.md`, `model/model_v3/lever_smoke.json`, tests, `results/reactive-council/`, the tripwire baseline.

## Acceptance criteria
- Every lever off is byte for byte the unreactive result; budget and tripwire pass.
- A hand case per response; the response reads only information available that year.
- The study table against 288c's baseline cells, with severity, cost of the response, and no chosen gain.

## Checks to run
`python3 project/tools/check_agent_docs.py`; the model tripwire; `tests/model/model_v3/test_budget.py`; `tests/model/model_v3/test_lever_register.py`; the model suite.

## Out of scope
Choosing a gain or rule; changing the unreactive baseline; the capital-allocation levers A and K (stage two); the cap (361c: no setting works).

## Open questions
- Which of the three responses the author considers politically available (the reversal in particular): the guru asks at S1.

## Implementation notes
<!-- progress:start -->
- **Done:** nothing yet.
- **Next:** hold until 288c's first run is read.
- **Decisions:** none.
- **Gotchas:** none.
- **Resume:** none.
- **Not run:** everything.
- **State:** hold
<!-- progress:end -->
