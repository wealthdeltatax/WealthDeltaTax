# Friction log

Any agent appends here when the **instructions, workflow or tooling** failed it: a rule that was missing, stale or contradictory, a command that does not work as written, an ambiguity that forced a guess. Log only what cost time or caused a wrong action. Not here: a flaw in the brief (change report), work for a new brief (`project/brief-suggestions.md`), preferences.

Append at the bottom, at most four lines per entry, when it happens (commit it with your next checkpoint). Never edit or delete another entry; only the guru sets `Status`. The file merges with git's union driver (`.gitattributes`), so concurrent appends do not conflict.

Entry format:
```
### <date> · <brief or task> · <role>
- Instruction: <file and section, or "none: missing">
- Happened: <what went wrong, with the first error line>
- Cost: <time lost, rework, wrong action, blocked>
- Suggest: <optional one line>
```
The guru adds `- Status: open | fixed <commit> | dropped (reason)` when triaging. One entry is noted; two on the same instruction mean the guide is edited. Fixed and dropped entries move to `project/agents/friction-log-archive.md`; keep this file under about 100 lines.

## Entries

### 2026-11-29 · 211c · code
- Instruction: the claude.ai plugin copy of the `wdt-code` skill (the repo stub and `project/skills/wdt-code.skill` are correct).
- Happened: the loaded skill says read docs/agents/code.md: "cat: docs/agents/code.md: No such file or directory".
- Cost: a few minutes finding the guide through `AGENTS.md`.
- Suggest: the author re-uploads the five `project/skills/*.skill` files to the claude.ai account.
- Status: open (author to-do `skills` in the lane plan, 2026-11-30)

### 2026-11-29 · 211c · code
- Instruction: `project/agents/friction-log.md`, entry format.
- Happened: `check_agent_docs.py` scans the log, so quoting a missing path in backticks fails it and `tests/project` ("named path does not exist").
- Cost: a few minutes; one entry reworded.
- Status: open (noted, one entry)

### 2026-11-30 · 188g sweep · guru
- Instruction: the claude.ai plugin copy of the `wdt-guru` skill (same fault as the 211c entry on `wdt-code`).
- Happened: it names the guru guide and change report under an old docs folder that does not exist; found through `AGENTS.md`.
- Cost: a few minutes.
- Status: open (second entry on the account copies; no repo guide can fix them: author to-do `skills`)

### 2026-11-30 · 188g retirement · guru
- Instruction: none: missing (nothing guards `project/decisions.md` against being overwritten).
- Happened: commit 845f398 cut it from 551 lines to 14; the lane plan check, doc check and project tests all passed on that tree.
- Cost: history gone from main until restored from git.
- Suggest: a project test that fails when the decision log loses an existing heading. Status: open

### 2026-11-30 · 212c · code
- Instruction: `results/final-run/how-to-run.md`, steps 1, 3 and 6.
- Happened: step 6 gave the read dispatch without `run_accept=false`, so following it as written would also have started the 5 h accept job; the brief carried the flag. Step 6 also left out how to get the log and strip it, and steps 1 and 3 described the 181c state.
- Cost: none (caught from the brief).
- Status: fixed in this brief. Suggest: make `run_accept` default to false in the workflow, so no dispatch starts it by omission.

### 2026-11-30 · 212c · code
- Instruction: `results/final-run/how-to-run.md`, step 7 (`validation.md` copied from the previous record).
- Happened: the run 2 record's `validation.md` is committed empty (0 bytes); no check notices. Not edited: older records are out of 212c's scope.
- Cost: a few minutes. Suggest: restore it from the run 2 validator output, or note the gap in that folder. Status: open
### 2026-11-30 · 207c · code
- Instruction: the `wdt-code` skill text names the guide `code.md` and the change report under an old `docs` folder; the real files are `project/agents/agent-code.md` and `project/agents/change-report.md`.
- Happened: reading the guide at the skill's path failed; found it through `AGENTS.md` and `project/START_HERE.md`. The session also had no checkout and had to attach and clone the repo first.
- Cost: a few minutes.
- Suggest: fix the account copy of the skill (see the 2026-11-29 entry); no repo guide can.

### 2026-11-30 · 212c and 207c · code (entered by the guru; the 212c agent's own entry is on its branch)
- Instruction: `project/agents/brief-template.md` (run `build_lane_plan.py` after editing a header).
- Happened: briefs changed their status and merged without the generated lane plan, which is outside a code brief's Touches; the local doc check and project tests passed and only `fast` on `main` failed (runs 46373721306, 46383648278, 46388384287), skipping the steps after it.
- Cost: `main` red for about 12 hours. Fix: the template now puts the two generated files inside every brief's Touches. A local check for it is still missing (brief-suggestions).
- Status: fixed (brief-template.md, 2026-11-30)

### 2026-11-30 · 207c · guru
- Instruction: register row checklist (`project/agents/agent-guru.md`).
- Happened: it did not name the tripwire's register hash; 207c added rows, did not run the tripwire, and `main`'s `fast` would have failed on it (hidden behind the stale lane plan).
- Cost: one more red run and push.
- Status: fixed (checklist, 2026-11-30)

### 2026-11-30 · 215c · code
- Instruction: none: missing (a checklist for adding manifest ids, like the register row checklist in `project/agents/agent-guru.md`).
- Happened: ids also have to reach `metrics.json`, the page cards, the tripwire `output_ids` value, the 2.10 table, id pins in the model tests and step 5 of `accept.sh`; the last is in no fast check ("no entry for OP8").
- Cost: a second author approval, a rework and a second model-suite run.
### 2026-11-30 · 209c · code
- Instruction: the claude.ai plugin copy of the `wdt-code` skill, and the register row checklist (`project/agents/agent-guru.md`).
- Happened: the plugin copy still names the old docs/agents folder for the code guide (as in 211c). The checklist covers a register row, not a lever: a `levers.json` entry must be in `build_gbr.py`'s layout and needs `levers_sha256` re-pinned too (tripwire `DIFFERS pack`).
- Cost: one failed tripwire run. Suggest: name both in the checklist.

### 2026-11-30 · 209c · code
- Instruction: "Checks to run: As 207c" (`tests/model/gate`).
- Happened: `test_real_repository_is_closed_today` runs `check_gate.py --all`, which did not finish here (killed at 300 s; its timeout is 3600 s). The other 16 pass in 4 s. The `converge or split` model_v3 tests also run for more than an hour on 2 cores.
- Cost: two terminated runs. Suggest: name the deselection, or where these run.

### 2026-12-01 · 209c · code
- Instruction: the finish steps of 209c, step 3.
- Happened: they expect "six new register rows"; 209c adds five (I-D15a to I-D15e) and one lever entry.
- Cost: none beyond a check of the counts. Suggest: none.

### 2026-12-01 · 209c · code
- Instruction: finish step 5, `gh workflow run model-checks.yml --ref main -f run_converge=true`.
- Happened: `run_accept` defaults to true, so the command also starts the 5 h `accept` job, against `AGENTS.md` Tests rule 4.
- Cost: one run cancelled and dispatched again. Suggest: add `-f run_accept=false` to the command, or default the input to false.
### 2026-12-01 · 219c · code
- Instruction: "Run the register checklist" (219c, Inputs).
- Happened: for a unit-and-value change to an existing row the checklist is not written down in one place; I found the steps from earlier entries (inputs.md, judgement-decisions.md, inputs-display.yml, build_inputs, page_cards, make_fixture, then the `inputs.json` hash in the tripwire baseline). The tripwire fails with DIFFERS inputs until the hash is re-pinned by hand.
- Cost: one failed tripwire run. Suggest: list these steps in `agent-code.md` under Generated files.

### 2026-12-01 · 221c · code
- Instruction: 221c part A ends "set Status to `review` and stop"; `AGENTS.md` Auto-merge speaks only of a finished brief.
- Happened: not clear whether part A's report should reach `main` before the guru reads it; left on the branch.
- Cost: none yet; the guru reads the branch. Suggest: a brief with parts says whether each part merges.

### 2026-12-02 · 232c · code
- Instruction: step 0 of 232c, run the household `quick` headline run (about 20 minutes) on main, `--workers 1`.
- Happened: I committed the brief's progress block while the unsplit run was going. The run stamps `git_sha` (HEAD) in each unit; the plan unit had the old sha and the later units the new one, so the merge refused (`header field git_sha`) after 19 minutes. An unsplit run holds its units in memory, so nothing was left to merge.
- Cost: one 19-minute run lost and rerun. Suggest: `agent-code.md` (Running tests or Limits of a session) says "no commit, checkout or rebase while a model run is going; editing files is fine, `git_sha` is HEAD only".
### 2026-12-02 · 235c · code
- Instruction: the `wdt-code` role skill stub (points to `AGENTS.md` and the old path docs-slash-agents-slash-code.md).
- Happened: the old path docs-slash-agents-slash-code.md does not exist; the code guide is `project/agents/agent-code.md` (AGENTS.md and START_HERE.md name it). The stub's change-report path was stale the same way.
- Cost: one failed lookup; the router in AGENTS.md recovered it.
- Suggest: point the stub at `project/agents/agent-code.md` and `project/agents/change-report.md` (the stub changes only when the file it points to moves; this one moved).
### 2026-12-02 · 240c · code
- Instruction: the plugin copy of the `wdt-code` skill (the one the Skill tool loads first) points to an old location for the code guide and the change report.
- Happened: that location does not exist in the repo (the files are in `project/agents/`); the repo's own `.claude/skills/wdt-code/SKILL.md` has the right paths.
- Cost: one extra look to see which copy was right. Suggest: refresh the plugin copy of the five role stubs from `.claude/skills/`.

### 2026-12-02 · 240c · code
- Instruction: `AGENTS.md` Auto-merge ("diff stays inside the brief's `Touches`").
- Happened: setting the brief's Status to `review` makes `build_lane_plan.py --check` fail until `project/STATUS.md` (agent table) and `project/lane-plan.html` are regenerated; neither is in a brief's `Touches`.
- Cost: one failed check, and an auto-merge that the rule forbids. Suggest: allow the two generated lane-plan files in every brief's `Touches`.

### 2026-12-04 · 259c · code
- Instruction: `AGENTS.md` Auto-merge ("diff stays inside the brief's `Touches`").
- Happened: same as the 240c entry: Status `review` needs `project/STATUS.md` and `project/lane-plan.html` regenerated, and neither is in `Touches`.
- Cost: the auto-merge rule forbids merging. Suggest: allow the two generated lane-plan files in every brief's `Touches` (second occurrence).

### 2026-12-04 · 263c · code
- Instruction: `AGENTS.md` Auto-merge ("diff stays inside the brief's `Touches`").
- Happened: third time (240c, 259c, 263c): Status `review` needs `project/lane-plan.html` regenerated, outside `Touches`. Also: `results/council-stall/stall.py` loads its own copy of `council_two.py` as module `ct`, so a study that loads both gets two copies and patches the wrong one (cost one debug round).
- Cost: the auto-merge rule forbids merging. Suggest: allow the generated lane-plan files in every brief's `Touches`; have `stall.py` reuse an already loaded `ct`.

### 2026-12-05 · 266c · code
- Instruction: `AGENTS.md` Auto-merge ("diff stays inside the brief's `Touches`").
- Happened: fourth time: Status `review` needs `project/lane-plan.html` regenerated, outside `Touches`. `stall.py` still loads its own `ct`; I reused `st.ct`. `levers.json` `retirement_order` is read by no code.
- Cost: no auto-merge. Suggest: lane-plan files allowed in every `Touches`; remove or wire the dead lever.
