# 445: Governing Council chambers: the DR pool and the TP bond

- **Status:** underway; assigned to agent 6 (author, 2026-12-18); split out of 444c S4; S1 pushed (`results/chambers/design.md`, `predictions.md`); guru's rulings G1 to G6 below (2026-12-18); S2 may start
- **Agent:** 6
- **Needs:** none
- **Length:** 2
- **Asks:** none
- **Author/date:** K. Ogata with the guru, 2026-12-18
- **Depends on:** 415c (run 10's base); 434c (the household arm's per-person net positions, merged PR 253); 443c and 444c (read only; this brief does not wait for them and is rerun on their definition if it changes)
- **Read:** `project/brief-suggestions.md` ("Governing Council chambers: what the model should measure for DR and TP", with the TP bond rulings); `results/ldw-household/report.md`; `results/headline/run.py` and `model-specs/household-arm-paths.md`; `project/coverage-gaps.md`

## Goal
Measure what the model can say about two Governing Council chambers from the household arm: who sits in the DR pool and how much of it benefits, and who the TP bond lets in and what it costs them. Measures and ranges only; no chamber design, no legitimacy rule, no paper headline.

## Decisions (author, 2026-12-18)
- DR is a random draw of adults who are neither TP nor FS (mandatory in the draw, serving optional). The DR vote share and the nay threshold are fixed, not tied to population.
- TP membership is a refundable bond: bond = max(floor, b x stated net worth), in cash, held in an index-linked government instrument, refunded at par plus the safe return at any time, cooling-off of at least one year (a council parameter). Forfeiture (harassment, intimidation, bribery, corruption, espionage) is enforced by existing watchdogs and is not modelled. A third party may fund someone's bond, with the statement disclosed at proposal time.
- Bond size, floor, b and the cooling-off are council parameters: swept, no default chosen by the model. Acceptance of drawn service is a labelled switch, no default. The individual is the unit (household net position split equally over adults). A range wherever the evidence gives no single value.

## Guru's rulings on S1 (G1 to G6, 2026-12-18; S2 may start)
1. **FS.** FS is not defined in the repo and the model does not decide it. Keep your reading as a labelled switch: a set-aside share f of adults (0, 1, 5%), taken from the pool pro rata, **f = 0 the base for the checks**, nothing claimed about who FS are. Say in the report that FS is undefined and that f is a stand-in. (The author is asked to define FS; if it is a defined group the switch is replaced then.)
2. **Age.** Accept the death phase as the only age proxy, labelled; add no external age distribution (not a model question here). Say in the report which results would change with real ages.
3. **Join rule.** Right: stake = |net position|, so net beneficiaries and net payers can both join. Report joiners **split by sign** (those who join to defend the WDT, those who join to see it cut), as well as together, with the carry for each; do not collapse them.
4. **Schedule.** Use 434c's two shapes at its solved scales as the rate levels. Do not wait for 443c or 444c. Label the figures "434c schedule, rho = 1" and say that they are rerun on 444c's retired-fraction definition when it merges (a follow-up, not this brief's).
5. **Switches and grid: approved as written.** Acceptance flat (10, 25, 50, 100%), step (s0 0, 500, 2,000, 5,000) and logistic; the materiality cut 0, 500, 2,000, 5,000 (pounds a year an adult, in the model's real pounds; an assumption, labelled); the bond grid floors £50k, £250k, £1m, £5m x b 0 to 20% x understatement u 0, 25, 50% x cooling-off x safe return 0, 1, 2% x cash strict or loose. **No default on any switch**; every table shows the switch next to the number. Strict cash uses the line's non-pension net financial wealth from `decile_composition.csv`; say it is the line's mean, not a person's holding. If the 504 x 20 grid makes the tables unreadable, the report shows the corners and a few cuts and stores the full grid in the CSV.
6. **Path reading: in.** Keep the pool's beneficiary share by period (the 434c bands, years 1 to 10 up to 21 to 30) for DR only. The four time measures (time to 50%, stays at or above, share of years below, longest spell) are 444c's; do not compute them here.

Also: the per-path line records are stored by the convention 434c used (check `results/ldw-household/run.py`); keep a file size the repo can hold and say where the full records live if they do not fit. The tests in section 5 of your S1 stand. Report any prediction scored wrong as a finding, not a fix.

## Design
1. **S1: the grid and predictions (read only), then stop for the guru.** DR: the pool (non-TP, non-FS adults) by decile and age; its beneficiary share (net gainers under the schedule) at each rate level; acceptance as a function of the stake (a labelled switch, no default). TP: the bond grid (floor x b), TP size, its revenue share, its mean net bill, the share of TP who are net beneficiaries, carry against net position, and a flood test (a third party funding many bonds). Predictions written before the run.
2. **S2: the driver and the run** (`[dry]`, `[run]`; the caller from the current template: branch `code/NNN*`, the tag in the concurrency group). Three seeds; per-path outputs stored.
3. **S3: the report.** The measures as ranges, what is no longer comparable with the single-chamber figures, the unknowns named (the acceptance rate, the data for stated net worth), predictions scored.

## Touches
`results/chambers/` (driver, report, tables; workflow `445c chambers`); no model change.

## Stages and session budget
S1 (stop), S2, S3; each ends with a push.

## Acceptance criteria
Every measure above with seeds and ranges; the switches labelled with no default; the predictions scored; the unknowns named.

## Checks to run
`check_agent_docs.py`; `build_lane_plan.py --check`; the driver's tests.

## Out of scope
Chamber design, a legitimacy rule, forfeiture, a paper headline, spouse transfers and defined-benefit schemes, political and practical implementation.
