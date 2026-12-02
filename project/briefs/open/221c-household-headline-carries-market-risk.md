# 221: The household headline run carries market risk

- **Status:** review; part B done 2026-12-02 on `brief/221-household-headline`, not merged: one item for the guru (empty cells at 1,000 paths); pull request 20, CI green
- **Agent:** 5
- **Needs:** none
- **Length:** 2
- **Author/date:** K. Ogata with the guru, 2026-12-01
- **Depends on:** 214c (finding), 121c (the `paths` option)
- **Read:** `results/household-refunds/report.md`; `model-specs/household-arm-paths.md`; `model/model_v3/runner/arm.py` (the `paths` option, `mu`); `model/model_v3/run.py`; `project/decisions.md` entry "214c finding and ruling"; `project/brief-suggestions.md` entry on identity I1

## Goal
Author, 2026-12-01: the steady growth assumption is useful for modelling but not realistic, and S must be stress tested. The headline household run (`run.py --arm household`) therefore carries market risk, so the fund pays refunds and S is drawn. Today it runs fixed class gains: no refund at any grid point, S never drawn (214c).

## Design
**Scope (author, 2026-12-01): market returns only, for now.** GDP growth paths (`gdp_paths`) stay off; they may come later as a labelled comparator, in a new brief.

**Part A: the blocker (may start now; no model change).** Found by 209c: with `paths` on, one grid walk stops on identity I1 (tau_0 0.04, tau_m 0.9, k_ln 2, ratio 0.25, 200 paths, tornado stream, median saving, mid regime; switches off; 50 paths pass). Reproduce it, find the cause, say whether it is the same fault as the `gdp_paths` entry from 148c in `project/brief-suggestions.md`, and how large the gap is against the tolerance. Write `results/household-headline/part-a.md`, set Status to `review` and stop. A fix is not part of A. Never loosen the identity.

**Part B: the default (after 216c and 223c are retired).** Turn the arm's `paths` option on in the headline run (per-path market returns, loading 1, property and physical fixed; `household-arm-paths.md`). The fixed-gains run stays available as a labelled comparator ("no refunds"). The headline outputs change, so this is not byte-identical: name every output, table and figure that moves, re-pin the tripwire and fixtures, and report the old and new headline numbers side by side.
- Cost: per-path evaluation runs more work than fixed gains. Report run time against the quick and rough budgets and the ledger; do not raise a budget without the guru.
- Run size: the rough size's 20 paths is enough for the headline numbers only if the report shows the spread; say so.

## Touches
Part A: `results/household-headline/`, `project/brief-suggestions.md` (append only). Part B: `model/model_v3/run.py`, `model/model_v3/runner/arm.py` (check its line budget first), the run manifest, `tests/model/model_v3/`, the tripwire baseline and fixtures, `results/household-headline/`, `results/speedup/ledger.md`. A fix to the identity fault adds its files by guru edit. Both: `project/lane-plan.html` and the agent table in `project/STATUS.md` (generated; only if this header changes).

## Acceptance criteria
- A: the failure is reproduced by a command in the report; the cause is shown with numbers, or the report says what was ruled out and that it is unknown.
- B: the headline household run reports refunds and S draws, and no grid point raises.
- B: the fixed-gains comparator reproduces the pre-change numbers byte for byte (`cmp`, `--run-date 2026-01-01`) and is labelled "no refunds".
- B: every moved output is named, old and new headline numbers are side by side, and the spread across paths is shown at the run size used.
- B: run time is reported against the quick and rough budgets.

## Checks to run
A: none beyond the reproduction and `tests/project`. B: the tests of the files changed, the comparator `cmp`, and the pre-merge CI run on the pull request (`AGENTS.md` Tests).

## Out of scope
The waterfall wiring (216c); any change to the fund rule.

## Open questions
None.

## Review of part A (guru, 2026-12-01)
Part A is accepted (branch `brief/221-household-headline`; merge it into `main` with its report). Findings: the I1 stop is a settlement remainder treated as a value (5 of 135 walks at 200 paths, none at 20); a second fault, the refund step charging the family, also moves today's fixed-gains headline (42 of 1,431 cells). Both are fixed in 223c (Agent 4), which reads the report. Part B starts after 216c and 223c retire, and then adds: the survey of all 135 walks at the run size passes with `paths` on; the headline numbers are compared with the 223c-fixed fixed-gains run, not with today's file.

Author, 2026-12-01 (night): one convergence run on GitHub (`run_converge` only, `run_accept` off) after part B merges, to cover the 223c fixes and the new default together. The guru dispatches it; the agent does not.

## Implementation notes
<!-- progress:start -->
- **Done:** part B: `paths` on by default, `--fixed-gains` comparator, test, `part-b.md`, ledger row, one suggestion.
- **Next:** guru rules on the no-payer path (12 empty `quick` cells; a final run would refuse) and on the comparator's one label line; then merge pull request 20.
- **Decisions:** the schedule-choosing map stays on fixed gains; the comparator file carries one extra label line (`gains`).
- **Gotchas:** `quick` is 2.02 times main here (1,146 s against 567 s, one core) and 291 s on the runner against 1,589 s; `rough` P10 to P90 is about half the 1,000-path width.
- **Resume:** `python -m pytest -q tests/model/model_v3/test_headline_paths.py`; `part_a.py survey 1000`
- **Not run:** `final`, split, convergence, legacy `quick` comparison, GDP paths or switches with `paths` on.
- **State:** review (part B)
<!-- progress:end -->

### Change report (part B)
```
Change report
- Task: 221c part B, the household headline run carries market risk. Merge by pull request.
- Files changed: model/model_v3/run.py; tests/model/model_v3/test_headline_paths.py; results/household-headline/ (part-b.md, b_moved_rough.csv, b_moved_quick.csv, b_survey_200.csv, survey_1000.csv); results/speedup/ledger.md (one row); project/brief-suggestions.md (one entry); this brief.
- What is different now: `run.py --arm household` runs with market paths (the arm's `paths` option) by default, so refunds and fund draws are in the headline. `--fixed-gains` is the labelled comparator ("no refunds"). The schedule-choosing map stays on fixed gains.
- New or changed interfaces: `--fixed-gains`; `run_point(..., paths=False)`; `arm_ctx(g, pt, market=False, paths=None)`; `run.arm.gains` label line.
- Acceptance criteria:
  - headline reports refunds and S draws, no grid point raises: met (0 of 135 walks stop at 200 and at 1,000 paths)
  - comparator reproduces the pre-change numbers: met except one added label line (`cmp` rough and quick; everything else identical)
  - every moved output named, old and new, spread at the run size: met (29 of 47 outputs, 755 of 1,914 cells at quick; CSVs; spread in the report)
  - run time against budgets: reported (rough 0.99; quick 2.02 times main, 1,146 s against 567 s); 291 s on the runner (`speed` job) against the 1,589 s budget
- Deviations: the comparator is not byte-identical (one label line); tripwire baseline and fixtures not re-pinned because none moves (the tripwire does not call run.py; no fixture reads a run file).
- Risks / follow-ups: 12 empty quick cells and a final run would refuse (path with no payer; suggestions entry); rough spread understates the headline's.
- Instruction friction: none new.
- Verification: pre-merge CI on pull request 20 passed; `speed` job 291 s; model suite without slow and converge 564 passed (before the new test; the new test 4 passed), 13 slow tests passed, tripwire passes, tests/project, document checks.
- Not run: see the progress block.
- Overview sections likely needing an update: the household headline (now with market risk; the fixed-gains comparator).
```
