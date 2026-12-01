"""docs_only.py (briefs 220c, 222c): the list equals AGENTS.md Tests rule 1; documents-only, mixed, empty, no base and a bad base on a temp git repo;
the proven-pass rule on run histories given as data; the workflow names the job and steps the tool reads."""
import importlib.util
import re
import subprocess
from pathlib import Path

import pytest

ROOT = Path(__file__).resolve().parents[3]
spec = importlib.util.spec_from_file_location('docs_only', ROOT / 'project' / 'tools' / 'docs_only.py')
do = importlib.util.module_from_spec(spec)
spec.loader.exec_module(do)


def rule_1_list():
    text = (ROOT / 'AGENTS.md').read_text(encoding='utf-8')
    rule = re.search(r'^1\. \*\*Retest only on a relevant change\.\*\* (.*)$', text, re.M).group(1)
    inside = rule[rule.index('(') + 1:rule.index(')')]                                    # the first parenthesis: the list of documents
    return set(re.findall(r'`([^`]+)`', inside))


def test_the_list_equals_agents_md_tests_rule_1():
    assert set(do.DOC_PREFIXES) | set(do.DOC_FILES) == rule_1_list()


@pytest.mark.parametrize('paths,verdict', [
    (['project/briefs/open/220c-x.md', 'project/STATUS.md', 'research/notes/a.md', 'project/inbox/from-openai/x.md', 'project/agents/agent-code.md', 'project/decisions.md', 'project/lane-plan.html'], 'docs'),
    (['project/briefs/open/220c-x.md', 'model/model_v3/run.py'], 'all'),
    (['project/briefs/x.md', 'tests/project/tools/test_docs_only.py'], 'all'),
    (['.github/workflows/model-checks.yml'], 'all'),
    (['website/notes/pages/FUND.md'], 'all'),
    (['project/tools/docs_only.py'], 'all'),                                                 # project/tools is code, not a document
    (['project/briefs/../model/x.py'], 'all'),
    (['project/lane-plan-lanes.json'], 'docs'),                                              # 222c: records no suite reads
    (['project/brief-suggestions.md'], 'docs'),
    (['project/lane-plan-lanes.json', 'project/brief-suggestions.md'], 'docs'),
    (['project/lane-plan-lanes.json', 'model/x.py'], 'all'),
    ([], 'all'),
])
def test_decide(paths, verdict):
    assert do.decide(paths)[0] == verdict


def git(repo, *a):
    return subprocess.run(['git', '-C', str(repo), *a], check=True, capture_output=True, text=True).stdout.strip()


def test_changed_and_main_on_a_temp_repo(tmp_path, capsys):
    git(tmp_path, 'init', '-q')
    git(tmp_path, '-c', 'user.name=t', '-c', 'user.email=t@t', 'commit', '-q', '--allow-empty', '-m', 'a')
    base = git(tmp_path, 'rev-parse', 'HEAD')
    (tmp_path / 'project' / 'briefs').mkdir(parents=True)
    (tmp_path / 'project' / 'briefs' / 'b.md').write_text('x')
    git(tmp_path, 'add', '-A')
    git(tmp_path, '-c', 'user.name=t', '-c', 'user.email=t@t', 'commit', '-q', '-m', 'b')
    assert do.changed(base, str(tmp_path)) == ['project/briefs/b.md']
    assert do.changed('0' * 40, str(tmp_path)) is None and do.changed('', str(tmp_path)) is None and do.changed('deadbeef' * 5, str(tmp_path)) is None


def test_main_without_a_token_or_on_a_manual_run_prints_all(capsys):
    assert do.main(['docs_only.py'], env={}) == 0
    assert capsys.readouterr().out.startswith('all ')
    assert do.main(['docs_only.py'], env={'GITHUB_REPOSITORY': 'o/r', 'GITHUB_TOKEN': 't', 'GITHUB_EVENT_NAME': 'workflow_dispatch'}) == 0
    assert capsys.readouterr().out.startswith('all manual')


def test_main_with_an_unreachable_api_prints_all(capsys, monkeypatch):
    def boom(*a, **k):
        raise OSError('no network')
    monkeypatch.setattr(do, 'api', boom)
    assert do.main(['docs_only.py'], env={'GITHUB_REPOSITORY': 'o/r', 'GITHUB_TOKEN': 't', 'GITHUB_EVENT_NAME': 'push'}) == 0
    assert capsys.readouterr().out.startswith('all ')


# ---- 222c: skip only what has already passed. A history is a list of run records, newest first; `world` maps a commit to its changed paths against HEAD.

REPO = 'o/r'
DOC, CODE = 'project/briefs/open/x.md', 'model/model_v3/run.py'


def passed_jobs(ran=do.PASS_STEPS):
    return [{'name': do.JOB_NAME, 'conclusion': 'success', 'steps': [{'name': n, 'conclusion': 'success' if n in ran else 'skipped'} for n in do.PASS_STEPS]}]


def run(sha, i, event='push', conclusion='success', repo=REPO, prs=None, status='completed'):
    return {'id': i, 'head_sha': sha, 'event': event, 'conclusion': conclusion, 'status': status, 'html_url': f'https://x/runs/{i}',
            'head_repository': {'full_name': repo}, 'pull_requests': prs or []}


def verdict(runs, world, jobs=None, event='push', ancestor=lambda a, b: True):
    jobs = jobs or {}
    return do.verdict(event, runs, REPO, lambda sha: world.get(sha), lambda i: jobs.get(i, passed_jobs()), ancestor)


def test_no_proven_pass_runs_everything():
    assert verdict([], {}).startswith('all ')
    assert verdict([run('a' * 40, 1)], {}).startswith('all ')                                # a pass whose diff is unknown: not counted


def test_a_proven_pass_and_only_documents_since_skips_and_names_the_run():
    v = verdict([run('a' * 40, 7)], {'a' * 40: [DOC, 'project/STATUS.md']})
    assert v.startswith('docs ') and 'https://x/runs/7' in v


def test_a_proven_pass_and_nothing_since_skips():
    assert verdict([run('a' * 40, 7)], {'a' * 40: []}).startswith('docs ')


def test_a_proven_pass_and_one_other_file_since_runs():
    assert verdict([run('a' * 40, 7)], {'a' * 40: [DOC, CODE]}).startswith('all ')


@pytest.mark.parametrize('bad', [dict(conclusion='failure'), dict(conclusion='cancelled'), dict(conclusion='skipped'), dict(conclusion=None, status='in_progress'),
                                 dict(event='schedule'), dict(repo='fork/r')])
def test_a_run_that_is_not_a_clean_pass_does_not_count(bad):
    assert verdict([run('a' * 40, 7, **bad)], {'a' * 40: []}).startswith('all ')


def test_a_docs_only_run_that_skipped_the_heavy_steps_does_not_count():
    for ran in [(), do.PASS_STEPS[:2], do.PASS_STEPS[1:]]:
        assert verdict([run('a' * 40, 7)], {'a' * 40: []}, jobs={7: passed_jobs(ran)}).startswith('all ')
    assert verdict([run('a' * 40, 7)], {'a' * 40: []}, jobs={7: []}).startswith('all ')
    failed = passed_jobs(); failed[0]['conclusion'] = 'failure'
    assert verdict([run('a' * 40, 7)], {'a' * 40: []}, jobs={7: failed}).startswith('all ')


def test_fault_1_a_docs_push_that_cancelled_a_code_run_still_runs_the_code():
    # history: P passed full; C (code) was cancelled by the push of D (docs). HEAD = D. P..D includes C's code.
    runs = [run('c' * 40, 9, conclusion='cancelled'), run('p' * 40, 5)]
    world = {'c' * 40: [DOC], 'p' * 40: [CODE, DOC]}
    assert verdict(runs, world).startswith('all ')


def test_fault_2_a_docs_push_after_a_failed_code_run_still_runs_the_code():
    runs = [run('c' * 40, 9, conclusion='failure'), run('p' * 40, 5)]
    world = {'c' * 40: [DOC], 'p' * 40: [CODE, DOC]}
    assert verdict(runs, world).startswith('all ')


def test_a_later_docs_push_after_a_passing_code_run_skips():
    runs = [run('d' * 40, 11), run('c' * 40, 9), run('p' * 40, 5)]                           # d: a skipping docs run; c: the full pass
    world = {'d' * 40: [DOC], 'c' * 40: [DOC, 'project/decisions.md'], 'p' * 40: [CODE]}
    jobs = {11: passed_jobs(()), 9: passed_jobs(), 5: passed_jobs()}
    v = verdict(runs, world, jobs)
    assert v.startswith('docs ') and 'runs/9' in v


def test_a_pull_request_run_counts_only_when_its_base_is_an_ancestor_of_its_head():
    pr = [{'base': {'sha': 'b' * 40}}]
    runs = [run('a' * 40, 7, event='pull_request', prs=pr)]
    assert verdict(runs, {'a' * 40: []}, ancestor=lambda a, b: True).startswith('docs ')     # the fast-forward case: main equals the tested head
    assert verdict(runs, {'a' * 40: []}, ancestor=lambda a, b: False).startswith('all ')     # the base moved: the merge commit it tested is not that head
    assert verdict([run('a' * 40, 7, event='pull_request')], {'a' * 40: []}).startswith('all ')   # no pull request on the record (a fork run has none)


def test_a_fork_pull_request_run_never_counts():
    runs = [run('a' * 40, 7, event='pull_request', repo='fork/r', prs=[{'base': {'sha': 'b' * 40}}])]
    assert verdict(runs, {'a' * 40: []}).startswith('all ')


def test_a_manual_run_always_runs_everything():
    assert verdict([run('a' * 40, 7)], {'a' * 40: []}, event='workflow_dispatch').startswith('all ')


def test_an_error_while_reading_the_history_runs_everything():
    def bad_jobs(i):
        raise RuntimeError('api down')
    assert do.verdict('push', [run('a' * 40, 7)], REPO, lambda s: [], bad_jobs, lambda a, b: True).startswith('all ')


def test_the_number_of_job_reads_is_capped():
    runs = [run(f'{i:040d}', i) for i in range(1, 60)]
    world = {r['head_sha']: [] for r in runs}
    jobs = {r['id']: passed_jobs(()) for r in runs}                                          # none is a full pass: the cap stops the search, and everything runs
    assert verdict(runs, world, jobs).startswith('all ')


def test_is_ancestor_on_a_temp_repo(tmp_path):
    git(tmp_path, 'init', '-q')
    c = ['-c', 'user.name=t', '-c', 'user.email=t@t']
    git(tmp_path, *c, 'commit', '-q', '--allow-empty', '-m', 'a')
    a = git(tmp_path, 'rev-parse', 'HEAD')
    git(tmp_path, *c, 'commit', '-q', '--allow-empty', '-m', 'b')
    b = git(tmp_path, 'rev-parse', 'HEAD')
    assert do.is_ancestor(a, b, str(tmp_path)) and not do.is_ancestor(b, a, str(tmp_path))


def test_the_workflow_names_the_job_and_heavy_steps_the_tool_reads():
    text = (ROOT / '.github' / 'workflows' / 'model-checks.yml').read_text(encoding='utf-8')
    assert f'name: {do.JOB_NAME}' in text
    for step in do.PASS_STEPS:
        assert re.search(rf'^      - name: {re.escape(step)}$', text, re.M), step
    assert 'actions: read' in text


def test_run_accept_is_off_by_default():
    text = (ROOT / '.github' / 'workflows' / 'model-checks.yml').read_text(encoding='utf-8')
    assert re.search(r"run_accept:\n\s+description: .*\n\s+type: boolean\n\s+default: false", text)
