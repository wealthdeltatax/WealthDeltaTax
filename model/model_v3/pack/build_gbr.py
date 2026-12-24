"""Builds data/country-packs/GBR from the held files (brief 048c). A data tool, not core: run once from the repo root and commit the output.

    python3 -B -I model/model_v3/pack/build_gbr.py

Writes the nine CSV files, manifest.json and NOTICE.md, copies data/jst/jst_r6.json unchanged to GBR/source/, and rewrites the x1_pointers and
x1_skipped parts of levers.json's pack_mappings. Numbers are computed from the held sheets and rounded to the precision the register prints them at
(percent shares one decimal, receipts two, pounds whole) so X1 can compare them exactly; a value no sheet gives is left out, never filled. A re-run gives
byte-identical files. No test beyond the hash check of test_pack.py.
"""
import csv
import hashlib
import json
import shutil
import subprocess
from pathlib import Path

import numpy as np
import openpyxl

ROOT = Path(__file__).resolve().parents[3]
OUT = ROOT / 'data' / 'country-packs' / 'GBR'
WEALTH, REVENUE, ETB = 'data/rates/totalwealthtables.xlsx', 'data/rates/Revenue composition spreadsheet.xlsx', 'data/uk-source-workbooks/etbreferencetablesfye202324final.xlsx'
HOUSING = 'literature/Housing affordability in England and Wales 2025.pdf'
CELLS, COMP = 'research/tables/104r-parameter-map-design/104r-parameter-map-design-cell-weights.csv', 'research/tables/102r-parameter-map-stocks-and-cells/band_composition_by_pack_band.csv'   # 109c: held derived files (derive_bands_stages.py, 104r)
DECILES = 'results/kernel-wiring/kernel-wiring-decile-composition.csv'   # 115c: the held derived file (decile_composition.py, WAS Round 8 Table 2.2)
JSTX, REF_YEAR = 'data/rates/JSTdatasetR6.xlsx', 2019   # REF_YEAR: v2's exp_ref_year
SCHEMA = {'returns': 'year eq_tr housing_tr bond_tr capital_tr cpi gdp_pc', 'wealth_distribution': 'variable band value unit basis year',
          'wealth_tail': 'series year value unit low high basis', 'receipts': 'line fiscal_year pct_gdp gbp_bn basis',
          'household_incidence': 'variable group tax value unit fiscal_year basis', 'tax_rules': 'rule tax_year subject lower upper rate amount flag',
          'public_expenditure': 'function fiscal_year pct_gdp gbp_bn basis', 'cell_weights': 'band stage persons max_rounding basis',
          'band_composition': 'band class value unit basis year', 'decile_composition': 'decile band class value unit basis year'}
KEY = {'wealth_distribution': 'variable band', 'wealth_tail': 'series year', 'receipts': 'line', 'household_incidence': 'variable group tax'}
SKIP = {'derived from the return series, checked by the model not stored': ['I-D1c', 'I-D1d', 'I-D1e'] + [f'I-H6{c}' for c in 'abcdefghi'],
        'needs W_min, a register input, so no pack row': [f'I-H2a{i}' for i in range(1, 8)],
        'no held sheet gives the HMRC series': ['I-D7d'],
        'data not in the repo (register In repo cell says no)': ['I-D4d', 'I-D4f', 'I-W5c', 'I-W5d', 'I-T1a', 'I-T1b', 'I-T1e'] + [f'I-H1{c}' for c in 'abcdefghij'] + [f'I-T7{c}' for c in 'abcdef']}
ROWS, POINTERS, BOOKS = {d: [] for d in SCHEMA}, {}, {}


def sheet(path, name):
    BOOKS[path] = BOOKS.get(path) or openpyxl.load_workbook(ROOT / path, read_only=True, data_only=True)
    return [list(r) for r in BOOKS[path][name].iter_rows(values_only=True)]


def txt(x):
    return '' if x is None else f'{x:.6f}'.rstrip('0').rstrip('.') if isinstance(x, float) else str(x)


def add(ds, ids, **cells):
    """One pack row; `ids` are the register rows that point at it (X1)."""
    ROWS[ds].append([cells.get(c, '') for c in SCHEMA[ds].split()])
    col = 'pct_gdp' if ds == 'receipts' else 'value'
    for i in ids:
        POINTERS[i] = [ds, {k: int(cells[k]) if str(cells.get(k)).isdigit() else (cells.get(k) or None) for k in KEY.get(ds, '').split()}, col]


def returns():
    j = json.loads((OUT / 'source' / 'jst_r6.json').read_text(encoding='utf-8'))['countries']['GBR']
    for k, y in enumerate(j['years']):
        if y <= 2019:    # the return sample ends in 2019 (author, 2026-11-18)
            v = {s: j['series'][s][k] for s in ('eq_tr', 'housing_tr', 'bond_tr', 'capital_tr', 'cpi', 'rgdpmad')}
            ROWS['returns'].append([y] + [txt(None if v[s] is None else v[s] * (100 if s.endswith('_tr') else 1)) for s in v])
    # 070c. gdp_pc is JST rgdpmad (real GDP per head, as published, level) and the reference expenditure is JST expenditure over gdp in 2019 (v2's exp_ref_year);
    # both are read from JSTdatasetR6.xlsx, Sheet1, the GBR row of the year, and must equal the json the loader copies (a held sheet, no number from memory).
    x = [r for r in sheet(JSTX, 'Sheet1')]
    h, gbr = x[0], {r[0]: r for r in x[1:] if r[2] == 'GBR'}
    cell = lambda y, c: gbr[y][h.index(c)]
    assert all(cell(y, 'rgdpmad') == j['series']['rgdpmad'][j['years'].index(y)] for y in range(1870, 2020)) and cell(2019, 'expenditure') == j['series']['expenditure'][j['years'].index(2019)]
    ROWS['public_expenditure'].append(['total', str(REF_YEAR), txt(round(100 * cell(REF_YEAR, 'expenditure') / cell(REF_YEAR, 'gdp'), 2)), '', 'outturn'])


def wealth():
    t = sheet(WEALTH, 'Table 2.2')
    at = lambda b, ds: sum(t[2 + 10 * b + d][10] for d in ds)   # block 0 total, 1 property, 2 financial, 4 pension; rows are deciles 1 to 10
    bands = {'D4-5': [4, 5], 'D6-7': [6, 7], 'D8-9': [8, 9], 'D10': [10]}
    row = lambda var, band, v, unit, ids: add('wealth_distribution', ids, variable=var, band=band, value=txt(v), unit=unit, basis='household', year='2020-22')
    for band, ds, ids in zip(bands, bands.values(), [('I-D9e',), ('I-D9f', 'I-T6h'), ('I-D9g', 'I-T6i'), ('I-D9h', 'I-T6j')]):
        row('net_financial_share', band, round(100 * at(2, ds) / at(0, ds), 1), 'pct_of_band', ids)
    row('pension_share', 'all', round(100 * at(4, range(1, 11)) / at(0, range(1, 11)), 1), 'pct_of_band', ('I-W5e',))
    for band, ids in zip(list(bands)[1:], ['I-T6b', 'I-T6c', 'I-T6d']):
        row('pension_share', band, round(100 * at(4, bands[band]) / at(0, bands[band]), 1), 'pct_of_band', (ids,))
    for band, ids in zip(list(bands)[1:], ['I-T6e', 'I-T6f', 'I-T6g']):
        row('property_share', band, round(100 * at(1, bands[band]) / at(0, bands[band]), 1), 'pct_of_band', (ids,))
    for band, ids in zip(bands, ['I-T4a', 'I-T4b', 'I-T4c', 'I-T4d']):
        row('gain_bearing_wealth', band, round((at(1, bands[band]) + at(2, bands[band])) / 1000), 'gbp_bn', (ids,))
    # 067c, the base's inputs. wealth_total: Table 2.2 block 0 (GBP million, April 2020 to March 2022) over the deciles, 'all' is Table 2.1 row 8 (GBP bn, as printed).
    t1 = sheet(WEALTH, 'Table 2.1')
    assert t1[7][1].startswith('Total Wealth (including Pr') and t1[28][1].startswith('Total Wealth (including Pr') and 'Aggregate' in t1[3][0] and 'Weighted' in t1[24][0]
    for d in range(1, 11):
        row('wealth_total', f'D{d}', round(at(0, [d]) / 1000, 3), 'gbp_bn', ())
    row('wealth_total', 'all', t1[7][-1], 'gbp_bn', ())
    # households: Table 2.1 row 29 (weighted frequency, total wealth including pensions); a decile holds a tenth of the households by definition, so D1 to D10 are
    # the printed total over ten (the tables print no count per decile). Adults are not in any held table by decile, so no adults rows (the guru's 067c question, answered).
    for b in [f'D{d}' for d in range(1, 11)] + ['all']:
        row('households', b, round(t1[28][-1] / 1000 / (1 if b == 'all' else 10), 1), 'thousand', ())
    # median house price: the ONS bulletin 'Housing affordability in England and Wales: 2025', England, year ending Sept 2025, all dwellings (GBP 300,000); checked against the PDF text.
    pdf = subprocess.run(['pdftotext', '-layout', str(ROOT / HOUSING), '-'], capture_output=True, text=True, check=True).stdout
    assert 'the median average home in England, at \u00a3300,000' in pdf
    add('wealth_distribution', (), variable='median_house_price', band='all', value='300000', unit='gbp', basis='adult', year='YE Sep 2025')
    # gdp: 'Total revenues' sheet, GDP column, GBP bn nominal, mean of financial years 2020-21 and 2021-22 (the survey's April 2020 to March 2022); income-year basis as the wealth rows.
    rv = sheet(REVENUE, 'Total revenues')
    g = {r[0]: r[6] for r in rv if r and r[0] in ('2020-21', '2021-22')}
    assert len(g) == 2 and all(isinstance(v, float) for v in g.values())
    row('gdp', 'all', round(sum(g.values()) / 2, 2), 'gbp_bn', ())


def cells():
    """109c. cell_weights: persons by pack band and stage as 104r prints them (a person-based proxy: persons 16+ placed by household wealth, not households). band_composition:
    the 102r shares of band net wealth, April 2020 to March 2022, one decimal as printed; debt is netted inside property and net financial by the survey, so no debt row."""
    for r in csv.DictReader(open(ROOT / CELLS, newline='', encoding='utf-8')):
        ROWS['cell_weights'].append([r['pack_band'], r['stage'], r['persons'], r['max_rounding'], 'person-based proxy: persons 16+ by household wealth band, WAS Round 8'])
    for r in csv.DictReader(open(ROOT / COMP, newline='', encoding='utf-8')):
        if r['round'] == 'April 2020 to March 2022':
            ROWS['band_composition'] += [[r['pack_band'], c, txt(round(float(r['share_' + k + '_pct']), 1)), 'pct_of_band', 'household', '2020-22'] for c, k in
                                         (('property', 'property'), ('net_financial', 'financial'), ('physical', 'physical'), ('pension', 'pension'))]
    tail = '; D10b and the Rich List tiers take this mix (assumption: the survey misses business wealth)'       # 115c: ten deciles, shares of decile net wealth as held, negatives included
    for r in csv.DictReader(open(ROOT / DECILES, newline='', encoding='utf-8')):
        ROWS['decile_composition'] += [[r['decile'], r['band'], c, f"{float(r[c + '_pct']):.2f}", 'pct_of_decile', 'household' + (tail if r['decile'] == 'D10' else ''), '2020-22']
                                       for c in ('property', 'net_financial', 'physical', 'pension')]


def tail():
    want = {'shweal_p99p100_992_j': ('wid_top1', 'I-W7a'), 'shweal_p90p100_992_j': ('wid_top10', 'I-W7b')}
    with open(ROOT / 'data/wid/wid_long.csv', newline='', encoding='utf-8') as fh:
        for r in csv.DictReader(fh):
            if r['country'] == 'GB' and r['series_key'] in want and r['year'] in ('2000', '2010', '2024'):
                name, rid = want[r['series_key']]
                add('wealth_tail', (rid,) if r['year'] == '2024' else (), series=name, year=r['year'], value=txt(round(100 * float(r['value']), 1)), unit='pct_wealth', basis='adult')
    ROWS['wealth_tail'].sort(key=lambda r: (r[0], int(r[1])))


REAL = 'results/308c-current-system-comparator/inputs-real.csv'   # 389c: OBR EFO October 2026, Table A.5 over Table A.3 GDP (378c, 377r), 2025-26 outturn, National Accounts basis
OUTTURN = {'income_tax': 'b0_income_tax', 'nics': 'b0_nics', 'vat': 'b0_vat', 'corporation_tax': 'b0_corporation_tax', 'business_rates': 'b0_business_rates', 'council_tax': 'b0_council_tax',
           'cgt': 'b0_cgt', 'iht': 'b0_iht', 'stamp_duties': 'b0_stamp_duties'}
OUTTURN_GBP = {'stamp_property': 16.6, 'stamp_shares': 4.7,   # the two parts of stamp duties (GBP bn, 21.3 in all; inputs-real.csv b0_stamp_duties label)
               'fuel_duty': 24.6}                              # 404c: EFO October 2026 Table A.5 fuel duties, GBP bn (OA-20261213-01; inputs-real.csv holds no fuel line)
OUTTURN_REAL_GBP = {'paye': 'it_paye', 'self_assessment': 'it_sa'}   # 404c: GBP bn rows of inputs-real.csv (EFO Table A.5, income tax components)
TOTAL_HMRC = ('income_tax', 'nics', 'vat', 'corporation_tax', 'fuel_duty', 'cgt', 'iht', 'stamp_duties')


def receipts():
    """404c: every 2025-26 line is the OBR EFO October 2026 outturn, National Accounts basis (Table A.5 over Table A.3 GDP, 3,070 bn), three decimals; none is a forecast.
    389c rebased eleven lines; 404c adds paye, self_assessment and fuel_duty (GBP bn over GDP). The table's other income-tax adjustments (-5.2 bn, it_other in inputs-real.csv) are not a pack line: paye + self_assessment exceeds income_tax by them, and levers.json `parts_tol` says so for income_tax.
    total_hmrc and total_current are the pack's own sums, not the EFO aggregates (the EFO's 1,105 bn National Accounts taxes and 1,231 bn current receipts have other contents; OA-20261213-01):
    total_hmrc = income_tax + nics + vat + corporation_tax + fuel_duty + cgt + iht + stamp_duties (the eight HMRC heads the pack holds); total_current = total_hmrc + business_rates + council_tax."""
    real = {r['id']: r for r in csv.DictReader(open(ROOT / REAL, newline='', encoding='utf-8'))}
    gdp = float(real['gdp']['real_central'])
    value = {k: float(real[i]['real_central']) for k, i in OUTTURN.items()}
    value.update({k: 100 * float(real[i]['gbp_bn']) / gdp for k, i in OUTTURN_REAL_GBP.items()})
    value.update({k: 100 * g / gdp for k, g in OUTTURN_GBP.items()})
    value = {k: round(v, 3) for k, v in value.items()}                     # each line to three decimals first: the totals are sums of the printed lines
    value['total_hmrc'] = round(sum(value[k] for k in TOTAL_HMRC), 3)
    value['total_current'] = round(value['total_hmrc'] + value['business_rates'] + value['council_tax'], 3)
    lines = zip('income_tax paye self_assessment nics vat corporation_tax fuel_duty cgt iht stamp_duties stamp_property stamp_shares business_rates council_tax total_hmrc total_current'.split(), 'abcdefghijklmnop')
    for line, k in lines:
        ids = ('I-T3' + k,) + (('I-D7b',) if line == 'corporation_tax' else ())
        add('receipts', ids, line=line, fiscal_year='2025-26', pct_gdp=txt(value[line]), basis='outturn')


DECILE_TAXES = (('income_tax', [f'I-H9{c}' for c in 'abcdefghij']), ('nics', [f'I-H10{c}' for c in 'abcdefghij']), ('vat', [f'I-H11{c}' for c in 'abcdefghij']))


def etb_shares(table, tax):
    """315c: the share (percent, two decimals) of a tax borne by each of ten income deciles of households, from an ETB table's averages times its household counts. NICs are the employee line plus
    employers' NICs allocated by wages and salaries (borne by the employee as lower pay; the ONS's own allocation of employers' NI is by consumption); a suppressed cell ('..') counts as zero."""
    t = sheet(ETB, table)
    find = lambda lab: next(r for r in t if str(r[1]).startswith(lab) or str(r[0]).startswith(lab))[2:12]
    num = lambda xs: np.array([x if isinstance(x, (int, float)) else 0.0 for x in xs], float)
    hh = num(find('Number of households'))
    if tax == 'nics':
        emp = num(find('National Insurance')) * hh
        wag = num(find('Wages and salaries')) * hh
        er = num(find("Employers' N")) * hh
        paid = emp + er.sum() * wag / wag.sum()
    else:
        paid = num(find({'income_tax': 'Income Tax', 'vat': 'Value Added'}[tax])) * hh
    return [round(float(x), 2) for x in 100 * paid / paid.sum()]


def incidence():
    t = sheet(ETB, 'Table 2b')
    find = lambda lab, tb=t: next(r for r in tb if str(r[1]).startswith(lab) or str(r[0]).startswith(lab))[2:12]
    hh, gross, direct, indirect = (find(x) for x in ('Number of households', 'Gross income', 'Total direct', 'Total indirect'))
    row = lambda var, grp, tax, v, unit, ids, basis='equivalised_disposable': add('household_incidence', ids, variable=var, group=grp, tax=tax, value=txt(v), unit=unit, fiscal_year='2023-24', basis=basis)
    for d, c in enumerate('klmnopqrst'):
        row('total_tax', f'D{d + 1}', '', direct[d] + indirect[d], 'gbp_per_household_year', (f'I-H1{c}',))
        row('gross_income', f'D{d + 1}', '', gross[d], 'gbp_per_household_year', (f'I-H3{c}',))
    for tax, lab, ids in (('council_tax', 'Council Tax an', ('I-D6a', 'I-D6h')), ('business_rates', 'Commercial and', ('I-D6o', 'I-D6p'))):
        paid = [a * b for a, b in zip(find(lab), hh)]
        row('tax_share_top_decile', 'D10', tax, round(100 * paid[9] / sum(paid), 1), 'pct_of_tax', ids[:1])
        row('tax_share_bottom_five', 'D1-5', tax, round(100 * sum(paid[:5]) / sum(paid), 1), 'pct_of_tax', ids[1:])
    c = sheet(ETB, 'Table 2c')
    stamp = next(r for r in c if str(r[1]).startswith('Stamp Duty'))
    nh = next(r for r in c if str(r[1]).startswith('Number of households'))
    row('tax_share_top_decile', 'D10', 'stamp_property', round(100 * stamp[11] * nh[11] / (stamp[12] * nh[12]), 1), 'pct_of_tax', ('I-D6q',), 'original')
    for tax, ids in DECILE_TAXES:                                                   # 315c: the decile split of income tax, NICs and VAT (central: Table 2b)
        for d, i in enumerate(ids):
            row('tax_share_decile', f'D{d + 1}', tax, etb_shares('Table 2b', tax)[d], 'pct_of_tax', (i,))
    t16 = next(r for r in sheet(ETB, 'Table 16') if str(r[0]).strip() == '2023/24')
    row('share_receiving_net_benefit', 'all', '', t16[1], 'pct_individuals', ('I-H2b',))


def write(name, rows):
    with open(OUT / name, 'w', newline='', encoding='utf-8') as fh:
        csv.writer(fh, lineterminator='\n').writerows([SCHEMA[name[:-4]].split()] + rows)


BUILT = '2026-11-21'
NOTES = 'Pack values are as published; the model expresses them in 2025-26 prices (base_year, stage C1).'
FROM = {'returns': ['model_v2/jst_r6.json'], 'public_expenditure': ['model_v2/jst_r6.json'], 'wealth_distribution': [WEALTH, REVENUE, HOUSING], 'wealth_tail': ['model_v2/wid_out/wid_long.csv'], 'receipts': [REAL],
        'household_incidence': [ETB], 'cell_weights': [CELLS], 'band_composition': [COMP], 'decile_composition': [DECILES]}   # dataset -> the repo file it is read from; a dataset with no source file carries the build date


def added(path):
    """The day a source file entered the repository, following renames (the oldest add commit)."""
    out = subprocess.run(['git', 'log', '--follow', '--diff-filter=A', '--format=%as', '--', path], cwd=ROOT, capture_output=True, text=True, check=True).stdout.split()
    assert out, f'{path} is not in git history'
    return out[-1]


def retrieved(ds):
    return min(added(p) for p in FROM[ds]) if ds in FROM else BUILT


def main():
    (OUT / 'source').mkdir(parents=True, exist_ok=True)
    shutil.copyfile(ROOT / 'data/jst/jst_r6.json', OUT / 'source' / 'jst_r6.json')
    for f in (returns, wealth, tail, receipts, incidence, cells):
        f()
    src = {'returns': ('JST Macrohistory R6, model_v2/jst_r6.json (series incl. rgdpmad, real GDP per head)', 'cite-only', 'JST R6'), 'wealth_distribution': ('ONS WAS Round 8, totalwealthtables.xlsx Tables 2.1, 2.2; ONS Housing affordability 2025 (median price); IFS Revenue composition, Total revenues (GDP)', 'cite-only', 'WAS Round 8'),
           'wealth_tail': ('WID.world, model_v2/wid_out/wid_long.csv', 'cite-only', 'WID 2026-10-16'), 'receipts': ('OBR EFO October 2026 Table A.5 over Table A.3 GDP, 2025-26 outturn, National Accounts basis (via results/308c-current-system-comparator/inputs-real.csv): 11 lines; IFS Revenue composition spreadsheet, % GDP (cash), forecast: paye, self_assessment, fuel_duty, total_hmrc, total_current', 'cite-only', 'OBR EFO October 2026 (outturn); EFO March 2023 (five lines, forecast)'),
           'household_incidence': ('ONS effects of taxes and benefits FYE 2024, Tables 2b, 2c, 16', 'ogl-v3', 'ETB FYE 2024'), 'tax_rules': ('none held', 'unverified', 'none'),
           'public_expenditure': ('JST Macrohistory R6, model_v2/jst_r6.json (expenditure over gdp, 2019)', 'cite-only', 'JST R6'),
           'cell_weights': ('ONS WAS Round 8 economic status by wealth band, via 102r and 104r cell_weights.csv (persons 16+, a person-based proxy)', 'cite-only', 'WAS Round 8'),
           'band_composition': ('ONS WAS Round 8, totalwealthtables.xlsx Table 2.2, via 102r band_composition_by_pack_band.csv', 'cite-only', 'WAS Round 8'),
           'decile_composition': ('ONS WAS Round 8, totalwealthtables.xlsx Table 2.2, via docs/model-v3/kernel-wiring/decile_composition.csv (112r)', 'cite-only', 'WAS Round 8')}
    files = []
    for ds in SCHEMA:
        write(ds + '.csv', ROWS[ds])
        files.append({'name': ds + '.csv', 'dataset': ds, 'sha256': hashlib.sha256((OUT / (ds + '.csv')).read_bytes()).hexdigest(), 'rows': len(ROWS[ds]),
                      'source': src[ds][0], 'licence': src[ds][1], 'retrieved': retrieved(ds), 'vintage': src[ds][2]})
    (OUT / 'manifest.json').write_text(json.dumps({'country': 'GBR', 'currency': 'GBP', 'base_year': '2025-26', 'pack_version': 3, 'built': BUILT,
                                                                       'notes': NOTES, 'files': files}, indent=1) + '\n', encoding='utf-8')
    (OUT / 'NOTICE.md').write_text('# GBR pack notice\n\nContains public sector information licensed under the Open Government Licence v3.0 (ONS). JST Macrohistory R6 is CC BY-NC-SA 4.0 '
                                   '(Jorda, Schularick and Taylor): cite only, non-commercial. IFS and WID rows are cite only. The pack stays a private input of the repo.\n\n'
                                   'Each file\'s `retrieved` date is the day its source file entered this repository (git history, renames followed); a file with no source file carries the build date.\n\n'
                                   'wealth_distribution.csv base rows (brief 067c): wealth_total D1 to D10 from totalwealthtables.xlsx Table 2.2 (block 1, last column, GBP million, over 1000) and all from Table 2.1 row 8; '
                                   'households from Table 2.1 row 29 (weighted frequency, 26,991,000), each decile the total divided by ten (a decile holds a tenth of households by definition; no table prints a count per decile); '
                                   'no adults rows (no held table gives adults by decile); median_house_price GBP 300,000 is England, year ending Sept 2025, all dwellings, from `Research/Housing affordability in England and Wales 2025.pdf` '
                                   '(the existing-dwelling median in `medianpricepaidforadministrativegeographiesexisting.xlsx` table 1a is GBP 297,000); gdp is the mean of financial years 2020-21 (2,085.204) and 2021-22 (2,337.757) '
                                   'GBP bn in `Revenue composition spreadsheet.xlsx` sheet Total revenues, column G, nominal as published. The file is cite only because the GDP series comes from the IFS spreadsheet.\n\n'
                                   'returns.csv gdp_pc (brief 070c) is the JST series rgdpmad, real GDP per head, a level in the units JST publishes (the repo\'s description of the variable says Maddison, 1990 USD; the held file carries no unit label), '
                                   'JSTdatasetR6.xlsx Sheet1, GBR rows 1870 to 2019 (2019 is row 1510). public_expenditure.csv holds one row, function total, fiscal_year 2019 (a calendar year, v2\'s exp_ref_year): '
                                   'pct_gdp is 100 x JST expenditure over gdp, 2019, cells expenditure 830.452 and gdp 2,255.283, = 36.82. JST is used first, as v2 did. '
                                   'Cross-check, not stored: PSS_May_2024_TES_UPDATED.xlsx Data_for_charts, Total Managed Expenditure over Nominal GDP is 39.58 for 2019-20 (888.4 / 2,244.5) and 39.48 for 2018-19; '
                                   'JST general government expenditure and TME differ in definition and in calendar against fiscal year. gbp_bn is left empty: the JST description calls the unit millions but the GBR values are billions.\n\n'
                                   'cell_weights.csv and band_composition.csv (brief 109c, pack_version 2) are read from the held derived files `docs/research/data/104r/cell_weights.csv` and `docs/research/data/102r/band_composition_by_pack_band.csv`. '
                                   'cell_weights are persons aged 16+ placed by household wealth band and economic stage (retired, or not retired = working, unemployed and inactive not retired): a person-based proxy, not households; max_rounding is the 102r bound in persons. '
                                   'band_composition holds the shares of band net wealth, April 2020 to March 2022, one decimal as printed (they sum to 100 within 0.5); there is no debt row because the survey nets debt inside property and net financial wealth.\n\n'
                                   'decile_composition.csv (brief 115c, pack_version 3) is read from the held derived file `docs/model-v3/kernel-wiring/decile_composition.csv` (112r): the shares of each decile\'s net wealth by class, WAS Round 8 Table 2.2, April 2020 to March 2022, two decimals as held, '
                                   'negative shares included (D1 holds net debt in property and net financial wealth: property -4.72, net financial -104.92, physical 169.46, pension 40.18). Each decile sums to 100 within rounding. '
                                   'receipts.csv (brief 389c, pack_version 3 unchanged) holds each line once, with its own basis. Eleven lines (income_tax, nics, vat, corporation_tax, business_rates, council_tax, cgt, iht, stamp_duties, stamp_property, stamp_shares) are the 2025-26 OUTTURN of the OBR Economic and fiscal outlook October 2026, Table A.5 receipts over Table A.3 nominal GDP (GBP 3,070bn), National Accounts basis, read from `results/308c-current-system-comparator/inputs-real.csv` (378c, from note OA-20261212-03), three decimals; stamp_property and stamp_shares are 16.6 and 4.7 GBP bn over GDP. The nine taxes sum to 30.958% of GDP (31.46 before) and the six of phase 1 to 7.701 (8.11 before). '
                                   '404c: the five lines 389c left at the March 2023 forecast are now the same outturn: paye 280.5, self_assessment 54.1 and fuel_duty 24.6 GBP bn over GDP, The table\'s other income-tax adjustments (-5.2 GBP bn, -0.169 points) are not a pack line: paye + self_assessment exceeds income_tax by them (0.173), and the parts rule carries that as a stated tolerance for income_tax only (0.175). total_hmrc and total_current are the pack\'s own sums (the eight HMRC heads income_tax, nics, vat, corporation_tax, fuel_duty, cgt, iht, stamp_duties; and that plus business_rates and council_tax), not the EFO aggregates (1,105 and 1,231 GBP bn, which have other contents). No 2025-26 line is a forecast.\n\n'
                                   'D10b and the Rich List tiers take the D10 mix: an assumption, stated in the `basis` of the D10 rows (the survey misses business wealth).\n', encoding='utf-8')
    p = ROOT / 'model' / 'model_v3' / 'levers.json'
    text, lev = p.read_text(encoding='utf-8'), json.loads(p.read_text(encoding='utf-8'))
    lev['pack_mappings'].update(x1_pointers=dict(sorted(POINTERS.items())), x1_skipped={i: why for why, ids in SKIP.items() for i in ids})
    cut = text.index(',\n  "pack_mappings"')
    p.write_text(text[:cut] + ',\n  "pack_mappings": ' + json.dumps(lev['pack_mappings'], indent=2).replace('\n', '\n  ') + '\n}\n', encoding='utf-8')


if __name__ == '__main__':
    main()
