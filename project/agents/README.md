# Agent guides (read only what your job needs)

Start with `project/START_HERE.md` at the repo root.

| Job | Read |
|---|---|
| Design, positions, consistency, briefs, status | `agent-guru.md`, then `reference/framework.md` when judging a new idea |
| Implement a brief, fix model or pipeline code | `agent-code.md`, then `reference/code/conventions.md` and, for large-file edits, `reference/code/patch-and-test.md` |
| Draft, edit or format a paper | `agent-writing.md`, then `reference/writing/style-guide.md`; `reference/writing/prose-rules.md` for the prose pass |
| Compress prose or remove AI tells | `reference/writing/prose-rules.md` |
| References, bibliography, literature coverage | `agent-research.md`, then `reference/research/reference-workflow.md` |
| Site build, deploy, rendering problems | `agent-web.md`, then `reference/web/preprocessing.md` or `reference/web/citation-keys.md` as the task needs |
| OpenAI agent (notes only; reads main, pushes new markdown files to a branch) | `openai-session-start.md` every session, then `agent-openai.md` and `../inbox/README.md` |
| A speed-up (faster path, caching, workers, a size) | `reference/code/speedup.md`, then `results/speedup/ledger.md` for what is done and closed |
| Finish a task | `change-report.md` |
| Stop mid-task, or resume one | `handover.md` |
| An instruction or tool failed you | `friction-log.md` (append an entry) |
| Guru: keep overview and status true | `overview-maintenance.md` |
| Guru: write a brief | `brief-template.md` |

## Skills
The five role skills are stubs: `.claude/skills/<role>/SKILL.md` (10 lines, no rules) is the source and Claude Code loads it from the repo. `project/skills/wdt-<role>.skill` is the same file zipped for the claude.ai account (plus `project/skills/repo-scaffold.skill`). All rules live in this folder, never in a stub. After changing a stub, run `python project/tools/build_skills.py` (a zip with `wdt-<role>/SKILL.md` per role); `python project/tools/build_skills.py --check` verifies they match.

Reference files in `reference/` are long on purpose and are read only when the guide names them.

Do not open `project/OVERVIEW.md` in full, `project/briefs/done/`, `research/model-lessons/` or finished briefs unless the task says so.
