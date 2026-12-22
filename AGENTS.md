# Notes for agents working on this repo

Read `project/START_HERE.md`, then the guide for your role in `project/agents/`. This file holds only the rules every role shares.

## Roles and tags
`guru` (design partner; owns docs, overview, status, briefs), `code` (model, pipeline, tests, tools), `write` (papers), `research` (references, literature), `web` (Quarto site, deploy), `openai` (notes only), `ops` (mechanical jobs ordered by the guru, on a small model: `project/agents/agent-ops.md`), `author` (K. Ogata, decides open questions).

## Who owns what
By path; where a task crosses a line, name one change owner and the other role as reviewer, and do not edit the same file in parallel.

| Path | Owner | Note |
|---|---|---|
| `model/`, `tests/`, `project/tools/`, `results/` | code | tests: others propose, code implements; a study brief's agent writes its own caller workflow |
| `website/`, `.github/workflows/` | web | no change to paper claims |
| `papers/legacy/` | write | substantive argument changes need the author |
| `literature/`, `research/` | research | author-controlled fields need confirmation |
| `project/` (overview, status, briefs, agents, skills), `model-specs/` | guru | does not override the rows above; a brief's `Touches` lets its agent edit `model-specs/` |
| `project/progress/` | the brief's agent | progress block and change reports, one file a brief (407c); the guru reads and does not edit |

## Names (275c: one scheme, role first)
- **Branch** `<role>/<brief>-<slug>`, e.g. `code/275-naming`; from now on only. Older `brief/NNN-slug` branches keep their name; nothing merged is renamed.
- **Commit subject** `<role>(<brief>): <what>`, e.g. `code(275c): add run-name`; outside a brief `<role>(fix): <what>`. Stage specific files; one logical change per commit.
- **Run name** (`run-name:` on every workflow) `<brief> <role> <what> [<detail>]` (the brief number first, so runs and workflows group by brief; 2026-12-14), about 40 characters: `260c code nine-taxes study`, `code standard-checks`, `guru final-run 6`. A push-triggered run has the fixed prefix in its file; a dispatch takes the input `by` (default `code`). `check_agent_docs.py` fails on a workflow without one.
- **Workflow name** (`name:`) starts with the brief number: `404c pack lines study`, not `pack lines study (404c)`; the Actions list then groups by brief. The workflows that belong to no brief (deploy, model-checks, lane-plan, provenance, read, and the two reusables) start with `. ` (a full stop and a space) so they sort first; `! ` and other escaped characters did not sort first on GitHub. **Pull request title** `<brief> <stage>: <what>`, e.g. `392c S2: run 9 arms and report`; the pull request number is GitHub's. (author, 2026-12-14)
- **Results** under `results/`: a lower-case slug; final runs `results/final-run/<date>-run<N>`. A run record names who pushed it.

## Modes: Manual and Automated (author, 2026-12-13)
The author names the mode in the session prompt (`Mode: Automated`); with none named the mode is **Manual**.
- **Manual**: nobody waits for or polls a run. After a run starts, push, write its id as "started, not read", do any stage that does not need it, else end the chat.
- **Automated**: the agent waits for its own runs (a dispatched study or read, the pull request's `standard-checks` when the next step needs it) and carries on in the same session. Everything else is unchanged: push before every dispatch, do any stage that does not need the output first, and stop for the author, the guru or a judgement call as in Sessions and stages.
  - **Wait schedule, per run:** 1 minute, then 5, then 15, then 30, then every 60 minutes. Between waits do nothing and read nothing: one wait, then one status check (`gh run view <id> --json status,conclusion`, one line). Read the logs only when the run has completed. Never loop on the status, never watch, never recheck sooner than the schedule says.
  - **How to wait:** with a sleep in the shell, one call per wait and no output, setting the call's timeout above the sleep (`.claude/settings.json` allows up to 60 minutes; the hourly wait sleeps 58). If the shell refuses that timeout, chain sleeps of at most nine minutes. A wait costs tokens only as calls: that is why the schedule is coarse. Three waits cover 21 minutes, which is most runs; a split full-run part (about 70 minutes) takes the 30-minute and one or two 60-minute waits.
  - **Limit:** after four hours of waiting on one run, write the id as "started, not read", say so in the progress block and end the chat (Manual's rule).
  - Write `Mode: Automated` in the progress block's Resume line, so a later session knows.

## Sessions and stages (author, 2026-12-06)
A brief's stages are the order of work, not session limits. Carry on from one stage to the next in the same session, and stop only when you must:
- **The next step needs the output of a run you have just started** (Manual mode; Automated waits, see Modes): push, write the run id in the change report and the progress block as "started, not read", and end the chat. Reading the run is the next session. If a later stage does not need that output, do it first.
- **The author has to rule** (`NEEDS THE AUTHOR`, a question the brief cannot answer), a conflict needs judgement, or the author sends the wrap-up prompt (`project/agents/handover.md`).
- Nothing else ends a session: not a finished stage, not a pushed checkpoint, not a green check.
Every stage ends with a commit and a push (`<role>(<brief>): wip stage N done`), before the next stage starts and before any run is dispatched, so a session that dies loses at most the stage in progress. No checks are needed to push. This replaces the "one session does one stage" lines in briefs written before 2026-12-06.

## Git
- `main` deploys the site on every push. Never force-push `main`. No branch ruleset (author, 2026-12-05; `project/github/README.md`): guru docs-only edits may go straight to it.
- One branch per task, from a fresh `main`: `git fetch`, then `git checkout main && git reset --hard origin/main`, then branch. In a shallow clone, once: `git config remote.origin.fetch '+refs/heads/*:refs/remotes/origin/*'`, `git fetch --depth=50 origin` (a rebase or the pack build needs `git fetch --unshallow origin`). Push with `git push -u origin HEAD`.
- **No stacked pull requests (author, 2026-12-13).** Every pull request targets `main`. A later stage opens its pull request only after the earlier one has merged (the brief's `Depends on` says so); until then work on it locally or on the same branch. A stacked pull request merged into its base branch is lost on main.
- **Merge early, one at a time (author, 2026-12-13).** Ops merges each pull request, on the guru's order, as soon as its `standard-checks` is green, in dependency order. Merging main into your branch is the agent's job before opening the pull request and again if the guru reports a conflict; do not push to a branch while it is being merged, and read `git log origin/<branch>` before you push (the guru may have merged main into it). A pull request that adds a lever, a budget row or a provenance row will conflict with the next one that does: open it small and early.
- A pull request that conflicts with main runs no checks and prints no message (`mergeable` false): merge main into the branch first (302c).
- **A branch never commits a generated file (407c).** `project/lane-plan.html`, the agent table in `project/STATUS.md` and `model-specs/parameter-provenance.csv` and `.md` are regenerated by a workflow on `main` after a merge (`lane-plan.yml`, `provenance.yml`); do not run the generators to commit their output, and on a conflict in one of them take upstream. On a branch `build_lane_plan.py --check` and the provenance tests only show that the generator runs clean on your inputs; a malformed header, a lever with no row, or a ranking or curated-csv drift still fails (a content error). The tripwire baseline (`project/restructure/move-tripwire-baseline.json`) pins no hash of `levers.json` or the pack (407c): a lever or pack brief does not touch it. A changed register row or legacy fixture re-pins that one hash; the 20-path numbers are re-pinned only on the author's word. Lists that many branches add to hold one item to a line, sorted: put a new item at its place, not at the end (`tests/project/tools/test_one_item_a_line.py`).
- Never pipe `git rebase`, `git push` or `git merge` through `tail` or `head`: the pipe hides the exit code. Run it bare, then `git status -sb`.
- A stop-hook warning of unpushed commits is checked silently (`git ls-remote origin <branch>` against `git rev-parse HEAD`); report it only when they differ.
- `project/STATUS.md` prose and `project/decisions.md` are edited by the guru, and by ops pasting the guru's text: fetch immediately before editing, keep to your own lines, on a conflict take upstream and reapply.

## Finishing a brief (no rebase loop)
1. Push the branch. `standard-checks` on the pull request runs the quick end-to-end rough run and one 2-path run per entry of `model/model_v3/lever_smoke/` (302c): nothing to dispatch or wait for. A brief that adds a non-default lever adds its own file there, `<brief>-<slug>.json` with `brief`, `name` and the `run.py` `args` (`--lever name=value`; name a grid point if the default register has no feasible point). If model code changed, dispatch `timing-check` (`gh workflow run model-checks.yml --ref <branch> -f run_timing_check=true`; the workflow must be on `main`), not waited for; it can cancel the branch's other `standard-checks` run (one group per branch), so that run reads cancelled: expected, the pull request runs `standard-checks` itself.
2. Open the pull request with `gh api repos/wealthdeltatax/WealthDeltaTax/pulls -f title= -f head= -f base=main -f body=` (`gh pr create` is blocked). `standard-checks` starts by itself.
3. Do not enable auto-merge (with no ruleset nothing holds a merge for the checks). Ops (on the guru's order) or the author merges once `standard-checks` on the pull request is green: `gh api -X PUT repos/wealthdeltatax/WealthDeltaTax/pulls/<n>/merge -f merge_method=merge`.
4. Write the change report (`project/agents/change-report.md`) with every run id as "started, not read" and end the chat (this is the last stage; mid-brief stages follow Sessions and stages above); in Manual mode do not wait for any run. A rebase only for a textual conflict. The author or guru restarts a chat when runs finish; a failure goes to the guru (the brief and run name trace the cause).
- **Say `READY TO MERGE` only when:** every criterion met and measured; every check the brief names run and passed; the change report committed; the diff inside the brief's `Touches` (plus its progress file, `project/agents/friction-log.md` and `project/brief-suggestions.md`); no open question for the author.
- **Otherwise leave it pushed and say `NEEDS THE AUTHOR`:** a criterion unmet or a check not run; the brief says the author reviews; the diff touches `papers/legacy/` or deletes tracked files the brief does not name; a conflict needs judgement. After a merge, `standard-checks` runs on `main`; a failure goes to the guru.
- A change under `website/`, `data/input-register/`, `literature/`, `model/` or `.github/` deploys the site when it merges: the local build the brief names must pass before it is merged; if the deploy Action fails on `main`, the guru reverts the merge commit at once.

## Tests (author, 2026-12-01 and 12-03)
1. **What runs where.** Anything over about 2 minutes (run, study, pilot, timing or check) runs on GitHub Actions, never in the agent's session (author, 2026-12-22). So do the suites, the tripwire, the full lever smoke list and every study, whatever their length. Before every push of code, run locally only what shows that the code runs (author, 2026-12-14; 407c):
   - `python -I project/tools/check_agent_docs.py` and `python -I project/tools/build_lane_plan.py --check`
   - the rough run, 20 paths: `PYTHONPATH=model python model/model_v3/run.py --size rough` (without `PYTHONPATH=model` it stops with "No module named model_v3")
   - the smoke entry of any lever you touched: `PYTHONPATH=model python model/model_v3/run.py --size rough <its args> --out <scratch dir>` (an entry carries no `--size`; without it the run is full size)
   - `pytest` on the test files you wrote or changed (those files only; `tests/project` too when rule 2 asks for it)
   - your study driver's smallest case, under a time cap of about 2 minutes

   `results/dashboard/build.py` may also run locally (it reads committed csv and runs no model). Never recapture a pin, digest or fixture locally (the fixtures hold only on the AVX512 path: set `NPY_DISABLE_CPU_FEATURES=X86_V4`).
2. Retest only on a relevant change: a rebase or pull that brings in only documents (`project/briefs/`, `project/progress/`, `project/STATUS.md`, `project/decisions.md`, `project/lane-plan.html`, `project/lane-plan-lanes.json`, `project/brief-suggestions.md`, `project/agents/`, `project/inbox/`, `research/notes/`) needs those two checks and `tests/project`; any other path means the tests for it (`git diff --stat <last-tested> origin/main`; unsure: relevant). In CI, a results file that nothing heavy loads also counts as a document (`RESULTS_READ` in `docs_only.py`), and the tripwire and the byte-equality tests (marker `equality`) run only when a change can affect them (407c).
3. Write every run id in the report as "started, not read" until you have read it (the pull request's `standard-checks` too); never write "passed" before the result exists. No reruns after the merge without a reason in the review.
4. The big runs (`convergence-test`, `smoke`, `acceptance-run`, `full-run`, split runs, anything over about 10 minutes) run only when the author asks or the brief says why. Waiting for runs: Modes above. The guru writes ids in `project/STATUS.md` (Runs started).

## Runs: one study run per brief (author, 2026-12-05)
A study or read workflow starts only by `workflow_dispatch` or on a push whose head commit message contains `[run]` (or the tag the workflow file names, where two studies share a branch); `standard-checks` stays automatic. After a run has started, a later commit changes the driver only if it can alter the run's numbers. A change that only adds an option or output is named in the report as "no effect on the run" and not rerun; the neutral check (same outputs with the option off) is what lets the first run stand. A rerun is for a changed default path, a failed run or a result in doubt, and the report says which. Every figure in a report names the run id, the brief and the commit. Detail: the code guide.

## Rules for all
- **No subagents (author, 2026-12-10).** Do not start subagents, parallel agents, forks or background workers for a brief. Do the task yourself, one step after another: stage by stage, file by file. If the work seems too big for one session, checkpoint as `project/agents/handover.md` says and end the session; do not split it across agents. (Starting a GitHub Actions run the brief names is not a subagent.)
- Generated, never edit by hand: `_build/`, `_site/`, `website/registry/anchors.yml`, `website/registry/crosslinks.json`, the lane plan and STATUS agent table. Change the source and regenerate.
- Router first, then your guide, then only the files the task names. Do not open `project/briefs/done/` or `research/model-lessons/`. `project/OVERVIEW.md` is a map and can be stale: read by section, the files are the truth.
- Convert a PDF, Office file, ODS or RTF first: `python -I project/tools/to_markdown.py file`. `papers/legacy/` is canonical: never rewrite a paper to make a check pass.
- End every task with the change report (one line if it changed no files). A result that misses its target is reported with numbers; do not change the check. If a task conflicts with the repo or is ambiguous on something that matters, stop and ask with a proposal.
- A session can end at any time: checkpoint as `project/agents/handover.md` says.
- An instruction, workflow or tool that fails you: append an entry to `project/agents/friction-log.md` at once (always allowed in `Touches`) and name it in the report. A problem outside your brief: an entry in `project/brief-suggestions.md`.
- Only the guru edits `project/OVERVIEW.md` and `project/STATUS.md`; others report changes and flag drift.
- Role skills are stubs that point here. Change behaviour by editing `AGENTS.md` or `project/agents/`, never a stub.
