"""Brief 403c: the older study printers say what they cannot say. Each prints a "no axes" line (the study kept no per-path severity, persistence or runway), labels the old failure columns "(diagnostic)", and the 75% success share as a screening share, never as a verdict; the metrics register carries the three axes (P15 to P17) and P10 and P11 read as diagnostics. One printer runs on its committed data."""
import json
import re
import subprocess
import sys
from pathlib import Path

import pytest

ROOT = Path(__file__).resolve().parents[3]
PRINTERS = ["306c-pace-of-replacement", "311c-effects-stage-one", "319c-threshold-map", "335c-threshold-growth", "349c-fund-calibration", "313c-promise-floor", "339c-promise-regimes", "341c-line-anchor", "207c-fund-cap", "321c-effects-spending", "362c-ledger-sizes",
            "300c-transition-burden", "270c-corporate-levy", "293c-corporate-levy-tranche", "285c-corporate-levy-credited", "268c-council-scenario/pace_map"]
BARE = re.compile(r"\|\s*(political failure|political fail|fund failure|fund fail|political 0 / c|political %)\s*(%\s*)?\|")


def src(name):
    p = ROOT / "results" / (name + "_tables.py" if "/" in name else name + "/tables.py")
    return p.read_text(encoding="utf-8")


@pytest.mark.parametrize("name", PRINTERS)
def test_a_printer_says_no_axes_and_labels_the_flags(name):
    s = src(name)
    assert "NO_AXES" in s and "no axes" in s.lower(), name
    assert not BARE.search(s), f"{name}: a failure flag column is printed as a bare header"
    assert "never\\\" means not by the horizon" in s or "transition-burden" in name


@pytest.mark.parametrize("name", ["270c-corporate-levy", "293c-corporate-levy-tranche", "285c-corporate-levy-credited"])
def test_the_75_percent_share_is_a_screening_share(name):
    s = src(name)
    assert "screening share" in s and "not a verdict" in s


def test_ledger_sizes_runs_on_its_committed_data_with_no_old_flag_as_a_verdict(tmp_path):
    (tmp_path / "sizes.json").write_text((ROOT / "results" / "362c-ledger-sizes" / "sizes.json").read_text(encoding="utf-8"), encoding="utf-8")
    r = subprocess.run([sys.executable, "-I", str(ROOT / "results" / "362c-ledger-sizes" / "tables.py"), str(tmp_path)], capture_output=True, text=True, cwd=ROOT)
    assert r.returncode == 0, r.stderr[-500:]
    t = (tmp_path / "tables.md").read_text(encoding="utf-8")
    assert "no axes in this study" in t and "political failure (diagnostic)" in t and "| political failure |" not in t


def test_the_metrics_register_reads_p10_p11_as_diagnostics_and_has_the_three_axes():
    md = (ROOT / "model-specs" / "metrics.md").read_text(encoding="utf-8")
    row = lambda i: next(l for l in md.split("\n") if l.startswith(f"| {i} |"))
    assert "not a verdict" in row("P10") and "not a verdict" in row("P11") and "numerical, not material" in row("P11")
    ids = [m["id"] for m in json.loads((ROOT / "data" / "input-register" / "metrics.json").read_text(encoding="utf-8"))["metrics"]]
    assert {"P15", "P16", "P17"} <= set(ids)
    assert all(k in md for k in ("P15 | Failure severity", "P16 | Failure persistence", "P17 | Lowest runway from year 50"))
