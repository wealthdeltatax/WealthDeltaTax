# GitHub settings kept as files (brief 275c)

`main-ruleset.json`: a branch ruleset on the default branch. It blocks deleting `main` and force pushes, and requires the check `standard-checks (suites, checks, tripwire)` (the exact name GitHub lists, read from a pull request's check runs on 2026-12-05) with **"require branches to be up to date" off**, so a move of `main` does not restart a pull request's checks. Bypass: repository role Admin (id 5, the owner) only through a pull request; the GitHub Actions app (id 15368, the `lane-plan.yml` push) always. Direct pushes to `main` stop for everyone else.

Import (the author, only after the brief 275c merge, because direct pushes to `main` stop): Settings, Rules, Rulesets, New ruleset, Import a ruleset, choose `project/github/main-ruleset.json`, review, Create. If GitHub rejects a field (the bypass ids), fix it in the form and tell the guru. Auto-merge and automatic branch deletion are already ticked.

Study and read workflow templates agents copy: `study-caller.yml.template`, `read-caller.yml.template` (they call `study-reusable.yml` and `read-reusable.yml`).

Sources read 2026-12-05: GitHub Docs, "Workflow syntax" (run-name, concurrency), "Automatically merging a pull request" (auto-merge needs the repository setting and a rule that blocks an immediate merge; the page does not mention rulesets), "Managing rulesets" (import path), "Triggering a workflow" (GITHUB_TOKEN events start no run), REST "rules" (ruleset JSON shape). Merge queue: not adopted, not checked.
