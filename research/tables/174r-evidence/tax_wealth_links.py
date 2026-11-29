#!/usr/bin/env python3
"""Brief 206r: how each of nine taxes (share of GDP, cash basis) relates to household wealth to GDP, house prices to GDP and equity prices to GDP.

    python -I research/tables/174r-evidence/tax_wealth_links.py     (run retired_tax_series.py first; deterministic)

Reads retired-tax-gdp-annual-full.csv (this folder), the held IFS workbook (only for nominal GDP, see below), data/uk-wealth-tables/097r/ons_nbs_household_stocks_annual.csv
(series CGRC, S.14+S.15 total net worth B.90, end-year stock, GBP m, 1997-2025) and data/jst/jst_r6.json (UK hpnom, eq_capgain, gdp; ends 2020). Writes next to this script:
  tax-wealth-links.csv   one row per tax x driver x window x form x lag
  tax-steps.csv          per tax: distribution of year-on-year changes in the share (outturn, cash basis) and the largest step
  tax-step-causes.csv    for each tax its largest step and its largest step with a documented policy cause (step computed here; cause text and source from CAUSES below)
  gdp-implied.csv        nominal GDP by financial year implied by the workbook (the check that every tax row implies the same GDP)

Definitions (fixed so the numbers regenerate):
  Taxes     the six of 174r (corporation tax total, CGT, IHT, stamp duties total, business rates, council tax) plus income tax, National Insurance, VAT. Outturn years only.
  GDP       the workbook's own nominal GDP for the financial year: tax in GBP bn (sheet Composition (cash)) divided by its share (sheet % GDP (cash)); the largest difference between
            the rows used is written to gdp-implied.csv (it is 0 to the rounding of the sheet).
  Drivers   W = NBS household net worth (CGRC, end of calendar year 20XX) / GDP of financial year 20XX-YY; H = JST house price index / JST nominal GDP; E = cumulated JST equity price
            change / JST nominal GDP (as 174r). Financial year 20XX-YY is matched to calendar year 20XX. Levels of H and E are scaled to 1.0 in 2010 (arbitrary units); W is a ratio (4.0 = 400 per cent).
  Control   driver 'gdp' = nominal GDP (the workbook's), changes only: it shows how much of a share's change moves with nominal GDP growth itself, which every ratio driver
            shares through its denominator (tax/GDP and wealth/GDP both have GDP below the line).
  Lag       k = 0, 1, 2: the tax share of financial year y is related to the driver of calendar year y - k (the driver leads).
  Forms     level: share_y (percentage points of GDP) on X_{y-k}; change: share_y - share_{y-1} (points) on log X_{y-k} - log X_{y-k-1}.
  Windows   own: every year with both series; common: tax years 2000-01 to 2020-21 for every driver, lag and form (n = 21 each), so the three drivers are compared on the same years.
  Inference OLS slope with the 95 per cent interval from the classical standard error and from a Newey-West (Bartlett) standard error with lag floor(4 (n/100)^(2/9)); t critical value with n - 2 degrees of freedom.
            The HAC interval is the one used for 'excludes zero'; with n about 20 to 40 it is still optimistic. slope_per_sd is the slope times the sample standard deviation of X.
"""
import csv
import json
import sys
from pathlib import Path

import numpy as np
import openpyxl
from scipy import stats as sps

ROOT = Path(__file__).resolve().parents[3]
HERE = Path(__file__).resolve().parent
XLSX = ROOT / 'data/rates/Revenue composition spreadsheet.xlsx'
NBS = ROOT / 'data/uk-wealth-tables/097r/ons_nbs_household_stocks_annual.csv'
JST = ROOT / 'data/jst/jst_r6.json'
NINE = ['corporation_tax', 'capital_gains_tax', 'inheritance_tax', 'stamp_duties_total', 'business_rates', 'council_tax', 'income_tax', 'national_insurance', 'vat']
COMMON = (2000, 2020)


# (tax, kind, financial-year start of the step's end year, cause, status, source). kind 'largest' must equal the computed largest absolute step (asserted).
# status: 'sheet' = stated in the workbook's notes; 'obr-read' = stated on an OBR page read for 206r on 2026-11-29; 'hansard-read' = Hansard read for 206r; 'via-174r' = the OBR statement as recorded in
# 174r-retired-tax-trends.md section 4 (not re-read for 206r); 'basis' = visible in the data (cash against national accounts); 'none' = not stated in any source read (no cause is inferred).
CAUSES = [
    ('corporation_tax', 'largest', 1991, 'not stated in the workbook notes or in the OBR pages read', 'none', ''),
    ('corporation_tax', 'policy', 2008, 'OBR: onshore corporation tax fell 0.6 points of GDP in 2008-09 "partly following" the main rate cut from 30% to 28%', 'via-174r', 'OBR WP15 (Mee 2020), as recorded in 174r note section 4'),
    ('capital_gains_tax', 'largest', 2009, 'OBR: the sharp 2009-10 base fall reflects the financial crisis and the unwinding of forestalling around the abolition of taper relief', 'via-174r', 'OBR Tax by tax, CGT, as recorded in 174r note section 4'),
    ('capital_gains_tax', 'policy', 2009, 'as above (forestalling reversal after the 2008 rate and taper-relief change)', 'via-174r', 'as above'),
    ('inheritance_tax', 'largest', 2008, 'not stated in the sources read; OBR (via 174r) attributes the later rise to asset prices and the frozen nil-rate band, which is a drift, not a step', 'none', ''),
    ('inheritance_tax', 'policy', None, 'no step with a documented policy cause found', 'none', ''),
    ('stamp_duties_total', 'largest', 2008, 'OBR: property prices and transactions fell in the financial crisis (market, not policy)', 'via-174r', 'OBR Tax by tax, property transaction taxes, as recorded in 174r note section 4'),
    ('stamp_duties_total', 'policy', None, 'no step with a documented policy cause found in the sources read', 'none', ''),
    ('business_rates', 'largest', 2020, 'pandemic reliefs (174r note: 0.96 in 2020-21)', 'via-174r', '174r note section 3.1; the relief schemes themselves were not re-read'),
    ('business_rates', 'policy', 2020, 'as above', 'via-174r', 'as above'),
    ('council_tax', 'largest', 1991, 'not stated in the workbook notes; the sheet label spans domestic rates, community charge and council tax, so a regime change is possible but is not documented in the notes read', 'none', ''),
    ('council_tax', 'policy', None, 'no step with a documented policy cause found in the sources read', 'none', ''),
    ('income_tax', 'largest', 1979, 'June 1979 Budget: basic rate cut from 33% to 30%, top rate on earned income from 83% to 60%, higher-rate threshold from 8,000 to 10,000 pounds (the same Budget raised VAT, see VAT). The sheet states that pre-1999-00 income tax comes from private correspondence and is not consistent with ONS series RURC', 'hansard-read', 'HC Deb 12 June 1979 vol 968 (income tax); workbook note row 82'),
    ('income_tax', 'policy', 1979, 'as above', 'hansard-read', 'as above'),
    ('national_insurance', 'largest', 2007, 'cash-basis step with no counterpart on the national accounts basis (see basis_note): a timing difference between the two sheets, not a rate change', 'basis', 'workbook sheets % GDP (cash) and % GDP (national accounts)'),
    ('national_insurance', 'policy', 2016, 'OBR: abolition of the contracting-out rebate raised receipts by around 0.3 points of GDP in 2016-17', 'obr-read', 'OBR Tax by tax, National insurance contributions'),
    ('vat', 'largest', 2020, 'OBR: consumer spending fell more steeply than GDP in the pandemic (receipts fell in cash and as a share of GDP); a deferral scheme and a 5% rate for hospitality from July 2020 also applied', 'obr-read', 'OBR Tax by tax, VAT'),
    ('vat', 'policy', 1979, 'June 1979 Budget: one unified VAT rate of 15% in place of two rates, effective the following Monday (18 June 1979 by inference from the statement date)', 'hansard-read', 'HC Deb 12 June 1979 vol 968 (indirect taxation)'),
]


def gdp_implied():
    """{financial year start: GBP bn} from the workbook, and the largest disagreement between rows (GBP bn)."""
    wb = openpyxl.load_workbook(XLSX, data_only=True)
    c, s = wb['Composition (cash)'], wb['% GDP (cash)']
    out, worst = {}, 0.0
    for col in range(2, s.max_column + 1):
        y = s.cell(3, col).value
        if not (isinstance(y, str) and len(y) == 7 and y[4] == '-') or str(s.cell(2, col).value).strip().lower() != 'outturn':
            continue
        vals = [c.cell(r, col).value / s.cell(r, col).value for r in (4, 8, 9, 50) if s.cell(r, col).value]
        out[int(y[:4])] = vals[0]
        worst = max(worst, max(vals) - min(vals))
    return out, worst


def drivers(gdp):
    nbs = {int(r['period']): float(r['value']) for r in csv.DictReader(NBS.open(encoding='utf-8')) if r['series_id'] == 'CGRC' and r['value']}
    w = {y: nbs[y] / 1000.0 / gdp[y] for y in nbs if y in gdp}                      # GBP m -> bn over GBP bn
    c = json.loads(JST.read_text(encoding='utf-8'))['countries']['GBR']
    yrs, s = c['years'], c['series']
    h, e, idx = {}, {}, 1.0
    for i, y in enumerate(yrs):
        if s['eq_capgain'][i] is not None:
            idx *= 1.0 + float(s['eq_capgain'][i])
        if s['gdp'][i] and s['hpnom'][i]:
            h[y] = float(s['hpnom'][i]) / float(s['gdp'][i])
        if s['gdp'][i] and s['eq_capgain'][i] is not None:
            e[y] = idx / float(s['gdp'][i])
    h = {y: v / h[2010] for y, v in h.items()}
    e = {y: v / e[2010] for y, v in e.items()}
    return {'wealth': w, 'house': h, 'equity': e, 'gdp': dict(gdp)}


def hac_ci(x, y, alpha=0.05):
    """OLS slope with classical and Newey-West 95% intervals, r, r2."""
    n = len(x)
    X = np.column_stack([np.ones(n), x])
    b = np.linalg.lstsq(X, y, rcond=None)[0]
    u = y - X @ b
    xtx_i = np.linalg.inv(X.T @ X)
    se_ols = float(np.sqrt(u @ u / (n - 2) * xtx_i[1, 1]))
    L = int(np.floor(4 * (n / 100.0) ** (2.0 / 9.0)))
    S = (X * u[:, None]).T @ (X * u[:, None])
    for l in range(1, L + 1):
        G = (X[l:] * u[l:, None]).T @ (X[:-l] * u[:-l, None])
        S += (1 - l / (L + 1.0)) * (G + G.T)
    V = xtx_i @ S @ xtx_i * n / (n - 2)
    se_hac = float(np.sqrt(V[1, 1]))
    t = float(sps.t.ppf(1 - alpha / 2, n - 2))
    r = float(np.corrcoef(x, y)[0, 1])
    return b[1], b[1] - t * se_ols, b[1] + t * se_ols, b[1] - t * se_hac, b[1] + t * se_hac, r, r * r


def pair(share, X, k, form, window):
    """Aligned lists (x, y, first, last) for tax year y and driver year y - k."""
    ys = []
    for y in sorted(share):
        if window == 'common' and not COMMON[0] <= y <= COMMON[1]:
            continue
        if form == 'level':
            ok = (y - k) in X
        else:
            ok = (y - 1) in share and (y - k) in X and (y - k - 1) in X
        if ok:
            ys.append(y)
    if form == 'level':
        return [X[y - k] for y in ys], [share[y] for y in ys], ys
    return [float(np.log(X[y - k] / X[y - k - 1])) for y in ys], [share[y] - share[y - 1] for y in ys], ys


def main():
    gdp, worst = gdp_implied()
    D = drivers(gdp)
    rows = list(csv.DictReader((HERE / 'retired-tax-gdp-annual-full.csv').open(encoding='utf-8')))
    shares = {t: {int(r['financial_year'][:4]): float(r['receipts_percent_GDP']) for r in rows if r['tax'] == t and r['basis'] == 'cash' and r['flag'] == 'outturn'} for t in NINE}
    with (HERE / 'gdp-implied.csv').open('w', newline='', encoding='utf-8') as fh:
        w = csv.writer(fh, lineterminator='\n')
        w.writerow(['financial_year_start', 'nominal_gdp_gbp_bn', 'note'])
        for y in sorted(gdp):
            note = f'tax GBP bn over its share, sheet Composition (cash) over sheet % GDP (cash), income tax row; largest disagreement among rows 4, 8, 9, 50 over all years: {worst:.4f} bn' if y == min(gdp) else ''
            w.writerow([y, f'{gdp[y]:.3f}', note])
    out = []
    for tax in NINE:
        for drv in ('wealth', 'house', 'equity', 'gdp'):
            for window in ('common', 'own'):
                for form in ('change', 'level'):
                    if drv == 'gdp' and form == 'level':
                        continue                                          # control only: the level of nominal GDP is a pure trend
                    for k in (0, 1, 2):
                        x, y, ys = pair(shares[tax], D[drv], k, form, window)
                        if len(x) < 8:
                            continue
                        x, y = np.array(x), np.array(y)
                        b, ol, oh, hl, hh, r, r2 = hac_ci(x, y)
                        unit = 'points of GDP per unit log change' if form == 'change' else ('points of GDP per 1.0 of wealth/GDP' if drv == 'wealth' else 'points of GDP per 1.0 of index (2010 = 1)')
                        out.append(dict(tax=tax, driver=drv, window=window, form=form, lag=k, n=len(x), first_year=ys[0], last_year=ys[-1], corr=f'{r:+.2f}', slope=f'{b:+.3f}', slope_unit=unit,
                                        ols_lo95=f'{ol:+.3f}', ols_hi95=f'{oh:+.3f}', hac_lo95=f'{hl:+.3f}', hac_hi95=f'{hh:+.3f}', slope_per_sd=f'{b * x.std(ddof=1):+.3f}', r2=f'{r2:.2f}',
                                        hac_excludes_zero='yes' if hl > 0 or hh < 0 else 'no'))
    with (HERE / 'tax-wealth-links.csv').open('w', newline='', encoding='utf-8') as fh:
        wr = csv.DictWriter(fh, list(out[0]), lineterminator='\n')
        wr.writeheader()
        wr.writerows(out)
    st = []
    for tax in NINE:
        s = shares[tax]
        yrs = sorted(s)
        d = np.array([s[y] - s[y - 1] for y in yrs if y - 1 in s])
        a = np.abs(d)
        yy = [y for y in yrs if y - 1 in s]
        i = int(np.argmax(a))
        st.append(dict(tax=tax, n_changes=len(d), median_abs_change=f'{np.median(a):.3f}', p90_abs_change=f'{np.percentile(a, 90):.3f}', sd_change=f'{d.std(ddof=1):.3f}',
                       largest_abs_change=f'{d[i]:+.3f}', largest_year=f'{yy[i] - 1}-{str(yy[i] - 1 + 1)[2:]} to {yy[i]}-{str(yy[i] + 1)[2:]}',
                       second_largest=f'{d[np.argsort(-a)[1]]:+.3f}', second_year=f'{yy[int(np.argsort(-a)[1])] - 1}-{str(yy[int(np.argsort(-a)[1])])[2:]} to {yy[int(np.argsort(-a)[1])]}-{str(yy[int(np.argsort(-a)[1])] + 1)[2:]}',
                       share_range=f'{max(s.values()) - min(s.values()):.3f}'))
    with (HERE / 'tax-steps.csv').open('w', newline='', encoding='utf-8') as fh:
        wr = csv.DictWriter(fh, list(st[0]), lineterminator='\n')
        wr.writeheader()
        wr.writerows(st)
    cs = []
    for tax, kind, y, cause, status, src in CAUSES:
        s = shares[tax]
        d = {yy: s[yy] - s[yy - 1] for yy in s if yy - 1 in s}
        big = max(d, key=lambda k: abs(d[k]))
        if kind == 'largest':
            assert y == big, (tax, y, big)
        row = dict(tax=tax, kind=kind, step_into=(f'{y}-{str(y + 1)[2:]}' if y else ''), step_points=(f'{d[y]:+.3f}' if y else ''), cash_value_before=(f'{s[y - 1]:.3f}' if y else ''), cash_value_after=(f'{s[y]:.3f}' if y else ''),
                   cause=cause, status=status, source=src, basis_note='')
        if tax == 'national_insurance' and kind == 'largest':
            na = {int(r['financial_year'][:4]): float(r['receipts_percent_GDP']) for r in rows if r['tax'] == tax and r['basis'] == 'national_accounts' and r['flag'] == 'outturn'}
            row['basis_note'] = f'national accounts basis step into {y}-{str(y + 1)[2:]}: {na[y] - na[y - 1]:+.3f}'
        cs.append(row)
    with (HERE / 'tax-step-causes.csv').open('w', newline='', encoding='utf-8') as fh:
        wr = csv.DictWriter(fh, list(cs[0]), lineterminator='\n')
        wr.writeheader()
        wr.writerows(cs)
    n_ok = sum(r['hac_excludes_zero'] == 'yes' and r['form'] == 'change' and r['window'] == 'common' and r['driver'] != 'gdp' for r in out)
    print(f'{len(out)} link rows; GDP rows disagree by at most {worst:.4f} bn; wealth years {min(D["wealth"])}-{max(D["wealth"])}; common-window change rows (wealth, house, equity) with a HAC interval excluding zero: {n_ok}')
    return 0


if __name__ == '__main__':
    sys.exit(main())
