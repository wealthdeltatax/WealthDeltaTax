import csv
import importlib.util
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
spec = importlib.util.spec_from_file_location("drop_status", ROOT / "project/tools/drop_status.py")
ds = importlib.util.module_from_spec(spec)
spec.loader.exec_module(ds)


def test_wanted_list_is_well_formed():
    items = ds.load()
    assert len(items) == 55
    assert len({i["code"] for i in items}) == len(items)
    assert len({i["file_name"] for i in items}) == len(items)
    ledger_ids = set()
    cls = ROOT / "results/416r-source-check/classification-462r.csv"
    with open(cls, newline="", encoding="utf-8") as f:
        ids = {r["id"] for r in csv.DictReader(f) if r["route"] == "457r"}
    settled = {x for i in items for x in i["settles_rows"].split()}
    assert settled == ids


def test_present_matches_code_or_name(tmp_path):
    it = {"code": "D05", "file_name": "ofgem.xlsx"}
    assert ds.present(it, [tmp_path / "D05 anything.pdf"])
    assert ds.present(it, [tmp_path / "ofgem.csv"])
    assert not ds.present(it, [tmp_path / "D050.pdf"])
