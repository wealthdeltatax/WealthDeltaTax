"""Output layer, final-run writer (334c): the files the presentation reads, under results/181c-final-run/<run>/. Pure arrays in, files out.

Takes plain numpy arrays (years x paths) per situation and metric from a driver (the driver, not this module, runs the model: R4, out/ imports no core and no runner),
takes P10, P50 and P90 across paths, and writes point.json, fan.csv, levers.csv, ribbons.csv and cube.csv. `read` loads the files back and
raises on a missing file, an empty file or a missing column: it is the contract of model-specs/lever-register.md ('The data contract') as code.
Conventions: every file carries run, brief and commit (CSV: the first three columns; point.json: `meta`); a final run pools at least three seeds and refuses a
non-finite number, a provisional one (the dry run) writes an empty cell; floats go out with 12 significant digits so the bytes are the same on every platform.
A per-path scalar (unpaid-refund severity, political failure) is handed over as its running value by year (peak to date, total to date, share unmet to date).
"""
from __future__ import annotations

import csv
import json
import re
from pathlib import Path

import numpy as np

META = ("run", "brief", "commit")
KINDS = ("environment", "policy", "effect", "judgement")
SITUATIONS = ("a", "b")
FAN_METRICS = ("six_share", "nine_share", "fund_pct_gdp", "payer_share", "net_wdt_pct_gdp", "bloc", "half", "maj50",
               "refund_peak", "refund_total", "political_failure")
FAN_LABEL = "across the paths of this case; not a confidence interval; policy and effect ranges are swept, not sampled"
COLUMNS = {
    "fan.csv": (*META, "situation", "year", "metric", "p10", "p50", "p90", "label"),
    "levers.csv": (*META, "lever", "kind", "default", "range", "brief", "evidence"),
    "ribbons.csv": (*META, "situation", "lever", "value", "sign", "metric", "year", "p10", "p50", "p90", "label"),
    "cube.csv": (*META, "situation", "x", "end_threshold", "gap", "six_median_time", "nine_never_share", "promise_severity", "fund_failure", "label"),
}
POINT_KEYS = ("lever", "value", "kind", "source")
RIBBON_LABEL = "range across the grid, not a probability"
RIBBON_YEARS = (25, 50, 100, 300)    # a year beyond the run's horizon is left out
CUBE_VALUES = ("six_median_time", "nine_never_share", "promise_severity", "fund_failure")


class FinalRunError(ValueError):
    """The run information or an array does not fit the contract, or a file read back does not."""


def _meta(meta: dict, final: bool) -> dict:
    missing = [k for k in (*META, "seeds") if meta.get(k) in (None, "")]
    if missing:
        raise FinalRunError(f"run information missing: {', '.join(missing)}")
    if final and int(meta["seeds"]) < 3:
        raise FinalRunError(f"a final run pools at least three seeds, got {meta['seeds']}")
    out = {k: meta[k] for k in (*META, "seeds")}
    if meta.get("ledger") is not None:                                    # 362c: what a run's ledger rows used (`ledger_meta`), in point.json's meta only; a run without it writes the file as before
        bad = [f"{n}.{k}" for n, d in meta["ledger"].items() for k, v in d.items() if not isinstance(v, (int, float)) or isinstance(v, bool) or not np.isfinite(v)]
        if bad:
            raise FinalRunError(f"ledger meta fields not finite numbers: {', '.join(bad)}")
        out["ledger"] = {n: dict(d) for n, d in meta["ledger"].items()}
    return out


def ledger_meta(wealth_scale, payer_factor, rescale, income_scale) -> dict:
    """362c: the per-row fields of the assumptions ledger that change numbers on a sampled run (model-specs/assumptions-ledger.md). Plain numbers and arrays in: `wealth_scale` the draw of I-D4a over its centre and `payer_factor`
    one minus I-D5a (per path; 1 and 1 on a default run) for N10; `rescale` = (fired, line_years, sum of |f - 1| over the fired, opening fired, opening sum) from the household hook for N12 (route units rescaled to a line's new value after a settlement: share of line-years in
    which one fired, mean |f - 1| of the fired ones; and the rescale at a phase's opening, the same two); `income_scale` for N13. N11, N20 and N29 stay code only (the guru's ruling)."""
    ws, pf, (fired, ly, absf, ofired, oabs) = np.asarray(wealth_scale, float), np.asarray(payer_factor, float), (float(v) for v in rescale)
    return dict(N10=dict(wealth_scale_mean=float(ws.mean()), wealth_scale_min=float(ws.min()), wealth_scale_max=float(ws.max()), payer_factor_mean=float(pf.mean()), payer_factor_min=float(pf.min()), payer_factor_max=float(pf.max())),
                N12=dict(share_of_line_years=fired / ly if ly else 0.0, mean_abs_rescale=absf / fired if fired else 0.0, opening_share_of_line_years=ofired / ly if ly else 0.0, opening_mean_abs_rescale=oabs / ofired if ofired else 0.0), N13=dict(income_scale=float(income_scale)))


def num(x, final: bool) -> str:
    """One cell: 12 significant digits; a non-finite value is an error in a final run and an empty cell in a provisional one."""
    x = float(x)
    if not np.isfinite(x):
        if final:
            raise FinalRunError("non-finite number in a final run")
        return ""
    return format(x, ".12g")


def quantiles(a) -> np.ndarray:
    """(T, 3): P10, P50 and P90 over the finite paths of each year of a (T, P) array; a year with no finite path is NaN."""
    a = np.asarray(a, float)
    if a.ndim != 2 or a.shape[1] < 1:
        raise FinalRunError(f"expected an array of years by paths, got shape {a.shape}")
    out = np.full((a.shape[0], 3), np.nan)
    for t, row in enumerate(a):
        row = row[np.isfinite(row)]
        if row.size:
            out[t] = np.percentile(row, (10, 50, 90))
    return out


def _write_csv(path: Path, name: str, rows) -> Path:
    path.mkdir(parents=True, exist_ok=True)
    with open(path / name, "w", newline="", encoding="utf-8") as f:
        w = csv.writer(f, lineterminator="\n")
        w.writerow(COLUMNS[name])
        w.writerows(rows)
    return path / name


def write_point(out_dir, meta: dict, coordinates, final: bool = False) -> Path:
    """point.json: the hand-picked point, each coordinate with lever, value, kind and source ('choice', 'assumed', a register row or 'evidence missing')."""
    m, rows = _meta(meta, final), [dict(c) for c in coordinates]
    for c in rows:
        if sorted(c) != sorted(POINT_KEYS) or c["kind"] not in KINDS or not str(c["source"]).strip():
            raise FinalRunError(f"coordinate {c.get('lever')!r}: needs {POINT_KEYS}, a kind of {KINDS} and a non-empty source")
    if not rows:
        raise FinalRunError("point.json needs at least one coordinate")
    path = Path(out_dir)
    path.mkdir(parents=True, exist_ok=True)
    (path / "point.json").write_bytes((json.dumps({"meta": m, "coordinates": rows}, sort_keys=True, indent=1, ensure_ascii=False, allow_nan=False) + "\n").encode("utf-8"))
    return path / "point.json"


def write_fan(out_dir, meta: dict, fan: dict, final: bool = False) -> Path:
    """fan.csv from fan[situation][metric] = (T, P) array: one row per situation, metric and year (1 to T), with P10, P50 and P90 across the paths."""
    m = _meta(meta, final)
    rows = []
    for s in sorted(fan):
        missing = [k for k in FAN_METRICS if k not in fan[s]]
        if s not in SITUATIONS or missing:
            raise FinalRunError(f"fan[{s!r}]: a situation of {SITUATIONS} with every metric of the contract; missing {missing}")
        for k in FAN_METRICS:
            q = quantiles(fan[s][k])
            rows += [[m["run"], m["brief"], m["commit"], s, str(t + 1), k, *(num(v, final) for v in q[t]), FAN_LABEL] for t in range(len(q))]
    return _write_csv(Path(out_dir), "fan.csv", rows)


def register_rows(text: str) -> list:
    """The lever register's tables (lever-register.md sections 1 to 3) as rows: lever, kind, default, range, brief, evidence. An effect has default 0 and its size tried as the range."""
    kind, rows = None, []
    for line in text.splitlines():
        h = re.match(r"## (\d)\. (Environment|Policy|Effects)", line)
        if h:
            kind = h.group(2).lower().replace("effects", "effect")
            continue
        if line.startswith("## "):
            kind = None
        cells = [c.strip() for c in line.strip().strip("|").split("|")] if kind and line.startswith("|") else []
        if len(cells) < 4 or cells[0] in ("Lever", "") or set(cells[0]) <= set("-: "):
            continue
        if kind == "effect":
            rows.append(dict(lever=cells[0], kind=kind, default="0", range=cells[1], brief=cells[2], evidence=cells[3]))
        else:
            rows.append(dict(lever=cells[0], kind=kind, default=cells[1], range=cells[2], brief=cells[3], evidence=cells[4] if len(cells) > 4 else ""))
    return rows


def write_levers(out_dir, meta: dict, rows, final: bool = False) -> Path:
    """levers.csv: the register as data, so the page can say where a ribbon's range comes from."""
    m, rows = _meta(meta, final), list(rows)
    if not rows:
        raise FinalRunError("levers.csv needs at least one lever")
    cols = COLUMNS["levers.csv"][len(META):]
    return _write_csv(Path(out_dir), "levers.csv", [[m["run"], m["brief"], m["commit"], *(str(r[k]) for k in cols)] for r in rows])


def time_stats(t) -> tuple:
    """(P10, P50, P90 over the paths that finished, share that never did) of a per-path year array in which NaN means never."""
    t = np.asarray(t, float)
    done = t[np.isfinite(t)]
    q = np.percentile(done, (10, 50, 90)) if done.size else (np.nan,) * 3
    return (*q, 1.0 - done.size / t.size)


def sign_of(value) -> str:
    """'-', '0' or '+' for a numeric lever value; '' for a named one (a levy rule, a path shape)."""
    try:
        v = float(value)
    except (TypeError, ValueError):
        return ""
    return "-" if v < 0 else "+" if v > 0 else "0"


def write_ribbons(out_dir, meta: dict, cells, effects=(), final: bool = False) -> Path:
    """ribbons.csv from one-at-a-time cells {situation, lever, value, series {metric: (T, P)}, times {'six' | 'nine': (P,)}} or a skipped cell {situation, lever, value, skipped: reason}.
    Rows: every fan metric at the years of RIBBON_YEARS the run reaches (P10, P50, P90), then the six's and nine's time (median and P10 to P90 of those done) and never-share.
    `effects` names the effect levers: each must appear on both sides of zero, or carry a skipped cell with its reason (333c: T1, S1 and S1d negative), else this raises."""
    m, rows, seen = _meta(meta, final), [], {}
    for c in cells:
        s, lev, val, sg = c["situation"], c["lever"], c["value"], sign_of(c["value"])
        seen.setdefault(lev, set()).add(sg)
        head = [m["run"], m["brief"], m["commit"], s, lev, val, sg]
        if c.get("skipped"):
            rows.append([*head, "skipped", "", "", "", "", f"skipped: {c['skipped']}"])
            continue
        for k in FAN_METRICS:
            q = quantiles(c["series"][k])
            rows += [[*head, k, y, *(num(v, final) for v in q[y - 1]), RIBBON_LABEL] for y in RIBBON_YEARS if y <= len(q)]
        for g in ("six", "nine"):
            lo, mid, hi, never = time_stats(c["times"][g])
            rows += [[*head, f"{g}_median_time", "", *(num(v, final) for v in (lo, mid, hi)), RIBBON_LABEL], [*head, f"{g}_never_share", "", *(num(never, final),) * 3, RIBBON_LABEL]]
    lost = [e for e in effects if not ({"-", "+"} <= seen.get(e, set()))]
    if lost:
        raise FinalRunError(f"effect levers without both signs or a skipped cell: {lost}")
    return _write_csv(Path(out_dir), "ribbons.csv", rows)


def write_cube(out_dir, meta: dict, cells, final: bool = False) -> Path:
    """cube.csv from cells {situation, x, end_threshold, gap, six_median_time, nine_never_share, promise_severity, fund_failure}: the grid of the 3D view. `gap` may name a case ('a', 'b', 'b+B1') as well as a number."""
    m, rows = _meta(meta, final), []
    for c in cells:
        if c["situation"] not in SITUATIONS:
            raise FinalRunError(f"cube cell: situation {c['situation']!r} is not one of {SITUATIONS}")
        rows.append([m["run"], m["brief"], m["commit"], c["situation"], *(c[k] for k in ("x", "end_threshold", "gap")), *(num(c[k], final) for k in CUBE_VALUES), RIBBON_LABEL])
    if not rows:
        raise FinalRunError("cube.csv needs at least one cell")
    return _write_csv(Path(out_dir), "cube.csv", rows)


def read(out_dir, files=("point.json", "fan.csv", "levers.csv")) -> dict:
    """Load the files back and check the contract: a missing or empty file, a missing column, a wrong coordinate or an empty run, brief or commit raises. Returns name -> rows (point.json: its dict)."""
    out, path = {}, Path(out_dir)
    for name in files:
        if not (path / name).is_file() or (path / name).stat().st_size == 0:
            raise FinalRunError(f"{name}: missing or empty")
        if name == "point.json":
            d = json.loads((path / name).read_text(encoding="utf-8"))
            bad = [k for k in (*META, "seeds") if not d.get("meta", {}).get(k)] + [c.get("lever", "?") for c in d.get("coordinates", []) if sorted(c) != sorted(POINT_KEYS) or c["kind"] not in KINDS or not str(c["source"]).strip()]
            if bad or not d.get("coordinates"):
                raise FinalRunError(f"{name}: no coordinates, or meta or coordinate fields missing: {bad}")
            out[name] = d
            continue
        with open(path / name, newline="", encoding="utf-8") as f:
            rd = csv.DictReader(f)
            absent = [c for c in COLUMNS[name] if c not in (rd.fieldnames or ())]
            rows = list(rd)
        if absent or not rows:
            raise FinalRunError(f"{name}: columns missing {absent}" if absent else f"{name}: no rows")
        if any(not r[k] for r in rows for k in META):
            raise FinalRunError(f"{name}: a row without run, brief or commit")
        out[name] = rows
    return out
