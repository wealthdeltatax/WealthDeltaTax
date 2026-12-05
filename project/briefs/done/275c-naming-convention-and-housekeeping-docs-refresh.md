# 275: One short naming convention for runs, branches and commits (who pushed it), and a refresh of the skills, agent guides and housekeeping docs

- **Status:** done; retired 2026-12-05 (PR 61; role-first names on branches, commits and all 32 run names; [run] gate on the 15 study workflows; reusable study and read workflows; finish without a rebase loop; guides under size; ruleset ready, not imported)
- **Agent:** 3
- **Needs:** none
- **Length:** 3
- **Author/date:** K. Ogata with the guru, 2026-12-04
- **Depends on:** none; best run when few agents are mid-brief (it edits the files they read), so start it when the author says
- **Read:** `AGENTS.md`, `project/START_HERE.md`, everything in `project/agents/`, `.claude/skills/*/SKILL.md`, `project/skills/*.skill`, `project/agents/friction-log.md` and its archive, `.github/workflows/*.yml` names, `results/final-run/how-to-run.md`, `archive/README.md`

## Goal
(1) Runs, branches and commits say at a glance who pushed them and what for. (2) The instruction documents shrink to the useful information only; what is dropped is archived, not lost.

## Part A: naming convention (decide, document in one place, apply from now on)
Propose and apply one short scheme, for example:
- **Role tag:** `guru`, `code`, `research`, `web`, `write`, `author`, `openai`.
- **GitHub Actions run name** (`run-name:` on every workflow): `<role> <brief> <what> [<detail>]`, e.g. `code 260c nine-taxes study`, `code 260c nine-taxes read`, `guru final-run 6`, `code standard-checks`. Push-triggered runs take the role and brief from a fixed prefix in the workflow file; dispatched runs take a `by` input defaulting to `code`.
- **Branch:** `<role>/<brief>-<slug>` (today `brief/NNN-slug`; say whether to rename or keep, and migrate nothing already merged).
- **Commit subject:** `<role>(<brief>): <what>`.
- **Result folders and records** under `results/`: lower-case slug, plus date and run number for final runs (`final-run/2026-12-03-run5` stays); the run record names the pusher.
Check the existing 25 workflows, the study and read pairs, the dashboard's full-run listing and `how-to-run.md`; keep every name short (about 40 characters). Write the rule once (suggest `AGENTS.md`, six lines) and point the guides at it; update the study and read workflow template that agents copy; add a check to `check_agent_docs.py` if it is cheap (every workflow has a `run-name:` starting with a role tag).

## Part A2: do not repeat a long run without a reason (author, 2026-12-05)
A study workflow that starts on every push to its branch reruns an hour-long job when the agent's finishing commit touches the driver (266c: a `--only-six` flag added after the first run started a second, redundant run). Aim: one study run per brief unless the numbers could have changed.
- **Rule to write (in the code guide and the workflow template):** after a study run has started, a later commit changes the driver only if the change can alter the run's numbers; a change that only adds an option or output (a flag, a table) is named in the change report as "no effect on the run" and is not rerun. The report cites the first run's id and its artifact sha256; a reader can trace any figure to that run and its brief.
- **Mechanism:** workflows start by `workflow_dispatch` only, or on a push whose commit message carries `[run]`; a push without the marker never starts a long study. Keep `standard-checks` automatic. Apply to the existing study and read workflows (names only: path filters and triggers), and to the template agents copy.
- **Trust rule:** if the driver's default path is unchanged (neutral check: same outputs with the new option off), the first run stands; say so in the change report and do not rerun. A rerun is for a changed default path, a failed run or a result in doubt, and the report says which.
- **Traceability:** every figure in a report names the run id, the brief and the commit that produced it (the naming convention in Part A carries the brief and role in the run name).

## Part A3: GitHub features to adopt (author agreed 2026-12-05; repo is public, so standard runners are free; limits: 20 concurrent jobs, 6 h a job)
The author has ticked **Allow auto-merge** and **Automatically delete head branches** (Settings, General, Pull Requests). No ruleset exists yet. Read the GitHub documentation for each item (fetch, cite) before relying on it.
- **Opt-in long runs:** a study workflow starts only by `workflow_dispatch` or on a push whose head commit message contains `[run]` (a job `if:` on the message); `standard-checks` stays automatic. Use `concurrency` keyed on workflow and branch: `cancel-in-progress: true` for `standard-checks`, `false` for studies (a cancel would lose the run).
- **Reusable workflows:** one reusable study workflow and one read workflow (inputs: brief id, driver path, artifact name, role tag), called by thin per-brief files, replacing the near-identical 25 copies. The template agents copy becomes the thin caller. Run names carry role and brief (Part A).
- **Job summary:** every study and read run writes a short summary to the run page: brief, role, commit, seed, artifact sha256, "no effect on the run" notes.
- **Finish without a rebase loop (the problem: the Auto-merge rule says rebase on `origin/main` and push fast-forward only, so each move of `main` restarts the checks and an agent looped).** New finish steps: push the branch, open the pull request, `standard-checks` starts, enable auto-merge (`gh pr merge --auto --merge`, or the REST equivalent if `gh pr create` or merge is refused; record how it works from a session), write the change report, end the chat. No rebase unless there is a textual conflict. Rewrite the Auto-merge section of `AGENTS.md` to this.
- **Ruleset (the author imports the JSON; the agent writes it and tests nothing on `main`):** a branch ruleset on the default branch: block deletion and force pushes; require the `standard-checks` status check with **"require branches to be up to date" off**; the owner as bypass actor; auto-merge works only once this exists. Verify the exact check name as GitHub lists it. Ship it as `project/github/main-ruleset.json` with a four-line "how to import" note (Settings, Rules, Rulesets, New ruleset, Import a ruleset). It must not take effect until the new finish steps are in `AGENTS.md` (direct pushes to `main` stop).
- **Check `main` after every merge:** `standard-checks` also runs on `main`; a failure goes to the guru, who reverts or fixes (the brief and run name trace the cause).
- **Generated lane-plan files stop conflicting:** briefs do not commit `project/lane-plan.html` or the generated block of `project/STATUS.md`. Regenerate them in one post-merge workflow on `main` (a push by `GITHUB_TOKEN` does not start other workflows; check that the push is allowed under the ruleset), and move the `build_lane_plan.py --check` run in `standard-checks` to `main` only; branches check only the brief's own header syntax. Update `brief-template.md` and the Touches rule (the generated files leave every Touches).
- **Not adopting:** environment reviewers (too much friction), merge queue (probably not available to a user-owned repo; say if verified otherwise).

## Part B: refresh and shorten the instruction documents
Targets: the five role skills (`.claude/skills/*/SKILL.md` and the `project/skills/*.skill` packages, which must be rebuilt and re-listed for the author's re-upload to the claude.ai account, lane plan to-do `skills`), `AGENTS.md`, `START_HERE.md`, `project/agents/*.md` (code, guru, research, web, writing, openai, brief-template, change-report, handover, overview-maintenance, README, friction log), `OVERVIEW`, `STATUS` and `decisions` housekeeping rules.
- **Keep only what an agent needs to act:** the rule, the command, the path, the one gotcha. Remove history ("friction log, five sessions"), dated notes whose rule is now permanent, duplicated rules (one home per rule, the rest link), and anything for a role no longer used.
- **Archive, do not delete:** move removed text to `archive/project/docs/<file>-<date>.md` (one file per source) with a line in `archive/README.md`.
- **Target sizes (propose, then meet):** `AGENTS.md` under 60 lines, each role guide under 40, each skill stub under 10, `brief-template.md` under 60.
- **Resolve the stale and the contradictory:** the stubs' paths, the test rules (all tests on Actions; only `rough-run` waited for), the auto-merge rule, the Touches rule for generated lane-plan files, `run_acceptance` defaults, run names (Part A). Read every file for statements that are no longer true (for example: the plugin copies, "fast" checks, old job names).
- **Do not change meaning:** a rule's content changes only where this brief or the author says so; list every rule you dropped as obsolete in the change report with a one-line reason.

## Touches
`AGENTS.md`, `project/START_HERE.md`, `project/agents/`, `.claude/skills/`, `project/skills/`, `archive/project/docs/`, `archive/README.md`, `.github/workflows/*.yml` (run names, triggers, concurrency, path filters, reusable study and read workflows, the post-merge lane-plan workflow; nothing that changes what `standard-checks` tests except where Part A3 says), `project/github/`, `project/tools/check_agent_docs.py` and its tests, `results/final-run/how-to-run.md`, `project/STATUS.md`, `project/lane-plan.html`, `project/lane-plan-lanes.json`.

## Acceptance criteria
- The Part A3 items are done as written: reusable study and read workflows, job summaries, the `AGENTS.md` finish steps without a rebase, `project/github/main-ruleset.json` with its import note, the post-merge lane-plan workflow; the author imports the ruleset after reading it.
- No study workflow starts a long run on a plain push; the first-run trust rule and the `[run]` marker (or dispatch only) are written in the code guide and the template; the existing workflows follow them.
- The naming rule exists in one place; every workflow has a role-tagged `run-name:`; the template and how-to-run use it.
- Every target file meets its size or the change report says why not; every removed passage is in the archive.
- `check_agent_docs.py`, `build_lane_plan.py --check`, `tests/project` and `standard-checks` pass on Actions; a workflow-name change is exercised by one `standard-checks` run on the pull request.
- Rebuilt `.skill` packages listed for the author.
- The author reads the shortened `AGENTS.md` and the five stubs before merge: **Status `review`; NEEDS THE AUTHOR** (no auto-merge; and the ruleset is imported by the author only after the new finish steps are merged).

## Out of scope
Changing model code, results or papers; renaming old branches or runs; the account upload itself.

## Report back
Change report as in `AGENTS.md`, with a table of dropped rules and their reasons.

## Implementation notes

### Progress
- **Done:** all blocks: Part A naming (AGENTS.md Names, run-name on all 32 workflows, check in `check_agent_docs.py` plus a test); A2 `[run]` gate and dispatch input on the 15 study workflows; A3 reusable `study-reusable.yml` and `read-reusable.yml`, caller templates in `project/github/`, job summary with artifact sha256, `lane-plan.yml`, `project/github/main-ruleset.json`, new finish steps in AGENTS.md; Part B shortened guides, archive, `.skill` packages rebuilt.
- **Next (author):** read the shortened `AGENTS.md` and the five stubs; import the ruleset after the merge; re-upload the five `.skill` files. **State:** NEEDS THE AUTHOR; PR opened, `standard-checks` started, not read.
- **Not run:** `tests/project` (on Actions via `standard-checks`); the ruleset (never tested; no change on `main`); auto-merge (cannot be exercised before the ruleset exists).

```
Change report
- Task: 275c One naming convention for runs, branches and commits, and a refresh of the instruction documents
- Files changed: AGENTS.md and project/agents/* (shortened, new Names, Finishing, Runs sections); project/agents/reference/{code,guru,research}/ (moved text); .claude/skills/*/SKILL.md (7 lines each) and project/skills/*.skill (rebuilt); archive/project/docs/*-2026-12-05.md and archive/README.md (the old text); .github/workflows/*.yml (run-name on all 32; [run] gate, dispatch input `by` and a note on the 15 study files; `by` input, run-name and the lane-plan step removed in model-checks.yml; new study-reusable.yml, read-reusable.yml, lane-plan.yml); project/github/ (main-ruleset.json, README.md, two caller templates); project/tools/check_agent_docs.py and tests/project/tools/test_check_agent_docs.py (rule 5); results/final-run/how-to-run.md; project/lane-plan-lanes.json, project/lane-plan.html (regenerated); this brief
- What is different now: names carry the role first (branch, commit, run name); a study starts only by dispatch or a `[run]` commit; a study or read is a thin caller of one reusable workflow with a job summary (brief, role, commit, seed, artifact sha256, "no effect on the run"); finishing a brief is push, pull request, auto-merge, report, end chat, with no rebase loop; the lane plan and agent table are regenerated after a merge; a ruleset file is ready for the author
- New or changed interfaces: dispatch input `by` (default code) on model-checks and the study workflows; `[run]` in a head commit message; `check_agent_docs.py` fails on a workflow without a role-tagged run-name; `lane-plan.yml`
- Acceptance criteria: A3 items as written: met in files, not exercised (the ruleset is not imported, auto-merge needs it, the reusable workflows have no caller yet). No study workflow starts on a plain push: met (job `if` on dispatch or `[run]`; read workflows keep their own-file push trigger, 15-minute reads). Naming rule in one place, every workflow role-tagged: met (AGENTS.md Names; check in `check_agent_docs.py`). Target sizes: AGENTS.md 59 (<60), guides code 37, guru 30, research 32, web 25, writing 27, openai 38 (<40), stubs 7 (<10), brief-template 56 (<60): met. Every removed passage archived: met (whole old file per source). Script checks pass locally; `tests/project` and `standard-checks` on the pull request: started, not read. `.skill` packages rebuilt: listed for the author (lane-plan to-do `skills`). Author reads AGENTS.md and the stubs: pending
- Deviations from the brief: `build_lane_plan.py --check` is not in `standard-checks` on `main` either; `lane-plan.yml` runs it after regenerating, because a check on `main` would be red until the regeneration lands (a branch's header syntax is still checked by `check_agent_docs.py`). Auto-merge command not exercised: the GraphQL fallback is documented only. The reusable workflows are untested until the first brief calls them. Docs did not say a ruleset satisfies auto-merge (they name branch protection); expected, to confirm on first use. Bypass: owner role Admin through a pull request only; GitHub Actions app always (id 15368, read from check runs); verify the ids on import. Required check context read from PR 55: `standard-checks (suites, checks, tripwire)`. Merge queue not checked. Existing 15 study and read workflows were not converted to callers (names, triggers only, as A2 says); the dashboard full-run listing was not found in `project/tools`
- Risks / follow-ups: the ruleset blocks direct pushes to `main` for everyone but the bypass actors: sessions pushing as the owner keep the PR-only bypass; the guru's docs-only direct pushes stop after import; a push by `lane-plan.yml` must be accepted (check on the first merge after import). Friction-log entry 266c (second study run) is addressed by the Runs rule; the guru sets its status. Old study branches filters still name `brief/NNN-*`
- Instruction friction: none new; the two entries with Status fixed moved to the archive
- Verification: `check_agent_docs.py` and `build_lane_plan.py --check` pass (rc 0); every workflow parsed with a YAML loader; sizes counted with `wc -l`; no test run locally (AGENTS.md Tests). Pull request `standard-checks`: started, not read
- Overview sections likely needing an update: the agent and workflow sections of OVERVIEW (names, finish steps, `lane-plan.yml`, `project/github/`)
- Commit / branch: code/275-naming-housekeeping (PR below)
```

Dropped or changed rules (every one; reason in one line):

| Rule (old place) | Now | Reason |
|---|---|---|
| Push to `main` only by auto-merge or guru docs-only (AGENTS Git) | PR route; docs-only direct until the ruleset | Part A3 |
| Rebase on `origin/main`, push HEAD:main fast-forward (Auto-merge) | push, PR, enable auto-merge, no rebase | Part A3: the rebase loop |
| Commit types `feat fix refactor docs chore perf` | `<role>(<brief>): <what>` | Part A |
| STATUS.md and lane-plan edits conflict, fetch before editing (Git) | prose only; generated files not committed by briefs | generated after merge |
| Generated lane-plan files in every Touches; "the `fast` check fails when stale" (template, guru) | out of every Touches | Part A3; `fast` renamed in 245c |
| Running tests table and "friction log, five sessions" history (code guide) | AGENTS.md Tests | duplicate; history |
| `pytest tests/project` run by the guru locally | Actions | Tests rule 2 |
| "If the repo keeps a generated brief index, regenerate it" (template) | dropped | no such index exists |
| `research.md`, `code.md` pointers in the template | removed | files do not exist (now `agent-*.md`) |
| Stop-hook paragraph in handover | AGENTS.md Git | duplicate |
| "Read first" section of the OpenAI guide | the session-start checklist | duplicate |
| Guru: "Keep files within budget. Docs-only edits may go straight to main" | Owns line; AGENTS Git | duplicate, ruleset |
| "Wait for local build, watch the Action" wording (Auto-merge) | one line in Finishing | shortened, meaning kept |
