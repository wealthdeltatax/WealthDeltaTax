# 391: A fund-size cap as a council rule: caps of 0.5, 1, 2, 3 and 5 x GDP against uncapped

- **Status:** ready (the author ruled the release, 2026-12-12)
- **Agent:** 5
- **Needs:** none
- **Length:** 3
- **Asks:** none
- **Author/date:** K. Ogata with the guru, 2026-12-12 (after the 364c, 370c, 378c retirements)
- **Depends on:** 383c (done: why L grows); 361c (fund-cap-fix); 364c (the council control)
- **Read:** `results/fund-size/report.md` (S1 to S3); `results/fund-cap-fix/report.md`; `results/fund-cap-trace/report.md`; `results/proactive-council/design.md`; `model-specs/lever-register.md` (fund cap, council control); `project/inbox/from-openai/OA-20261212-01*.md` (no universal size threshold)

## Goal
383c answered why L reaches 1,000% of GDP: it grows from return compounding (median return 4.77% against GDP growth 1.57%), not from the pause rule or the cap, and the reactive council leaves L untouched where nothing failed. What 383c did not do is test a rule that limits the size. This brief sweeps a fund-size cap as part of the council's rule and reads it on the three failure axes beside the uncapped baseline.

## Design
Caps as multiples of GDP (the existing `fund_cap` is a multiple of L*, so a GDP-denominated form is added): 0.5, 1, 2, 3, 5 x GDP and uncapped, applied to the proactive council (364c) at its base control and lag 1, and to the unreactive council as a reference. Today `fund_cap` is refused while the council control is on (364c); S1 lifts that refusal for this form only and says what else it touches. Release of the excess is by the author's ruling (Asks), with the existing 361c modes as the starting set (`replace`, `rebate`, `replace_safe`). Read: the three axes, the retired share at years 100, 200 and 300, L's year-100 and year-200 medians, and how often the cap binds. The author's earlier finding stands: no universal threshold exists (OA-20261212-01; Alaska about 125% of GDP, Norway about 385% reported, unverified), so the sweep reads what each cap costs and buys and sets no figure. Flow-limited designs (a cap on spending out of L) stay out of scope.

## Author ruling 2026-12-12 (release)
Fund above the cap is released as faster replacement (the existing `replace` mode only; `rebate` and `replace_safe` are not swept). The proactive council's rules still apply on top: it reads cash, L and its own D, its signed pace and reversals (pro rata reinstatement), lag, bands and anti-oscillation parts work as in 364c; the cap adds an extra source of replacement and does not turn the council off. S1 states how a cap release and a council reversal interact in the same year (guru default: a reversal wins, the cap release is skipped that year) and tests it.

## Touches
`model/model_v3/core/` (the cap in GDP terms, the council refusal), `levers.json` (a new lever form), `model-specs/lever-register.md`, `runner.py`, `conftest.py` layer table, `architecture.md` budget rows and totals, the tripwire baseline, a study driver and caller workflow, tests (see the Touches checklist in `brief-template.md`).

## Stages
- S1: the cap form, the refusal lifted, tests, the tripwire re-pin. Checkpoint: pushed; check: a cap above L changes nothing (identity)
- S2: the study on Actions (one part first, chunk 1000, three workers), `results/fund-cap-council/report.md`

## Acceptance criteria
- With the cap off or above L the council cells equal 364c's cells for the same paths (a test).
- Every cap and release mode is in the grid or listed with its reason; the report reads each cell against the uncapped cell and the unreactive baseline.

## Checks to run
The cap tests; the identity check; the tripwire; the Actions run.

## Out of scope
Choosing a cap; the threshold as a control (386c); flow-limited caps; an equity allocation of L.

## Open questions
The Asks: what the excess does. Answered (ruling above).

## Next in this agent's plan (guru, 2026-12-12 night)
The author is away; the guru merges only when the author asks, so do not wait for a merge. When this brief is finished (its PR open, its checks read, its progress block set to review), start the next brief on the list at once and keep going down the list:
1. 396c flow-limited fund rule (`project/briefs/open/396*`)
Rules for the run of work: (1) If the next brief's Needs are not merged yet, stack: branch from your own open PR's branch, and say so in the PR; if the Need is another agent's, do the part of the next brief that does not need it (its S1 design note or reading), push it, and go to the one after. (2) Stop at any stage that says it stops for the author or the guru (a design note to be accepted, a grid to be approved, a ruling): push it, set the progress block to say what waits and for whom, and move to the next brief. (3) Mode: Automated (`AGENTS.md`, Modes): wait on your own runs by that schedule (1, 5, 15, 30 minutes, then hourly), read them, and go on. (4) Update every brief's progress block as you go; if all remaining briefs are blocked, write what blocks each in your last progress block and stop.

## Implementation notes
<!-- progress:start -->
- **Done:** S1. Lever `fund_cap_gdp` (off, or a multiple g above 0 of GDP; not with `fund_cap`): `waterfall.cap_setting` returns `dict(multiple, use, gdp=True)`; the release is `X = max(L - g x GDP_t, 0)` under the same gates, modes and records as `fund_cap` (the L*-form's dict and records are unchanged). With `council_control` on the GDP form is allowed (`Replacement.cap_cut(t, X, council_ok)`; the L*-form still raises) and the release is an extra source of replacement on top of the council's pace. **Interaction (tested):** a year in which the council's level is a reversal (f below 0) skips the release (`Replacement.reversal(t)`); L keeps the excess and the pounds withheld are the new record `cap_skipped` (T, P; GDP form only). Tests `test_fund_cap_gdp.py` (setting and refusals; the ceiling by hand; a cap above L changes nothing with the council on and off, every shared key equal; a binding cap with the council adds cuts, a skipped year releases nothing and is a reinstatement year, deterministic). Touched: `core/waterfall.py` (budget 275 to 295), `core/replacement.py`, `levers.json`, `lever-register.md`, `parameter-provenance.md`, `fund-cap.md` (a section), `lever_smoke.json` (one entry), `architecture.md` (the waterfall budget and the totals, the new test row), tripwire baseline `levers_sha256` re-pinned (the only difference: legacy, evaluation and the pack tree held).
- **S2 done:** driver `results/fund-cap-council/run.py`, `tables.py`, `.github/workflows/fund-cap-council.yml`; smoke run 49015908654 green, one part first (49031351377, 257 s, peak 2.4 GB a job), then all four cells (a and b, x 10 and 20; levy N1; 1,000 paths; 12 settings each) in run 49031873345, green, decoded per job with the new `decode_read.py`; data and the report in `results/fund-cap-council/` (`report.md`, `data/`). The uncapped rows equal 364c's cells in all eight comparisons. Result: every cap breaks the unreactive council (99.7 to 100% of paths breach, L spent); the proactive council keeps L near the cap but breaches in 43 to 100% of paths at caps up to 2 x GDP; only 5 x GDP at x 20 stays near the uncapped failure rate (2.7% against 0.2%) and gives back about a third of the retirement at year 100.
- **Next:** review.
- **Decisions:** the assumptions ledger row N24 is not edited (the dashboard page reads the ledger and its committed page would need rebuilding); the GDP form is in `lever-register.md` and `fund-cap.md`. The GDP form keeps the L*-form's gates (S at target, live unit, the promise floor, deferred refunds).
- **Gotchas:** custom hooks that override `cap_cut(t, X)` still work (the new keyword is passed only for the GDP form).
- **Resume:** none.
- **Not run:** other levies and paces (x 5, 30; N2, N3); no `[run]`; no headline-size run.
- **State:** review
<!-- progress:end -->
