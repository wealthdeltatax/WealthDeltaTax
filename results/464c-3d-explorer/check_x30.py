"""464c, before the build: does the scenario job (project/tools/chart_scenario_job.py, 463c) give the export's cell?

    NPY_DISABLE_CPU_FEATURES=X86_V4 python3 -I results/464c-3d-explorer/check_x30.py --out out [--paths N --horizon T]

The guru's check (2026-12-21): 463c's scenario job imports run 11's cell function, but its x 30 result was never compared with the export's x 30
cell. This runs the job for the x 30 reference cell (arm C, fund return 4.74, tranche levy N1, ten death phases, situations a and b, the three
seeds of the export) and compares every series row (situation, quantity, year, p10, p50, p90, n_paths) with the export's `nph=0|stage=base` cell
(`results/442c-run11/export/series.csv.gz`). Both pool the seeds by the same sketch (`measures.pool_sketches`), so with the same paths the numbers
are expected to be equal; a difference beyond 1e-9 of the value (print rounding) is reported with the quantity, year and both numbers.
`--paths` and `--horizon` give a smoke run: its numbers are not the export's and the comparison is then only a check that the driver runs.
Writes out/tables.md, out/compare.json and out/job/ (the job's own files). Reads the export, changes nothing in it.
"""
import argparse, csv, gzip, json, subprocess, sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
EXPORT = ROOT / 'results' / '442c-run11' / 'export' / 'series.csv.gz'
SCEN = '''id = "464c-x30-check"
label = "Arm C, fund return 4.74, pace x 30, ten death phases: the 464c check against the export's base cell"
source_status = "provisional"

[job]
x = 30.0
R = 4.74
situations = ["a", "b"]
nph = [10]
seeds = [20261118, 20261125, 20261201]
'''
REL = 1e-9


def key_of(cell_id):
    """The cell keys that identify the same cell in both files: the arm, situation, pace, levy and the fixed flags. The job names the fund return and the
    calendar and the stage `scenario`; the export's base cell leaves the fund return out (4.74 is its default), carries `nph=0` and the stage `base`."""
    d = dict(p.split('=', 1) for p in cell_id.split('|'))
    return tuple((k, d[k]) for k in sorted(d) if k not in ('R', 'nph', 'stage'))


def read_series(path, want):
    """Rows of a tidy series file whose cell_id satisfies `want(cell_id)`, as {(key, quantity, year): (p10, p50, p90, n_paths)}."""
    out = {}
    with gzip.open(path, 'rt', newline='') as fh:
        for r in csv.DictReader(fh):
            if want(r['cell_id']):
                out[(key_of(r['cell_id']), r['quantity'], int(r['year']))] = tuple(r[c] for c in ('p10', 'p50', 'p90', 'n_paths'))
    return out


def num(s):
    return float(s) if s not in ('', None) else None


def main():
    ap = argparse.ArgumentParser(); ap.add_argument('--out', required=True); ap.add_argument('--paths', type=int, default=0); ap.add_argument('--horizon', type=int, default=0)
    ap.add_argument('--workers', type=int, default=1)       # the job runs in one process; the flag is for the workflow's command line
    a = ap.parse_args(); out = Path(a.out); out.mkdir(parents=True, exist_ok=True)
    scen = out / 'scenario.toml'; scen.write_text(SCEN)
    cmd = [sys.executable, '-I', str(ROOT / 'project' / 'tools' / 'chart_scenario_job.py'), str(scen), '--out', str(out / 'job')] + (['--paths', str(a.paths)] if a.paths else []) + (['--horizon', str(a.horizon)] if a.horizon else [])
    print('running', ' '.join(cmd), flush=True)
    subprocess.run(cmd, check=True)
    job = read_series(out / 'job' / 'series.csv.gz', lambda c: True)
    keys = {k for k, _, _ in job}
    exp = read_series(EXPORT, lambda c: c.endswith('|nph=0|stage=base') and key_of(c) in keys)
    quantities_job = sorted({q for _, q, _ in job}); quantities_exp = sorted({q for _, q, _ in exp})
    only_job = [q for q in quantities_job if q not in quantities_exp]; only_exp = [q for q in quantities_exp if q not in quantities_job]
    per_q, diffs, missing_in_job, compared = {}, [], [], 0
    for (k, q, y), ev in sorted(exp.items()):
        jv = job.get((k, q, y))
        if jv is None:
            if q in quantities_job: missing_in_job.append((dict(k)['sit'], q, y))
            continue
        for name, e, j in zip(('p10', 'p50', 'p90', 'n_paths'), ev, jv):
            ef, jf = num(e), num(j)
            if ef is None and jf is None: continue
            compared += 1
            d = float('inf') if ef is None or jf is None else abs(ef - jf)
            scale = max(1.0, abs(ef) if ef is not None else 0.0)
            s = per_q.setdefault(q, dict(n=0, equal=0, max_abs=0.0, max_rel=0.0))
            s['n'] += 1
            if d <= REL * scale: s['equal'] += 1
            else:
                diffs.append(dict(sit=dict(k)['sit'], quantity=q, year=y, stat=name, export=e, job=j, abs=d))
            s['max_abs'] = max(s['max_abs'], d if d != float('inf') else 1e300); s['max_rel'] = max(s['max_rel'], d / scale if d != float('inf') else 1e300)
    cells = sorted({dict(k)['sit'] for k in keys})
    res = dict(brief='464c', check='scenario job against the export, x 30 reference cell', smoke=dict(paths=a.paths, horizon=a.horizon) if (a.paths or a.horizon) else None,
               situations=cells, compared=compared, differing=len(diffs), quantities=per_q, only_in_job=only_job, only_in_export=only_exp,
               export_rows_missing_in_job=len(missing_in_job), tolerance=f'{REL} of max(1, |value|)', worst=sorted(diffs, key=lambda d: -d['abs'])[:25])
    json.dump(res, open(out / 'compare.json', 'w'), indent=1)
    lines = ['# 464c: the scenario job against the export, x 30 reference cell', '',
             f'Compared {compared} numbers (situations {", ".join(cells)}; p10, p50, p90 and n_paths of every quantity and year both files hold). Equal within {REL} of max(1, |value|): {compared - len(diffs)}. Different: {len(diffs)}.'
             + (f' SMOKE RUN ({a.paths} paths, horizon {a.horizon}): its numbers are not the export\'s.' if res['smoke'] else ''), '',
             f'Quantities only in the job (not in the export): {", ".join(only_job) or "none"}. Only in the export: {", ".join(only_exp) or "none"}. Export rows with no job row: {len(missing_in_job)}.', '',
             '| quantity | numbers | equal | max abs difference | max relative difference |', '|---|---|---|---|---|']
    lines += [f'| {q} | {s["n"]} | {s["equal"]} | {s["max_abs"]:.3g} | {s["max_rel"]:.3g} |' for q, s in sorted(per_q.items())]
    if diffs:
        lines += ['', 'Largest differences:', '', '| situation | quantity | year | statistic | export | job |', '|---|---|---|---|---|---|']
        lines += [f'| {d["sit"]} | {d["quantity"]} | {d["year"]} | {d["stat"]} | {d["export"]} | {d["job"]} |' for d in res['worst'][:25]]
    (out / 'tables.md').write_text('\n'.join(lines) + '\n')
    print('\n'.join(lines))


if __name__ == '__main__':
    main()
