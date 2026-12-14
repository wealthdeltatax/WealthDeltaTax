"""docs_only.py -- may CI skip the heavy steps? (briefs 220c, 222c; the list is `AGENTS.md` Tests rule 1, a test compares the two)

    python -I project/tools/docs_only.py            (in CI: reads GITHUB_REPOSITORY, GITHUB_TOKEN, GITHUB_EVENT_NAME)

Prints one line, `docs ...` or `all ...`. `docs`: an earlier commit passed a full run of `standard-checks` (called `fast` before 245c) (the suites, the model suite and the tripwire all ran
and passed) and differs from HEAD only in documents of the list below, or not at all; the line names that run. `all`: everything runs, because no such
run was found, the run is manual, or anything failed (the API, a diff, a missing token). Always exits 0; the caller reads the first word.

A run counts as a pass only if it concluded `success`, came from this repository (never a fork), and its `standard-checks` job (or `fast`, its old name) has the three heavy steps in
`PASS_STEPS` all `success` (a skipped step is not one). A pull-request run counts only if its job has the step `PR_HEAD_STEP`: since 222c a pull-request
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

WORKFLOW_FILE = 'model-checks.yml'
JOB_NAME = 'standard-checks (suites, checks, tripwire)'                                      # the job and its heavy steps: a test checks them against the workflow
OLD_JOB_NAMES = ('fast (suites, checks, tripwire)',)                                         # 245c: the name before the rename; runs of older commits still prove their commit under it
PASS_STEPS = ('Suites, one pytest per suite', 'Model suite, without convergence and smoke', 'Tripwire')
PR_HEAD_STEP = 'Checkout (full history; a pull request checks out its head commit, 222c)'     # the checkout step of a run that tested its head_sha
PASS_EVENTS = ('push', 'pull_request', 'workflow_dispatch')
JOB_QUERIES = 40                                                                             # at most this many runs have their jobs read; more means everything runs


def is_doc(path):
    return '..' not in path.split('/') and (path.startswith(DOC_PREFIXES) or path in DOC_FILES)


def decide(paths):
    """('docs' | 'all', reason) for a list of changed paths. An empty list is 'all' here; `find_proof` treats an empty difference from a proven pass as a skip."""
    paths = [p for p in paths if p]
    if not paths:
        return 'all', 'no changed path found: everything runs'
    other = [p for p in paths if not is_doc(p)]
    if other:
        return 'all', f'{len(other)} of {len(paths)} changed paths are not documents (first: {other[0]})'
    return 'docs', f'all {len(paths)} changed paths are documents'


def full_pass(jobs, event='push'):
    """True if the `standard-checks` job (or `fast`, its name before 245c) of this run succeeded and each heavy step ran and succeeded (jobs: the `jobs` list of the REST API).
    A pull-request run also needs the step that checks out its head commit."""
    need = PASS_STEPS + ((PR_HEAD_STEP,) if event == 'pull_request' else ())
    for job in jobs or []:
        if job.get('name') in (JOB_NAME, *OLD_JOB_NAMES) and job.get('conclusion') == 'success':
            steps = {s.get('name'): s.get('conclusion') for s in job.get('steps') or []}
            return all(steps.get(n) == 'success' for n in need)
    return False


def counts(run, repo):
    """Cheap tests of a run record: finished with success, an event that runs the job in full, from this repository."""
    head_repo = (run.get('head_repository') or {}).get('full_name')
    return (run.get('status') == 'completed' and run.get('conclusion') == 'success' and run.get('event') in PASS_EVENTS
            and bool(repo) and head_repo == repo and bool(run.get('head_sha')))


def find_proof(runs, repo, diff, jobs, limit=JOB_QUERIES):
    """The newest run (of `runs`, newest first) that proves its commit and differs from HEAD only in documents, as (run, paths); else None.
    diff(sha) -> changed paths between sha and HEAD, or None if the diff fails; jobs(run_id) -> the job list of the run."""
    asked = 0
    for run in runs:
        if not counts(run, repo):
            continue
        paths = diff(run['head_sha'])
        if paths is None or (paths and decide(paths)[0] != 'docs'):
            continue                                                                         # an empty difference stays: nothing changed since a pass
        asked += 1
        if asked > limit:
            return None
        if full_pass(jobs(run['id']), run['event']):
            return run, paths
    return None


def verdict(event, runs, repo, diff, jobs):
    """The one-line verdict. Any exception means everything runs."""
    if event == 'workflow_dispatch':
        return 'all manual run: everything runs'
    try:
        found = find_proof(runs, repo, diff, jobs)
    except Exception as e:                                                                   # fail closed: an error never skips a test
        return f'all error while looking for a passing run ({type(e).__name__}): everything runs'
    if found is None:
        return 'all no earlier commit with a full passing run differs from this one only in documents: everything runs'
    run, paths = found
    what = 'no changed path' if not paths else f'{len(paths)} changed paths, all documents'
    return f'docs proven by the full run {run["html_url"]} (commit {run["head_sha"][:10]}, {run["event"]}): {what}'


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
    print(verdict(event, runs, repo, changed, lambda run_id: api(f'/repos/{repo}/actions/runs/{run_id}/jobs?per_page=100', token, root)['jobs']))
    return 0


if __name__ == '__main__':
    sys.exit(main(sys.argv))
