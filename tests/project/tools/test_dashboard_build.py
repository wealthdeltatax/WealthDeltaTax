"""results/dashboard/build.py (228c, v2 230c): household arm only, repeatable, glossary enforced, stage-1-only and 231c series copies."""
import importlib.util
import json
import shutil
from pathlib import Path

import numpy as np
import pytest

ROOT = Path(__file__).resolve().parents[3]
DASH = ROOT / "results" / "dashboard"
spec = importlib.util.spec_from_file_location("dash_build", DASH / "build.py")
db = importlib.util.module_from_spec(spec)
spec.loader.exec_module(db)
PAGE = DASH / "index.html"


def data_of(page):
    s = Path(page).read_text(encoding="utf-8")
    a, b = s.index(db.START) + len(db.START), s.index(db.END)
    return json.loads(s[a:b].strip()[len("window.DATA="):-1])


def test_household_only_and_repeatable(tmp_path):
    p1, p2 = tmp_path / "a.html", tmp_path / "b.html"
    for p in (p1, p2):
        shutil.copy(PAGE, p)
        db.write(p, db.build(ROOT / "results" / "screening", page=p))
    d = data_of(p1)
    assert len(d["points"]) == 448 and {r["arm"] for r in d["points"]} == {"household"}
    assert len({r["id"] for r in d["points"]}) == 448
    assert "legacy" not in p1.read_text(encoding="utf-8").lower().replace("legacy_points", "")
    assert p1.read_bytes() == p2.read_bytes()


def test_glossary_covers_required_and_page_terms():
    g = db.glossary(PAGE)
    assert all(t in g for t in db.REQUIRED)


def test_builder_fails_on_term_without_entry(tmp_path, monkeypatch):
    g = json.loads(db.GLOSSARY and Path(db.GLOSSARY).read_text(encoding="utf-8"))
    del g["fill"]
    f = tmp_path / "g.json"
    f.write_text(json.dumps(g), encoding="utf-8")
    monkeypatch.setattr(db, "GLOSSARY", str(f))
    with pytest.raises(SystemExit, match="fill"):
        db.glossary(PAGE)


def _copy(tmp_path, series2=False):
    src = ROOT / "results" / "screening"
    for n in ("household_points.json", "household_series.npz", "household_paths.npz"):
        shutil.copy(src / n, tmp_path / n)
    if series2:
        keys = list(json.load(open(src / "household_points.json"))["points"])
        t = np.arange(1, 101, dtype="f4")
        o2, o3 = {}, {}
        for k in keys:
            o2[f"q/{k}/cover_S"] = np.stack([t, t, t])          # the wrong 231c names: must be ignored
            o2[f"q/{k}/tax_total_pct_gdp"] = np.stack([t, t, t])
            o2[f"q/{k}/tax_wealth_pct_gdp"] = np.stack([t, t, t])
            o2[f"q/{k}/cover_n"] = t                            # 1-D: skipped
            o3[f"q/{k}/cover_S_fix"] = np.stack([t, t, t])
            o3[f"q/{k}/cover_SL_fix"] = np.stack([t, t, t])
        np.savez(tmp_path / "household_series2.npz", **o2)
        np.savez(tmp_path / "household_series3.npz", **o3)
    page = tmp_path / "p.html"
    shutil.copy(PAGE, page)
    db.write(page, db.build(tmp_path, page=page))
    return data_of(page)


def test_stage1_only_copy_and_marks(tmp_path):
    d = _copy(tmp_path)
    assert len(d["points"]) == 48 and {r["stage"] for r in d["points"]} == {"1"}
    r = [p for p in d["points"] if p["key"] == "x5_n3_E0_p0.75_o20"][0]
    assert set(r["mk"]["S_pct_gdp"]) == {"10", "25", "50", "100"} and "above" in r["mk"]
    assert "cover_S_fix" not in r["ser"]


def test_series_of_231c_are_embedded_when_present(tmp_path):
    d = _copy(tmp_path, series2=True)
    r = d["points"][0]
    assert {"cover_S_fix", "cover_SL_fix", "tax_total_pct_gdp", "tax_wealth_pct_gdp"} <= set(r["ser"])
    assert "cover_S" not in r["ser"] and "cover_n" not in r["ser"] and r["ser"]["tax_total_pct_gdp"][0] == []
