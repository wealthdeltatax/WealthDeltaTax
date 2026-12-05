# 275: One short naming convention for runs, branches and commits (who pushed it), and a refresh of the skills, agent guides and housekeeping docs

- **Status:** ready
- **Agent:** none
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

## Part B: refresh and shorten the instruction documents
Targets: the five role skills (`.claude/skills/*/SKILL.md` and the `project/skills/*.skill` packages, which must be rebuilt and re-listed for the author's re-upload to the claude.ai account, lane plan to-do `skills`), `AGENTS.md`, `START_HERE.md`, `project/agents/*.md` (code, guru, research, web, writing, openai, brief-template, change-report, handover, overview-maintenance, README, friction log), `OVERVIEW`, `STATUS` and `decisions` housekeeping rules.
- **Keep only what an agent needs to act:** the rule, the command, the path, the one gotcha. Remove history ("friction log, five sessions"), dated notes whose rule is now permanent, duplicated rules (one home per rule, the rest link), and anything for a role no longer used.
- **Archive, do not delete:** move removed text to `archive/project/docs/<file>-<date>.md` (one file per source) with a line in `archive/README.md`.
- **Target sizes (propose, then meet):** `AGENTS.md` under 60 lines, each role guide under 40, each skill stub under 10, `brief-template.md` under 60.
- **Resolve the stale and the contradictory:** the stubs' paths, the test rules (all tests on Actions; only `rough-run` waited for), the auto-merge rule, the Touches rule for generated lane-plan files, `run_acceptance` defaults, run names (Part A). Read every file for statements that are no longer true (for example: the plugin copies, "fast" checks, old job names).
- **Do not change meaning:** a rule's content changes only where this brief or the author says so; list every rule you dropped as obsolete in the change report with a one-line reason.

## Touches
`AGENTS.md`, `project/START_HERE.md`, `project/agents/`, `.claude/skills/`, `project/skills/`, `archive/project/docs/`, `archive/README.md`, `.github/workflows/*.yml` (run names only, nothing else), `project/tools/check_agent_docs.py` and its tests, `results/final-run/how-to-run.md`, `project/STATUS.md`, `project/lane-plan.html`, `project/lane-plan-lanes.json`.

## Acceptance criteria
- The naming rule exists in one place; every workflow has a role-tagged `run-name:`; the template and how-to-run use it.
- Every target file meets its size or the change report says why not; every removed passage is in the archive.
- `check_agent_docs.py`, `build_lane_plan.py --check`, `tests/project` and `standard-checks` pass on Actions; a workflow-name change is exercised by one `standard-checks` run on the pull request.
- Rebuilt `.skill` packages listed for the author.
- The author reads the shortened `AGENTS.md` and the five stubs before merge: **Status `review`; NEEDS THE AUTHOR** (no auto-merge).

## Out of scope
Changing model code, results or papers; renaming old branches or runs; the account upload itself.

## Report back
Change report as in `AGENTS.md`, with a table of dropped rules and their reasons.
