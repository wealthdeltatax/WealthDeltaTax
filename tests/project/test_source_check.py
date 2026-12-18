import csv, json, re, subprocess, sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / "project/tools"))
import source_check as sc  # noqa: E402


def test_ledger_covers_every_sampled_claim():
    led = list(csv.DictReader(open(sc.OUT / "ledger.csv")))
    ids = {r["id"] for r in led}
    assert len(ids) == len(led)
    reg = json.load(open(ROOT / "data/input-register/inputs.json"))["inputs"]
    for r in reg:
        for s in r["sources"]:
            assert f"REG-{r['id']}-{s}" in ids
    for key, _, _ in sc.bib_entries():
        assert f"BIB-{key}" in ids
    for c in json.load(open(ROOT / "literature/internal.json"))["citations"]:
        assert f"CIT-{c['id']}" in ids


def test_no_blank_status_and_no_verified_without_evidence():
    for r in csv.DictReader(open(sc.OUT / "ledger.csv")):
        assert r["status"] in sc.STATUSES
        if r["status"].startswith("verified"):
            assert r["evidence"] and r["checked_by"]


def test_twenty_canaries():
    c = list(csv.DictReader(open(sc.OUT / "canaries.csv")))
    assert len(c) == 20 and len({x["canary"] for x in c}) == 20
