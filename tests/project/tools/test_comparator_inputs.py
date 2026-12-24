"""378c S1: the real-series input table of the current-system comparator (results/308c-current-system-comparator/inputs-real.csv) is complete, adds up and agrees with the comparator's own pack-vintage inputs."""
import ast
import csv
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
D = ROOT / "results" / "308c-current-system-comparator"
ROWS = {r["id"]: r for r in csv.DictReader(open(D / "inputs-real.csv", encoding="utf-8"))}
NINE = ("iht", "stamp_duties", "cgt", "business_rates", "council_tax", "corporation_tax", "income_tax", "nics", "vat")


def run_constants():
    out = {}
    for n in ast.parse((D / "run.py").read_text(encoding="utf-8")).body:
        if isinstance(n, ast.Assign):
            names = [t.id for t in n.targets[0].elts] if isinstance(n.targets[0], ast.Tuple) else [t.id for t in n.targets if isinstance(t, ast.Name)]
            vals = n.value.elts if isinstance(n.targets[0], ast.Tuple) else [n.value]
            out.update({k: ast.literal_eval(v) for k, v in zip(names, vals) if k in ("B0", "EPS", "ETA", "WINDOW", "AGE", "ERO")})
    return out


def test_every_row_has_a_source_a_status_and_a_vintage_or_a_pack_ref():
    for i, r in ROWS.items():
        assert r["source"] and r["status"], i
        if r["status"].startswith("data"):
            assert r["vintage"], i


def test_pack_columns_equal_the_comparator_inputs():
    c = run_constants()
    for k in NINE:
        assert float(ROWS["b0_" + k]["pack_central"]) == c["B0"][k], k
    for k, v in c["EPS"].items():
        r = ROWS["eps_" + k]
        assert (float(r["pack_low"]), float(r["pack_central"]), float(r["pack_high"])) == v, k
    for key, name in (("window", "WINDOW"), ("ageing", "AGE"), ("erosion", "ERO")):
        r = ROWS[key]
        assert (float(r["pack_low"]), float(r["pack_central"]), float(r["pack_high"])) == tuple(c[name]), key
    assert float(ROWS["eta_wealth"]["pack_central"]) == c["ETA"]["income_tax"]


def test_real_shares_are_the_pounds_over_gdp_and_add_up():
    gdp = float(ROWS["gdp"]["gbp_bn"])
    for k in NINE:
        r = ROWS["b0_" + k]
        assert abs(float(r["real_central"]) - 100 * float(r["gbp_bn"]) / gdp) < 6e-4, k
    nine = sum(float(ROWS["b0_" + k]["gbp_bn"]) for k in NINE)
    six = sum(float(ROWS["b0_" + k]["gbp_bn"]) for k in NINE[:6])
    assert abs(nine - 950.4) < 1e-9 and abs(100 * nine / gdp - 30.958) < 5e-4 and abs(100 * six / gdp - 7.700) < 5e-4
    assert abs(sum(float(ROWS[i]["gbp_bn"]) for i in ("it_paye", "it_sa", "it_other")) - float(ROWS["b0_income_tax"]["gbp_bn"])) < 0.15   # OBR rounds each line to 0.1
    assert abs(sum(float(ROWS["b0_" + k]["pack_central"]) for k in NINE) - 31.46) < 1e-9


def test_derived_trend_and_anchor_are_the_series_values():
    ls = {y: float(ROWS["labour_share_" + y]["real_central"]) for y in ("2007", "2023", "2025")}
    assert abs(100 * (1 - (ls["2025"] / ls["2007"]) ** (10 / 18)) - float(ROWS["erosion"]["real_central"])) < 0.005
    assert abs(100 * (1 - (ls["2023"] / ls["2007"]) ** (10 / 16)) - float(ROWS["erosion"]["real_high"])) < 0.005
    assert abs((48.6 - 40.5) / 5 - float(ROWS["ageing"]["real_central"])) < 1e-9
