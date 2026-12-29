# 544: Long studies leave a runner free for checks

- **Status:** ready; agent 4 (author, 2026-12-29); built; measurement when no study is running
- **Agent:** 4
- **Needs:** ~508c
- **Length:** 1
- **Asks:** none
- **Author/date:** K. Ogata with the guru, 2026-12-28
- **Depends on:** none
- **Read:** `project/github/study-caller.yml.template`; `.github/workflows/study-reusable.yml`; the newest study caller with a matrix

## Goal
A long study uses at most 19 of the 20 hosted runners (GitHub Free's limit on concurrent jobs), so a check can start at once, and gives up more as checks ask for them.

## Decisions (author, 2026-12-28)
19 by default; down to 18 if other checks need runners, if there is a way.

## Design
1. The caller template's matrix job gets `max-parallel`, from a `workflow_dispatch` input `parallel`, default 19; a push start (no inputs) also gets 19: `max-parallel: ${{ fromJSON(inputs.parallel || '19') }}`. Keep `fail-fast: false`.
2. GitHub fixes `max-parallel` when the run starts. The move to 18 is therefore not a setting: with one check on the spare runner, a second check waits until a study job ends and should take that slot before the study's next job. GitHub documents no queue order, so measure it: a matrix of more than 20 short sleep jobs, then two one-job runs dispatched; record when each started.
3. So that the wait is short, size a study's jobs to about 60 minutes or less (more groups than runners, one artifact each, as now). Say so in the template.
4. Two studies at once would ask for 38. State in the template: one long study at a time; a second is started with `parallel` set so the two sum to 19, and the first was started low enough for it.
5. A test: a study caller added after this brief that has a matrix also sets `max-parallel`.

## Touches
`project/github/study-caller.yml.template`; callers of studies not yet run; `tests/project/`; `project/agents/agent-code.md` (one line). Do not edit the workflow of a run in progress.

## Stages and session budget
One stage; pull request.

## Acceptance criteria
The measurement shows 19 study jobs at most, and where the freed slot went when a second check waited. If the study's next job took it instead, say so and propose the fallback (start at 18).

## Checks to run
`check_agent_docs.py`; `standard-checks` on the pull request.

## Out of scope
The split jobs in `model-checks.yml`; a runner pool or self-hosted runners; old callers.

## Open questions
None.

## Released 2026-12-29: order and conflicts (author, with the guru)

- Assigned to agent 4. The build is on `code/544-free-runner`; what is left is the measurement and the pull request.
- Do not push the measurement while any study runs, 508c included: it would take runners and spoil the reading.
- Possible conflict: `project/github/study-caller.yml.template` and `project/agents/agent-code.md`; other studies' new callers must set `max-parallel` once this is merged.
