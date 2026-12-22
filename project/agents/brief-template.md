# Brief template

Save to `project/briefs/open/NNNx-short-slug.md`; keep a brief as short as the change allows. The heading inside stays `# NNN: Title` (no letter). Example file: `001c-model-audit.md`.

**Lane letter `x`** says which role runs it: `g` guru (`wdt-guru`), `w` writing (`wdt-write`), `c` code (`wdt-code`), `r` research (`wdt-research`), `s` site (`wdt-web`). Number: the next unused three digits across `project/briefs/open/` and `project/briefs/done/`.

The header lines are read by `project/tools/build_lane_plan.py`, which generates the lane plan and the STATUS agent table; `check_agent_docs.py` fails on a malformed one. A brief **never commits the generated files**: `lane-plan.yml` regenerates them after the merge, so they are in no brief's `Touches`. A brief whose stages run apart may add `- **Row:** 183a | agent 4 | ready | needs none | length 1 | text` lines.

```markdown
# NNN: <Title>

- **Status:** underway | review | ready | unassigned | author | hold  (first word; the rest is free text; unassigned = ready to go, maybe waiting on Needs, no agent yet; hold = needs more information or refinement)
- **Agent:** 2 to 6, author, openai (notes under project/inbox), or none
- **Needs:** <ids of open briefs, ~ before a soft file-order need, e.g. 151c, ~176c; none>
- **Length:** <sessions; default 1>
- **Asks:** <optional: decisions needed from the author, separated by semicolons; "none" or empty shows no card; delete when answered>
- **Author/date:** <author> with the guru, <YYYY-MM-DD>
- **Depends on:** <brief numbers, or none>
- **Read:** <exact files and overview sections; nothing else need be opened; a file that is not on `main` is named with its branch, for example `x.md` on `code/NNN-name`>

## Goal
What the user gets, and why. One or two sentences.

## Decisions (author, <date>)
The author's stated rules, in their words where it matters.

## Design
Behaviour written so someone who was not in the conversation can build it. A brief that cannot be split says why in one line here.

## Touches
Files and areas affected (not the generated lane plan or STATUS table). A brief that runs a study names its caller workflow under `.github/workflows/` here (friction 287c, 281c: otherwise the verdict is NEEDS THE AUTHOR for one added file).

## Stages and session budget
Sequential stages only: `- <id>: <what>. Checkpoint: <what is pushed>; check: <cheapest check>`. Parallel parts are separate briefs; research and data briefs are capped by blocks. Rules and size limits: `reference/guru/brief-splitting.md`. Required in every brief (author, 2026-12-06): stages are the order of work, not session limits; each stage ends with a push; the session carries on and ends only where a run's output is needed or the author must rule (`AGENTS.md`, Sessions and stages). A one-stage brief writes one line.

## Inputs and early check (build stages)
Each register row, pack field or file the stage reads and where it exists (a missing one needs its own brief first). If the stage feeds a target number, the cheapest check against it, and: stop and report the numbers if it misses.

## Acceptance criteria
Measurable: a test, a bound, a manual check. For experiments, an adoption bar written before measuring.

## Checks to run
Only the checks that prove this brief: name the test files and quick checks; no whole suites (one pass of `standard-checks` runs on the pull request, `AGENTS.md`). Anything over about 2 minutes runs on Actions; over about 10 minutes also needs its reason. A brief that needs held workbooks or a repo script says the run needs a checkout and a shell.

## Out of scope

## Open questions
The implementer asks rather than guesses on these.

## Implementation notes
Progress and change reports: `project/progress/<NNN><lane>.md` (the agent's file, 407c).
```
The agent creates that file at its first stage (`handover.md`); the progress block and the change reports (`change-report.md`) go there, not in the brief.

The progress block:
```
<!-- progress:start -->
- **Done:** / **Next:** / **Decisions:** / **Gotchas:** / **Not run:** / **State:** (pushed commit)
- **Resume:** exact branch name and `git fetch origin <branch>:refs/remotes/origin/<branch>`, last block pushed, first action
<!-- progress:end -->
```

**A new lever** comes with a neutrality test (off equals today, byte for byte) and its own smoke file `model/model_v3/lever_smoke/<brief>-<slug>.json` (407c); name both in Acceptance.

**Touches checklist (friction 341c, 333c).** A brief that adds a lever with a new module also touches `runner.py` (the context field), the layer table in `conftest.py`, the budget rows in `architecture.md`, `lever-register.md` and a workflow caller (407c: a lever does not touch the tripwire baseline). A brief that widens a lever's range greps for the same bound downstream (`replacement.py` refused S1 below 0) and lists the files, tests included (a test file can sit at its budget). A brief that scales a household-year quantity says to do it inside `arm.py`'s own `_year` (a driver patch cannot be scaled from above; `line-anchor.md`).

A brief's results folder is `results/<NNNc>-<name>/` (the brief number first, so `results/` sorts by brief; author, 2026-12-19). A `Touches` line names it so.
