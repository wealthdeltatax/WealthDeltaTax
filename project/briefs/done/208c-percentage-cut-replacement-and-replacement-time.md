# 208: Planned-cut replacement rule, extra cuts and replacement time (rewritten 2026-11-30)

- **Status:** done; reviewed and retired by the guru 2026-12-01 (E3 fixed before merge; CI green on main; legacy arm only; the household early check moves to 216c)
- **Agent:** 2
- **Needs:** none
- **Length:** 2
- **Author/date:** K. Ogata with the guru, 2026-11-30
- **Depends on:** 213c, 204r (precedents), 206r (bands)
- **Read:** `model-specs/swf-redesign.md` sections 4, 6, 7, 9 and 11; `results/replacement-time/report.md` and `core/replacement.py` on the branch (reuse the state, T_G(q) and the nine bases); `results/fund-waterfall/report.md` and the hook protocol in `core/waterfall.py` (`NoHook`: `demand(t)` -> (D, Delta); `after(t, residual, S, L, surplus)` -> (planned, extra)); `model-specs/metrics.md` M1e, P3, P5, F1

## Goal
Build the replacement rule the author restated on 2026-11-30: a planned cut of a fixed share of the original each year, drawn from L when revenue is short, with an optional extra cut from surplus, a fill period before the first cut, and a pause on L. Report replacement time. Behind a switch, off by default (the M1e trigger stays).

## Decisions (author, 2026-11-30)
x% a year, 1 to 10 (1% is 100 years), every whole percent if run time allows; the planned cut is not bounded by the cash of the year; for modelling all revenue above L cuts further taxes; no cut until S and L are both at 100% of target, once; pause on L at year end below p of target (0.5 to 1.0); failing to replace cut taxes is a political failure, not a fund failure; the example figures are guesses.

## Design
One change to 213c's interface, which is yours: `after()` is not given the targets, and the fill rule (S and L at 100% of target) and the pause (L below p of L*) need them. Pass the year's `St` (S*) and `Lt` (L*) to `after` (`after(t, residual, S, L, surplus, St, Lt)`), update `NoHook` and the stub hook in `test_waterfall.py`, and add a test that a hook sees the targets. The pause test reads L as passed (after step 6, before the planned draw): state that reading in the report. Nothing else in `waterfall.py` changes.
Section 6 steps 5 to 7 and sections 4 and 9; step 1 to 6 are 213c's. This brief implements the hook 213c defines.
- State: phi_k per tax, the council vector m_k and phase rule, `started` (the fill period over), `paused`. `demand(t)` gives D_t = sum phi_k b_k(t) and Delta_t, the cost of the next planned step if it would be made. `after(t, ...)` makes the planned step if started and not paused (phi_k += m_k x, capped at 1), draws any shortfall from L, then the extra cut.
- Extra cut cases E0 none, E1 all surplus (the author's modelling rule, central), E2 five-year mean surplus, E3 only if L meets its new target. Delta_phi = X / sum_k b_k(t) pro rata; unspent surplus stays in L (213c `cap` false for E0, E2, E3).
- Political failure: a committed amount D_t that L cannot cover is recorded (size, years) and counted in P3; never carried as fund debt.
- Taxes, bases and phase rule as the branch (six, then income tax, NI and VAT, theta 1.0; the bases from `data/country-packs/GBR/receipts.csv`). The wealth switch (209c) is separate.
- Outcomes: section 9 (replacement time T_G(q), fill period, pauses, political failure). The ids are 215c's; this brief returns them under working names in `r['repl']`.
- Remove from the branch: the cash bound `Delta_max = max(0, X - D)`, the resume level `r` and the maximum pause (rows retired in the register, pins re-set). Keep: the nine bases, `Replacement` state, T_G(q), the shape check of the author's example (figures are guesses, not targets).

**Guru review, 2026-12-01 (on `main`; keep this paragraph and this header when rebasing).** Reproduced: `early_check_legacy.json` byte for byte; `tests/model/model_v3 -m "not converge and not split"` 538 passed; data 118; project 40; tripwire PASS. One fix before merge: **E3 does not follow section 6.** The spec releases X only if L would still meet its *new* target after the cut; the code tests this year's target, which does not include the new cut, so E3 behaves much like E1 (report reading 4 says so; the change report's "Deviations: none" does not). Pass `n` into the replacement spec from the waterfall settings and test L after the planned draw against `max(Lt, n (D + Delta + X))` (Lt already holds the 3 A floor), all or nothing; add a test with n = 3 where L meets this year's target but not the new one, and no cut follows; rerun the early check and correct the report. Also state in the report that under E1 one path of the first 20 replaces all nine taxes by year 10. Then rerun the fast model suite, merge by the auto-merge rule (before 209c), and mark ready to retire. The household early check stays open until 214c merges: retire waits for it. Author, 2026-12-01: E1 is a limit case and no extra-cut case is central until 217c; keep `E1` as the code default if you like, but say in the register row and the report that it is not a central case, and replace "central" wherever it is said of E1.

## Touches
`model/model_v3/core/replacement.py` (layer L1, budget 250), `model/model_v3/core/waterfall.py` (the signature above only; 165 lines), `model/model_v3/core/revenue.py` (hook only), `tests/model/model_v3/test_waterfall.py` (the stub), `tests/model/model_v3/conftest.py`, `test_groups.py`, `test_replacement.py`, `model-specs/inputs.md` and the register files by the checklist in `project/agents/agent-guru.md` (rows: `x`, `m_k`, `p`, `theta`, extra-cut case, phase rule; retire `r` and max pause; re-pin the tripwire hash and the register count), `results/replacement-time/` (update the report), `results/speedup/ledger.md`, `project/lane-plan.html` and the agent table in `project/STATUS.md` (generated; only if this header changes). Watch for: in 213c's check L was below its target in 195 of 200 legacy paths (about 5.7 years each, the target moves with A), so with p = 0.75 and the n rule expect pauses to start early; report how often, do not retune p. Not the outputs manifest, validator or runner (215c, 216c).

## Inputs and early check
Start the branch work by rebasing `brief/208-percentage-cut-replacement` onto main (213c is merged) (its 207c commits are duplicates and drop out; if the rebase needs a judgement call stop and say `NEEDS THE AUTHOR`). Early check, stop and report the numbers if it misses: with the Proposed defaults (p 0.75, n 3, E1) at `median_mid`, legacy arm first and the household arm when 214c has merged (the waterfall refuses it until then), 200 paths, report the year both reserves fill, the year Phi_six reaches 0.5 and the share of paths that do not; if no step is made in 100 years, stop. The earlier early check (cash-bound rule) does not carry over; say so in the report.

## Acceptance criteria
- Switch off: byte-identical to main.
- Constant economy (CK1): fill period, then a planned step of exactly m_k x of the original a year; phi in [0, 1] and non-decreasing; no fund failure.
- A test per case E0 to E3; a test that a shock to L pauses cuts and recovery resumes them without restarting the fill period; a test that an L-exhausting year records a political failure and no unpaid refund; a test that no cut is made before both reserves are at 100%.
- T_G(q) for the six, all nine and each tax; the share of paths that never reach q is a stated marker.
- Register rows pass the checklist; time against the budgets.

## Checks to run
As 213c, plus the shape check of the author's example.

## Out of scope
Fund steps 1 to 6 (213c); ids and validator (215c); runner (216c); the sweep (217c); the wealth switch.

## Open questions
Values of `m_k` for NI and VAT (the author gave income tax only): keep the 0.1 placeholder and label it. Whether the planned and extra cut share one pro rata base is the guru's placement (Proposed).

## Implementation notes
<!-- progress:start -->
- **Done:** all of the brief, on the legacy arm: `core/replacement.py` (the hook), `after()` given S* and L* (`waterfall.py`, stub, test), `revenue(repl=)`, rows I-D8o to I-D8t (319 rows, tripwire re-pinned), tests, early check (200 paths), report, ledger row.
- **Next:** the household arm and its early check when 214c merges; the guru's review.
- **Decisions:** x has no Proposed value: 1, 2, 3, 5, 10% run; register central 0.05 is a label; `Delta` is read before the fill and pause are known; E3 reads L at this year's target; P3 under `repl` is the political failure; the branch was rebuilt from main (old block 1 tagged locally, not reused except the file names).
- **Gotchas:** repl spec key `bases` (the phase-two receipts) is not `extra` (the extra-cut case); R11 flags a number followed by `, m` in code.
- **Resume:** `git fetch origin brief/208-percentage-cut-replacement`; `export NPY_DISABLE_CPU_FEATURES=X86_V4`.
- **Not run:** household arm (refused until 214c); `quick`-size comparison; the whole `tests/model/model_v3` suite (a 176-test subset passed).
- **State:** ready for review (legacy arm)
<!-- progress:end -->

### Change report
```
Change report
- Task: 208c planned-cut replacement rule, extra cuts and replacement time
- Files changed: model/model_v3/core/replacement.py (new: the hook); core/waterfall.py (after() gets St, Lt; NoHook); core/revenue.py (repl= switch, hook only); tests/model/model_v3/test_replacement.py (new), test_waterfall.py (stub, targets test), conftest.py (layer row); model-specs/architecture.md (rows), inputs.md, judgement-decisions.md, data/input-register/* (rows I-D8o to I-D8t), tests/model/data/test_build_inputs.py (pins), project/restructure/move-tripwire-baseline.json (inputs.json hash), tests/model/data/fixtures and website/notes/pages (generated); results/replacement-time/ (report, early check); results/speedup/ledger.md; project/agents/friction-log.md
- What is different now: with revenue(waterfall=..., repl=...) the model cuts taxes by a planned step of m_k x of the original a year after both reserves fill, pauses on L, adds an extra cut from surplus (E0 to E3), and reports replacement time T_G(q), pauses and political failure. Off by default.
- New or changed interfaces: revenue(repl=dict(bases, x, p, theta, extra, phase, m)); hook.after(t, residual, S, L, surplus, St, Lt); six register rows.
- Acceptance criteria: all met on the legacy arm (report 4); switch-off hash equal to main; household arm and quick size not run.
- Deviations from the brief: E3 was first built against this year's target; corrected after the guru review of 2026-12-01 (new target `max(L*, n (D + Delta + X))`, `n` passed from the waterfall settings). Other readings the brief left open are in the report (section 5).
- Risks / follow-ups: E1 is a limit case, not central (author, 2026-12-01); with n = 3, p = 0.75 and E1, pauses start in year 9 and political failure in year 13 in every path; x has no effect under E1; the runner does not pass repl (216c); household early check waits for 214c.
- Instruction friction: none new this session after the rewrite (the 2026-11-30 entry on the withdrawn cash bound stays).
- Verification: tests/model/data 118, gate 23 of 24 (the real-repository check runs the whole model_v3 suite, hours: not run), cards 8, project tools 40, model_v3 subset 176 passed; tripwire PASS on a full-history clone; early check 200 paths; switch-off hash.
- Overview sections likely needing an update: the fund and replacement section once 216c wires it.
- Commit / branch: brief/208-percentage-cut-replacement, merged to main by the auto-merge rule after the E3 fix (fast suite 539 passed, data 118, project 40, cards 8, tripwire PASS)
```
Brief 208c merged, ready to retire once the household early check has run (waits for 214c; the guru's review says retire waits for it).
