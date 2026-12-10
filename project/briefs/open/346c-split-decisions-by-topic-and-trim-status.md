# 346: Split decisions by topic and trim status

- **Status:** hold (paused so agent 6 takes 354c, which gates 288c; S1 merged, S2 released when agent 6 is free)
- **Agent:** none
- **Needs:** none
- **Length:** 2
- **Asks:** none
- **Author/date:** K. Ogata with the guru, 2026-12-09
- **Depends on:** none
- **Read:** `project/decisions.md` (1,091 lines), `project/STATUS.md` (303 lines), `project/tools/check_agent_docs.py`

## Goal
Make the decision log and the status board quicker to read without losing any entry: an index of decisions by topic, and a STATUS that carries only current work.

## Design
Add `project/decisions-index.md`: topic headings (pace, fund, promise, effects, levy, data, process and so on), each listing the dated entries with a one-line summary and a line anchor. Leave `decisions.md` itself in its order, unchanged. Propose, in the same file, which STATUS sections are history; with the guru's say, move them to `project/status-archive.md`. Check that `check_agent_docs.py` and the lane-plan build still pass and that links to either file still resolve.

## S2 released (guru, 2026-12-10)
Move the STATUS 'Recently done' entries dated 2026-12-07 and older, unchanged, to `project/status-archive.md`; keep 2026-12-08 onwards and the open sections in STATUS; add a pointer; refresh 'Last updated'. The agent table block is generated: leave it.

## Stages
- S1: the index
- S2: the STATUS trim (after the guru agrees the list)

## Touches
`project/decisions-index.md` (new), `project/status-archive.md` (new), `project/STATUS.md`

## Acceptance criteria
- Every dated entry of `decisions.md` appears in the index once.
- `decisions.md` has no changed line; the document checks pass.

## Checks to run
`python3 project/tools/check_agent_docs.py`; the tripwire if any file under `model/` is touched (it must not be).

## Out of scope
Any change to a model default or result; anything that touches the 288c run or its driver; a rerun of any study.

## Open questions
None.

## Implementation notes
<!-- progress:start -->
- **Done:** S1. `project/decisions-index.md`: 367 dated entries of `decisions.md` listed once each under 11 topics (pace, fund, promise, levy, headline, effects, data, runs, repo, research, process), each with a one-line summary and its line number (as of `b5da15d8`). Counted by script: 367 entries in the digest, 367 in the index, same set of lines, no repeats. `git diff -- project/decisions.md` is empty. S2 proposal written at the end of the index (which STATUS sections are history).
- **Next:** the guru agrees or changes the S2 list; then S2: move STATUS "Recently done" lines 46 to 291 (2026-12-07 and older) unchanged to `project/status-archive.md`, add a pointer, refresh "Last updated", rerun the checks.
- **Decisions:** "Dated entry" means a line that opens with a date, not only the 183 `##` headings: the digest also holds dated `- ` bullets (2026-12-03 to 2026-12-06) and dated paragraphs (2026-11-22 to 2026-12-10), 367 in all. One primary topic per entry. Topics were assigned by keywords in the entry's head, so some placements are arguable; the guru can move a line. Brief header (Status hold, Agent none) left as is.
- **Gotchas:** This brief was on hold until 288c is dispatched (it is not: waiting on 341c and 351c). The author asked for it by name on 2026-12-10, so S1 was done; S2 was not started. Line numbers go stale when entries are added above them.
- **Resume:** S2 only, on the guru's word; `project/STATUS.md` lines 30 to 291 are the section in question.
- **Not run:** no model run, nothing under `model/` touched (tripwire not needed). `check_agent_docs.py` and `build_lane_plan.py --check`: both exit 0.
- **State:** S1 done and merged; S2 paused
<!-- progress:end -->
