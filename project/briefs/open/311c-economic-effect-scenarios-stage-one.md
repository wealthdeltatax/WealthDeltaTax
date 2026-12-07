# 311: Economic effect scenarios, stage one: the author's predicted effects as levers, and how large each must be

- **Status:** ready
- **Agent:** 4
- **Needs:** none
- **Length:** 3
- **Asks:** none
- **Author/date:** K. Ogata with the guru, 2026-12-07
- **Depends on:** 306c, 294c, 295c, 299c
- **Read:** `model-specs/coarse-effects-plan.md` (the plan and the author's eight predictions mapped to channels); `model/model_v3/` return and GDP draws; `results/pace-of-replacement/` (306c)

## Goal
The author predicts effects the data cannot show. Build each as a swept lever, zero by default, and report for each how large it would have to be to change the result. The model measures the fiscal consequence of an assumed effect; it never estimates the effect.

## Design
1. **Levers (level 1, default 0, zero case equals today's output, 0 differences):** E1 output level boost (1 to 10%); E2 extra annual growth (0 to 1 point); E3 productivity; E4 efficiency dividend (from lower friction in tax decisions and the end of NI, both sides); B1 taxable base growth (automation and corporate wealth tolerated, the labour share falling and wealth share rising); T1 shock dampening (a share of A1 to A4's outflow shock absorbed by the refund commitment); S1 spending response (government spending path lower as the burden on average households falls; and as the fund lowers borrowing and interest, a debt-service line); M1 inbound investment and migration (positive base inflow), swept beside the negative case (flight, avoidance) with the same size. Each names its transmission (wages, profits, asset returns, consumption, taxable wealth accrual, WDT receipts); a GDP rise is not assumed to become revenue one for one.
2. **Output per lever:** the six's and the nine's median time to replace and never-share (both situations), fund and promise marks (310c's severity if merged), the bloc at year 30. And the **break-even**: the size of each effect at which the six replace in 50 years (median) and in 25 years.
3. **Combinations:** the efficiency dividend with base growth, and with shock dampening, at their break-evens; no other.

## Touches
`model/model_v3/levers.json`, the return and GDP draw module and `runner/`, `model-specs/coarse-effects-plan.md` (stage 1 specified), `model-specs/effects.md` (new, written before the code), `tests/model/model_v3/`, `lever_smoke.json` (one entry per lever), `results/effects-stage-one/` (new), its workflow. Names the layer, budget and tripwire rows (guru checklist).

## Stages
- S1: the spec note per lever and its transmission; push. S2: the levers, tests, smoke entries; zero equals today's (0 differences); push. S3: the study; dispatch with `[run]`; push. S4: read; break-even table; report; change report; pull request.

## Acceptance criteria
- Zero for every lever equals today's results; no lever alters another with it at zero.
- The break-even table for each lever, both situations, with run id, brief and commit.
- The report states that each effect is assumed, none estimated.

## Out of scope
Behavioural simulation, political durability (stage 3 of the plan), institutional stress (stage 4), and any claim that an effect is real.

## Progress (code)
- S1 done: model-specs/effects.md. S2 done: core/effects.py (+ replacement `spend`, runner Ctx.eff and core_run, levers.json keys, lever_smoke 10 entries, test_effects.py 8 tests, LAYER and budget rows, tripwire levers_sha256 re-pinned); rough local checks only; the full checks run on pull request 95 (draft, opened after a rebase on main at ffa398e).
- S3 done: results/effects-stage-one/ (run.py, tables.py, be.py the break-even), .github/workflows/effects-stage-one.yml. The study: 306c's base cell (268c council, constant levy, x_used, both situations), three seeds x 200 paths, 300 years; checks first (every lever at 0 with odd constants against the base: 0 differences; neutral against 268c's stored counts); a grid per lever (E1 E2 E3 E4 B1 M1 with its mirror, T1, S1, S1 debt); break-evens by linear interpolation, never extrapolated; E4 with B1 and E4 with T1 at the break-evens (a lever not reaching its target enters at its largest size, marked at maximum). 310c marks left out (not merged). Nothing local was run (Actions only).
- Next: S4, read the study run with decode_read.py (run id below once started), write report.md and tables.md (break-even table, both situations, run id, brief, commit), the change report, mark the pull request ready. Resume: branch code/311-economic-effect-scenarios.
- Runs: study run 47904116146 (brief 311c, commit 407df3b5, 200 paths x 3 seeds, 300 years): started, not read. standard-checks dispatched by hand on the branch, 47903387593: started, not read (the pull request's own events were delayed; see the friction log). A later marked commit (b8ca880) queued a duplicate study run, 47904465893, cancelled while pending; the one to read is 47904116146.
- Next: S4 in a new session: `gh run view 47904116146 --log > run.log`, `python -I project/tools/decode_read.py run.log outdir`; check checks.json (0 differences, neutral matches 268c) and `errors`, then report.md and tables.md with the break-even table, the change report, the pull request ready.
