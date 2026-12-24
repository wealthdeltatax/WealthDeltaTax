"""docs_only.py (briefs 220c, 222c): the list equals AGENTS.md Tests rule 2; documents-only, mixed, empty, no base and a bad base on a temp git repo;
a moved file; the proven-pass rule on run histories given as data; the workflow names the job and steps the tool reads."""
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
    rule = re.search(r'^2\. Retest only on a relevant change: (.*)$', text, re.M).group(1)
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
    (['results/INDEX.md', 'results/230c-dashboard/build.py', 'project/STATUS.md'], 'docs'),        # 407c: results nothing heavy loads
    (['results/292c-headline/run.py'], 'all'),
    (['results/cell-baseline/inputs_used.json'], 'all'),
    (['results/../model/x.py'], 'all'),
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


def passed_jobs(ran=do.PASS_STEPS, head_step=True):
    names = do.PASS_STEPS + ((do.PR_HEAD_STEP,) if head_step else ())
    return [{'name': do.JOB_NAME, 'conclusion': 'success', 'steps': [{'name': n, 'conclusion': 'success' if n in ran or n == do.PR_HEAD_STEP else 'skipped'} for n in names]}]


def run(sha, i, event='push', conclusion='success', repo=REPO, status='completed'):
    return {'id': i, 'head_sha': sha, 'event': event, 'conclusion': conclusion, 'status': status, 'html_url': f'https://x/runs/{i}', 'head_repository': {'full_name': repo}}


def verdict(runs, world, jobs=None, event='push'):
    jobs = jobs or {}
    return do.verdict(event, runs, REPO, lambda sha: world.get(sha), lambda i: jobs.get(i, passed_jobs()))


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
    for ran in [(), do.PASS_STEPS[1:], do.PASS_STEPS[::2]]:                                  # nothing, no suites, no model suite
        assert verdict([run('a' * 40, 7)], {'a' * 40: []}, jobs={7: passed_jobs(ran)}).startswith('all ')
    assert verdict([run('a' * 40, 7)], {'a' * 40: []}, jobs={7: []}).startswith('all ')
    failed = passed_jobs(); failed[0]['conclusion'] = 'failure'
    assert verdict([run('a' * 40, 7)], {'a' * 40: []}, jobs={7: failed}).startswith('all ')


def test_a_pass_that_skipped_only_the_tripwire_counts():
    """492c (author, 2026-12-23): the tripwire is skipped when nothing it covers changed since a proven commit. A failed or missing tripwire step proves nothing."""
    world, ran = {'a' * 40: []}, do.PASS_STEPS[:2]
    assert verdict([run('a' * 40, 7)], world, jobs={7: passed_jobs(ran)}).startswith('docs ')
    failed = passed_jobs(ran); failed[0]['steps'][2]['conclusion'] = 'failure'
    assert failed[0]['steps'][2]['name'] == 'Tripwire' and verdict([run('a' * 40, 7)], world, jobs={7: failed}).startswith('all ')
    gone = passed_jobs(ran); del gone[0]['steps'][2]
    assert verdict([run('a' * 40, 7)], world, jobs={7: gone}).startswith('all ')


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


def test_a_pull_request_run_counts_only_if_it_checked_out_its_head_commit():
    runs = [run('a' * 40, 7, event='pull_request')]
    assert verdict(runs, {'a' * 40: []}).startswith('docs ')                                 # the fast-forward case: main equals the tested head
    old = {7: passed_jobs(head_step=False)}                                                  # an older run tested a merge commit: it proves nothing about its head
    assert verdict(runs, {'a' * 40: []}, jobs=old).startswith('all ')
    assert verdict([run('a' * 40, 7)], {'a' * 40: []}, jobs=old).startswith('docs ')         # a push run always tested its head_sha
    failed = {7: passed_jobs()}; failed[7][0]['steps'][-1]['conclusion'] = 'failure'
    assert verdict(runs, {'a' * 40: []}, jobs=failed).startswith('all ')


def test_a_fork_pull_request_run_never_counts():
    runs = [run('a' * 40, 7, event='pull_request', repo='fork/r')]
    assert verdict(runs, {'a' * 40: []}).startswith('all ')


def test_a_manual_run_always_runs_everything():
    assert verdict([run('a' * 40, 7)], {'a' * 40: []}, event='workflow_dispatch').startswith('all ')


def test_an_error_while_reading_the_history_runs_everything():
    def bad_jobs(i):
        raise RuntimeError('api down')
    assert do.verdict('push', [run('a' * 40, 7)], REPO, lambda s: [], bad_jobs).startswith('all ')


def test_the_number_of_job_reads_is_capped():
    runs = [run(f'{i:040d}', i) for i in range(1, 60)]
    world = {r['head_sha']: [] for r in runs}
    jobs = {r['id']: passed_jobs(()) for r in runs}                                          # none is a full pass: the cap stops the search, and everything runs
    assert verdict(runs, world, jobs).startswith('all ')


def test_a_moved_file_is_not_documents_only(tmp_path):
    c = ['-c', 'user.name=t', '-c', 'user.email=t@t']
    git(tmp_path, 'init', '-q')
    (tmp_path / 'model').mkdir()
    (tmp_path / 'model' / 'a.py').write_text('print(1)\n' * 20)
    git(tmp_path, 'add', '-A'); git(tmp_path, *c, 'commit', '-q', '-m', 'a')
    base = git(tmp_path, 'rev-parse', 'HEAD')
    (tmp_path / 'project' / 'inbox').mkdir(parents=True)
    git(tmp_path, 'mv', 'model/a.py', 'project/inbox/a.py'); git(tmp_path, *c, 'commit', '-q', '-m', 'move')
    paths = do.changed(base, str(tmp_path))
    assert set(paths) == {'model/a.py', 'project/inbox/a.py'} and do.decide(paths)[0] == 'all'


def test_the_workflow_names_the_job_and_heavy_steps_the_tool_reads():
    text = (ROOT / '.github' / 'workflows' / 'model-checks.yml').read_text(encoding='utf-8')
    assert f'name: {do.JOB_NAME}' in text
    for step in do.PASS_STEPS:
        assert re.search(rf'^      - name: {re.escape(step)}$', text, re.M), step
    assert 'actions: read' in text
    assert re.search(rf"^      - name: '{re.escape(do.PR_HEAD_STEP)}'$", text, re.M) and 'ref: ${{ github.event.pull_request.head.sha' in text


def test_run_acceptance_is_off_by_default():
    text = (ROOT / '.github' / 'workflows' / 'model-checks.yml').read_text(encoding='utf-8')
    for name in ('run_acceptance', 'run_accept'):                                            # the new name and its deprecated alias (245c)
        assert re.search(rf"{name}:\n\s+description: .*\n\s+type: boolean\n\s+default: false", text), name


def test_the_old_job_name_still_proves_a_pass():
    """245c: the job was called `fast (suites, checks, tripwire)`; a run of an older commit under that name still counts."""
    old = [dict(j, name=do.OLD_JOB_NAMES[0]) for j in passed_jobs()]
    assert do.full_pass(old, 'push') and do.full_pass(passed_jobs(), 'push')
    assert not do.full_pass([dict(j, name='some other job') for j in passed_jobs()], 'push')


# ---- 407c S4: the path gate, what a heavy run includes, and the lever smoke's entries


def test_the_results_folders_that_are_loaded_are_all_listed():
    """Derived from the model, the model tests and the workflow, following scripts that load scripts."""
    ref = re.compile(r"results/([\w-]+)/[\w./-]*?\.(?:py|json|csv|toml|yml)\b|['\"]results['\"]\s*/\s*['\"]([\w-]+)['\"]|results/([\w-]+)/[\w-]+['\"]")
    todo = [*ROOT.glob('tests/model/**/*.py'), *ROOT.glob('model/model_v3/**/*.py'), *ROOT.glob('model/tools/*.py'), ROOT / '.github/workflows/model-checks.yml']
    seen, found = set(), set()
    while todo:
        f = todo.pop()
        if f in seen:
            continue
        seen.add(f)
        text = f.read_text(encoding='utf-8')
        found |= {d for m in ref.finditer(text) for d in m.groups() if d and (ROOT / 'results' / d).is_dir()}
        todo += [p for m in re.finditer(r'results/([\w-]+(?:/[\w-]+)*\.py)', text) if (p := ROOT / 'results' / m.group(1)).is_file()]
        if f.relative_to(ROOT).parts[0] == 'results':
            todo += [p for m in re.finditer(r"['\"]([\w-]+\.py)['\"]", text) if (p := f.parent / m.group(1)).is_file()]
    assert found - set(do.RESULTS_READ) == set(), 'add the folder to RESULTS_READ'


def test_a_heavy_run_takes_its_tripwire_equality_and_smoke_settings_from_the_change():
    world = {'a' * 40: ['website/x.md']}
    line, s = do.gate('pull_request', [run('a' * 40, 7)], REPO, world.get, lambda i: passed_jobs())
    assert line.startswith('all ') and s == {'TRIPWIRE': 'false', 'EQUALITY': 'false', 'SMOKE_BASE': 'a' * 40}
    line, s = do.gate('push', [run('a' * 40, 7)], REPO, lambda sha: [CODE, 'model/model_v3/runner/pool.py'], lambda i: passed_jobs())
    assert s == {'TRIPWIRE': 'true', 'EQUALITY': 'true'}                                     # main: no SMOKE_BASE, every entry
    assert do.gate('pull_request', [], REPO, world.get, None)[1] == {}                       # no proof: nothing is switched off


def test_the_proof_nearest_to_head_is_taken_over_a_newer_one():
    runs = [run('b' * 40, 9), run('a' * 40, 5)]
    v = verdict(runs, {'b' * 40: [CODE, 'data/x.csv'], 'a' * 40: [DOC]})
    assert v.startswith('docs ') and 'runs/5' in v


def smoke():
    spec = importlib.util.spec_from_file_location('lever_smoke', ROOT / 'model' / 'tools' / 'lever_smoke.py')
    m = importlib.util.module_from_spec(spec); spec.loader.exec_module(m)
    return m


def test_the_lever_smoke_runs_what_the_change_touches(tmp_path):
    ls = smoke()
    for brief, lever in (('1', 'fund_cap'), ('2', 'flow_cap')):
        (tmp_path / f'{brief}-x.json').write_text('{"brief": "%s", "name": "%s", "args": ["--lever", "%s=on"]}' % (brief, lever, lever))
    pick = lambda paths, old, new: [e['name'] for e in ls.select(paths, old, new, lambda p: ls.needs_all(p, do.results_read), folder=tmp_path)]
    both, base = ['fund_cap', 'flow_cap'], {'fund_cap': 'off', 'flow_cap': 'off', 'pack_mappings': {}}
    assert pick([ls.LEVERS], base, dict(base, flow_cap='share')) == ['flow_cap']
    assert pick([ls.SMOKE + '1-x.json'], base, base) == ['fund_cap']
    assert pick(['website/x.md'], base, base) == []
    assert pick(['model/model_v3/runner/runner.py'], base, base) == both
    assert pick([ls.LEVERS], base, dict(base, pack_mappings={'a': 1})) == both               # no entry names it
    assert pick([ls.LEVERS], base, dict(base, horizon_years=150)) == both                    # a lever no entry names
    assert pick([ls.LEVERS], base, dict(base, note='x')) == []
