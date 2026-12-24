"""442c R2: the tidy export of run 11. One row per cell-seed, every axis a typed column, the exact flags (never one `success`), the outcomes, the paired run 10 value and change, and a JSON manifest.
  python results/442c-run11/export.py --rows DIR/rows.csv [DIR2/rows.csv ...] --out results/442c-run11/export [--failed failed.json]
The `.npz` fragments stay the full source; their keys are in the manifest. Regions outside the grid are unknown, not failed."""
import argparse
import csv
import gzip
import json
import sys
from pathlib import Path

HERE = Path(__file__).parent
sys.path.insert(0, str(HERE))
import measures as M

OLD = (HERE.parent / '415c-run10' / 'rows_coarse.csv.gz', HERE.parent / '415c-run10' / 'rows_p2.csv')
CONTEXT = dict(
    G='run 10 arm G: levy and batch cells, household arm, unreactive plain hook',
    U='run 10 arm U: unreactive council (the plain schedule)',
    C='run 10 arm C: proactive council lag 1, tranche levy N1, lien default, fund return 4.74 unless R is set (reference context)',
    W='run 10 arm W: arm C with the wealth growth ceiling W and the fund return R',
    L='run 10 arm L: arm C with the gross-income incidence', T='run 10 arm T: arm C with the fixed asset-indexed threshold', R='run 10 arm R: arm C with the required-tax cut',
    K='run 10 arm K: arm C with the corporate coupling pair', Z='run 10 arm Z: arm C with the fund-size return effect', P1='run 10 arm P1: arm C with a two-phase schedule', P2='run 10 arm P2: the refined two-phase cells')
OUTCOMES = ('fail_pct', 'fail100_pct', 'six_never_pct', 'nine_never_pct', 'unpaid_refund_paths_pct', 'fund_pct_gdp_p50_y100', 'fund_pct_gdp_p50_y300', 'six_p50', 'nine_p50', 'L100_p50')
FLAGS = dict(breach_any_year_pct='fail_pct', breach_by_year_100_pct='fail100_pct', never_six_pct='six_never_pct', never_nine_pct='nine_never_pct', unpaid_refund_paths_pct='unpaid_refund_paths_pct', backstop_paths_pct='backstop_paths_pct',
             kept_by_success_filter_pct='kept_pct', **{f'combined_funding_met_pct_w{w}': f'cf_p1_ok_pct_w{w}' for w in ('1_20', '21_50', '51_100', '101_200', '201_300')})
AXES = [dict(name='stage', label='stage of run 11', unit='', kind='category'), dict(name='arm', label='arm', unit='', kind='category'), dict(name='sit', label='situation (a, b: never pooled)', unit='', kind='category'),
        dict(name='pace_x', label='pace x: share of the nine retired a year', unit='% a year', kind='ordered'), dict(name='fund_return', label="the fund's mean real return", unit='% a year', kind='ordered'), dict(name='levy', label='tranche levy', unit='', kind='category'),
        dict(name='death_phases', label='death phases of the household arm (10 is the base)', unit='count', kind='ordered'), dict(name='seed', label='seed of the path draw', unit='', kind='id'), dict(name='window_arm', label='assessment-window arm (446c), empty = none', unit='', kind='category')]


def f(v):
    try:
        return float(v)
    except (TypeError, ValueError):
        return v


def build(rows_files, failed=()):
    old = {}
    for p in OLD:
        if p.exists():
            for r in (csv.DictReader(gzip.open(p, 'rt') if p.suffix == '.gz' else open(p))):
                old[M.pair_key(r)] = r
    out = []
    for rf in rows_files:
        for r in csv.DictReader(open(rf)):
            win = r.get('stage') == 'windows'
            row = dict(stage=r.get('stage', ''), arm=r['arm'], context=('446c windows arm at 15 death phases in the reference context (proactive council lag 1, N1, lien default)' if win else CONTEXT.get(r['arm'].split('_')[0], CONTEXT.get(r['arm'], ''))),
                       sit=r['sit'], pace_x=f(r.get('x') or r.get('pace')), fund_return=f(r['ret']) if win else (f(r['R']) if r.get('R') not in ('', None) else 4.74), levy=r.get('levy', 'N1'), death_phases=int(float(r.get('nph') or 0)) or (15 if win else 10),
                       seed=int(float(r['seed'])), paths=int(float(r.get('paths') or 0)), horizon=int(float(r.get('horizon') or r.get('years') or 0)), window_arm=r['arm'] if win else '')
            for k, src in FLAGS.items():
                row[k] = f(r.get(src, ''))
            for c in sorted(r):
                if c.startswith(('r3_', 'fund_pct_gdp_', 'fund_pct_base_', 'six_', 'nine_', 'L_y', 'D_y', 'T_y', 'ref_', 'tax_', 'owed_', 'pv', 'open_', 'S_y', 'prem_')) and c not in row:
                    row[c] = f(r[c])
            if not win:
                o = old.get(M.pair_key(r))
                row['paired_run10'] = o is not None
                for k in OUTCOMES:
                    row[f'run10_{k}'] = f(o[k]) if o is not None and k in o else ''
                    row[f'change_{k}'] = (f(r[k]) - f(o[k])) if o is not None and k in o and k in r and r[k] != '' and o[k] != '' else ''
            out.append(row)
    cols = []
    for row in out:
        for k in row:
            if k not in cols:
                cols.append(k)
    return out, cols


CELL_KEYS = tuple(k for k in M.KEYS if k not in ('seed', 'a', 'n'))


def cell_id(row, nph=0):
    """R5: a cell is the pair key without the seed and the path slice (a, n): the same cell over its seeds, which the series pools. The death phases join it (run 10's own cells carry none)."""
    return '|'.join(f'{k}={M.norm(row.get(k, ""))}' for k in CELL_KEYS if M.norm(row.get(k, '')) != '') + f'|nph={int(float(row.get("nph") or 0))}|stage={row.get("stage", "")}'


def build_series(rows_files):
    """R5: pool each cell's seeds from the `ser_*` keys of the job fragments next to each rows.csv (DIR/frag/jobNNNNN.npz). Returns (rows, summary): rows are dicts cell_id, arm, year, quantity, p10, p50, p90, n_paths."""
    import numpy as np
    cells = {}
    for rf in rows_files:
        d = Path(rf).parent
        for r in csv.DictReader(open(rf)):
            fp = d / 'frag' / f'job{int(float(r["job"])):05d}.npz'
            if r.get('stage') == 'windows' or not fp.exists():
                continue
            z = np.load(fp)
            if 'ser_years' not in z.files:
                continue
            cells.setdefault(cell_id(r), dict(arm=r['arm'], parts=[]))['parts'].append({k: z[k] for k in z.files if k.startswith('ser_')})
    out, nq = [], {}
    for cid, c in sorted(cells.items()):
        parts = c['parts']
        years = parts[0]['ser_years']
        n_all = int(sum(p['ser_n'] for p in parts))
        for q in sorted({k[6:] for p in parts for k in p if k.startswith('ser_q_')}):
            have = [p for p in parts if f'ser_q_{q}' in p]
            pooled = M.pool_sketches([p[f'ser_q_{q}'] for p in have])
            n = int(sum(p['ser_n'] for p in have))
            for yi, y in enumerate(years):
                out.append(dict(cell_id=cid, arm=c['arm'], year=int(y), quantity=q, p10=float(pooled[yi, 0]), p50=float(pooled[yi, 1]), p90=float(pooled[yi, 2]), n_paths=n))
            nq[q] = nq.get(q, 0) + 1
        bc = np.mean([p['ser_breach'] for p in parts], axis=0)
        for yi, y in enumerate(years):
            out.append(dict(cell_id=cid, arm=c['arm'], year=int(y), quantity='breach_cumulative', p10='', p50=float(bc[yi]), p90='', n_paths=n_all))
    return out, dict(cells=len(cells), rows=len(out), cells_by_quantity=nq)


def write_series(out_dir, rows_files, run_id='', status='provisional'):
    """Write series.csv.gz and return the size report; the manifest block is `series_manifest`."""
    import hashlib
    rows, summ = build_series(rows_files)
    p = Path(out_dir) / 'series.csv.gz'
    with gzip.open(p, 'wt', newline='') as fh:
        w = csv.DictWriter(fh, fieldnames=SERIES_COLS)
        w.writeheader()
        w.writerows(rows)
    b = p.read_bytes()
    summ.update(gz_bytes=len(b), sha256=hashlib.sha256(b).hexdigest(), fits_25MB=len(b) < 25 * 1024 * 1024)
    return summ


SERIES_COLS = ['cell_id', 'arm', 'year', 'quantity', 'p10', 'p50', 'p90', 'n_paths']


def series_manifest(summ, run_id='', status='provisional'):
    return dict(schema_version=1, run_id=run_id, source_status=status, file='series.csv.gz', rows=summ['rows'], cells=summ['cells'], gz_bytes=summ['gz_bytes'], sha256=summ['sha256'], location=('committed' if summ['fits_25MB'] else 'workflow artifact (over 25 MB)'),
                columns=dict(cell_id='string', arm='string', year='int: the model year (year y is array row y - 1; the model has no year 0)', quantity='string, one of `quantities`', p10='float', p50='float', p90='float', n_paths='int: paths pooled over the cell\'s seeds'),
                years=list(M.SER_YEARS), quantities={**{k: dict(unit=u, source=src, kind=('share of paths: value in p50, p10 and p90 empty' if kind == 'b' else 'percentiles over paths')) for k, (u, src, kind) in M.QUANTITIES.items()},
                                                     M.TAX_QUANTITY + '<tax name>': dict(unit="% of the tax's base revenue replaced", source='hk.PHI[:, i, :] x 100, the nine taxes of hk.names[:9]', kind='percentiles over paths')},
                pooling=f'P10, P50, P90 of the equal-weight mixture of the cell\'s seeds, read from each seed\'s percentile levels {M.SER_LEVELS[0]}-{M.SER_LEVELS[-1]} (11 around each reported percentile): an approximation (exact with one seed); `block_share` exists only for the cells run 10 extracts; windows-arm cells carry no series')


def manifest(out, cols, failed, seeds):
    arms = {}
    for r in out:
        arms.setdefault(r['arm'], set()).add(r['seed'])
    return dict(brief='442c', rows=len(out), columns=cols, axes=AXES,
                outcome_columns=OUTCOMES, flags={k: dict(source=v, definition='a percentage of the cell-seed\'s paths; one column per condition, never one success field') for k, v in FLAGS.items()},
                success_filter_of_R1='nine complete (finite time) and combined funding met in every 20-to-100-year window that fits (p1) and no unpaid refund on the path; the share of paths kept is `kept_by_success_filter_pct`',
                fund_size_R3='r3_*: the fund (% of GDP) and F* (% of GDP, 436c identity max(D - (M1a + M1b), 0) / max(rg - 0.002, RG_MIN)) at years 30, 50, 100, 200, 300 and the peak: p5, p50, p95; the multiple fund / F*; the share of paths above 1, 1.5, 2, 3 times F* and above 100, 200, 300, 500% of GDP; no threshold is part of any flag',
                paired='run10_* and change_* come from results/415c-run10/rows_coarse.csv.gz and rows_p2.csv by the key (arm, sit, x, levy, seed, a, n, W, R, z, gross, req, rows, coupled, thr, p2_f, p2_year, ctl_lag); windows and phase arms have no run 10 pair (labelled arms)',
                horizons=dict(years=300, fund_years=[30, 50, 100, 200, 300, 'peak'], breach_by_year_100_beside_any_year=True),
                seeds_per_arm={a: sorted(s) for a, s in arms.items()},
                npz_keys=dict(six='time to six complete (float32, P)', nine='time to nine complete (P)', fund_pct_gdp='fund % GDP at years 100, 200, 300 (3, P)', phi_six='phi of the six at 100, 200, 300', phi_nine='phi of the nine at 100, 200, 300', unmet_max='largest unmet refund % GDP (P)',
                              start_year='start year (P)', phi_taxes='each tax phi at 100, 200, 300', level='council level at years 50, 100, 200, 300', changes='council changes (P)', years_at='years at each level', r3_fund='fund % GDP at 30, 50, 100, 200, 300 and peak (6, P)',
                              r3_fstar='F* % GDP at the same (6, P)', r3_labels='labels of the six', flag_cf_ok='combined funding met on every window (P, bool)', flag_no_shortfall='no unpaid refund (P, bool)', flag_nine_done='the nine completes (P, bool)'),
                failed_cells=failed,
                statement='Regions outside the grid are unknown, not failed. The grid is the cells listed here; a cell absent from the export was not run.')


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--rows', nargs='+', required=True)
    ap.add_argument('--out', required=True)
    ap.add_argument('--failed', default='')
    ap.add_argument('--series', action='store_true', help='R5: also write series.csv.gz from the fragments next to each rows.csv')
    ap.add_argument('--run-id', default='')
    a = ap.parse_args()
    out, cols = build(a.rows)
    failed = json.load(open(a.failed)) if a.failed else []
    o = Path(a.out)
    o.mkdir(parents=True, exist_ok=True)
    with gzip.open(o / 'cells.csv.gz', 'wt', newline='') as fh:
        w = csv.DictWriter(fh, fieldnames=cols)
        w.writeheader()
        w.writerows(out)
    mf = manifest(out, cols, failed, None)
    if a.series:
        summ = write_series(o, a.rows, a.run_id)
        mf['series'] = series_manifest(summ, a.run_id)
        print(f"series: {summ['rows']} rows, {summ['cells']} cells, {summ['gz_bytes']} gz bytes, fits 25 MB: {summ['fits_25MB']}")
    json.dump(mf, open(o / 'manifest.json', 'w'), indent=1, default=str)
    print(f'{len(out)} rows, {len(cols)} columns -> {o}')


if __name__ == '__main__':
    main()
