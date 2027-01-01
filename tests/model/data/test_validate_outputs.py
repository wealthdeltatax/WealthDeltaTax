"""validate_outputs.py: rules V1 to V12 on the fixture and on mutations of it (brief 030c)."""

from __future__ import annotations

import copy
import json
import math
import subprocess
import sys

import pytest

from conftest import FIXTURE, INPUTS_JSON, MANIFEST, PIPELINE

SCRIPT = str(PIPELINE / "validate_outputs.py")


@pytest.fixture()
def run(vo, manifest):
    def _run(doc, mode="default", inputs_path=INPUTS_JSON):
        return vo.validate(doc, manifest, MANIFEST, inputs_path, mode)
    return _run


def hits(findings, rule, level=None):
    return [f for f in findings if f.rule == rule and (level is None or f.level == level)]


def errors(findings):
    return [f for f in findings if f.level == "error"]


def cell(doc, oid, **match):
    """First cell of output oid whose fields equal match."""
    for c in doc["outputs"][oid]["cells"]:
        if all(c.get(k) == v for k, v in match.items()):
            return c
    raise LookupError(oid, match)


# ── the fixture ──────────────────────────────────────────────────────────────

def test_fixture_covers_every_manifest_entry(fixture_doc, manifest):
    ids = {e["id"] for e in manifest["outputs"]} | {e["id"] for e in manifest["checks"]}
    assert set(fixture_doc["outputs"]) == ids
    assert fixture_doc["run"]["fixture"] is True


def test_fixture_is_current(make_fixture):
    """Fails when outputs.yml or inputs.json changed: run python tests/model/data/make_fixture.py."""
    assert FIXTURE.read_text(encoding="utf-8") == make_fixture.render(make_fixture.build())


def test_fixture_passes_in_fixture_mode_without_findings(run, fixture_doc):
    assert run(fixture_doc, "fixture") == []


def test_fixture_fails_in_final_mode(run, fixture_doc):
    f = run(fixture_doc, "final")
    assert {x.where for x in errors(f)} == {"run.status", "run.fixture"}


def test_fixture_in_default_mode_only_warns(run, fixture_doc):
    f = run(fixture_doc)
    assert errors(f) == [] and [x.where for x in f] == ["run.fixture"]


def test_cli_exit_codes_and_every_rule_is_reported():
    base = [sys.executable, "-I", SCRIPT, str(FIXTURE)]
    ok = subprocess.run(base + ["--fixture"], capture_output=True, text=True)
    assert ok.returncode == 0 and "result: PASS" in ok.stdout
    for n in range(1, 13):
        assert f"  V{n} " in ok.stdout or f"  V{n:<2}" in ok.stdout
    bad = subprocess.run(base + ["--final"], capture_output=True, text=True)
    assert bad.returncode == 1 and "result: FAIL" in bad.stdout
    assert subprocess.run(base + ["--final", "--fixture"], capture_output=True).returncode == 2
    gone = subprocess.run([sys.executable, "-I", SCRIPT, str(FIXTURE) + ".missing"], capture_output=True)
    assert gone.returncode == 2


def test_manifest_notes_name_the_known_findings(vo, manifest):
    notes = {n.rule: n.message for n in vo.manifest_notes(manifest)}
    for oid in ("DH1a", "CK1", "OH1b2"):
        assert oid in notes["M1"]
    # brief 045g (V3-0) gave the six list-valued `by` entries and CK1 a vocabulary map, so the M2 note must be gone
    assert "M2" not in notes


# ── V1, V2 ───────────────────────────────────────────────────────────────────

def test_v1_schema(run, doc):
    doc["schema"] = "wdt-outputs/2"
    assert hits(run(doc, "fixture"), "V1", "error")


def test_v2_unknown_output_and_summary_mismatch(run, doc):
    doc["outputs"]["ZZ9"] = {"summary": "p10_mean_p90", "cells": []}
    doc["outputs"]["O2"]["summary"] = "point_and_range"
    f = hits(run(doc, "fixture"), "V2", "error")
    assert {x.where for x in f} == {"ZZ9", "O2"}


# ── V3, V4 ───────────────────────────────────────────────────────────────────

@pytest.mark.parametrize("mutate", [
    lambda d: cell(d, "O2").__setitem__("schedule", "S_extreme"),
    lambda d: cell(d, "O2").__setitem__("horizon", "single"),
    lambda d: cell(d, "O2")["by"].__setitem__("wealth_band", "D1"),
    lambda d: cell(d, "O2")["by"].__setitem__("extra", "x"),
    lambda d: cell(d, "O2").pop("by"),
    lambda d: cell(d, "O3").__setitem__("line", "M3"),              # O3 declares no lines
    lambda d: cell(d, "OB1").__setitem__("line", "B9"),
    lambda d: cell(d, "OH1b").__setitem__("schedule", "S_central"),  # reported once, not per schedule
    lambda d: d["outputs"]["O2"]["cells"].__setitem__(0, "not a cell"),
])
def test_v3_dimension_errors(run, doc, mutate):
    mutate(doc)
    assert hits(run(doc, "fixture"), "V3", "error")


def test_v3_line_required_when_declared(run, doc):
    cell(doc, "OB1").pop("line")
    assert hits(run(doc, "fixture"), "V3", "error")


def test_v3_level2_input_must_be_a_register_id(run, doc):
    doc["level2"] = {"O2": {"p10": 1.0, "p90": 2.0, "tornado": [
        {"input": "I-D4a", "low_effect": -1.0, "high_effect": 1.5},
        {"input": "I-NOPE", "low_effect": -0.5, "high_effect": 0.5},
    ]}}
    f = hits(run(doc, "fixture"), "V3", "error")
    assert len(f) == 1 and "I-NOPE" in f[0].message


def test_v4_duplicate_cell(run, doc):
    cells = doc["outputs"]["O2"]["cells"]
    cells.append(dict(cells[0]))
    assert hits(run(doc, "fixture"), "V4", "error")


# ── V5, V6 ───────────────────────────────────────────────────────────────────

def test_v5_null_is_allowed_only_when_provisional(run, doc):
    cell(doc, "O2")["mean"] = None
    assert not hits(run(doc, "fixture"), "V5")
    assert hits(run(doc, "final"), "V5", "error")
    doc["run"]["status"] = "final"
    assert hits(run(doc), "V5", "error")


@pytest.mark.parametrize("bad", ["0.2", True, math.nan, math.inf])
def test_v5_not_a_finite_number(run, doc, bad):
    cell(doc, "O2")["p10"] = bad
    assert hits(run(doc, "fixture"), "V5", "error")


def test_v5_missing_field(run, doc):
    cell(doc, "OS1").pop("lo")
    assert hits(run(doc, "fixture"), "V5", "error")


def test_v6_ordering(run, doc):
    c = cell(doc, "O2")
    c["p10"], c["p90"] = 5.0, 1.0
    assert hits(run(doc, "fixture"), "V6", "error")
    c["p10"], c["mean"], c["p90"] = 1.0, 9.0, 2.0
    f = run(doc, "fixture")
    assert hits(f, "V6", "warning") and not hits(f, "V6", "error")
    c = cell(doc, "OS1")
    c["lo"], c["hi"] = 3.0, 1.0
    assert hits(run(doc, "fixture"), "V6", "error")
    c["lo"], c["point"], c["hi"] = 1.0, 9.0, 2.0
    assert hits(run(doc, "fixture"), "V6", "warning")


def test_v6_tornado_order_and_range(run, doc):
    doc["level2"] = {"O2": {"p10": 2.0, "p90": 1.0, "tornado": [
        {"input": "I-D4a", "low_effect": -0.1, "high_effect": 0.2},
        {"input": "I-D4b", "low_effect": -1.0, "high_effect": 0.5},
    ]}}
    f = hits(run(doc, "fixture"), "V6", "error")
    assert len(f) == 2


# ── V7, V9, V11: errors in final mode, warnings in a provisional file ────────

def drop_cell(doc):
    doc["outputs"]["O2"]["cells"].pop(0)


def drop_output(doc):
    del doc["outputs"]["O2"]


def stale_inputs_hash(doc):
    doc["run"]["inputs_sha256"] = "0" * 64


def drop_year(doc):
    doc["outputs"]["OP6"]["cells"] = [c for c in doc["outputs"]["OP6"]["cells"] if c["by"]["year"] != "25"]


@pytest.mark.parametrize("rule,mutate", [
    ("V7", drop_cell), ("V7", drop_output), ("V9", stale_inputs_hash), ("V11", drop_year),
])
def test_strict_rules_by_mode(run, doc, rule, mutate):
    mutate(doc)
    assert hits(run(doc, "default"), rule, "warning") and not hits(run(doc, "default"), rule, "error")
    assert hits(run(doc, "final"), rule, "error")
    doc["run"]["status"] = "final"
    assert hits(run(doc, "default"), rule, "error")


def test_v7_names_the_missing_cell(run, doc):
    drop_cell(doc)
    msg = hits(run(doc), "V7")[0].message
    assert "1 cell(s) missing" in msg and "S_" in msg


def test_v7_a_once_output_needs_no_schedule_product(run, doc):
    assert all("schedule" not in c for c in doc["outputs"]["OH1c"]["cells"])
    assert not hits(run(doc, "fixture"), "V7")


def test_v9_unreadable_inputs_file(run, doc, tmp_path):
    f = run(doc, "final", tmp_path / "missing.json")
    assert hits(f, "V9", "error") and "cannot read" in hits(f, "V9")[0].message


# ── V8 ───────────────────────────────────────────────────────────────────────

@pytest.mark.parametrize("field,value", [
    ("manifest_version", "other"), ("manifest_sha256", "0" * 64),
])
def test_v8_stale_manifest_is_error_but_a_stale_fixture_only_warns(run, doc, field, value):
    doc["run"][field] = value
    assert hits(run(doc, "default"), "V8", "error")
    assert hits(run(doc, "fixture"), "V8", "warning") and not hits(run(doc, "fixture"), "V8", "error")


@pytest.mark.parametrize("field,value", [
    ("country_pack", "FR"), ("status", "draft"), ("run_date", "17/11/2026"), ("paths", -1), ("base_year", "2025"),
])
def test_v8_run_field_errors(run, doc, field, value):
    doc["run"][field] = value
    assert hits(run(doc, "fixture"), "V8", "error")


def test_v8_missing_run_field_and_missing_run(run, doc):
    del doc["run"]["model_version"]
    assert hits(run(doc, "fixture"), "V8", "error")
    del doc["run"]
    assert hits(run(doc, "fixture"), "V8", "error")


def test_v8_fixture_flag(run, doc):
    doc["run"]["fixture"] = False
    assert hits(run(doc, "fixture"), "V8", "error")


# ── V10 ──────────────────────────────────────────────────────────────────────

def test_v10_series_rules(run, doc):
    c = cell(doc, "OP6", horizon="single", schedule="S_central", by={"year": "10"})
    series = c["series"]
    assert not hits(run(doc, "fixture"), "V10")
    c["series"] = series[1:]                      # starts at t = 2
    assert hits(run(doc, "fixture"), "V10", "error")
    c["series"] = [series[0], series[2], series[1]] + series[3:]   # t not increasing
    assert hits(run(doc, "fixture"), "V10", "error")
    c["series"] = series[:5]                      # year 10 not reached
    assert any("year" in x.message for x in hits(run(doc, "fixture"), "V10", "error"))
    c["series"] = []
    assert hits(run(doc, "fixture"), "V10", "error")


def test_v10_missing_series_is_strict(run, doc):
    cell(doc, "OP6").pop("series")
    assert hits(run(doc, "default"), "V10", "warning")
    assert hits(run(doc, "final"), "V10", "error")


def test_v10_series_points_are_checked_as_numbers(run, doc):
    cell(doc, "OP6")["series"][3]["mean"] = "x"
    assert hits(run(doc, "fixture"), "V5", "error")


# ── V12 ──────────────────────────────────────────────────────────────────────

def test_v12_unknown_fields_warn_only(run, doc):
    doc["extra"] = 1
    doc["run"]["note"] = "x"
    doc["outputs"]["O2"]["note"] = "x"
    cell(doc, "O2")["diagnostic"] = 1
    cell(doc, "O3")["series"] = [{"t": 1, "p10": 1.0, "mean": 2.0, "p90": 3.0}]
    f = run(doc, "fixture")
    assert len(hits(f, "V12", "warning")) == 5 and not errors(f)


# ── line_horizons and the added run fields (brief 058c) ──────────────────────

def m15b(doc):
    return [c for c in doc["outputs"]["OW3"]["cells"] if c.get("line") == "M15b"]


def finalise(doc):
    """The fixture as a complete final model file (fixture flag removed, status final)."""
    doc["run"]["status"] = "final"
    doc["run"].pop("fixture", None)
    return doc


def test_m15b_is_reported_at_transition_only_in_the_fixture(doc):
    assert {c["horizon"] for c in m15b(doc)} == {"transition"}
    assert {c["horizon"] for c in doc["outputs"]["OW3"]["cells"] if c.get("line") == "M15a"} == \
        {"transition", "short", "long"}


def test_v7_complete_final_file_passes(run, doc):
    f = run(finalise(doc), "default")
    assert hits(f, "V7") == []


def test_v7_cell_outside_line_horizons_fails_in_every_mode(run, doc):
    extra = dict(m15b(doc)[0], horizon="short")
    doc["outputs"]["OW3"]["cells"].append(extra)
    for mode in ("fixture", "default", "final"):
        assert hits(run(doc, mode), "V7", "error"), mode


def test_v7_missing_transition_cell_fails_when_final_only(run, doc):
    cells = doc["outputs"]["OW3"]["cells"]
    cells.remove(m15b(doc)[0])
    assert not hits(run(doc, "fixture"), "V7", "error")
    assert not hits(run(doc, "default"), "V7", "error")   # provisional status: warning
    assert hits(run(finalise(doc), "default"), "V7", "error")


@pytest.mark.parametrize("name", ["pack_sha256", "pack_country", "levers_sha256"])
def test_v8_added_run_fields(run, doc, name):
    del doc["run"][name]
    assert hits(run(doc, "default"), "V8", "warning")      # provisional
    assert not hits(run(doc, "default"), "V8", "error")
    assert hits(run(finalise(doc), "default"), "V8", "error")
    assert not hits(run(doc, "default"), "V12")


def test_v8_pack_country_must_equal_country_pack(run, doc):
    doc["run"]["pack_country"] = "XXX"
    assert hits(run(doc, "default"), "V8", "error")


def test_added_run_fields_are_known_fields_and_absent_list_changes_nothing(vo, manifest, doc):
    assert hits(vo.validate(doc, manifest, MANIFEST, INPUTS_JSON, "fixture"), "V12") == []
    m = dict(manifest)
    m.pop("run_fields_added")
    for k in ("pack_sha256", "pack_country", "levers_sha256"):
        del doc["run"][k]
    assert vo.validate(doc, m, MANIFEST, INPUTS_JSON, "fixture") == []


# ── arms and withheld entries (brief 122c) ───────────────────────────────────

LEGACY_ONLY = ("OW3", "OM1")                                          # 126c: every id has returned to the household arm, so the manifest restricts none; V7 is tested on a manifest that restricts these two


@pytest.fixture()
def held(manifest):
    """The manifest with `arms: [legacy]` put back on OW3 and OM1: the mechanism the validator keeps for an id an arm cannot produce."""
    return held_of(manifest)


@pytest.fixture()
def run_held(vo, held):
    return lambda doc, mode="default", inputs_path=INPUTS_JSON: vo.validate(doc, held, MANIFEST, inputs_path, mode)


def household(doc, arm="household"):
    """The fixture as a final household-arm file: the two legacy-only ids withheld (summary, no cells, the label), run.arm set."""
    finalise(doc)["run"]["arm"] = arm
    for oid in LEGACY_ONLY:
        doc["outputs"][oid] = {"summary": doc["outputs"][oid]["summary"], "cells": [], "withheld": "legacy_only"}
    return doc


def test_the_manifest_restricts_no_id_to_the_legacy_arm_since_126c(vo, manifest):
    assert {i for i, e in vo.load_entries(manifest).items() if e.arms or e.arms_by} == set()
    assert {i for i, e in vo.load_entries(held_of(manifest)).items() if e.arms} == set(LEGACY_ONLY)


def held_of(manifest):
    m = copy.deepcopy(manifest)
    for e in m["outputs"]:
        if e["id"] in LEGACY_ONLY:
            e["arms"] = ["legacy"]
    return m


@pytest.mark.parametrize("arm", ["household", {"arm": "household", "central": False}])
def test_a_household_file_with_every_id_present_passes_final(run, doc, arm):
    d = finalise(doc)
    d["run"]["arm"] = arm
    f = run(d, "final")
    assert errors(f) == [] and hits(f, "V12") == [] and not hits(f, "V7")


@pytest.mark.parametrize("arm", ["household", {"arm": "household", "central": False}])
def test_a_household_file_with_the_restricted_ids_withheld_passes_final(run_held, doc, arm):
    f = run_held(household(doc, arm), "final")
    assert errors(f) == [] and hits(f, "V12") == []


@pytest.mark.parametrize("arm", ["legacy", {"arm": "legacy"}, None])
def test_the_same_file_under_a_legacy_or_missing_arm_fails_v7(run_held, doc, arm):
    d = household(doc)
    d["run"].pop("arm") if arm is None else d["run"].update(arm=arm)
    f = run_held(d, "final")
    assert {x.where for x in hits(f, "V7", "error")} == {*LEGACY_ONLY}


def test_a_value_under_a_withheld_id_fails_v7_under_the_household_arm(run_held, doc):
    run = run_held
    d = household(doc)
    d["outputs"]["OW3"] = {"summary": d["outputs"]["OW3"]["summary"], "cells": [dict(horizon="single", p10=1.0, mean=2.0, p90=3.0)], "withheld": "legacy_only"}
    assert [x.where for x in hits(run(d, "final"), "V7", "error")] == ["OW3"]
    d["outputs"]["OM1"].pop("withheld")                                    # a household file may not hold an id the arm cannot produce without the label
    assert [x.where for x in hits(run(d, "final"), "V7", "error")] == ["OW3", "OM1"]


def test_the_tornado_m3_head_is_a_household_value_since_126c(run_held, doc):
    run, d = run_held, household(doc)
    assert any(c["by"]["headline"] == "M3" for c in d["outputs"]["OT1"]["cells"]) and errors(run(d, "final")) == []


def test_withheld_is_refused_on_an_id_the_arm_produces_and_a_wrong_label_is_refused(run_held, doc):
    run, d = run_held, household(doc)
    d["outputs"]["O2"] = {"summary": d["outputs"]["O2"]["summary"], "cells": [], "withheld": "legacy_only"}
    d["outputs"]["OM1"]["withheld"] = "other"
    assert [x.where for x in hits(run(d, "final"), "V7", "error")] == ["O2", "OM1"]


def test_v8_run_arm_must_name_an_arm(run, doc):
    doc["run"]["arm"] = "hybrid"
    assert [x.where for x in hits(run(doc, "fixture"), "V8", "error")] == ["run.arm"]


def test_a_stated_marker_is_accepted_only_for_its_own_output(run, doc, vo):
    c = cell(doc, "OF1") if "OF1" in doc["outputs"] else None
    assert c is not None
    stat = next(k for k in ("mean", "point") if k in c)
    c[stat] = "none_passes_75"
    assert not [f for f in hits(run(doc), "V5", "error") if "OF1" in f.where and stat in f.message]
    other = next(o for o in doc["outputs"] if o != "OF1" and doc["outputs"][o]["cells"] and stat in doc["outputs"][o]["cells"][0])
    doc["outputs"][other]["cells"][0][stat] = "none_passes_75"
    assert [f for f in hits(run(doc), "V5", "error") if other in f.where]


# ── run.switches and needs_switch (215c) ─────────────────────────────────────

SWITCH_IDS = {"OP8": "replacement", "OP9": "waterfall", "OP10": "waterfall", "OP11": "replacement", "OP12": "replacement", "OP13": "waterfall"}
SWITCH_SETS = [None, {}, {"waterfall": False, "replacement": False}, {"waterfall": True}, {"replacement": True},
               {"waterfall": True, "replacement": True, "wealth_link": True}]


def switched(doc, switches, present):
    """The fixture as a final file with run.switches as given (None: no field), holding the switch ids or not."""
    finalise(doc)["run"].pop("switches")
    if switches is not None:
        doc["run"]["switches"] = switches
    if not present:
        for oid in SWITCH_IDS:
            del doc["outputs"][oid]
    return doc


def test_the_manifest_marks_exactly_the_switch_ids(vo, manifest):
    assert {i: e.needs_switch for i, e in vo.load_entries(manifest).items() if e.needs_switch} == SWITCH_IDS
    assert set(SWITCH_IDS.values()) <= set(vo.SWITCHES) and "switches" in manifest["run_fields_added"]


@pytest.mark.parametrize("switches", SWITCH_SETS)
def test_a_final_file_needs_a_switch_id_only_when_its_switch_is_on(run, doc, switches):
    f = run(switched(doc, switches, present=False), "final")
    on = {i for i, s in SWITCH_IDS.items() if (switches or {}).get(s)}
    assert {x.where for x in errors(f)} == on and {x.rule for x in errors(f)} <= {"V7"}
    assert hits(f, "V12") == []


@pytest.mark.parametrize("switches", SWITCH_SETS)
def test_a_switch_id_present_with_its_switch_off_is_a_v12_warning(run, doc, switches):
    f = run(switched(doc, switches, present=True), "final")
    off = {i for i, s in SWITCH_IDS.items() if not (switches or {}).get(s)}
    assert errors(f) == [] and {x.where for x in hits(f, "V12", "warning")} == off


def test_a_switch_id_with_a_missing_cell_fails_only_when_on_and_bad_values_fail_either_way(run, doc):
    doc["outputs"]["OP12"]["cells"].pop()
    assert [x.where for x in hits(run(switched(copy.deepcopy(doc), {"replacement": True}, True), "final"), "V7", "error")] == ["OP12"]
    off = switched(doc, None, True)
    assert not hits(run(off, "final"), "V7")
    off["outputs"]["OP12"]["cells"][0]["point"] = "x"
    assert [x for x in hits(run(off, "final"), "V5", "error") if "OP12" in x.where]


@pytest.mark.parametrize("bad", [True, ["waterfall"], {"waterfal": True}, {"waterfall": 1}, {"waterfall": "false"}])
def test_v8_run_switches_must_map_known_names_to_booleans(run, doc, bad):
    assert [x.where for x in hits(run(switched(doc, bad, True), "final"), "V8", "error")] == ["run.switches"]


@pytest.mark.parametrize("oid", ["OP8", "OP9"])
def test_the_never_reached_marker_is_accepted_for_the_year_ids(run, doc, oid):
    c = doc["outputs"][oid]["cells"][0]
    c.update(point="not_reached", lo="not_reached", hi="not_reached")
    assert not [x for x in errors(run(doc, "fixture")) if oid in x.where]
    doc["outputs"]["OP12"]["cells"][0]["point"] = "not_reached"
    assert [x for x in hits(run(doc, "fixture"), "V5", "error") if "OP12" in x.where]
