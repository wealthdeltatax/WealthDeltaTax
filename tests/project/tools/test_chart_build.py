"""project/tools/chart_build.py and chart_scenario_job.py (brief 463c): every spec renders on the run 11 export; the same input gives the same bytes; changing the scenario file changes
the figure with no code change; no number drawn is absent from its table; every caption carries the run id and the source status; a cell without a series stops with a message; the
scenario job's committed files match their manifest."""
import copy
import gzip
import hashlib
import csv
import importlib.util
import json
import re
import shutil
import tomllib
from pathlib import Path

import pytest

ROOT = Path(__file__).resolve().parents[3]
spec_ = importlib.util.spec_from_file_location("chart_build", ROOT / "project" / "tools" / "chart_build.py")
cb = importlib.util.module_from_spec(spec_)
spec_.loader.exec_module(cb)
SCEN = ROOT / "project" / "charts" / "scenarios" / "default.toml"
SPECS = sorted((ROOT / "project" / "charts" / "specs").glob("*.json"))
COMMIT = "TESTCOMMIT"
RUN_ID = json.loads((ROOT / "results/442c-run11/export/manifest.json").read_text())["series"]["run_id"]


@pytest.fixture(scope="module")
def rendered(tmp_path_factory):
    out = tmp_path_factory.mktemp("charts")
    res = {}
    for s in SPECS:
        files = cb.render_all(s, SCEN, out, COMMIT)
        spec = json.loads(s.read_text())
        res[spec["id"]] = dict(files=files, plotted=copy.deepcopy(cb.LAST["plotted"]), caption=cb.LAST["caption"], spec=spec)
    return res


def test_every_spec_renders_svg_pdf_and_html(rendered):
    assert len(rendered) == len(SPECS) >= 12
    for k, r in rendered.items():
        exts = {f.suffix for f in r["files"]}
        assert {".svg", ".pdf", ".html"} <= exts, k
        assert all(f.stat().st_size > 1000 for f in r["files"]), k
        if r["spec"].get("y_modes"):
            assert any(f.name == f"{k}-clip.svg" for f in r["files"]), f"{k}: both axis modes"


def test_same_input_same_bytes(tmp_path):
    for sid in ("schedule-rate", "small-multiples"):
        a, b = tmp_path / "a", tmp_path / "b"
        sp = ROOT / "project" / "charts" / "specs" / f"{sid}.json"
        fa, fb = cb.render(sp, SCEN, a, COMMIT), cb.render(sp, SCEN, b, COMMIT)
        for x, y in zip(fa, fb):
            assert hashlib.sha256(x.read_bytes()).hexdigest() == hashlib.sha256(y.read_bytes()).hexdigest(), f"{sid} {x.suffix}"


def test_changing_the_scenario_file_changes_the_figure_with_no_code_change(tmp_path):
    text = SCEN.read_text()
    alt = tmp_path / "alt.toml"
    alt.write_text(text.replace("k_ln = 1.0", "k_ln = 2.0", 1))
    sp = ROOT / "project" / "charts" / "specs" / "schedule-rate.json"
    a = cb.render(sp, SCEN, tmp_path / "a", COMMIT)[0].read_bytes()
    b = cb.render(sp, alt, tmp_path / "b", COMMIT)[0].read_bytes()
    assert a != b


def test_no_number_drawn_is_absent_from_its_table(rendered):
    sc = tomllib.loads(SCEN.read_text())
    ex = sc["export"]["dir"]
    series = {}
    with gzip.open(ROOT / ex / "series.csv.gz", "rt") as f:
        for r in csv.DictReader(f):
            c = cb.parse_cell(r["cell_id"])
            if c.get("arm") == sc["cell"]["arm"] and c.get("x") == sc["cell"]["x"]:
                for k in ("p10", "p50", "p90"):
                    if r[k] != "":
                        series.setdefault(r["quantity"], set()).add((int(r["year"]), float(r[k])))
    for sid in ("fund-stocks", "receipts-refunds", "gap-breach", "nine-taxes", "sensitivity-phases"):
        r = rendered[sid]
        quantities = {ln["quantity"]: ln["label"] for row in r["spec"]["rows"] for ln in row["lines"]}
        by_label = {}
        for q, lab in quantities.items():
            by_label.setdefault(lab, set()).update(series[q])
        drawn = 0
        for p in r["plotted"]:
            lab = next((l for l in by_label if p["label"].startswith(l)), None)
            if lab is None:
                continue
            for x, y in zip(p["x"], p["y"]):
                drawn += 1
                assert (int(x), y) in by_label[lab], f"{sid}: {lab} at year {x} = {y} is not in series.csv.gz"
        assert drawn > 100, sid
    fan = {(r["situation"], int(r["year"]), r["metric"]): r for r in csv.DictReader(open(ROOT / sc["fan"]["file"]))}
    vals = {float(v[k]) for v in fan.values() if v["metric"] == "fund_pct_gdp" for k in ("p50",)}
    assert all(y in vals for p in rendered["fund-fan-342c"]["plotted"] if p["label"] == "median" for y in p["y"])
    cells = [r for r in csv.DictReader(gzip.open(ROOT / ex / "cells.csv.gz", "rt"))]
    allv = {float(r["breach_any_year_pct"]) for r in cells if r["breach_any_year_pct"] != ""} | {float(r["never_nine_pct"]) for r in cells if r["never_nine_pct"] != ""}
    assert all(y in allv for p in rendered["small-multiples"]["plotted"] if p["label"] for y in p["y"])


def test_every_caption_carries_the_run_and_the_status(rendered):
    for k, r in rendered.items():
        assert "provisional" in r["caption"], k
        assert COMMIT in r["caption"], k
        if k not in ("schedule-rate", "fund-fan-342c"):
            assert RUN_ID.split("+")[0] in r["caption"], k
    assert "dry-run" in rendered["fund-fan-342c"]["caption"] or "headline" in rendered["fund-fan-342c"]["caption"]


def test_a_cell_without_the_series_stops_with_a_message(tmp_path):
    sc = SCEN.parent / "x34-job.toml"
    with pytest.raises(cb.Stop, match="block_share"):
        cb.render(ROOT / "project/charts/specs/beneficiary-block.json", sc, tmp_path, COMMIT)


def test_the_job_figures_have_completion_curves(tmp_path):
    sc = SCEN.parent / "x34-job.toml"
    cb.render(ROOT / "project/charts/specs/completion.json", sc, tmp_path, COMMIT)
    plotted = cb.LAST["plotted"]
    assert any(p["label"].startswith("the six") and len(p["x"]) > 100 for p in plotted), "a curve, not three points"


def test_the_scenario_job_files_match_their_manifest():
    d = ROOT / "results" / "463c-charts" / "job-x34"
    m = json.loads((d / "manifest.json").read_text())
    for k in ("series", "paths"):
        assert hashlib.sha256((d / m[k]["file"]).read_bytes()).hexdigest() == m[k]["sha256"]
    rows = list(csv.DictReader(gzip.open(d / "series.csv.gz", "rt")))
    assert {r["arm"] for r in rows} == {"scenario"} and len(rows) == m["series"]["rows"]
    assert {"six_complete_cum", "nine_complete_cum", "fund", "breakeven_fund_Fstar"} <= {r["quantity"] for r in rows}
    assert {r["path"] for r in csv.DictReader(gzip.open(d / "paths.csv.gz", "rt"))} == {"p10", "p30", "p50", "p70", "p90"}
    assert m["source_status"] == "provisional" and m["run_id"].startswith("scenario-job@")
