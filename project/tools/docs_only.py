"""docs_only.py -- may CI skip the heavy steps? (briefs 220c, 222c; the list is `AGENTS.md` Tests rule 1, a test compares the two)

    python -I project/tools/docs_only.py            (in CI: reads GITHUB_REPOSITORY, GITHUB_TOKEN, GITHUB_EVENT_NAME)

Prints one line, `docs ...` or `all ...`. `docs`: an earlier commit passed a full run of `standard-checks` (called `fast` before 245c) (the suites, the model suite and the tripwire all ran
and passed; a tripwire rightly skipped
counts as passed, 492c) and differs from HEAD only in documents of the list below or in results files that nothing heavy loads (407c), or not at all; the line names that run. On `all` with such a run,
`$GITHUB_ENV` also gets TRIPWIRE and EQUALITY (`true`/`false`) and, on a pull request, SMOKE_BASE (the proven commit, from which the lever smoke picks its entries); a missing setting means run it. `all`: everything runs, because no such
run was found, the run is manual, or anything failed (the API, a diff, a missing token). Always exits 0; the caller reads the first word.

A run counts as a pass only if it concluded `success`, came from this repository (never a fork), and its `standard-checks` job (or `fast`, its old name) has the three heavy steps in
`PASS_STEPS` all `success` (a skipped step is not one, except those in
`SKIPPABLE_STEPS`: the tripwire is skipped only when nothing it covers changed since a proven commit, so such a run still proves its own; 492c, author 2026-12-23). A pull-request run counts only if its job has the step `PR_HEAD_STEP`: since 222c a pull-request
run checks out the pull request's head commit, so the commit it tested is its `head_sha` (an older pull-request run tested a merge commit and never counts).
A cancelled, failed or skipping run never counts. The decision is data in, verdict out (`find_proof`); the API and git calls are passed in, so the tests
give run histories as data.
"""
import json
import os
import subprocess
import sys
import urllib.request

DOC_PREFIXES = ('project/briefs/', 'project/progress/', 'project/inbox/', 'project/agents/', 'research/notes/')
DOC_FILES = ('project/STATUS.md', 'project/decisions.md', 'project/lane-plan.html', 'project/lane-plan-lanes.json', 'project/brief-suggestions.md')
# 407c S4: a change under results/ is as light as a document unless it is in a folder that the model, the model tests or the workflow load, directly or through another script (a test derives the set and compares)
RESULTS_READ = ('296c-beneficiary-bloc', 'cell-baseline', '285c-corporate-levy-credited', '293c-corporate-levy-tranche', '268c-council-scenario', '256c-council-stall', '253c-council-two', '308c-current-system-comparator', '419c-productivity-trace',
                '391c-fund-cap-council', '292c-headline', '255c-headline-corrected', '136c-household-vs-legacy', 'kernel-wiring', '434c-ldw-household', '299c-phased-design', '364c-proactive-council', '386c-proactive-council-threshold',
                '310c-promise-constraint', '235c-rate-trace', '421c-receipts-trace', '247c-reinvest', '266c-retirement-order', '397c-schedule-authority', '217c-screening', '192c-speedup', '385c-threshold-grid', '267c-tolerant-zone')
# 407c S4 (b), (c): what brings the tripwire, and the byte-equality tests (marker `equality`), back into a run
TRIPWIRE_PATHS = ('model/', 'data/', 'model-specs/', 'tests/model/', 'project/tools/move_tripwire.py', 'project/tools/move-tripwire-baseline.json', '.github/workflows/model-checks.yml', 'requirements.txt')
EQUALITY_PATHS = ('model/model_v3/runner/', 'model/model_v3/core/', 'model/model_v3/numerics.py', 'tests/model/model_v3/', '.github/workflows/model-checks.yml', 'requirements.txt')

WORKFLOW_FILE = 'model-checks.yml'
JOB_NAME = 'standard-checks (suites, checks, tripwire)'                                      # the job and its heavy steps: a test checks them against the workflow
OLD_JOB_NAMES = ('fast (suites, checks, tripwire)',)                                         # 245c: the name before the rename; runs of older commits still prove their commit under it
PASS_STEPS = ('Suites, one pytest per suite', 'Model suite, without convergence and smoke', 'Tripwire')
SKIPPABLE_STEPS = ('Tripwire',)                                                              # of PASS_STEPS, those that may also read `skipped` (492c)
PR_HEAD_STEP = 'Checkout (full history; a pull request checks out its head commit, 222c)'     # the checkout step of a run that tested its head_sha
PASS_EVENTS = ('push', 'pull_request', 'workflow_dispatch')
JOB_QUERIES = 40                                                                             # at most this many runs have their jobs read; more means everything runs


def is_doc(path):
    return '..' not in path.split('/') and (path.startswith(DOC_PREFIXES) or path in DOC_FILES)


def results_read(path):
    parts = path.split('/')
    return len(parts) > 2 and parts[0] == 'results' and parts[1] in RESULTS_READ


def is_light(path):
    """A path that no heavy step reads: a document, or a results file outside the folders that are loaded."""
    return is_doc(path) or (path.startswith('results/') and '..' not in path.split('/') and not results_read(path))


def flags(paths):
    """Which of the conditional heavy parts a heavy run needs, given what changed since the proven pass."""
    return {'TRIPWIRE': any(p.startswith(TRIPWIRE_PATHS) or results_read(p) for p in paths), 'EQUALITY': any(p.startswith(EQUALITY_PATHS) for p in paths)}


def decide(paths):
    """('docs' | 'all', reason) for a list of changed paths. An empty list is 'all' here; `find_proof` treats an empty difference from a proven pass as a skip."""
    paths = [p for p in paths if p]
    if not paths:
        return 'all', 'no changed path found: everything runs'
    other = [p for p in paths if not is_light(p)]
    if other:
        return 'all', f'{len(other)} of {len(paths)} changed paths are neither documents nor unread results (first: {other[0]})'
    return 'docs', f'all {len(paths)} changed paths are documents or unread results'


def full_pass(jobs, event='push'):
    """True if the `standard-checks` job (or `fast`, its name before 245c) of this run succeeded and each heavy step ran and succeeded, or is in `SKIPPABLE_STEPS` and was skipped (jobs: the `jobs` list of the REST API).
    A pull-request run also needs the step that checks out its head commit."""
    need = PASS_STEPS + ((PR_HEAD_STEP,) if event == 'pull_request' else ())
    for job in jobs or []:
        if job.get('name') in (JOB_NAME, *OLD_JOB_NAMES) and job.get('conclusion') == 'success':
            steps = {s.get('name'): s.get('conclusion') for s in job.get('steps') or []}
            return all(steps.get(n) == 'success' or (n in SKIPPABLE_STEPS and steps.get(n) == 'skipped') for n in need)
    return False


def counts(run, repo):
    """Cheap tests of a run record: finished with success, an event that runs the job in full, from this repository."""
    head_repo = (run.get('head_repository') or {}).get('full_name')
    return (run.get('status') == 'completed' and run.get('conclusion') == 'success' and run.get('event') in PASS_EVENTS
            and bool(repo) and head_repo == repo and bool(run.get('head_sha')))


def find_proof(runs, repo, diff, jobs, limit=JOB_QUERIES):
    """The run (of `runs`, newest first) that proves its commit and is closest to HEAD, as (run, paths); else None. Closest: the fewest changed paths that are not light, then the newest.
    diff(sha) -> changed paths between sha and HEAD, or None if the diff fails; jobs(run_id) -> the job list of the run."""
    near = []
    for i, run in enumerate(runs):
        if counts(run, repo):
            paths = diff(run['head_sha'])                                                    # an empty difference stays: nothing changed since a pass
            if paths is not None:
                near.append((sum(not is_light(p) for p in paths), i, run, paths))
    for _, _, run, paths in sorted(near, key=lambda x: x[:2])[:limit]:
        if full_pass(jobs(run['id']), run['event']):
            return run, paths
    return None


def gate(event, runs, repo, diff, jobs):
    """(the one-line verdict, the settings of a heavy run). Empty settings: run every part. Any exception means everything runs."""
    if event == 'workflow_dispatch':
        return 'all manual run: everything runs', {}
    try:
        found = find_proof(runs, repo, diff, jobs)
    except Exception as e:                                                                   # fail closed: an error never skips a test
        return f'all error while looking for a passing run ({type(e).__name__}): everything runs', {}
    if found is None:
        return 'all no earlier commit with a full passing run: everything runs', {}
    run, paths = found
    proof = f'the full run {run["html_url"]} (commit {run["head_sha"][:10]}, {run["event"]})'
    if all(is_light(p) for p in paths):
        what = 'no changed path' if not paths else f'{len(paths)} changed paths, all documents or unread results'
        return f'docs proven by {proof}: {what}', {}
    on = flags(paths)
    settings = {k: 'true' if v else 'false' for k, v in on.items()}
    if event == 'pull_request':
        settings['SMOKE_BASE'] = run['head_sha']                                             # 407c (d): the lever smoke runs the entries this change touches; main runs all
    return (f'all changes since {proof} need the heavy steps (tripwire {settings["TRIPWIRE"]}, byte-equality tests {settings["EQUALITY"]}, '
            f'lever smoke {"the touched entries" if "SMOKE_BASE" in settings else "every entry"})'), settings


def verdict(event, runs, repo, diff, jobs):
    """The verdict line of `gate`."""
    return gate(event, runs, repo, diff, jobs)[0]


def changed(base, repo='.'):
    """Changed paths between base and HEAD, or None when there is no usable base or the diff fails."""
    if not base or set(base) <= {'0'}:
        return None
    # --no-renames: a moved file lists its old and its new path (a rename alone would show only the new one, and a code file moved into a document folder would look like a document)
    r = subprocess.run(['git', '-C', repo, 'diff', '--name-only', '--no-renames', base, 'HEAD'], capture_output=True, text=True)
    return r.stdout.splitlines() if r.returncode == 0 else None


def api(path, token, root):
    req = urllib.request.Request(f'{root}{path}', headers={'Authorization': f'Bearer {token}', 'Accept': 'application/vnd.github+json', 'X-GitHub-Api-Version': '2022-11-28'})
    with urllib.request.urlopen(req, timeout=30) as r:
        return json.load(r)


def main(argv, env=None):
    env = os.environ if env is None else env
    repo, token, event = env.get('GITHUB_REPOSITORY', ''), env.get('GITHUB_TOKEN', ''), env.get('GITHUB_EVENT_NAME', '')
    root = env.get('GITHUB_API_URL', 'https://api.github.com')
    if event == 'workflow_dispatch':
        print(verdict(event, [], repo, None, None))
        return 0
    if not (repo and token):
        print('all no repository or token: everything runs')
        return 0
    try:
        runs = api(f'/repos/{repo}/actions/workflows/{WORKFLOW_FILE}/runs?status=success&per_page=100', token, root)['workflow_runs']
    except Exception as e:
        print(f'all could not read the run history ({type(e).__name__}): everything runs')
        return 0
    line, settings = gate(event, runs, repo, changed, lambda run_id: api(f'/repos/{repo}/actions/runs/{run_id}/jobs?per_page=100', token, root)['jobs'])
    print(line)
    if env.get('GITHUB_ENV') and settings:
        with open(env['GITHUB_ENV'], 'a', encoding='utf-8') as f:
            f.writelines(f'{k}={v}\n' for k, v in settings.items())
    return 0


if __name__ == '__main__':
    sys.exit(main(sys.argv))
