---
id: OA-20261206-01
type: discussion
question: How does the WDT GitHub and multi-agent workflow compare with established software-team practice, and what should change?
in-reply-to: none
supersedes: none
repo-commit: 7c3d752
sources: AGENTS.md; project/agents/agent-openai.md; project/agents/agent-code.md; project/agents/agent-guru.md; project/agents/agent-research.md; project/agents/openai-session-start.md; project/inbox/README.md; .github/workflows/model-checks.yml; .github/workflows/deploy.yml; .github/workflows/study-reusable.yml; GitHub Docs https://docs.github.com/en/pull-requests/concepts/deploying-code (read 2026-12-06); https://docs.github.com/en/pull-requests/reference/managing-and-standardizing-pull-requests (read 2026-12-06); https://docs.github.com/en/pull-requests/concepts/writing-code-for-a-project (read 2026-12-06)
verified: read-only
confidence: high
status: new
---

## Answer

The WDT workflow is substantially aligned with established software-team practice, and several elements are unusually well adapted to a multi-agent research project: role and path ownership, task branches, bounded briefs, acceptance criteria, a human decision authority, CI, reproducible study runs, and a separate untrusted research-note channel. It is not necessary to replace it with a conventional software workflow. The main material weakness is that the repository's most important safety rule is procedural rather than technically enforced: main has no branch ruleset/protection, so pull-request checks and review are not hard merge gates. The second concern is that the instruction to run no tests locally is more restrictive than normal industry practice and may increase debugging latency and Actions usage. Recommend strengthening enforcement and allowing a small local fast-feedback layer, not redesigning the system.

## Evidence

### What matches established practice

- GitHub describes branches as isolated places to develop changes, commits as meaningful incremental snapshots, and pull requests as the proposal/review mechanism before integration. This is exactly the pattern in AGENTS.md (Git, Names, Finishing a brief). Source: GitHub, Writing code for a project, https://docs.github.com/en/pull-requests/concepts/writing-code-for-a-project (read 2026-12-06).
- GitHub describes PRs as the collaboration surface for context, discussion, review, checks and diffs. The WDT agent's PR, change-report and guru-review sequence follows this pattern. Source: GitHub, Pull requests, https://docs.github.com/en/pull-requests/reference/pull-requests (read 2026-12-06).
- GitHub recommends standardising PRs with templates, code ownership and branch protections/rulesets. WDT has manual equivalents for task scope, file ownership, acceptance criteria and review, although not all are enforced by GitHub. Source: GitHub, Managing and standardizing pull requests, https://docs.github.com/en/pull-requests/reference/managing-and-standardizing-pull-requests (read 2026-12-06).
- AGENTS.md assigns ownership by path, defines branch and commit naming, requires a brief and acceptance criteria, defines a PR and CI sequence, and says only the guru/author merges after checks. These are sound controls for parallel work.
- project/agents/agent-openai.md explicitly limits that agent to read-only repository work and new Markdown notes on inbox/openai; project/inbox/README.md requires the guru to inspect, check and copy notes rather than merge the branch. This is a useful separation between evidence/recommendation and implementation/decision.
- .github/workflows/model-checks.yml runs standard-checks on pushes to main and pull requests, with expensive jobs manually dispatched. .github/workflows/study-reusable.yml centralises the study runner. .github/workflows/deploy.yml deploys the site on pushes to main.
- project/agents/agent-code.md ties studies to brief, role, commit, seed and artifact hash, and distinguishes a run that has merely started from one whose result has been read. This is particularly appropriate for a numerical research project where reproducibility and provenance matter.

### Main weakness: no technical protection on main

- AGENTS.md says: No branch ruleset (author, 2026-12-05; project/github/README.md): guru docs-only edits may go straight to it.
- The same guide says a PR's standard-checks must be green before the guru or author merges. That is a documented procedure, not an enforced merge condition if branch protection is absent.
- GitHub's documented branch protections can require pull requests, approving reviews and status checks before merge. Source: GitHub, Deploying code, https://docs.github.com/en/pull-requests/concepts/deploying-code (read 2026-12-06); Managing and standardizing pull requests above.
- The practical risk is accidental direct push or merge before CI finishes/fails. This matters because a push to main also triggers the live site deployment (.github/workflows/deploy.yml).
- A branch-protection API read was not available to this session (the integration returned 403); the no-ruleset statement is taken from the repository's own current AGENTS.md, not independently verified through GitHub settings.

### Other trade-offs

- Run none locally (AGENTS.md, Tests) is stricter than typical development workflows. Local fast unit tests and static checks usually provide rapid feedback, while CI remains the authoritative reproducible gate. WDT's numerical environment constraints and expensive runs explain much of the policy, but prohibiting all local tests can make simple debugging slower and consume more Actions time. This is a trade-off, not automatically a defect.
- The PR workflow tests the PR head commit, not a synthetic merge with the latest main (model-checks.yml comment). Without an up-to-date requirement or merge queue, another merge to main between test and merge can introduce an interaction that was not tested together. GitHub documents strict required checks (up-to-date base) and merge queues as controls for this problem.
- The workflow's guru or author merges arrangement is reasonable for a small project with one decision-maker. Requiring two human approvals, multiple code-owner approvals or a full enterprise release process would add little value at this scale.
- The role guides, brief system and generated status are extensive. That is justified by multiple agents and a large research model, but repeated instructions should continue to be centralised and mechanically checked to avoid contradictions. check_agent_docs.py is a good existing safeguard.
- WDT's no-auto-merge rule is sensible while there is no ruleset: auto-merge without merge requirements would not create a meaningful safety gate.

## What I could not check

- I did not run code, tests or GitHub Actions.
- I did not inspect every workflow file or every agent guide; the review focused on the shared rules, principal role guides and the main CI/deploy/study workflows.
- I could not independently inspect repository branch-protection settings because the GitHub integration denied that endpoint. The repository's own guide explicitly reports no ruleset.
- This is a workflow comparison, not a security audit of every action, dependency, token permission or workflow input.

## Suggested next step

Ask the guru to prepare a small proposal for a main branch ruleset: require pull requests for code and workflow changes, require the standard-checks status check, block force pushes and deletion, and decide explicitly whether to allow a narrow docs-only direct-push exception. Prefer one approval only if it can be supplied meaningfully; with a single human owner, the key protection is required CI plus PR review, not an arbitrary approval count. Separately consider allowing a documented fast local test subset while keeping Actions authoritative for acceptance and numerical results. Do not introduce a large enterprise-style process.