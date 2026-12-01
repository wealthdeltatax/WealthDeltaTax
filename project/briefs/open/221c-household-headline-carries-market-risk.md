# 221: The household headline run carries market risk

- **Status:** review; part A done 2026-12-01 on `brief/221-household-headline` (not merged); part B waits for 216c to be retired and the guru's reading of part A
- **Agent:** 4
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

**Part B: the default (after 216c is retired and the guru has read part A; the guru then adds any fix to this brief).** Turn the arm's `paths` option on in the headline run (per-path market returns, loading 1, property and physical fixed; `household-arm-paths.md`). The fixed-gains run stays available as a labelled comparator ("no refunds"). The headline outputs change, so this is not byte-identical: name every output, table and figure that moves, re-pin the tripwire and fixtures, and report the old and new headline numbers side by side.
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

## Implementation notes
<!-- progress:start -->
- **Done:** part A: `results/household-headline/part-a.md`, scripts and data; three new entries in `brief-suggestions.md`.
- **Next:** guru reads part A and adds any fix to this brief; part B after 216c is retired. The branch is not merged.
- **Decisions:** no model file changed; the probes in `part_a.py` are measurements, not fixes.
- **Gotchas:** walks that pass can still depend on both faults (report sections 4 and 5); 20 paths hides the I1 stop.
- **Resume:** `python -I results/household-headline/part_a.py repro` (commands in the script header).
- **Not run:** 1,000 paths; surveys with GDP paths or switches; `compare` and `charges` at 200 paths; model tests.
- **State:** review (part A); work commit 1b9f5ecd
<!-- progress:end -->

```
Change report
- Task: 221c part A, "The household headline run carries market risk"
- Files changed:
  - results/household-headline/part-a.md: the report
  - results/household-headline/part_a.py: reproduction, trace, probe, surveys, refund-step and headline comparisons
  - results/household-headline/part_a_148c.py: the two 148c failures at commit 99170cf4
  - results/household-headline/*.csv: trace, survey_20, survey_200, failures_200, compare_20, charges_20, headline
  - project/brief-suggestions.md: three entries appended
  - this brief (status, progress, report), project/agents/friction-log.md (one entry), generated lane plan and STATUS agent table if changed
- What is different now: nothing in the model. The I1 stop has a traced cause, and a second fault (the refund step charges the family, also under today's fixed gains) is measured.
- New or changed interfaces: none in the model; the two diagnostic scripts take the commands in their headers
- Acceptance criteria:
  - A, failure reproduced by a command in the report: met (`part_a.py repro`: 50 paths pass, 200 fail)
  - A, cause shown with numbers: met (report section 2; gap 3.5e13 against 1e-7; probe passes)
  - Part A questions: not the same single fault as 148c (its I1 half is the same family on another code path; its account half is `wo` omitted from the residual)
  - B: not started
- Deviations from the brief: went beyond the question to measure the refund-step fault found while tracing (no model change). No stage commits were pushed while investigating (`handover.md` asks for one per stage). One script (`part_a_148c.py`) runs only from a worktree at 99170cf4, and its I1 mode needs AVX-512.
- Risks / follow-ups: headline numbers today include refund-step charges (42 of 1,431 cells in a two-point rough run differ with the refund held at zero); they also sit inside what 216c reads. The fix and the refund rule are the guru's. Branch not merged: the brief is not finished.
- Instruction friction: one entry (merging a finished part of a brief)
- Verification: `check_agent_docs.py` and `build_lane_plan.py --check` exit 0; `pytest tests/project -q` 78 passed. Reproduction commands rerun with the final script (`headline.csv`, `charges_20.csv`, `failures_200.csv` byte-identical to the earlier run; `survey_200.csv` not rerun after the last script edits, which leave its code unchanged). Model tests not run (no model file changed).
  Figures from commands not saved in the folder: the traced fixed-gains line, the route-by-route values of the largest paths case, the split of `wo` by restart (section 6) and the 148c command on today's code
- Overview sections likely needing an update: the household arm (open faults)
- Commit / branch: 1b9f5ecd (work) and the commit carrying this report, brief/221-household-headline
```
