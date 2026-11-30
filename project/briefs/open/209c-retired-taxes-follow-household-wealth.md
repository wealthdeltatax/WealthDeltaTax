# 209: Retired-tax switch: taxes that follow household wealth (per tax)

- **Status:** ready; Agent 4 finishes it: rebase on main (208c, 220c merged), the three asks are accepted (2026-12-01), merge by the pull-request route (`AGENTS.md` Tests rule 5); work on `brief/209-retired-tax-switch` (1016aef)
- **Agent:** 4
- **Needs:** none
- **Ruled (author, 2026-12-01):** the edits outside Touches are accepted; the moved retirement years of other taxes are accepted; merge on the fast suite, with the slow convergence tests run on Actions after the merge (a waiver of the auto-merge rule for this brief)
- **Length:** 1
- **Author/date:** K. Ogata with the guru, 2026-11-30
- **Depends on:** 206r (per-tax link to wealth), 175r (history)
- **Read:** `model-specs/swf-redesign.md` sections 8 and 10; `research/notes/206r-nine-taxes-and-wealth.md`; `research/notes/174r-retired-tax-trends.md`; `model/model_v3/core/revenue.py` M1e lines; `project/decisions.md` entry of 2026-11-26

## Goal
A per-tax switch: each retired tax stays at a fixed share of GDP (default) or follows household wealth with an elasticity `eta_k`. Default off: all outputs byte-identical.

## Design
Section 8: `b_k(t) = b_k(0) (GDP_t / GDP_0) (w_t / w_0)^eta_k`, `w` = household wealth over GDP on the same path; `eta_k = 0` is the default. Wealth-linked group (grid `eta` in 0, 0.5, 1): capital gains tax, inheritance tax, stamp duties, income tax, NI. Fixed GDP share only: corporation tax, business rates, council tax, VAT. M1e follows `b_k(t)`; the base year uses the M1e level (not the 174r level; 174r and 206r bands are changes).
- Realism check (section 10), report only: share of paths whose six-together or income-tax year-to-year movement leaves 0.3 to 0.4 points of GDP typical, and whose trough-to-peak exceeds about 2.7 points for the six.

**Guru, 2026-12-01, finish steps for Agent 4 (keep this paragraph and this header).** The author accepted the three points (edits outside Touches; moved retirement years of other taxes; the convergence tests run on Actions after the merge, a waiver of the auto-merge rule for this brief). 208c and 220c are on main. Run `export NPY_DISABLE_CPU_FEATURES=X86_V4`. Do the steps in order and push the progress block after each.
1. **Rebase.** `git fetch`; `git checkout brief/209-retired-tax-switch`; `git rebase origin/main` (run bare, never piped; `AGENTS.md` Git). About seven files conflict: `data/input-register/inputs.json`, `inputs-display.yml`, `model-specs/inputs.md`, `judgement-decisions.md`, `core/revenue.py`, `tests/model/data/fixtures/outputs.fixture.json`, `tests/model/data/test_build_inputs.py` and `project/restructure/move-tripwire-baseline.json`. 208c added register rows I-D8o to I-D8t and the `repl=` arguments to `revenue()`. Keep both sides in the text files; never hand-merge a generated file: regenerate `inputs.json`, the display cards and the fixture with the register checklist scripts (`python model/tools/build_inputs.py`, `python website/build/page_cards.py`, `python tests/model/data/make_fixture.py`), then recompute the two count pins and re-pin the tripwire register and lever hashes (your commit 64dd767 shows how). Your rows keep the names I-D15a to I-D15e. Take upstream for `project/STATUS.md`, `lane-plan.html` and reapply only your own lines.
2. **The one new rule.** The replacement rule (`repl=`) holds b_k(t) at a fixed share of GDP. A run that passes `retired_tax_wealth` (any tax at any point) together with `repl` must raise a `ValueError` whose message says the rule is not yet fed the wealth-following receipts (a later brief). One test for it; the existing income tax and NI refusal stays as it is (they cannot be retired without `repl`, and the two cannot be combined, so these two taxes stay unusable for now: say so in the report). Nothing else in `core/replacement.py` or `core/waterfall.py` changes.
3. **Check once, on the final commit.** Switch off must still equal main: rerun the household `rough` run (`--size rough`, `--run-date 2026-01-01`) on `origin/main` and on the branch and `cmp` them. Expect exactly the two hash lines to differ (`inputs_sha256`, `levers_sha256`: your six new register rows and the lever entry; 208c's rows are on both sides now). Run the quick checks of the brief: `tests/model/model_v3/test_retired_tax_switch.py`, `test_replacement.py`, `test_waterfall.py`, the model data and project tests, the tripwire, `python -I project/tools/check_agent_docs.py`, `build_lane_plan.py --check`. Then one wider local run, `python -m pytest tests/model/model_v3 -q -m "not slow and not converge and not split"` (about 3 min, `AGENTS.md` Tests). Do not rerun the 13 slow tests locally: CI runs them.
4. **Merge by pull request.** Push the branch; open a pull request with `gh api repos/wealthdeltatax/wealthdeltatax/pulls -f title='209c retired-tax switch' -f head=brief/209-retired-tax-switch -f base=main -f body=...` (`gh pr create` is blocked here); CI runs the standard checks once (about 16 min; the change touches the model, so all of it runs). A failure is fixed by you, never by editing a test to pass. When green, merge with the same fast-forward rule (`git fetch`, the branch on top of `origin/main`, `git push origin HEAD:main`; if `main` moved by documents only, do not retest: `AGENTS.md` Tests rule 1).
5. **After the merge.** `gh workflow run model-checks.yml --ref main -f run_converge=true`, wait for it, put the run id and result in the change report. If it fails, report the failure and stop: the guru decides on a revert. `gh workflow run` needs the workflow on `main`, which it is now.
6. **Report.** Update the realism and time sections only where the rebase changed a number (the realism script rerun on the new base, the time rows noted as measured on the old base). State in the change report: the author's three accepted points, the rule from step 2, what was not run (`test_real_repository_is_closed_today`, the slow tests locally), the converge result, and "brief 209c merged, ready to retire". Remove `NEEDS THE AUTHOR` from the State line.
Stop and report instead of working around: a conflict that needs a judgement call, a switch-off difference beyond the two hash lines, or a failing convergence run.

## Touches
`model/model_v3/core/revenue.py` (M1e base only, switch hook), `data/input-register/inputs.md` with the register row checklist (five `eta` rows, one per wealth-linked tax, 0 / 0.5 / 1; the four others have no row), `tests/model/model_v3/` (tests, conftest and `test_groups.py` if a function moves layers), `results/retired-tax-switch/` (report).

## Inputs and early check
Reads `w_t`: confirm which wealth-over-GDP series each arm exposes. If the legacy arm has no household wealth path, the switch is household-arm only and refuses on the legacy arm with a stated marker (report, do not guess). Early check, stop and report the numbers if it misses: at `eta = 1` for all five, the six together stay inside the 2.7-point trough-to-peak band on the median path; if not, report by how much.

## Acceptance criteria
- Switch off: byte-identical (`cmp`).
- On: M1e changes only for the taxes set to follow wealth; one test per `eta` value and per group.
- Realism report written; register rows pass the checklist; time against the budgets.

## Checks to run
As 207c.

## Out of scope
The replacement rule (208c); the fund (207c).

## Open questions
None beyond the wealth series per arm (above). The `eta` grid is a judgement range: the evidence gives sign only (14 of 81 tests significant, about 4 by chance, n = 21).

## Implementation notes
<!-- progress:start -->
- **Done:** register rows I-D15a to I-D15e, switch `arm['retired_tax_wealth']`, tests, report and realism check; rebased on `03b2917`; checks rerun.
- **Next:** the author answers the three asks below; then merge (the guru).
- **Decisions:** `w_t` = start-of-year wealth over the previous year's GDP, year 1 over base-year GDP; both arms expose it. Income tax and NI rows exist and raise until 208c.
- **Gotchas:** retirement is cumulative, so other taxes' retirement years move. A lever entry needs `build_gbr.py`'s layout and both tripwire hashes.
- **Resume:** `python -m pytest -q tests/model/model_v3/test_retired_tax_switch.py`; `python -I results/retired-tax-switch/realism.py`
- **Not run:** the 8 `converge or split` model_v3 tests (not finished in over 1 h, earlier base); `test_real_repository_is_closed_today` (killed at 300 s, earlier base).
- **State:** NEEDS THE AUTHOR; branch `brief/209-retired-tax-switch`
<!-- progress:end -->

### Change report
- Task: 209c, retired-tax switch per tax. **NEEDS THE AUTHOR; not merged.**
- Files changed: `core/revenue.py` (`follow`, `retire` on (T, P) receipts); `runner/flow_switches.py` (`tax_eta`, `stated`), `runner.py`, `out_sweeps.py` (pass `b(t)`); `levers.json` (`wealth_eta`); register: `inputs.md`, `inputs.json`, `inputs-display.yml`, `judgement-decisions.md`, fixture, count pins; tripwire pins; `tests/model/model_v3/test_retired_tax_switch.py`; `results/retired-tax-switch/`; friction log, brief suggestions, this brief.
- What is different now: capital gains tax, inheritance tax and stamp duties receipts can follow household wealth (eta 0, 0.5, 1), on both arms. Off by default.
- New or changed interfaces: `arm['retired_tax_wealth'] = {tax: 'low'|'central'|'high'}`; `revenue(..., eta=None, fl=None)`; revenue output key `rec`.
- Acceptance criteria:
  - Switch off byte-identical: **met except recorded hashes.** `quick`, `rough`, `smoke` household `outputs.json` against `03b2917` differ only in `inputs_sha256` and `levers_sha256`; bench result digests identical. Legacy `smoke` writes nothing on either tree ("no feasible schedule point").
  - On, M1e changes only for the taxes set, a test per eta value and group: **partly met.** `b(t)` changes only for those taxes and tests cover the values and groups, but retirement is cumulative, so M1e of others moves through its retirement year: 0 to 14.4% of path-schedules (capital gains tax alone), 3.7 to 26.5% (all three).
  - Realism report, register checklist, time: **met** (report; `quick` 749 s to 756 s; the Actions `quick` budget was not measured).
  - Early check (eta 1, six within 2.7 points, median path): **passes**, largest 1.43 (legacy).
- Deviations from the brief: edits outside Touches (`runner.py`, `flow_switches.py`, `out_sweeps.py`, `levers.json`, register checklist files, tripwire baseline including `levers_sha256`, brief suggestions); the register is `model-specs/inputs.md`, not `data/input-register/inputs.md`; income tax and NI are not retired by the model yet.
- Risks / follow-ups: the fund never sees `b(t)`. If 208c's hook takes retired receipts as targets, `follow` has to move above the fund (it needs only walk wealth and GDP). Realism: income tax at eta 1 on return paths ranges 7.2 to 10.5 points (median, 100 years) against the six's 2.7 used as a yardstick. One grid walk fails I1 with the switch off (brief suggestions).
- Instruction friction: two entries in `project/agents/friction-log.md`.
- Verification: model_v3 `-m "not converge and not split"` 560 passed; data 118; cards 8; project 40; gate 16 (1 deselected); tripwire PASS; `check_agent_docs` and lane plan check clean; early check and realism rerun on `03b2917` (same `realism.csv`); retirement-year shares rerun on `d461bbb`. Not run: see the progress block.
- Overview sections likely needing an update: the model switches (retired taxes).
- Commit / branch: head of `brief/209-retired-tax-switch`.
- **Asks (author):** (1) accept the edits outside Touches; (2) accept that other taxes' retirement years move, or name another rule; (3) merge without the slow and `closed_today` tests, or say where to run them.
