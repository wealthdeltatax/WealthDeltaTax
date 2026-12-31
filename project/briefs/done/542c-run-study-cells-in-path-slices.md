# 542: Run study cells in path slices

- **Status:** done; retired unrun (author, 2026-12-28): a full run now takes about 4 to 5 hours, so splitting a cell is not worth it; it depended on 541c
- **Agent:** none
- **Needs:** 541c
- **Length:** 2
- **Asks:** none
- **Author/date:** K. Ogata with the guru, 2026-12-28
- **Depends on:** 541c (go, and the guru's reading of it); 537c and 540c merged
- **Read:** 541c's report in `results/541c-path-slices/`; its prototype there; `results/484c-pilot/engine.py`; `project/github/study-caller.yml.template`; `project/progress/540c.md`

## Goal
The next full study costs less runner time and clock time, with today's numbers.

## Decisions (author, 2026-12-28)
Investigate and apply splitting each cell across the four cores (541c and this brief). If 541c says no-go, this brief is dropped.

## Design
1. **A slices option on the study engine**, built as 541c recommends. Default 1, which is today's run byte for byte.
2. **Refuse, never approximate.** A cell with a read across paths that the split cannot reproduce stops with its name and the lever. A new lever with such a read must be refused too, not silently split.
3. **Guard.** A small test that split equals whole, and one that a refused cell stops.
4. **Sizing.** From measured seconds and memory: slices, workers, jobs, cells per job, timeouts, and the cost of a full rerun in runner-hours and clock time. Write it into the study caller template.

One brief: the option, its guard and its sizing change together.

## Touches
`results/484c-pilot/engine.py`, `model/model_v3/` (only what 541c names), `tests/model/model_v3/`, `results/542c-path-slices/`, `.github/workflows/542c-path-slices.yml`, `project/github/study-caller.yml.template`, `project/progress/542c.md`, `project/brief-suggestions.md`.

If `runner/runner.py` or `core/waterfall.py` must change, stop and ask: 531c splits those files.

## Stages and session budget
Branch `code/542-run-slices`. Stages are the order of work, not session limits.
- S1: points 1 to 3, checked locally at small size. Push.
- S2: the proof run and point 4 on Actions. Report, pull request.

## Inputs and early check
541c's report and its list of reads. S1, first check: with slices 1, one cell's `rows.csv` and `series.csv` equal `main`'s.

## Acceptance criteria
- Slices 1 equals `main`; the split equals the whole run on 541c's proof cells, in every column but `seconds`, `block_seconds` and `peak_rss_gb`.
- Cell-seeds per runner-hour within 10% of 541c's measured figure, or better.
- The refusal test passes.

## Checks to run
The new test files; `standard-checks` on the pull request; `timing-check` if `model/` changed.

## Out of scope
Rerunning published studies; 508c; the council's rule (539c); coarse-to-fine levels (538c).

## Open questions
None.
