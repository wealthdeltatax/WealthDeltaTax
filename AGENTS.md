# Notes for agents working on this repo

Read `project/START_HERE.md`, then the guide for your role in `project/agents/`. This file holds only rules every role shares; role rules live in the role's own guide.

## Roles
- **guru**: design partner, owns docs, overview, status, briefs, scaffold health.
- **code**: model and pipeline code, tests, tools.
- **writing**: drafts, edits, formats and compresses the papers.
- **research**: references, bibliography, literature.
- **web**: Quarto site, build, deploy.
- **The author** (K. Ogata) decides open questions.

## Who owns what
By path; where a task crosses a line, name one change owner and the other role as reviewer, and do not edit the same file in parallel.

| Path | Owner | Note |
|---|---|---|
| `model/`, `tests/`, `project/tools/`, `results/` | code | tests: others propose, code implements |
| `website/`, `.github/workflows/` | web | no change to paper claims |
| `papers/legacy/` | writing | substantive argument changes need the author |
| `literature/references.bib`, reference records, `research/`, `literature/` | research | author-controlled fields need confirmation |
| `project/` (overview, status, briefs, agents, skills), `model-specs/` | guru | does not override the rows above |
| Unclear or cross-role | guru coordinates | ask the author if it changes substance |

## Git
- `main` deploys the live site on every push (the workflow runs only on `main`, never on a branch). Push to `main` only by the auto-merge rule below, or for guru docs-only edits.
- One branch per task: `brief/NNN-slug` or `fix/<slug>`, from the latest `main`. Commit and push to the branch.
- Never force-push `main`. `git pull --rebase` before pushing.
- Branch only from a fresh main: `git fetch`, then `git checkout main && git reset --hard origin/main` (nothing of yours on local main), then branch. Do not rely on a local main you have not just reset.
- Never pipe `git rebase`, `git push` or `git merge` through `tail` or `head`: the pipe hides the exit code and the next command runs mid-conflict. Run it bare, then `git status -sb`. After a merge to `main`, do not rebase older commits onto it; if a rebase replays commits already merged, `git rebase --abort` and fast-forward instead.
- `project/STATUS.md` and `project/lane-plan.html` are edited by several agents and conflict often. Fetch immediately before editing them, keep the edit to your own lines, and on a conflict take upstream and reapply your lines. Do not resolve by keeping both sides.
- **Session start in a shallow clone (every code, research or web session):** the clone tracks `main` only, so a pushed branch has no `origin/<branch>` ref and the stop hook reports it as unpushed. Run once: `git config remote.origin.fetch '+refs/heads/*:refs/remotes/origin/*'`, then `git fetch --depth=50 origin`. Push the branch with `git push -u origin HEAD`. A session that rebases, runs the tripwire or builds the pack needs full history: `git fetch --unshallow origin`.
- A stop-hook warning of unpushed commits that appears anyway is checked silently (`git ls-remote origin <branch>` against `git rev-parse HEAD`). If they match, do nothing and do not mention it in the reply or the change report; report it only when they differ.
- Commit message: `type(scope): imperative summary`; types `feat fix refactor docs chore perf`. Stage specific files; one logical change per commit.

## Auto-merge
When a brief is finished, its agent merges its own branch into `main`; the author does not need to approve.
- **Merge when all hold:** every acceptance criterion is met and measured; every check the brief names has run and passed; the change report is written and committed; the diff stays inside the brief's `Touches` (plus `project/agents/friction-log.md` and the generated `project/STATUS.md`, `project/lane-plan.html`, `project/lane-plan-lanes.json`, which a Status change makes you regenerate); no open question for the author remains.
- **How:** `git fetch`, rebase the branch on `origin/main`, re-test only as the Tests rule below says, then `git push origin HEAD:main`. Fast-forward only; never force. Then say "brief NNN merged, ready to retire" in the change report.
- **Before merging a change that affects the site** (anything under `website/`, `data/input-register/`, `literature/`, `model/`, `.github/`): the local build named in the brief must pass first, because the push deploys at once. After the push, watch the Action; if it fails, revert the merge commit on `main` immediately and report.
- **Do not merge, leave the branch pushed and say `NEEDS THE AUTHOR`, when:** a criterion is unmet or a check was not run; the brief says the author reviews; the diff touches `papers/legacy/` (paper text) or deletes tracked files the brief does not name; a rebase conflict needs a judgement call.
- The guru reviews after the merge (criteria with numbers, status, decisions entry) and may revert.

## Tests: one full pass per brief (author, 2026-12-01)
Tests run once at each level and are not repeated by the next role. Levels and times are in `project/agents/agent-code.md` (Running tests).
1. **Retest only on a relevant change.** A rebase, pull or merge that brings in only documents (`project/briefs/`, `project/STATUS.md`, `project/decisions.md`, `project/lane-plan.html`, `project/lane-plan-lanes.json`, `project/brief-suggestions.md`, `project/inbox/`, `project/agents/`, `research/notes/`) needs only `python -I project/tools/check_agent_docs.py`, `python -I project/tools/build_lane_plan.py --check` and `python -m pytest tests/project -q` (seconds). Any other changed path (model specs, data, code, tests, `.github/`, `website/`) means the tests for what changed. If unsure, treat it as relevant. `git diff --stat <last-tested-commit> origin/main` shows which.
2. **Every test runs on GitHub Actions; only `rough-run` is waited for (author, 2026-12-03, replaces the 2026-12-02 rule).** Run no test locally: no `pytest`, no suite, no local `rough`. The two seconds-long script checks `python -I project/tools/check_agent_docs.py` and `python -I project/tools/build_lane_plan.py --check` may run locally; they are not tests. While working, run your own code or driver by hand if the brief needs its output. (1) **If your change touches model code,** push the branch first, then dispatch `rough-run` on it (`gh workflow run model-checks.yml --ref <branch> -f run_rough=true`; the workflow file must already be on `main`) and **wait for it** (about 2 to 3 min); it passes when the job succeeds and its `outputs.json` has no I1 or other error. If it fails, fix and push again. This is the only run an agent waits on. (2) Then open the pull request (`gh api`, see rule 5). `standard-checks` starts by itself on it; also dispatch `timing-check` (`-f run_timing_check=true`) if model code changed. (3) Write every run id in the brief's change report and progress block as "started, not read" (the `rough-run` as read, with its result); never write "passed" before the result exists. (4) **Then end your chat.** Do not wait for `standard-checks`, `timing-check` or any other run. The last message names the runs started (ids) and what is left to do when they are green (merge, read, next step). The author restarts the chat when the runs have finished. A failure is investigated by the restarted agent or the guru. Do not rerun for a rebase that satisfied rule 1.
3. **No reruns after the merge.** The guru and any later role read the change report, the diff and the CI result on the merged commit; they do not rerun the suites. A rerun needs a reason written in the review: a result that looks wrong, a criterion no run covered, or a probe of a suspected bug.
4. **The author asks for the big runs.** The `convergence-test`, `smoke`, `acceptance-run`, `full-run` and split runs (other than the `rough-run` and `timing-check` runs that rule 2 starts; `standard-checks` starts by itself), and anything else over about 10 minutes, run only when the author asks or when the brief says why it needs one. Nobody waits for a run to finish: the guru too starts a run, writes its id in `project/STATUS.md` (Runs started), and goes on; the author checks it later.
5. **Pre-merge run (220c):** CI is the pre-merge run. The agent opens a pull request (`gh pr create` is blocked here; use `gh api repos/wealthdeltatax/wealthdeltatax/pulls -f title= -f head= -f base= -f body=`), GitHub runs the standard checks once (only the document checks for a documents-only change, decided by `project/tools/docs_only.py`), and the agent merges when `standard-checks` passes (the `timing-check` run of rule 2 does not hold up the merge). No suite runs locally (rule 2); the 13 slowest tests carry the `slow` marker and run in CI too. After the agent ends its chat (rule 2), the restarted agent or the guru merges once `standard-checks` is green on the head commit.

## Skills
Role skills are stubs that point here. To change how a role behaves, edit the instructions the stub points to (`AGENTS.md`, `project/agents/`), never the skill, and do not propose skill edits for a rule, a routine or a path: a rule written in a stub is not read by the other agents. The stub changes only if the file it points to is renamed or moved (`project/agents/README.md` says how).

## Generated files (never edit by hand)
`_build/`, `_site/`, `website/registry/anchors.yml`, `website/registry/crosslinks.json`. Change the source and regenerate.

## Reading
- Router first, then your role guide, then only the files the task names. Do not open `project/briefs/done/` or `research/model-lessons/`.
- `project/OVERVIEW.md` is a map and can be out of date; the files are the truth. Read by section.
- A PDF, Office file, ODS or RTF you need to read: convert it first with `python -I project/tools/to_markdown.py file` and read the Markdown (details and the ODS/RTF route in `project/agents/agent-research.md`). Do not Read the raw binary.
- `papers/legacy/` is canonical. Never rewrite a paper to make a check pass.

## Finishing
- End every task that changed files with the change report (`project/agents/change-report.md`). A question answered or a review given in the reply needs no report.
- A session can end at any time: checkpoint as `project/agents/handover.md` says.
- If a result misses its target, say so with numbers. Do not change the check to make it pass.
- When an instruction, workflow or tool fails you (missing or stale rule, command that does not work as written, forced guess), append an entry to `project/agents/friction-log.md` at once; it is always allowed in a brief's `Touches`. Name it in the change report.
- A problem outside your brief that needs its own brief: do not fix it. Append an entry to `project/brief-suggestions.md` (format at the top of that file) and mention it in the change report.
- If the task conflicts with the repo or is ambiguous on something that matters, stop and ask with a proposed resolution.
- Only the guru edits `project/OVERVIEW.md` and `project/STATUS.md`; others report changes and flag drift.
