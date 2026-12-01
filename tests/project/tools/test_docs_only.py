"""docs_only.py (brief 220c): the list equals AGENTS.md Tests rule 1; documents-only, mixed, empty, no base and a bad base, on a temp git repo."""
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


def test_main_prints_all_without_a_base(capsys):
    assert do.main(['docs_only.py']) == 0
    assert capsys.readouterr().out.startswith('all ')
    assert do.main(['docs_only.py', '0' * 40]) == 0 and capsys.readouterr().out.startswith('all ')
