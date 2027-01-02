"""Brief 566c: three faults in the study tooling. Runs no model: the decoder, the fetch check of study-reusable.yml (against a fake `gh`) and 508c's cell settings."""
import base64
import gzip
import hashlib
import importlib.util
import os
import subprocess
import sys
from pathlib import Path
from types import SimpleNamespace

import pytest
import yaml

ROOT = Path(__file__).resolve().parents[3]


def load(name, path):
    spec = importlib.util.spec_from_file_location(name, path)
    mod = importlib.util.module_from_spec(spec)
    sys.modules[name] = mod
    spec.loader.exec_module(mod)
    return mod


def test_a_mark_between_the_step_column_and_the_timestamp_in_a_large_block(tmp_path):
    """562c: `gh run view --log` put a byte-order mark there, part way through a 1.2 MB file."""
    dr = load("decode_read_566", ROOT / "project" / "tools" / "decode_read.py")
    data = b"".join(hashlib.sha256(str(i).encode()).hexdigest().encode() + b"\n" for i in range(20000))       # 1.3 MB
    payload = base64.b64encode(gzip.compress(data, mtime=0))
    lines = [hashlib.sha256(data).hexdigest().encode() + b"  big.csv", b"=====FILE-BEGIN big.csv ====="]
    lines += [payload[i:i + 200] for i in range(0, len(payload), 200)] + [b"=====FILE-END big.csv ====="]
    assert len(lines) > 3000
    head = [b"study (5) / study 562c\tUNKNOWN STEP\t" + (b"\xef\xbb\xbf" if i in (1, 2816, len(lines) - 1) else b"") + b"2027-01-01T12:02:12.5197343Z " + ln for i, ln in enumerate(lines)]
    assert dr.run(b"\n".join(head), tmp_path) == 0
    assert (tmp_path / "big.csv").read_bytes() == data


def fetch_steps():
    wf = yaml.safe_load((ROOT / ".github" / "workflows" / "study-reusable.yml").read_text(encoding="utf-8"))
    steps = wf["jobs"]["study"]["steps"]
    download = next(s for s in steps if s.get("uses", "").startswith("actions/download-artifact"))
    check = next(s for s in steps if s.get("name", "").startswith("Every matching artifact"))
    return download, check


def test_the_download_passes_a_token_so_the_action_pages():
    assert fetch_steps()[0]["uses"] == "actions/download-artifact@v8"          # @v4 stopped at 100 even with a token (run 53268759182)
    with_ = fetch_steps()[0]["with"]
    assert with_["github-token"] == "${{ github.token }}" and with_["run-id"] == "${{ github.run_id }}"


@pytest.mark.parametrize("fetched, code, says", [(133, 0, "133 of 133"), (100, 1, "33 of 133 artifacts matching s-* are missing")])
def test_the_fetch_check_counts_every_matching_artifact(tmp_path, fetched, code, says):
    gh = tmp_path / "bin" / "gh"
    gh.parent.mkdir()
    gh.write_text("#!/bin/sh\nfor i in $(seq 1 133); do echo s-$i; done\necho other\n")
    gh.chmod(0o755)
    for i in range(1, fetched + 1):
        (tmp_path / "fetched" / f"s-{i}").mkdir(parents=True)
    env = dict(os.environ, PATH=f"{gh.parent}{os.pathsep}{os.environ['PATH']}", PATTERN="s-*", DIR=str(tmp_path / "fetched"), RUNNER_TEMP=str(tmp_path),
               GITHUB_REPOSITORY="o/r", GITHUB_RUN_ID="1")
    r = subprocess.run(["bash", "-eo", "pipefail", "-c", fetch_steps()[1]["run"]], env=env, capture_output=True, text=True)
    assert r.returncode == code, r.stdout + r.stderr
    assert says in r.stdout


@pytest.fixture(scope="module")
def n508():
    sys.path.insert(0, str(ROOT / "model"))
    return load("s508_566", ROOT / "results" / "508c-new-design" / "run.py")


@pytest.mark.parametrize("name, key", [("d-annual", "d_timing"), ("waiver-none", "death_waiver"), ("floor-off", "floor"), ("resets-death", "d_resets"), ("cap-received", "cap_shares")])
def test_a_lever_set_back_to_its_first_value_is_not_overridden_by_the_context(n508, name, key):
    lever, _, _ = n508.ONE[name]
    lv = {**n508.ARMS["area"][1], **lever}
    ctx = SimpleNamespace(settle=n508.settle_of(n508.ARMS["area"][1]))                 # the run's context, built from the switched defaults
    assert key in ctx.settle
    assert key not in (n508.changes(ctx, lv)["settle"] or {})


def test_every_one_lever_cell_differs_from_the_central_case_and_a_same_one_is_refused(n508):
    cells = n508.central_cells()
    n508.check_cells(cells)
    twin = dict(next(c for c in cells if c["arm508"] == "area"), one="twin", new=dict(n508.ARMS["area"][1]), sched=None, lam_d=None, couple=None, quarter=None)
    with pytest.raises(SystemExit, match="twin"):
        n508.check_cells([twin])


def test_the_unit_issued_columns_are_not_labelled_years(n508):
    for k in ("unit_issued_gdpyears_p50", "unit_issued_gdpyears_y1_30_p50"):
        assert n508.E.OWN[k][2] == "% GDP, summed over years"
