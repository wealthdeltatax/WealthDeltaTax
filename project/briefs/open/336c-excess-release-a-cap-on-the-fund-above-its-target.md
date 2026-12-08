# 336: Excess release: a cap on the fund above its target

- **Status:** ready
- **Agent:** none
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
- **Done:**
- **Next:**
- **Decisions:**
- **Gotchas:**
- **Resume:**
- **Not run:**
- **State:** ready
<!-- progress:end -->
