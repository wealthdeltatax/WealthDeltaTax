"""Parameter provenance table (brief 375c): every numeric input in the model's parameter files has a row in
model-specs/parameter-provenance.csv and .md, no row is left over, no value has drifted from its file, a row that
claims a source names it, and the four statuses are the only ones used. The test reads files only; it runs no model."""

from __future__ import annotations

import csv
import json
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
CSV = ROOT / "model-specs" / "parameter-provenance.csv"
MD = ROOT / "model-specs" / "parameter-provenance.md"
INPUTS = ROOT / "data" / "input-register" / "inputs.json"
LEVERS = ROOT / "model" / "model_v3" / "levers.json"
PACK = ROOT / "data" / "country-packs" / "GBR"
STATUSES = {"data", "literature", "assumption", "not evidenced"}
NOT_VALUES = ("schema", "note", "pack_mappings")          # levers.json keys that are text or mappings, not values


def fmt(v):
    """A value as the table writes it (the same rule as the table's generator): None is empty, floats are %g, lists and dicts JSON."""
    if v is None:
        return ""
    if isinstance(v, (list, dict)):
        return json.dumps(v)
    return f"{v:g}" if isinstance(v, float) else str(v)


def expected():
    """{parameter: value text} for every numeric or choice input in the three kinds of parameter file."""
    out = {}
    for r in json.load(open(INPUTS, encoding="utf8"))["inputs"]:
        out[r["id"]] = fmt(r["central"])
    lv = json.load(open(LEVERS, encoding="utf8"))
    for k, v in lv.items():
        if k in NOT_VALUES or k.endswith("_note"):
            continue
        if k in ("axes", "threshold_path"):
            for a, g in v.items():
                if a != "note":
                    out[f"levers.{k}.{a}" if k == "threshold_path" else f"levers.axes.{a}"] = fmt(g)
        else:
            out[f"levers.{k}"] = fmt(v)
    for p in sorted(PACK.rglob("*")):
        if p.is_file() and p.suffix in (".csv", ".json") and p.name != "manifest.json":
            out[f"pack.GBR.{p.relative_to(PACK)}"] = None          # a pack row's value is a row count; only its presence is checked
    return out


def rows():
    return list(csv.DictReader(open(CSV, encoding="utf8")))


def missing(exp, have):
    """Parameters in the files with no row: the test's failure condition, a function so that it can be tried on a table with a row removed."""
    return sorted(set(exp) - {r["parameter"] for r in have})


def test_every_parameter_has_a_row():
    assert missing(expected(), rows()) == []


def test_a_missing_row_is_caught():
    have = rows()
    gone = have[0]["parameter"]
    assert missing(expected(), have[1:]) == [gone]


def test_no_row_without_a_parameter():
    extra = sorted({r["parameter"] for r in rows()} - set(expected()))
    assert extra == [], f"rows for parameters that are no longer in a parameter file: {extra}"


def test_no_value_has_drifted_from_its_file():
    exp = expected()
    drift = [(r["parameter"], r["value"], exp[r["parameter"]]) for r in rows() if exp.get(r["parameter"]) is not None and r["value"] != exp[r["parameter"]]]
    assert drift == [], f"table value differs from the file (regenerate the table, or the file changed without a brief): {drift[:5]}"


def test_statuses_are_the_four():
    bad = [(r["parameter"], r["status"]) for r in rows() if r["status"] not in STATUSES]
    assert bad == []


def test_a_row_that_claims_data_or_literature_names_its_source():
    bad = [r["parameter"] for r in rows() if r["status"] in ("data", "literature") and not r["sources"]]
    assert bad == []
    for r in rows():
        if r["parameter"].startswith("I-") and r["sources"]:
            for c in r["sources"].split(";"):
                assert c in r["source_text"], f"{r['parameter']}: source {c} has no citation in the table"


def test_every_row_is_in_the_markdown_table():
    md = MD.read_text(encoding="utf8")
    absent = [r["parameter"] for r in rows() if f"| {r['parameter']} |" not in md]
    assert absent == [], f"rows missing from parameter-provenance.md: {absent[:5]}"


def test_no_duplicate_rows():
    ids = [r["parameter"] for r in rows()]
    assert len(ids) == len(set(ids))
    assert re.fullmatch(r"[A-Za-z0-9_.\-]+", ids[0])
