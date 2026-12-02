"""results/dashboard/build.py: builds on results/screening (896 points, 448 per arm), is repeatable, and works with only the stage 1 files (brief 228c)."""
import importlib.util
import json
import shutil
from collections import Counter
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
DASH = ROOT / "results" / "dashboard"
spec = importlib.util.spec_from_file_location("dash_build", DASH / "build.py")
db = importlib.util.module_from_spec(spec)
spec.loader.exec_module(db)


def data_of(page):
    s = Path(page).read_text(encoding="utf-8")
    a, b = s.index(db.START) + len(db.START), s.index(db.END)
    return json.loads(s[a:b].strip()[len("window.DATA="):-1])


def test_all_points_and_repeatable(tmp_path):
    p1, p2 = tmp_path / "a.html", tmp_path / "b.html"
    for p in (p1, p2):
        shutil.copy(DASH / "index.html", p)
        db.write(p, db.build(ROOT / "results" / "screening"))
    d = data_of(p1)
    assert len(d["points"]) == 896
    assert Counter(r["arm"] for r in d["points"]) == {"legacy": 448, "household": 448}
    assert len({r["id"] for r in d["points"]}) == 896
    assert p1.read_bytes() == p2.read_bytes()


def test_stage1_only_copy(tmp_path):
    src = ROOT / "results" / "screening"
    for f in src.glob("*_points.json"):
        if f.name in ("legacy_points.json", "household_points.json"):
            shutil.copy(f, tmp_path / f.name)
    page = tmp_path / "p.html"
    shutil.copy(DASH / "index.html", page)
    db.write(page, db.build(tmp_path))
    d = data_of(page)
    assert len(d["points"]) == 96 and {r["stage"] for r in d["points"]} == {"1"}
    assert all("ser" not in r for r in d["points"])
