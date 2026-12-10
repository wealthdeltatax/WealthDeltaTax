# 360: Trace the `fund_cap` `replace` cells (L ends at 0)

- **Status:** review (secondary, read-only; gates only the labelling of 288c's fund-cap ribbon rows)
- **Agent:** 4
- **Needs:** none
- **Length:** 1
- **Asks:** none
- **Author/date:** K. Ogata with the guru, 2026-12-11 (288c audit, finding from 350c)
- **Depends on:** 350c (done), 336c
- **Read:** `project/brief-suggestions.md` (`fund_cap` replace cells end with L 0 whatever the multiple); `results/fund-middle-path/report.md` ("replace"); `model-specs/fund-cap.md`; `model/model_v3/core/fund_design.py`, `core/revenue.py`

## Goal
In 350c every `fund_cap` `replace` cell (c 1, 2, 3, 5) behaved like the cap flag on: L 0, the six in 1 to 9 years, political failure 100%, nothing released to payers; the spec says L never falls below L* by a release. Say whether this is the rule working as specified or a defect, and what the `l_bound` no-effect in most groups means. 288c's ribbons include `fund_cap` rows, so they must be labelled correctly.

## Design
Reproduce on a tiny case (a, x 20, 50 paths, 30 years): one `replace` cell (c 3, `l_bound` 2). Trace per year: L, L*, the cap `c L*`, the surplus above it, where the release goes (faster cuts), the next planned step and the pause test `L >= p L*`. Read the code against `fund-cap.md` and say which line makes L end at 0 (if the release is spent on cuts that raise L* faster than L fills, say so). No model change; if a defect, write the fix as a brief suggestion with the lines, do not fix.

## Stages
- S1: the trace driver (analysis only), run on Actions or locally by the stated size, `results/fund-cap-trace/report.md`, the change report

## Touches
`results/fund-cap-trace/`; no `model/` file.

## Acceptance criteria
- The tiny case reproduced (L 0 and the six in 1 to 9 years) and the trace table per year.
- A verdict: as specified, or a defect with the code lines; what `l_bound` does and why it changes little.

## Checks to run
`python3 project/tools/check_agent_docs.py`; the model tripwire.

## Out of scope
Any fix; the headline run; the `rebate` cells.

## Open questions
None.

## Implementation notes
<!-- progress:start -->
- **Done:** S1. Tiny case traced on Actions (run 48661634879, read; an earlier run 48661276036 was situation a only). Report `results/fund-cap-trace/report.md`; suggestion entry added.
- **Next:** the guru decides whether to brief the rule fix (see the report and `project/brief-suggestions.md`).
- **Decisions:** none; no model change.
- **Gotchas:** the second run's two matrix jobs shared one artifact name (fixed afterwards); logs were read per job.
- **Resume:** none.
- **Not run:** nothing locally by rule; x other than 20 and `rebate` beyond the one cell were not traced.
- **State:** review
<!-- progress:end -->

Change report
- Task: 360c, trace the `fund_cap` `replace` cells (L ends at 0)
- Files changed: `results/fund-cap-trace/run.py` (trace driver on 350c's cell machinery), `results/fund-cap-trace/report.md`, `.github/workflows/fund-cap-trace.yml` (push with [run]), `project/brief-suggestions.md` (one entry), this brief. No `model/` file.
- What is different now: the cause is known. Verdict: as coded it follows the spec's rule, but the rule is defective for `replace`: the release X buys a cut costing X a year, which raises L* by n X (n 3) the next year while L has fallen by X, so L drops below p L* (pause) and D drains it to 0 (a, x 20, c 3: 74 to 0 in 5 years, political failure 82%; b 64%). `l_bound` caps only the `l A` part of L*; at x 20 L* without replacement peaks at 68% of GDP, below every g tested (1 to 3 x GDP), so it does not bind. The `rebate` cells are the cap working as specified.
- New or changed interfaces: none.
- Acceptance criteria: tiny case reproduced (L 0; the six finish 5 to 6 years after the start in the traced path) with a per-year trace table: met. A verdict with code lines and what `l_bound` does: met.
- Deviations from the brief: situation b traced beside a; four extra cells traced for contrast (rebate, no cap, `l_bound` off).
- Risks / follow-ups: the fix is a rule change (model and spec), entered as a brief suggestion for the guru; `l_bound` differences at other x and in b (350c) were not traced.
- Instruction friction: none
- Verification: `python3 -I project/tools/check_agent_docs.py` passes; the tripwire passes (no `model/` file touched). Both runs read.
- Overview sections likely needing an update: none until the rule is decided; 288c's `fund_cap` ribbon labels (report section "For 288c's labels").
- Commit / branch: `code/360-fund-cap-trace`, PR below.

