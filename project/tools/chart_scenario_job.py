"""chart_scenario_job.py -- one named scenario run for the chart generator (463c S2).

    NPY_DISABLE_CPU_FEATURES=X86_V4 python3 -I project/tools/chart_scenario_job.py SCENARIO.toml --out DIR [--paths N] [--horizon T]

For what the run 11 export cannot carry: one pace, fund return and death calendar from the scenario file's `[job]` table, run with run 11's own
cell function (results/442c-run11/run.py, imported and used unchanged), writing the same tidy format into DIR:
  series.csv.gz   cell_id, arm = scenario, year, quantity, p10, p50, p90, n_paths   (every quantity of the export, plus the completion curves
                  `six_complete_cum` and `nine_complete_cum`: the share of paths complete by the year, value in p50, as `breach_cumulative`)
  paths.csv.gz    cell_id, path, year, quantity, value: a few sample paths (the 10th, 30th, 50th, 70th and 90th percentile of the final fund) of the first seed
  manifest.json   scenario id, job, run id (the commit), source status, the sha256 of both files
Costs minutes: one cell-seed of 1,000 paths is about a minute on one core. `--paths` and `--horizon` are for a smoke run and are written to the manifest.
"""
import argparse, csv, gzip, hashlib, importlib.util, json, sys, tomllib
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
RUN11 = ROOT / 'results' / '442c-run11'
SAMPLE_PCT = (10, 30, 50, 70, 90)
PATH_Q = ('fund', 'breakeven_fund_Fstar', 'gap_unmet', 'receipts')


def main():
    ap = argparse.ArgumentParser(); ap.add_argument('scenario'); ap.add_argument('--out', required=True); ap.add_argument('--paths', type=int, default=0); ap.add_argument('--horizon', type=int, default=0)
    a = ap.parse_args(); sc = tomllib.loads(Path(a.scenario).read_text()); jb = sc['job']
    out = Path(a.out); (out / 'frag').mkdir(parents=True, exist_ok=True)
    argv = ['--stage', 'ph10', '--confirm-full', '442c', '--out', str(out), '--series', '1'] + (['--paths', str(a.paths)] if a.paths else []) + (['--horizon', str(a.horizon)] if a.horizon else [])
    sys.path.insert(0, str(RUN11)); saved = sys.argv; sys.argv = ['x'] + argv
    try:
        spec = importlib.util.spec_from_file_location('run11', RUN11 / 'run.py'); m = importlib.util.module_from_spec(spec); spec.loader.exec_module(m)
    finally: sys.argv = saved
    import numpy as np
    import export as EXP, measures as M
    R, np_ = m.setup_run10(); m.RUN.update(R=R, np=np_)
    jobs = []
    for nph in jb['nph']:
        for sit in jb['situations']:
            for s in jb['seeds']:
                j = m.j10(R, 'C', sit, float(jb['x']), s, ctl=dict(R.BASE_CTL), R=float(jb['R']), nph=int(nph)); j['stage'] = 'scenario'
                if a.paths: j['n'] = a.paths
                jobs.append(j)
    rows, comp, paths, first = [], {}, [], set()
    for i, j in enumerate(jobs):
        _, row, _, err = m.work((i, j))
        if err: sys.exit('scenario job failed: ' + err)
        rows.append(row)
        z = np.load(out / 'frag' / f'job{i:05d}.npz'); cid = EXP.cell_id(row)
        for tag in ('six', 'nine'):
            t = np.asarray(z[tag], float); comp.setdefault((cid, tag), []).append(t)
        if cid not in first and m.EX.get('raw') is not None:                    # sample paths of the cell's first seed, from the walk's own arrays (EX holds the last job's)
            first.add(cid); r = m.EX['raw'].r
            arrs, _ = M.ser_arrays(r, r['fund'], m.EX['hk'], m.EX['idn'], np.asarray(r['gdp'], float), m.EX.get('bloc'))
            fin = arrs['fund'][-1]; order = np.argsort(fin); P = len(order)
            for pc in SAMPLE_PCT:
                pi = int(order[min(P - 1, round(pc / 100 * (P - 1)))])
                for q in PATH_Q:
                    for y in M.SER_YEARS:
                        if y <= arrs[q].shape[0]: paths.append((cid, f'p{pc}', y, q, float(arrs[q][y - 1, pi])))
    with open(out / 'rows.csv', 'w', newline='') as fh:
        cols = sorted({k for r in rows for k in r}); w = csv.DictWriter(fh, fieldnames=cols); w.writeheader(); w.writerows(rows)
    ser, summ = EXP.build_series([out / 'rows.csv'])
    years = [y for y in M.SER_YEARS if not a.horizon or y <= a.horizon]
    for (cid, tag), ts in sorted(comp.items()):
        t = np.concatenate(ts); n = len(t)
        for y in years: ser.append(dict(cell_id=cid, arm='C', year=y, quantity=f'{tag}_complete_cum', p10='', p50=100.0 * float(np.mean(np.isfinite(t) & (t > 0) & (t <= y))), p90='', n_paths=n))
    for r in ser: r['arm'] = 'scenario'
    def gz(name, header, rows_):
        p = out / name
        with gzip.open(p, 'wt', newline='') as fh:
            w = csv.writer(fh); w.writerow(header); w.writerows(rows_)
        return hashlib.sha256(p.read_bytes()).hexdigest()
    h1 = gz('series.csv.gz', EXP.SERIES_COLS, ([r[c] for c in EXP.SERIES_COLS] for r in ser))
    h2 = gz('paths.csv.gz', ['cell_id', 'path', 'year', 'quantity', 'value'], paths)
    commit = __import__('subprocess').run(['git', '-C', str(ROOT), 'rev-parse', '--short=8', 'HEAD'], capture_output=True, text=True).stdout.strip()
    json.dump(dict(schema_version=1, scenario=sc['id'], source_status=sc['source_status'], run_id=f'scenario-job@{commit}', job=jb, smoke=dict(paths=a.paths, horizon=a.horizon) if (a.paths or a.horizon) else None,
                   series=dict(file='series.csv.gz', rows=len(ser), sha256=h1, extra_quantities=['six_complete_cum', 'nine_complete_cum']), paths=dict(file='paths.csv.gz', rows=len(paths), sha256=h2, sample_percentiles=list(SAMPLE_PCT))),
              open(out / 'manifest.json', 'w'), indent=1)
    print(f'scenario {sc["id"]}: {len(jobs)} cell-seeds, series {len(ser)} rows, paths {len(paths)} rows -> {out}')


if __name__ == '__main__':
    main()
