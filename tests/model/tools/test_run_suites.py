"""run_suites.py: each suite in its own process, failures reported, the rest still run (brief 077c). Suite: tests/model/tools."""
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
SCRIPT = str(ROOT / "model" / "tools" / "run_suites.py")


def suite(root, name, body, conftest=True):
    d = root / "tests" / name
    d.mkdir(parents=True)
    if conftest:
        (d / "conftest.py").write_text("", encoding="utf-8")
    (d / "test_x.py").write_text(body, encoding="utf-8")


def tree(tmp_path):
    suite(tmp_path, "data", "def test_a():\n    pass\n\ndef test_b():\n    pass\n")
    suite(tmp_path, "gate", "def test_boom():\n    assert 1 == 2\n\ndef test_other():\n    assert False\n")
    suite(tmp_path, "zeta", "def test_c():\n    pass\n")                 # discovered: has a conftest
    suite(tmp_path, "cards", "def test_d():\n    pass\n", conftest=False)  # named, no conftest
    suite(tmp_path, "loose", "def test_e():\n    pass\n", conftest=False)  # not named, no conftest: listed too (211c)
    (tmp_path / "tests" / "empty").mkdir()                                  # holds no test: not a suite
    return tmp_path


def run(root, *args):
    return subprocess.run([sys.executable, SCRIPT, "--root", str(root), *args], capture_output=True, text=True)


def names(r):
    return [l.split()[0] for l in r.stdout.splitlines()]


def test_list_discovers_named_suites_and_conftest_dirs(tmp_path):
    r = run(tree(tmp_path), "--list")
    assert r.returncode == 0 and r.stdout.split() == ["data", "gate", "cards", "loose", "zeta"]


def test_failing_suite_is_reported_and_the_others_still_run(tmp_path):
    r = run(tree(tmp_path))
    assert r.returncode == 1
    assert "2 passed" in next(l for l in r.stdout.splitlines() if l.startswith("data"))
    assert "1 passed" in next(l for l in r.stdout.splitlines() if l.startswith("zeta"))   # ran after gate failed
    assert "FAILED suite gate: tests/gate/test_x.py::test_boom, tests/gate/test_x.py::test_other" in r.stdout
    assert "4 of 5 suites passed; failed: gate" in r.stdout


def test_each_row_records_the_exact_command_and_exit_status(tmp_path):
    r = run(tree(tmp_path), "data", "gate")
    rows = {l.split()[0]: l for l in r.stdout.splitlines() if l.split()[:1] in (["data"], ["gate"])}
    assert "  0  " in rows["data"] and "(python -m pytest tests/data -q)" in rows["data"]
    assert "  1  " in rows["gate"] and "zeta" not in r.stdout


def test_all_passing_exits_zero_and_unknown_suite_exits_two(tmp_path):
    t = tree(tmp_path)
    assert run(t, "data", "zeta").returncode == 0
    bad = run(t, "nope")
    assert bad.returncode == 2 and "unknown suite(s) nope" in bad.stderr


def test_real_repo_lists_the_five_named_suites():
    r = run(ROOT, "--list")
    assert r.returncode == 0 and names(r)[:5] == ["data", "gate", "cards", "model_v3", "hooks"]


def test_groups_split_where_conftests_would_clash_and_other_folders_are_one_suite(tmp_path):
    suite(tmp_path, "group/alpha", "def test_a():\n    pass\n")                          # a conftest below: split
    suite(tmp_path, "group/beta", "def test_b():\n    pass\n", conftest=False)
    suite(tmp_path, "project/tools", "def test_c():\n    pass\n", conftest=False)        # no conftest anywhere: one suite
    suite(tmp_path, "other/beta", "def test_d():\n    pass\n")                           # same name twice: both listed
    (tmp_path / "tests" / "group" / "test_own.py").write_text("def test_e():\n    pass\n", encoding="utf-8")
    assert names(run(tmp_path, "--list")) == ["alpha", "beta", "group", "other/beta", "project"]
    r = run(tmp_path)
    assert r.returncode == 0 and "5 of 5 suites passed" in r.stdout
    assert "(python -m pytest tests/group/test_own.py -q)" in r.stdout


def test_real_repo_lists_every_folder_with_tests_and_the_recorded_times():
    r = run(ROOT, "--list")
    rows = dict((l.split()[0], l.split(None, 1)[1] if " " in l else "") for l in r.stdout.splitlines())
    assert {"project", "tools"} <= set(rows)
    assert rows["project"] == "4 s" and rows["tools"] == "" and rows["model_v3"].startswith("hours")
    covered = [ROOT / "tests" / p for p in ("model", "website")]
    listed = {d.name for g in covered for d in g.iterdir() if any(d.rglob("test_*.py"))} | {"project"}
    assert listed <= set(rows)
