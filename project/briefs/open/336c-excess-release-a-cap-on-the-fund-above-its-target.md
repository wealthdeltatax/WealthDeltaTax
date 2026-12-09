# 336: Excess release: a cap on the fund above its target

- **Status:** ready
- **Agent:** 3
- **Needs:** none
- **Length:** 3
- **Asks:** none; the council decides, both are shown
- **Author/date:** K. Ogata with the guru, 2026-12-08
- **Depends on:** 213c (the L* target), 304c (fund cost), 313c (promise cover) in flight
- **Read:** `research/notes/OA-20261127-01-fund-caps-and-excess-release.md`; `research/notes/OA-20261127-02-reserve-sizing-and-outflow-cover.md`; `model/model_v3/core/fund_design.py`; `model/model_v3/core/waterfall.py`; `model-specs/lever-register.md`

## Goal
The fund reaches 10^4 to 10^6 % of GDP by year 300 on a 4.7% return against 1.57% GDP growth (317c, 299c), so stock medians are unreadable beyond year 150 and the number is not a design. The author wants a cap: assets above a multiple of the target are released rather than piled up. OpenAI's note finds no sovereign fund with a fixed maximum stock and automatic transfer; the nearest are a target with residual balances invested elsewhere (Botswana), a target ratio with reduced assessments above a threshold (FDIC) and limits on annual withdrawal (Alaska, Norway). This brief builds one lever, default off.

## Design
Lever `fund_cap`: `off` (default, byte for byte) or a multiple c of the target L* above which the excess is released each year. Two release uses, as a second lever `cap_release`: `replace` (the excess pays for faster tax replacement, entering the replacement rule as extra cash) and `rebate` (the excess is returned to payers pro rata to their WDT paid), so the effect is on the pace or on the burden and is not a hidden spend. Never release below L*, never release what the refund promise needs (the 313c cover floor wins). Grid: c in {2, 3, 5, 10} times L*, both uses, in (a) and (b), 300 years. Report the year the cap first binds, the six's and nine's time to full replacement, the net WDT, the unpaid-refund severity and the fund % GDP at years 50, 100, 150, 300. Say plainly whether the cap makes the fund a stable object, and what the release does to the payers' burden in the long run.

## Stages
- S1: the lever and its release rule in the fund design and the waterfall, with the invariants (no release below L*, promise cover first), tests and a lever smoke row
- S2: the study, both situations and both uses, at 200 paths by three seeds
- S3: the report and the change report; the fund on a log axis and to year 300

## Touches
`model/model_v3/core/fund_design.py` or the waterfall file, `levers.json`, `lever_smoke.json`, `tests/model/model_v3/`, `model-specs/fund-design.md` or the nearest spec, `results/fund-cap/`.

## Acceptance criteria
- `fund_cap: off` is the old run, byte for byte; the tripwire holds.
- With the cap on, the fund never falls below L* because of the release; the 313c cover floor is never breached by a release; the books balance (I1 and the rest).
- The report shows where the cap binds, what it does to the six, the nine, the burden and the severity marks, in both situations.

## Checks to run
The model test suite, `tests/project`, the tripwire, the lever smoke.

## Out of scope
Any default change; the headline run; any claim about the real world.

## Open questions
None.

## Implementation notes
<!-- progress:start -->
- **Done:** S1 (levers `fund_cap`, `cap_release`; release in `core/waterfall.py`, cuts in `core/replacement.py`; spec `model-specs/fund-cap.md`; tests; two smoke rows). S2 driver, tables and workflow written, not started. Main merged in (313c, 316c, 335c, 339c, 319c): the release also leaves the refunds the capped promise has deferred (`Dq`) and reads the k-ahead cover floor; budget rows raised (runner 465, replacement 260), total set to the sum; tripwire re-pinned to the merged `levers.json` and PASS.
- **Next:** read the study (run 48261180373), then S3: the report (`results/fund-cap/report.md`), the change report, the fund on a log axis to year 300. The guru merges PR 108 on green `standard-checks` (48258703566 green on the merge commit).
- **Decisions:** where no tax is left to cut, `replace` returns the rest to payers (recorded as `rebate`); a rebate is an aggregate, not relief (M1c excludes it). Author agreed 2026-12-09.
- **Gotchas:** files outside Touches: `core/replacement.py`, `core/revenue.py`, `runner/runner.py`, `runner/fund_switches.py`, the tripwire baseline, `architecture.md`, `.github/workflows/fund-cap.yml`.
- **Resume:** `gh run list --branch code/336-excess-release`
- **Not run:** study 48261180373 started, not read (pushed as an empty commit with [run], no effect on the model; the two checks it also started: standard-checks 48261191348, started, not read). Local, by the guru's instruction: budget, rules, waterfall, effects, fund-cap and promise-floor tests (75 passed), the tripwire (PASS), and a rough run with the cap off against main (outputs equal except `levers_sha256` and the listed override).
- **State:** in progress: study started
<!-- progress:end -->
