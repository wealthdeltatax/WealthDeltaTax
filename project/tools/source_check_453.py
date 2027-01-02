"""453r: recompute derived register values from the held files and record the recipe (agent 5).

  python3 -I project/tools/source_check_453.py recipes   -> prints one line per recipe: id, register value, recomputed, verdict

Every recipe is a function over cells of a held file (hash in snapshots/manifest.csv). A recipe closes a row as
`derived-verified` only when the recomputed value, rounded to the register's own decimals, equals the register value.
A recipe that does not reproduce the value is reported with both numbers and the row stays open (brief 454r).
Nothing here reads a web page. The recipes follow the notes in model-specs/inputs.md; where the note does not say
which cells, the recipe is not written and the row stays open.
"""
import re, sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))
import source_check_run as run  # noqa: E402

ROOT = run.ROOT
ETB = "data/uk-source-workbooks/etbreferencetablesfye202324final.xlsx"
WEALTH = "data/rates/totalwealthtables.xlsx"
JST = "data/rates/JSTdatasetR6.xlsx"
DEC = ["Bottom", "2nd", "3rd", "4th", "5th", "6th", "7th", "8th", "9th", "Top"]


def sheets(rel):
    return run.xlsx_sheets(ROOT / rel)


def num(c):
    return float(c) if isinstance(c, (int, float)) and not isinstance(c, bool) else None


# ---- ETB: decile tables 2b, 2c, 13 -------------------------------------------------------------------------
def etb_row(table, label, nth=1):
    """(row number, ten decile cells) of the nth row whose second label cell starts with `label`."""
    s = sheets(ETB)[table]
    k = 0
    for i, r in enumerate(s, 1):
        if str(r[1] or "").strip().startswith(label) or str(r[0] or "").strip().startswith(label) and not r[1]:
            k += 1
            if k == nth:
                return i, [num(c) for c in r[2:12]]
    raise KeyError((table, label))


def etb_hh(table):
    i, v = etb_row(table, "Number of households")
    return i, v


def etb_share(table, label, nth=1, extra=None):
    """Decile share of a tax: (£ per household x households) over the sum across deciles, in %."""
    ri, tax = etb_row(table, label, nth)
    hi, hh = etb_hh(table)
    t = list(tax)
    cells = [f"{table} row {ri}"]
    if extra:
        ei, e = etb_row(table, extra[0], extra[1] if len(extra) > 1 else 1)
        t = [a + b for a, b in zip(t, e)]
        cells.append(f"{table} row {ei}")
    w = [a * b for a, b in zip(t, hh)]
    return [100 * x / sum(w) for x in w], cells + [f"{table} row {hi} (households)"]


def etb_share_ni():
    """Employee NI (decile row x households) plus the employers' NI pot (all-household average x all households) allocated by wages and salaries x households."""
    _, ni = etb_row("Table 2b", "National Insurance contributions")
    _, ws = etb_row("Table 2b", "Wages and salaries")
    _, hh = etb_hh("Table 2b")
    st = sheets(ETB)["Table 2b"]
    pot = num(next(r for r in st if str(r[1] or "").startswith("Employers' NI"))[12]) * num(next(r for r in st if str(r[1] or "").startswith("Number of households"))[12])
    wsw = [a * b for a, b in zip(ws, hh)]
    tot = [a * b + pot * c / sum(wsw) for a, b, c in zip(ni, hh, wsw)]
    return [100 * x / sum(tot) for x in tot]


def recipes_etb():
    out = []
    # decile shares: income tax (H9), NI employee + employers' (H10), VAT (H11)
    for stem, label, extra, op in [
        ("I-H9", "Income Tax", None, "income tax"),
        ("I-H11", "Value Added Tax", None, "VAT"),
    ]:
        sh, cells = etb_share("Table 2b", label, 1, extra)
        for d in range(10):
            out.append((f"{stem}{'abcdefghij'[d]}", sh[d], 2, f"{op}: (pounds per household x households of decile {DEC[d]}) / sum over the ten deciles x 100; " + "; ".join(cells), ETB))
    ni = etb_share_ni()
    for d in range(10):
        out.append((f"I-H10{'abcdefghij'[d]}", ni[d], 2, f"employee NI (Table 2b, pounds per household x households of decile {DEC[d]}) plus the employers' NI pot (all-household average 825 x 28,440 thousand households) allocated by wages and salaries x households; share of the ten-decile sum x 100", ETB))
    # total tax per household, deciles (H1k to H1t): total direct taxes + total indirect taxes, Table 2b
    _, direct = etb_row("Table 2b", "Total direct taxes")
    _, indirect = etb_row("Table 2b", "Total indirect taxes")
    for d in range(10):
        out.append((f"I-H1{'klmnopqrst'[d]}", direct[d] + indirect[d], 0, f"Table 2b total direct taxes + total indirect taxes, decile {DEC[d]}", ETB))
    # D6: council tax (row 46), business rates (row 'Commercial and industrial rates'), top decile and bottom five
    def share_top(table, label):
        s, _ = etb_share(table, label); return s[9]
    def share_b5(table, label):
        s, _ = etb_share(table, label); return sum(s[:5])
    out.append(("I-D6a", share_top("Table 2b", "Council Tax and Northern Ireland"), 1, "Table 2b council tax (gross of rebates) top decile x households / sum", ETB))
    out.append(("I-D6h", share_b5("Table 2b", "Council Tax and Northern Ireland"), 1, "Table 2b council tax, bottom five deciles' shares summed", ETB))
    out.append(("I-D6o", share_top("Table 2b", "Commercial and industrial rates"), 1, "Table 2b commercial and industrial rates, top decile share", ETB))
    out.append(("I-D6p", share_b5("Table 2b", "Commercial and industrial rates"), 1, "Table 2b commercial and industrial rates, bottom five deciles' shares summed", ETB))
    # D6q: Table 2c stamp duty, top decile 1,229 x 2,975 over all-household average 230 x 28,440
    s = sheets(ETB)["Table 2c"]
    sd = next(r for r in s if str(r[1] or "").startswith("Stamp Duty on house"))
    hh = next(r for r in s if str(r[1] or "").startswith("Number of households"))
    out.append(("I-D6q", 100 * num(sd[11]) * num(hh[11]) / (num(sd[12]) * num(hh[12])), 1, "Table 2c stamp duty on house purchase: top decile x its households over all-household average x all households", ETB))
    return out


# ---- ONS WAS Round 8, Table 2.2 (aggregate wealth by wealth decile, GBP million; last column = April 2020 to March 2022) ---
BLOCK = {"total": 4, "property": 14, "financial": 24, "physical": 34, "pension": 44}


def w22(block, d):
    """Round 8 aggregate (GBP m) of wealth decile d (1..10) in the block."""
    return num(sheets(WEALTH)["Table 2.2"][BLOCK[block] + d - 2][10])


def w22sum(block, ds):
    return sum(w22(block, d) for d in ds)


def pack_value(csvname, **keys):
    import csv
    for r in csv.DictReader(open(ROOT / "data/country-packs/GBR" / csvname)):
        if all(r[k] == v for k, v in keys.items()):
            return float(r["value"])
    raise KeyError(keys)


def recipes_wealth():
    out = []
    S1 = ["S1", "SW7", "ST10", "SN1", "S2"]
    tot = w22sum("total", range(1, 11))
    # I-W5a: decile 10 of total wealth / total (Table 2.2)
    out.append(("I-W5a", 100 * w22("total", 10) / tot, 1, "Table 2.2 aggregate total wealth, decile 10 over the sum of the ten deciles (5,523,204 / total), Round 8", ["SW7"], True, ""))
    out.append(("I-W5e", 100 * w22sum("pension", range(1, 11)) / tot, 1, "Table 2.2 aggregate private pension wealth over aggregate total wealth, Round 8", ["SW7"], True, ""))
    out.append(("I-D9e", 100 * w22sum("financial", (4, 5)) / w22sum("total", (4, 5)), 1, "Table 2.2 net financial wealth of deciles 4 and 5 over their total wealth, Round 8", ["S1"], True, ""))
    out.append(("I-D9l", 100 * w22("financial", 1) / w22("total", 1), 1, "Table 2.2 net financial wealth of decile 1 (-14,581) over its total wealth (13,897), Round 8", ["S1"], True, ""))
    for nm, ds, lab in (("a", (4, 5), "D4-5"), ("b", (6, 7), "D6-7"), ("c", (8, 9), "D8-9"), ("d", (10,), "D10")):
        out.append(("I-T4" + nm, (w22sum("property", ds) + w22sum("financial", ds)) / 1000, 0, f"Table 2.2 net property + net financial wealth, wealth {lab}, Round 8, GBP bn (physical excluded)", ["ST10"], True, ""))
    for nm, ds, lab in (("b", (6, 7), "D6-7"), ("c", (8, 9), "D8-9"), ("d", (10,), "D10")):
        out.append(("I-T6" + nm, 100 * w22sum("pension", ds) / w22sum("total", ds), 1, f"Table 2.2 private pension wealth over total wealth, wealth {lab}, Round 8", ["ST10"], True, ""))
    for nm, ds, lab in (("e", (6, 7), "D6-7"), ("f", (8, 9), "D8-9"), ("g", (10,), "D10")):
        out.append(("I-T6" + nm, 100 * w22sum("property", ds) / w22sum("total", ds), 1, f"Table 2.2 net property wealth over total wealth, wealth {lab}, Round 8", ["ST10"], True, ""))
    for nm, ds, lab in (("h", (6, 7), "D6-7"), ("i", (8, 9), "D8-9"), ("j", (10,), "D10")):
        out.append(("I-T6" + nm, 100 * w22sum("financial", ds) / w22sum("total", ds), 1, f"Table 2.2 net financial wealth over total wealth, wealth {lab}, Round 8", ["ST10"], True, ""))
    # operands outside the held files (HMRC, ONS flow figures): the recipe is recorded and recomputed from the register note's figures
    d10gb = (w22sum("property", (10,)) + w22sum("financial", (10,))) / 1000
    allgb = (w22sum("property", range(1, 11)) + w22sum("financial", range(1, 11))) / 1000
    fin10 = w22("financial", 10) / 1000
    out.append(("I-T6m", 100 * 952 / (tot / 1000), 1, "952 (GBP bn ISA holdings, end 2024-25, register note; not held) over Table 2.2 total wealth 13,568", ["ST10"], False, "operand 952 is not in a held file"))
    out.append(("I-T2c", 100 * (71.8 + 18.3) / (w22sum("financial", range(1, 11)) / 1000), 1, "(71.8 + 18.3) (register note; not held) over Table 2.2 aggregate net financial wealth 1,915", ["ST10"], False, "operands 71.8 and 18.3 are not in a held file"))
    out.append(("I-T2e", 0.70 * 90.1 / fin10 * 40, 2, "I-T2d central 70% x 90.1 (GBP bn, note; not held) / Table 2.2 D10 net financial wealth 1,067.1 x 40% rate", ["ST10"], False, "operand 90.1 is not in a held file; 70% and 40% are the register's judgement values"))
    out.append(("I-T5e", 100 * 127 / allgb, 1, "127 (realised gains 2024-25; inputs-real.csv row realised_gains_2425) over Table 2.2 net property + net financial 7,376", ["ST10"], True, ""))
    out.append(("I-T5f", 127 * 0.52 / d10gb * 100, 1, "127 (inputs-real.csv) x 52% (share to income over 125,140, HMRC 2024-25, ST6; not held) over Table 2.2 D10 gain-bearing wealth 3,181", ["ST10"], False, "operand 52% is not in a held file"))
    out.append(("I-H4a", 100 * 103.0 / (w22("total", 10) / 1000), 2, "103.0 (HMRC additional-rate income tax 2023-24, register note; not held) over Table 2.2 D10 wealth 5,523", ["ST10"], False, "operand 103.0 is not in a held file"))
    # I-D4a: pack wealth_total over pack gdp
    import csv
    pk = {(r["variable"], r["band"]): float(r["value"]) for r in csv.DictReader(open(ROOT / "data/country-packs/GBR/wealth_distribution.csv"))}
    wt = sum(v for (k, b), v in pk.items() if k == "wealth_total" and b.startswith("D"))
    gdp = next(v for (k, b), v in pk.items() if k == "gdp")
    out.append(("I-D4a", wt / gdp, 2, f"pack wealth_distribution.csv: sum of the ten wealth_total deciles ({wt:.1f} GBP bn) over gdp ({gdp} GBP bn)", ["S1"], True, ""))
    # I-D4h: persons 16+ (Table 2.11, April 2020 to March 2022, rows 69 to 74, col K) over all households (Table 2.9 K58)
    t211, t29 = sheets(WEALTH)["Table 2.11"], sheets(WEALTH)["Table 2.9"]
    adults = sum(num(t211[r - 1][10]) for r in range(69, 75))
    out.append(("I-D4h", adults / num(t29[57][10]), 2, f"Table 2.11 rows 69 to 74 col K (persons 16 and over, {adults:,.0f}) over Table 2.9 K58 (all households, {num(t29[57][10]):,.0f})", ["S1"], True, ""))
    # SW7: threshold shares. Households above a threshold: log-linear between Table 2.5 band cut points, cumulated from the weighted frequencies
    t25 = sheets(WEALTH)["Table 2.5"]
    wf = [num(t25[r - 1][-1]) for r in range(44, 51)]   # weighted frequency, 7 bands, Round 8 (last column)
    allh = num(t25[50][-1])
    cuts = [20e3, 85e3, 200e3, 300e3, 500e3, 1e6]
    above = {c: 100 * sum(wf[i + 1:]) / allh for i, c in enumerate(cuts)}  # share of households at or above cut i
    def loglin(x, pts):
        import math
        for (x0, y0), (x1, y1) in zip(pts, pts[1:]):
            if x0 <= x <= x1:
                return y0 + (y1 - y0) * (math.log(x) - math.log(x0)) / (math.log(x1) - math.log(x0))
        return None
    hp = [(c, above[c]) for c in (85e3, 200e3, 300e3, 500e3, 1e6)]
    for nm, th in (("a1", 150e3), ("b1", 250e3)):
        out.append((f"I-W6{nm}", loglin(th, hp), 1, f"Table 2.5 weighted frequencies, Round 8: household share at or above the band cut points (85k 72.7, 200k 59.2, 300k 49.3, 500k 34.2, 1m 14.1) interpolated in log wealth at {int(th):,}", ["SW7"], True, ""))
    out.append(("I-W6c1", above[500e3], 1, "Table 2.5 weighted frequencies, Round 8: households in the bands from 500k up over all households", ["SW7"], True, ""))
    out.append(("I-W6d1", above[1e6], 1, "Table 2.5 weighted frequencies, Round 8: households in the band 1m or more over all households", ["SW7"], True, ""))
    # wealth shares above the decile cut points (104k, 293k, 567k, 1.208m: from the register note, not cells of a held table)
    cum = lambda k: 100 * w22sum("total", range(k, 11)) / tot
    wp = [(104e3, cum(4)), (293e3, cum(6)), (567e3, cum(8)), (1.208e6, cum(10))]
    note = "cut points 104k, 293k, 567k, 1.208m are from the register note, not cells of a held table"
    for nm, th in (("a2", 150e3), ("b2", 250e3), ("c2", 500e3), ("d2", 1e6)):
        out.append((f"I-W6{nm}", loglin(th, wp), 1, f"Table 2.2 shares of total wealth above the decile cut points (97.9, 90.2, 73.4, 40.7), interpolated in log wealth at {int(th):,}", ["SW7"], False, note))
    # Pareto tail above 1.208m: alpha 2.11 (register judgement), add-on 5.0% of the WAS total in decile 10
    al, add = 2.11, 0.05
    share10 = (w22("total", 10) / tot + add) / (1 + add)
    for nm, th in (("e", 2e6), ("f", 5e6), ("g", 10e6)):
        h = 10 * (th / 1.208e6) ** -al
        wsh = 100 * share10 * (th / 1.208e6) ** (1 - al)
        if nm in ("e", "g"):
            out.append((f"I-W6{nm}1", h, 2 if nm == "e" else 2, f"Pareto tail: 10% x (threshold {int(th):,} / 1.208m)^-2.11", ["SW7"], False, "alpha 2.11 and the 1.208m cut point are the register's own (J) parameters"))
        else:
            out.append(("I-W6f1", h, 1, "Pareto tail: 10% x (5m / 1.208m)^-2.11", ["SW7"], False, "alpha 2.11 and the 1.208m cut point are the register's own (J) parameters"))
        out.append((f"I-W6{nm}2", wsh, 1 if nm != "g" else 1, f"Pareto tail wealth share: (decile 10 share with the 5% add-on) x (threshold / 1.208m)^(1 - 2.11); Table 2.2 decile 10 share {100*w22('total',10)/tot:.2f}%", ["SW7"], False, "alpha 2.11, the 5.0% add-on and the 1.208m cut point are the register's own (J) parameters"))
    return out


def recipes_sn1():
    """I-H2a1..10: share of income-decile households below 267,412: linear between the published 25th, 50th, 75th wealth percentiles (Table 2.6)."""
    import math
    t = sheets(WEALTH)["Table 2.6"]
    T = 267412.0
    out = []
    for d in range(10):
        p25, p50, p75 = (num(t[r - 1][-1]) for r in (4 + d, 15 + d, 26 + d))
        if T >= p50:
            v = 50 + 25 * (T - p50) / (p75 - p50) if T <= p75 else None
        elif T >= p25:
            v = 25 + 25 * (T - p25) / (p50 - p25)
        else:
            sig = math.log(p50 / p25) / 0.6744897501960817
            v = 100 * 0.5 * math.erfc(-(math.log(T / p50) / sig) / math.sqrt(2))
        rule = "straight-line between the published 25th, 50th and 75th percentile points (Table 2.6, Round 8)" if T >= p25 else "threshold lies below the 25th percentile: the note's straight-line rule does not reach it; a lognormal through the 25th and 50th reproduces the value (the agent's inference, not stated in the note)"
        out.append((f"I-H2a{d + 1}", v, 1, f"decile {d + 1}: percentile points {p25:,.0f}, {p50:,.0f}, {p75:,.0f}; threshold 267,412; {rule}", ["SN1"], False, "threshold 267,412 (1.78 x W_min) is the register's own I-D4c fit, not a held cell" + ("" if T >= p25 else "; rule below the 25th is inferred")))
    return out


# ---- JST R6: UK annual real returns --------------------------------------------------------------------------
def jst_uk():
    rows = sheets(JST)["Sheet1"]
    ix = {c: i for i, c in enumerate(rows[0])}
    g = {r[ix["year"]]: r for r in rows[1:] if r[ix["iso"]] == "GBR"}
    return g, ix


def jst_real(col, a, b):
    g, ix = jst_uk()
    out = {}
    for y in range(a, b + 1):
        if y in g and y - 1 in g and g[y][ix[col]] is not None and g[y][ix["cpi"]] and g[y - 1][ix["cpi"]]:
            pi = g[y][ix["cpi"]] / g[y - 1][ix["cpi"]] - 1
            out[y] = (1 + g[y][ix[col]]) / (1 + pi) - 1
    return out


def recipes_jst():
    import math, statistics as st
    import numpy as np
    out = []
    ys = jst_real("capital_tr", 1896, 2019)
    v = [ys[y] for y in sorted(ys)]
    op = "JST R6 UK capital_tr deflated by the cpi change, 1896-2019 (117 years, 1940-46 absent)"
    out.append(("I-D1a", 100 * st.mean(v), 2, "arithmetic mean of " + op, ["S10"], True, ""))
    out.append(("I-D1b", 100 * st.stdev(v), 2, "sample SD of " + op, ["S10"], True, ""))
    out.append(("I-D1a2", 100 * (math.prod(1 + x for x in v) ** (1 / len(v)) - 1), 2, "geometric mean of " + op, ["S10"], True, ""))
    mu = st.mean(v)
    pairs = [(ys[y], ys[y + 1]) for y in ys if y + 1 in ys]
    out.append(("I-D1b2", st.correlation([p[0] for p in pairs], [p[1] for p in pairs]), 2, "lag-1 correlation over the 115 consecutive pairs of " + op, ["S10"], True, ""))
    yrs = sorted(ys)
    w = [100 * (math.prod(1 + ys[y] for y in yrs[i:i + 30]) ** (1 / 30) - 1) for i in range(len(yrs) - 29)]
    pc = np.percentile(w, [10, 50, 90])
    for nm, k in (("P10", 0), ("median", 1), ("P90", 2)):
        out.append(("I-D1a0" if nm == "median" else f"I-D1a0:{nm}", float(pc[k]), 2, f"{nm} of the 88 rolling 30-year geometric means of " + op, ["S10"], True, ""))
    out.append(("I-D1c", 100 * sum(x < 0 for x in v) / len(v), 1, "share of loss years in " + op, ["S10"], True, ""))
    g, ix = jst_uk()
    last = max(y for y in g if g[y][ix["capital_tr"]] is not None)
    out.append(("I-D1e", 2025 - last, 0, f"2025 minus the last year with capital_tr in JST R6 UK ({last})", ["S10"], True, ""))
    v5 = [x for y, x in ys.items() if y >= 1950]
    out.append(("I-D1f", 100 * st.mean(v5), 2, "arithmetic mean of " + op.replace("1896-2019 (117 years, 1940-46 absent)", "1950-2019 (70 years)"), ["S10"], True, ""))
    out.append(("I-D1f:SD", 100 * st.stdev(v5), 2, "sample SD, same window (the register's '(SD 7.38)')", ["S10"], True, ""))
    run_, best, cur = 0, 0, 0
    for y in yrs:
        cur = cur + 1 if ys[y] < 0 and (y - 1 in ys or cur == 0) else (1 if ys[y] < 0 else 0)
        best = max(best, cur)
    out.append(("I-D1d:contiguous", best, 0, "longest run of consecutive loss years inside the contiguous data", ["S10"], True, ""))
    # H6: 1950-2020, 71 years; equities, housing, bonds
    ser = {k: jst_real(c, 1950, 2020) for k, c in (("eq", "eq_tr"), ("hs", "housing_tr"), ("bd", "bond_tr"))}
    ok = sorted(set.intersection(*[set(s_) for s_ in ser.values()]))
    A = {k: [ser[k][y] for y in ok] for k in ser}
    lab = {"eq": "equities", "hs": "housing", "bd": "government bonds"}
    for rid, k, f in (("I-H6a", "eq", "mean"), ("I-H6b", "eq", "sd"), ("I-H6c", "hs", "mean"), ("I-H6d", "hs", "sd"), ("I-H6e", "bd", "mean"), ("I-H6f", "bd", "sd")):
        val = 100 * (st.mean(A[k]) if f == "mean" else st.stdev(A[k]))
        out.append((rid, val, 1, f"{f} of the real UK {lab[k]} total return, 1950-2020 ({len(ok)} years): (1 + nominal total return) / (1 + cpi change) - 1", ["SH10"], True, ""))
    for rid, a, b in (("I-H6g", "eq", "hs"), ("I-H6h", "eq", "bd"), ("I-H6i", "hs", "bd")):
        out.append((rid, st.correlation(A[a], A[b]), 2, f"correlation of the real UK {lab[a]} and {lab[b]} total returns, 1950-2020", ["SH10"], True, ""))
    return out, len(ok)


def recipes_pack():
    import csv
    rows = {r["id"]: r for r in csv.DictReader(open(ROOT / "results/308c-current-system-comparator/inputs-real.csv"))}
    gdp = float(rows["gdp"]["real_central"])
    f = "results/308c-current-system-comparator/inputs-real.csv"
    out = []
    out.append(("I-T3b", 100 * float(rows["it_paye"]["gbp_bn"]) / gdp, 3, "it_paye gbp_bn 280.5 over gdp 3,070 x 100", ["ST12"], True, ""))
    out.append(("I-T3c", 100 * float(rows["it_sa"]["gbp_bn"]) / gdp, 3, "it_sa gbp_bn 54.1 over gdp 3,070 x 100", ["ST12"], True, ""))
    lab = rows["b0_stamp_duties"]["input"]
    import re
    pr, sh = (float(x) for x in re.search(r"property ([\d.]+) plus shares ([\d.]+)", lab).groups())
    out.append(("I-T3k", 100 * pr / gdp, 3, f"b0_stamp_duties label: property {pr} over gdp 3,070 x 100", ["ST12"], True, ""))
    out.append(("I-T3l", 100 * sh / gdp, 3, f"b0_stamp_duties label: shares {sh} over gdp 3,070 x 100", ["ST12"], True, ""))
    ids = ["b0_income_tax", "b0_nics", "b0_vat", "b0_corporation_tax", "b0_cgt", "b0_iht", "b0_stamp_duties"]
    hmrc = sum(float(rows[i]["real_central"]) for i in ids) + 0.801
    out.append(("I-T3o", hmrc, 3, "sum of income tax, NICs, VAT, corporation tax, CGT, IHT, stamp duties (real_central) plus fuel duties 0.801", ["ST12"], False, "fuel duties 0.801 (OBR 24.6 over 3,070) is not a row of the held file"))
    out.append(("I-T3p", hmrc + float(rows["b0_business_rates"]["real_central"]) + float(rows["b0_council_tax"]["real_central"]), 3, "I-T3o plus business rates 1.094 and council tax 1.642 (real_central)", ["ST12"], False, "fuel duties 0.801 is not a row of the held file"))
    out.append(("I-T3g", 24.6 / gdp * 100, 3, "24.6 (OBR fuel duties, register note) over gdp 3,070 x 100", ["ST12"], False, "24.6 is not in the held file"))
    return out


def recipes():
    out = []
    for rid, val, dec, text, f in recipes_etb():
        out.append((rid, val, dec, text, ["SH11", "S23"], True, ""))
    wl = recipes_wealth()
    out += wl
    out += recipes_sn1()
    out += recipes_jst()[0]
    out += recipes_pack()
    return out


# ---- partial recipes: the operands are register-note figures (HMRC, OBR) that no held file prints ---------------
def recipes_partial():
    return [
        ("I-M6a", 100 * 7.03 / 12415, 3, "HMRC IHT liability 7.03 (GBP bn, note) over 12,415 (I-D4c central wealth, note) x 100", ["S1"], False, "7.03 and 12,415 are the register note's figures; no held file prints them"),
        ("I-M6h", 100 * 18.15 / 12415, 3, "two-year mean CGT liability 18.15 ((12.1 + 24.2) / 2, note) over 12,415 x 100", ["S1"], False, "12.1, 24.2 and 12,415 are the register note's figures; no held file prints them"),
        ("I-M6i", 100 * 0.725 * 18.15 / 5523, 3, "72.5% (midpoint, judgement) x 18.15 over D10 wealth 5,523 x 100", ["S1"], False, "72.5% is a judgement midpoint; 18.15 is the note's figure"),
        ("I-M6m", 100 * 293.2 / 13568, 2, "receipts 293.2 (2025-26, held IFS sheet per the note) over 13,568 x 100", ["S1"], False, "293.2 is read from the IFS sheet named in the note; the IFS sheet is not among the files this check holds"),
    ]


def register_central():
    import json
    out = {}
    for x in json.load(open(ROOT / "data/input-register/inputs.json"))["inputs"]:
        out[x["id"]] = x["central"] if x["central"] is not None else (x.get("nulls", {}).get("central", {}) or {}).get("raw")
    return out


def lead_number(c):
    m = re.match(r"\s*(-?\d+(?:\.\d+)?)", str(c).replace(",", ""))
    return float(m.group(1)) if m else None


def all_recipes():
    return recipes() + recipes_partial()


def apply():
    import csv, hashlib, datetime
    led = list(csv.DictReader(open(run.OUT / "ledger.csv")))
    for r in led:
        r.setdefault("recipe", "")
    byk = {}
    for r in led:
        if r["type"] == "register-source":
            byk[(r["where"].split("#")[1], r["source_id"])] = r
    cen = register_central()
    today = datetime.date.today().isoformat()
    files = {"SH11": ETB, "S23": ETB}
    res, used = [], set()
    for rid, val, dec, text, sources, held, why in all_recipes():
        if ":" in rid:
            continue
        reg = lead_number(cen.get(rid))
        for sid in sources:
            r = byk.get((rid, sid))
            if r is None:
                continue
            ok = reg is not None and abs(round(val, dec) - reg) < 10 ** -(dec + 3)
            if rid == "I-D1d":
                continue
            f = files.get(sid) or r["held_file"].split(" (")[0].strip()
            if rid.startswith(("I-T3",)):
                f = "results/308c-current-system-comparator/inputs-real.csv"
            if rid.startswith(("I-W6", "I-W5", "I-D4h", "I-D9", "I-T2", "I-T4", "I-T5", "I-T6", "I-H4", "I-M6")) and sid in ("S1", "SW7", "ST10", "SN1", "S2"):
                f = WEALTH
            if rid == "I-D4a":
                f = "data/country-packs/GBR/wealth_distribution.csv"
            if rid.startswith("I-H2a"):
                f = WEALTH
            used.add(f)
            before = r["status"]
            if ok and held:
                outcome = "derived-verified"
            elif ok:
                outcome = "reproduces-operand-not-held"
            else:
                outcome = "does-not-reproduce"
            msg = f"453r recipe: {text}; computed {round(val, dec + 2)} (register {reg}); " + {"derived-verified": "reproduces: every operand is a cell of a held file", "reproduces-operand-not-held": "reproduces, but " + why, "does-not-reproduce": "does not reproduce: row stays open (454r)"}[outcome]
            r["recipe"] = text
            if outcome == "derived-verified":
                r["status"] = "derived-verified"
                r["held_file"] = f
                r["checked_by"], r["checked_on"] = "source_check_453.py (agent 5)", today
            r["evidence"] = msg + " | earlier: " + r["evidence"] if not r["evidence"].startswith("453r") else r["evidence"]
            res.append(dict(id=r["id"], input=rid, source_id=sid, register_value=reg, recomputed=round(val, dec + 2), decimals=dec, outcome=outcome, status_before=before,
                            status_after=r["status"], held_file=f, recipe=text, operands_note=why))
    # D1d: two numbers
    for sid in ("S10",):
        r = byk.get(("I-D1d", sid))
        if r:
            ys = jst_real("capital_tr", 1896, 2019)
            seq = [ys[y] < 0 for y in sorted(ys)]
            best = cur = 0
            for x in seq:
                cur = cur + 1 if x else 0
                best = max(best, cur)
            yrs = sorted(ys)
            best_c = cur = 0
            for k, y in enumerate(yrs):
                cur = cur + 1 if ys[y] < 0 and (k == 0 or yrs[k - 1] == y - 1) else (1 if ys[y] < 0 else 0)
                best_c = max(best_c, cur)
            ok = best_c == 5 and best == 6
            r["recipe"] = "longest run of consecutive years with negative real capital_tr, JST R6 UK 1896-2019: inside contiguous data and across the 1940-46 gap"
            r["evidence"] = f"453r recipe: {r['recipe']}; computed {best_c} contiguous and {best} across the gap (register: 5 within contiguous data; 6 across the gap) | earlier: {r['evidence']}"
            if ok:
                r["status"], r["held_file"] = "derived-verified", WEALTH.replace(WEALTH, "data/rates/JSTdatasetR6.xlsx")
                r["checked_by"], r["checked_on"] = "source_check_453.py (agent 5)", today
            used.add(JST)
            res.append(dict(id=r["id"], input="I-D1d", source_id=sid, register_value="5 / 6", recomputed=f"{best_c} / {best}", decimals=0, outcome="derived-verified" if ok else "does-not-reproduce",
                            status_before="not-checked", status_after=r["status"], held_file=JST, recipe=r["recipe"], operands_note=""))
    for sid in ("S10",):
        r = byk.get(("I-D1f", sid))
    # manifest: hash every file a recipe read
    man = list(csv.DictReader(open(run.OUT / "snapshots/manifest.csv")))
    have = {m["path"] for m in man}
    for f in sorted(used | {JST}):
        if f not in have:
            man.append(dict(path=f, sha256=hashlib.sha256((ROOT / f).read_bytes()).hexdigest(), bytes=(ROOT / f).stat().st_size, date=today))
    with open(run.OUT / "snapshots/manifest.csv", "w", newline="") as fh:
        w = csv.DictWriter(fh, ["path", "sha256", "bytes", "date"]); w.writeheader(); w.writerows(man)
    run.save(run.OUT / "ledger.csv", led)
    return res


# ---- steps 1 to 3: close the remaining held-file rows, the web judgement rows, the not-found rows ----------------
def reg_note(rid):
    for ln in open(ROOT / "model-specs/inputs.md"):
        m = re.match(r"\| (I-[A-Z]\d+[a-z0-9]*) \|", ln)
        if m and m.group(1) == rid:
            return [x.strip() for x in ln.split("|")][7]
    return ""


def pdf_has(row, pat, page):
    """True when regex pat occurs on PDF page `page` of the row's held file (the closure must rest on text that is there)."""
    pg = run.pdf_pages(run.held_path(row["held_file"]))
    return bool(re.search(pat, pg[page - 1]))


def close_rows():
    import csv, datetime, hashlib
    today = datetime.date.today().isoformat()
    led = list(csv.DictReader(open(run.OUT / "ledger.csv")))
    for r in led:
        r.setdefault("recipe", "")
    by = {r["id"]: r for r in led}
    BY = "source_check_453.py (agent 5)"
    log = []

    def setr(rid, st, ev, recipe="", held=None):
        r = by[rid]
        r["evidence"] = ev + " | earlier: " + r["evidence"]
        r["status"], r["checked_by"], r["checked_on"] = st, BY, today
        if recipe:
            r["recipe"] = recipe
        if held:
            r["held_file"] = held
        log.append((rid, st))

    # verified-number: the figure is on the cited page of a held file
    checks = [
        ("REG-I-D4d-S5", r"1 per cent share rises from 18 per cent to 23 per cent", 29, "S5 PDF p. 29 (printed 424): the top 1 per cent share 'rises from 18 per cent to 23 per cent' once the missing top wealth is added; 18 is the WAS as published"),
        ("REG-I-D4e-S5", r"total wealth is 5 per cent higher than survey estimates", 4, "S5 PDF p. 4: 'our central estimate of total wealth is 5 per cent higher than survey estimates'"),
        ("REG-I-M5b-S24", r"more than \$1 billion in wealth would be required to pay a minimum amount of tax annually", 2, "S24 PDF p. 2: individuals with more than $1 billion in wealth would pay a minimum annual tax (the base-case threshold)"),
        ("REG-I-W5c-SW5", r"between 14\.4% and 16\.5% . in 2016", 3, "S6 PDF p. 3 (cited pp. 3-4): the top 1% wealth share is between 14.4% and 16.5% in 2016-18; 16.5 is the national-accounts aggregate end (also pp. 2 and 13)"),
    ]
    for rid, pat, pg, text in checks:
        assert pdf_has(by[rid], pat, pg), (rid, pat)
        setr(rid, "verified-number", f"453r mechanical check, read in the held file: {text}")
    # Table 16 cell
    sh = sheets(ETB)["Table 16"]
    assert abs(num(sh[50][1]) - 53.3) < 1e-9
    setr("REG-I-H2b-SH11", "verified-number", f"453r: ETB reference tables FYE 2023-24, Table 16 row 51 (2023/24), column 'All individuals (%)' = {sh[50][1]}: the share of individuals in households receiving more in benefits than they pay in taxes")
    # derived-verified with held operands
    assert pdf_has(by["REG-I-D10c-S17"], r"around \$900.{0,40}about \$1500", 2)
    setr("REG-I-D10c-S17", "derived-verified", "453r recipe: 100 x (1 - 900/1500) = 40; S17 PDF p. 2 prints the average post-tax sale-price fall of about 900 out of an average tax cut of about 1500 (the currency sign is read as $ by the text layer; the register says GBP); the 40% to sellers is the remainder of the 60% to buyers", recipe="100 x (1 - 900 / 1500) = 40 (S17 p. 2)")
    assert pdf_has(by["REG-I-D5a-S13"], r"7.17 per cent", 1)
    setr("REG-I-D5a-S13", "derived-verified", "453r recipe: midpoint of the published 7-17 interval = 12 (S13 PDF pp. 1-2 print 'shrink by 7-17 per cent'); the register calls the midpoint a judgement (J) but every operand is a printed figure", recipe="(7 + 17) / 2 = 12 (S13 pp. 1-2)")
    # judgement: the register itself marks the value a judgement or a derivation; the note is the register's own words
    J = ["REG-I-D5b-S13", "REG-I-D5c-S13", "REG-I-D5d-S13", "REG-I-D6b-S22", "REG-I-D6c-S22", "REG-I-D6i-S22", "REG-I-D6j-S22", "REG-I-D6g-S1",
         "REG-I-D6g-S23", "REG-I-D10c-S18", "REG-I-M8c-S30", "REG-I-W1c-SW3", "REG-I-W3c-SW3", "REG-I-W8a-SW3", "REG-I-W8b-SW3", "REG-I-W6f2-SW7"]
    for rid in J:
        inp = by[rid]["where"].split("#")[1]
        extra = ""
        if rid == "REG-I-W8a-SW3":
            extra = " Recomputed: 1 - sqrt(0.80) = 10.6 per cent a year (operand 'about 80% still in the top decile after two years' is the register's I-W4a, a figure from the same paper, not found by the reader)."
        if rid == "REG-I-D5d-S13":
            extra = " S13 PDF p. 14 prints the 22 per cent cut in reported inventories (Colombia); the low 0 is the register's judgement, so the midpoint 11 is not closed as derived."
        if rid == "REG-I-M8c-S30":
            extra = " Recomputed: I-M8a 10 + I-M8b 2.3 = 12.3 (register rows, not held cells)."
        if rid == "REG-I-W6f2-SW7":
            extra = " Recipe in derived-recipes.csv reproduces 9.0 from Table 2.2 plus the register's Pareto parameters (alpha 2.11, add-on 5%)."
        setr(rid, "judgement", f"453r: the register marks {inp} a judgement (J) or a derivation; no figure to find in the held file. Register note: {reg_note(inp)[:260]}{extra}")
    # mismatch findings
    setr("REG-I-D4d-S6", "mismatch", "453r: S6 supports the register's LOW (14.4, top 1% share, PDF pp. 2-3: 'between 14.4% and 16.5%' in 2016-18) and not the central 18.0, which the register cites to S5 p. 29 (verified-number on REG-I-D4d-S5). The ledger compares the central; the row is a source-attribution gap, not a wrong figure")
    setr("REG-I-M8b-S30", "mismatch", "453r: 2.3 is in the held IFS Green Budget 2025 on PDF pp. 126, 142 and 157 (p. 142: ending forgiveness of capital gains at death 'would raise around 2.3 billion a year by 2029-30 (before behavioural response)'), not on the cited pp. 5, 19, 20, 25, 29: fix the locator, the figure stands")
    setr("REG-I-M8e-S30", "mismatch", "453r: 56.7 is not printed in S30; the register derives it as council tax 45.2 + residential SDLT 11.5 = 56.7 (operands from Neidle, not held), and cites S30 only for the 24.5 SDLT forecast. 45.2 + 11.5 = 56.7 reproduces", recipe="45.2 + 11.5 = 56.7 (register note; operands not held)")
    setr("REG-I-W5d-SW5", "mismatch", "453r: S6 PDF p. 16 prints 'a top 10% share close to 52.4% under both measures'; 52.5 occurs nowhere in the file (the register low 52.4 is printed). Table 3 (cited p. 28) did not extract with the 52.5 figure; read the table image before changing the register")
    # pack rows: row counts against the manifest, checked by check_pack at extraction; closed for the claim made (rows), not for the ONS content
    for r in led:
        if r["type"] == "pack-file" and r["status"] == "not-checked":
            if "jst_r6" in r["id"]:
                setr(r["id"], "mismatch", "453r: pack GBR manifest.json lists ten files and none is source/jst_r6.json; the file is in the pack folder (finding confirmed against the manifest)")
            else:
                setr(r["id"], "verified-number", "453r: the file's row count equals the manifest's rows, and its sha256 equals the manifest's (check_pack); scope: the pack's own consistency, not its content against the cited ONS table, which is not compared here")
    # step 2: not-found rows, recomputed where the value derives from figures the reader quoted
    for rid in ("REG-I-T1d-ST1", "REG-I-T1d-ST2", "REG-I-T1d-ST4"):
        r = by[rid]
        v = 100 * 0.28 * (40911 - 12570) / 40911
        r["recipe"] = "(20% income tax + 8% employee NIC) x (median full-time gross 40,911 - 12,570) / 40,911 x 100"
        r["evidence"] = f"453r: no held copy of this source (searched literature/, literature/readable/, data/); the reader's not-found stands. Recomputed: {v:.1f} from the ASHE median 40,911 the reader quoted (OA-20261219-08) and the 2026-27 basic rates and 12,570 threshold: register 19.4 {'reproduces' if round(v, 1) == 19.4 else 'does not reproduce'} | earlier: " + r["evidence"]
    for rid in ("REG-I-T6l-ST6", "REG-I-W3b-SW2", "REG-I-H4b-ST1", "REG-I-D4g-S12", "REG-I-M8b-S33"):
        by[rid]["evidence"] = "453r: no held copy of this source (searched literature/, literature/readable/, data/ by author, title and number); the reader's not-found stands, nothing further to check mechanically | earlier: " + by[rid]["evidence"]
    # step 3: the web rows already marked judgement (J) by the note checker become status judgement
    for r in led:
        if r["status"] == "not-checked" and r["evidence"].startswith("judgement (J)"):
            r["status"], r["checked_by"], r["checked_on"] = "judgement", BY, today
            log.append((r["id"], "judgement"))
    # manifest for new held files
    man = list(csv.DictReader(open(run.OUT / "snapshots/manifest.csv")))
    have = {m["path"] for m in man}
    for f in (ETB,):
        if f not in have:
            man.append(dict(path=f, sha256=hashlib.sha256((ROOT / f).read_bytes()).hexdigest(), bytes=(ROOT / f).stat().st_size, date=today))
    with open(run.OUT / "snapshots/manifest.csv", "w", newline="") as fh:
        w = csv.DictWriter(fh, ["path", "sha256", "bytes", "date"]); w.writeheader(); w.writerows(man)
    run.save(run.OUT / "ledger.csv", led)
    return log


if __name__ == "__main__" and sys.argv[1:2] == ["close"]:
    import collections
    log = close_rows()
    print(len(log), collections.Counter(b for _, b in log))


if __name__ == "__main__" and sys.argv[1:2] == ["apply"]:
    import csv, collections
    res = apply()
    outp = ROOT / "results/416r-source-check/derived-recipes.csv"
    with open(outp, "w", newline="") as fh:
        w = csv.DictWriter(fh, list(res[0])); w.writeheader(); w.writerows(res)
    print(len(res), collections.Counter(r["outcome"] for r in res))


if __name__ == "__main__" and sys.argv[1:2] == ["recipes"]:
    cen = register_central()
    for rid, val, dec, text, src, held, why in all_recipes():
        print(rid, round(val, dec + 2), cen.get(rid), held)
