"""525c S1: the export of 508c's rows that both views load (results/524c-explorer-inputs/ section 4, in 442c's format: cells.csv.gz and manifest.json).

    python3 -I results/508c-new-design/export/export.py --rows rows-core.csv [rows-central.csv rows-tails.csv] [--over rerun.csv ...] [--out results/508c-new-design/export]

One row per arm, cell, seed and run size. Columns are taken by name and values are copied as text, so every exported figure equals a row of the input.
A column an input does not carry is left empty and named in the manifest; nothing is derived except `levy` (from the variant), `never_six_pct`
(100 - six complete by year 300) and the two parts of the cell name. `--over` rows (534c's reruns) replace the row with the same key, or are added.
`rows-core-first.csv` (the first, superseded core run) is refused. The same input gives the same bytes."""
import argparse
import csv
import gzip
import hashlib
import io
import json
from pathlib import Path

HERE = Path(__file__).resolve().parent
REFUSED = ('rows-core-first.csv',)
KEY = ('arm508', 'cell', 'seed', 'paths')                      # a variant's cell name does not carry the arm
NEEDED = KEY + ('variant', 'sit', 'x', 'R', 'nph')             # without these a row cannot be placed: the export stops
ARMS = dict(control="508c control: the end-point rule without the new design's levers", area='508c new design, area assessment rule', endpoint='508c new design, end-point assessment rule')
RULES = dict(area='area rule', endpoint='end-point rule', control='control')
WITHIN_30 = ('combined_funding_met_pct_w1_20',)                # every other outcome reads years past 30
LIEN_NOTE = "Figures past year 30 are from before 554c's lien fix, which may move them."
LEVY = {'levy-coupled': 'coupled', 'levy-quarter': 'quarter'}  # every other variant runs the full levy


def axis(name, label, kind, unit=''):
    return dict(name=name, label=label, unit=unit, kind=kind)


AXES = [axis('stage', 'study', 'category'), axis('arm', 'arm', 'category'), axis('sit', 'situation (a, b: never pooled)', 'category'),
        axis('pace_x', 'pace x: share of the nine retired a year', 'ordered', '% a year'), axis('fund_return', "the fund's mean real return", 'ordered', '% a year'), axis('levy', 'tranche levy', 'category'),
        axis('death_phases', 'death phases of the household arm', 'ordered', 'count'), axis('policy', 'council policy', 'category'), axis('scenario', 'scenario', 'category'),
        axis('variant', 'one-lever variant (central = none)', 'category'), axis('run_size', 'paths in the run', 'ordered', 'count'), axis('lag', 'council lag', 'ordered', 'years'),
        axis('window', 'assessment window', 'category'), axis('res_block', 'block length of the draw', 'category'), axis('stress', 'stress', 'category'), axis('seed', 'seed of the path draw', 'id')]
LEVERS = dict(sit='sit', pace_x='x', fund_return='R', death_phases='nph', lag='lag', window='window', res_block='res_block', stress='stress')   # export name: 508c column


def outcome(name, source, label, unit='%', better=''):
    return dict(name=name, source=source, label=label, unit=unit, better=better)


SHARE = '% of paths'
OUTCOMES = [
    outcome('breach_any_year_pct', 'shortfall_paths_pct_gt_0p01', 'paths with a shortfall over 0.01% of GDP in any year', SHARE, 'lower'),
    outcome('breach_by_year_100_pct', 'breach_by_year_100_pct', 'the same, in any of years 1 to 100', SHARE, 'lower'),
    outcome('still_in_breach_at_horizon_pct', 'still_in_breach_at_horizon_pct', 'paths still short in the last year', SHARE, 'lower'),
    outcome('tier1_paths_pct', 'tier1_paths_pct', 'tier 1: share of paths where the long reserve had to pay a refund', SHARE, 'lower'),
    outcome('tier2_paths_pct', 'tier2_paths_pct', 'tier 2: a refund unpaid, a government draw, or a claim deferred or lost', SHARE, 'lower'),
    *[outcome(f'sev_{n}_pct', f'sev_{n}_pct', f'breaching paths, largest annual shortfall {t} of GDP', SHARE, 'lower') for n, t in (('S1_under5', 'under 5%'), ('S2_5to10', '5 to 10%'), ('S3_10to20', '10 to 20%'), ('S4_20plus', '20% or more'))],
    *[outcome(f'per_{n}_pct', f'per_{n}_pct', f'breaching paths, {t} years in breach', SHARE, 'lower') for n, t in (('P1_1to9', '1 to 9'), ('P2_10to49', '10 to 49'), ('P3_50to99', '50 to 99'), ('P4_100plus', '100 or more'))],
    *[outcome(f'run_{n}_pct', f'run_{n}_pct', f'all paths, lowest runway from year 50 {t} years', SHARE) for n, t in (('R0_30plus', '30 or more'), ('R1_20to30', '20 to 30'), ('R2_10to20', '10 to 20'), ('R3_5to10', '5 to 10'), ('R4_under5', 'under 5'))],
    outcome('max_gap_p90', 'shortfall_peak_p90', 'largest annual shortfall, 90th percentile', '% of GDP', 'lower'),
    outcome('six_p50', 'six_median', 'year six taxes are replaced, median over paths that finish', 'year', 'lower'),
    outcome('never_six_pct', 'six_complete_cum_y300', 'paths where six taxes are never replaced', SHARE, 'lower'),
    outcome('nine_p50', 'retired_year_p50', 'year nine taxes are replaced, median (9999 = never)', 'year', 'lower'),
    outcome('never_nine_pct', 'unfinished_paths_pct', 'paths where nine taxes are never replaced', SHARE, 'lower'),
    outcome('maj50_first_year_median', 'maj50_first_year_median', 'first year half of households are ahead, median', 'year', 'lower'),
    outcome('fund_pct_gdp_p50_y100', 'fund_pct_gdp_p50_y100', 'fund at year 100, median', '% of GDP'),
    outcome('fund_pct_gdp_p50_y300', 'fund_pct_gdp_p50_y300', 'fund at year 300, median', '% of GDP'),
    outcome('unpaid_refund_paths_pct', 'unpaid_refund_paths_pct', 'paths with an unpaid refund in any year', SHARE, 'lower'),
    outcome('backstop_paths_pct', 'backstop_paths_pct', 'paths with a government draw in any year', SHARE, 'lower'),
    outcome('kept_by_success_filter_pct', 'kept_by_success_filter_pct', 'paths kept by the success filter of 442c', SHARE, 'higher'),
    *[outcome(f'combined_funding_met_pct_w{w}', f'combined_funding_met_pct_w{w}', f'paths with combined funding met, years {w.replace("_", " to ")}', SHARE, 'higher') for w in ('1_20', '21_50', '51_100', '101_200', '201_300')],
]
COLUMNS = ['stage', 'arm', 'context', 'sit', 'pace_x', 'fund_return', 'levy', 'death_phases', 'policy', 'scenario', 'variant', 'run_size', 'lag', 'window', 'res_block', 'stress',
           'seed', 'paths', 'horizon', 'window_arm', 'cell', 'source'] + [o['name'] for o in OUTCOMES]


def read(path):
    path = Path(path)
    if path.name in REFUSED:
        raise SystemExit(f'{path.name} is the superseded first core run: nothing is drawn or published from it')
    with open(path, newline='', encoding='utf-8') as fh:
        reader = csv.DictReader(fh)
        rows, head = list(reader), reader.fieldnames or []
    missing = [c for c in NEEDED if c not in head]
    if missing:
        raise SystemExit(f'{path.name}: missing key columns {missing}')
    return rows, head, dict(file=path.name, rows=len(rows), sha256=hashlib.sha256(path.read_bytes()).hexdigest())


def collect(rows_files, over_files):
    """The input rows by key (later `over` rows replace), and, for each outcome, the input files that could not fill it."""
    by, inputs, lacking = {}, [], {}
    for files, over in ((rows_files, False), (over_files, True)):
        for f in files:
            rows, head, info = read(f)
            info.update(role='over' if over else 'rows', replaced=0)
            for o in OUTCOMES:
                if o['source'] not in head:
                    lacking.setdefault(o['name'], []).append(info['file'])
            seen = set()
            for r in rows:
                k = tuple(r[c] for c in KEY)
                if k in seen or (not over and k in by):
                    raise SystemExit(f'{info["file"]}: the key {k} occurs twice')
                seen.add(k)
                info['replaced'] += k in by
                by[k] = dict(r, _source=info['file'])
            inputs.append(info)
    return by, inputs, lacking


def export_row(r):
    parts = r['cell'].split('|')
    if len(parts) != 3:
        raise SystemExit(f'cell name {r["cell"]!r} is not <arm or variant>|<policy>|<scenario>')
    row = dict(stage='508c', arm=r['arm508'], context=ARMS[r['arm508']], levy=LEVY.get(r['variant'], 'full'), policy=parts[1], scenario=parts[2], variant=r['variant'],
               run_size=r['paths'], seed=r['seed'], paths=r['paths'], horizon=r.get('horizon', ''), window_arm='', cell=r['cell'], source=r['_source'])
    row.update({name: r.get(src, '') for name, src in LEVERS.items()})
    for o in OUTCOMES:
        v = r.get(o['source'], '')
        if o['name'] == 'never_six_pct' and v != '':
            v = f'{100.0 - float(v):.10g}'
        row[o['name']] = v
    return row


def build(rows_files, over_files=()):
    by, inputs, lacking = collect(rows_files, over_files)
    rows = sorted((export_row(r) for r in by.values()), key=lambda r: tuple(r[c] for c in ('arm', 'cell', 'seed', 'paths')))
    levers = [a['name'] for a in AXES if a['kind'] in ('ordered', 'category')]
    keys = [tuple(r[c] for c in ['arm', 'seed'] + levers) for r in rows]
    if len(set(keys)) != len(keys):
        raise SystemExit('two rows share every lever and seed: a lever is missing from the table')
    empty = [o['name'] for o in OUTCOMES if all(r[o['name']] == '' for r in rows)]
    partial = {o['name']: sum(r[o['name']] == '' for r in rows) for o in OUTCOMES if o['name'] not in empty and any(r[o['name']] == '' for r in rows)}
    man = dict(brief='508c', made_by='525c', rows=len(rows), columns=COLUMNS, axes=AXES, outcome_columns=[o['name'] for o in OUTCOMES if o['name'] not in empty],
               flags={}, outcomes={o['name']: dict({k: o[k] for k in ('source', 'label', 'unit', 'better')}, past_year_30=o['name'] not in WITHIN_30) for o in OUTCOMES},
               merge_arms=dict(name='508c', lever='rule', label='assessment rule', values=RULES), lien_note=LIEN_NOTE, arms_note="The control is the end-point rule without the new design's levers.",
               not_filled=empty, partly_filled=partial, inputs_lacking=lacking, inputs=inputs, arms=ARMS,
               statement='Regions outside the grid are unknown, not failed. The grid is the cells listed here; a cell absent from the export was not run.')
    return rows, man


def write(rows, man, out):
    out = Path(out)
    out.mkdir(parents=True, exist_ok=True)
    text = io.StringIO(newline='')
    w = csv.DictWriter(text, fieldnames=COLUMNS, lineterminator='\n')
    w.writeheader()
    w.writerows(rows)
    with open(out / 'cells.csv.gz', 'wb') as raw, gzip.GzipFile(filename='', mode='wb', fileobj=raw, mtime=0) as gz:      # no time and no name in the header
        gz.write(text.getvalue().encode())
    (out / 'manifest.json').write_text(json.dumps(man, indent=1) + '\n')


def main(argv=None):
    ap = argparse.ArgumentParser()
    ap.add_argument('--rows', nargs='+', required=True)
    ap.add_argument('--over', nargs='*', default=[])
    ap.add_argument('--out', default=str(HERE))
    a = ap.parse_args(argv)
    rows, man = build(a.rows, a.over)
    write(rows, man, a.out)
    print(f'{len(rows)} rows, {len(man["outcome_columns"])} outcome columns, not filled: {man["not_filled"]}, partly filled: {sorted(man["partly_filled"])} -> {a.out}')


if __name__ == '__main__':
    main()
