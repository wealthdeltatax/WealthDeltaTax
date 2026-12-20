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


def test_verified_rows_have_a_hashed_snapshot_and_reader_status_is_valid():
    assert "verified-by-reader" in sc.STATUSES
    man = {r["path"] for r in csv.DictReader(open(sc.OUT / "snapshots/manifest.csv"))}
    import source_check_run as run
    for r in csv.DictReader(open(sc.OUT / "ledger.csv")):
        if r["status"] in ("verified-quote", "verified-number") and r["type"] != "oa-claim":
            p = run.held_path(r["held_file"]) if r["held_file"] else None
            if p is None and r["type"] == "paper-citation":
                m = re.match(r"(\d+a?b?_[^:]+\.md):", r["evidence"]); p = ROOT / "papers/legacy" / m.group(1)
            assert p is not None and str(p.relative_to(ROOT)) in man, r["id"]
        assert r["status"] != "verified-by-reader" or ("http" in r["evidence"] and r["checked_on"])


def test_derived_verified_rows_have_a_recipe_and_a_hashed_held_file():
    """453r: a derived-verified row carries its recipe, the file it read is in the manifest, and a judgement row names the register's note."""
    man = {r["path"] for r in csv.DictReader(open(sc.OUT / "snapshots/manifest.csv"))}
    for r in csv.DictReader(open(sc.OUT / "ledger.csv")):
        if r["status"] == "derived-verified":
            assert r["recipe"].strip(), r["id"]
            assert r["held_file"].split(" (")[0].strip() in man, (r["id"], r["held_file"])
        if r["status"] == "judgement":
            assert r["evidence"].strip(), r["id"]


def test_recipes_reproduce_the_derived_rows():
    """453r: the recompute tool still reproduces every row it closed (reads the held files; no model, no network)."""
    r = subprocess.run([sys.executable, "-I", "project/tools/source_check_453.py", "recipes"], cwd=sc.ROOT, capture_output=True, text=True, timeout=300)
    assert r.returncode == 0, r.stderr[-500:]
    assert len(r.stdout.splitlines()) > 100
