"""210r: compare the section 3.1 table of research/notes/174r-retired-tax-trends.md with research/tables/174r-evidence/retired-tax-stats.csv (cash basis, outturn). Read only.
A figure agrees when it equals the CSV value rounded to the note's printed precision. Run from the repo root: python -I research/tables/210r-evidence/check_174r_table.py ; exits 1 on a difference."""
import csv, re, sys
from decimal import Decimal, ROUND_HALF_UP
note = open('research/notes/174r-retired-tax-trends.md', encoding='utf-8').read().split('### 3.1', 1)[1].split('### 3.2', 1)[0]
rows = {}
for line in note.splitlines():
    if line.startswith('|') and not line.startswith('|---') and not line.startswith('| Tax'):
        c = [x.strip() for x in line.strip('|').split('|')]; rows[c[0]] = c
KEY = {'Corporation tax (total)': 'corporation_tax', 'of which onshore': 'corporation_tax_onshore', 'Capital gains tax': 'capital_gains_tax', 'Inheritance tax': 'inheritance_tax', 'Stamp duties (total)': 'stamp_duties_total',
       'of which property transaction taxes (from 1999–00)': 'stamp_property_transaction_taxes', 'of which stamp taxes on shares (from 1999–00)': 'stamp_taxes_on_shares', 'Business rates': 'business_rates',
       'Council tax': 'council_tax', 'The six together': 'six_taxes_sum', 'Total HMRC (context)': 'total_hmrc'}
csvrows = {r['tax']: r for r in csv.DictReader(open('research/tables/174r-evidence/retired-tax-stats.csv')) if r['basis'] == 'cash'}
def val(s): return float(s.replace('−', '-').replace('+', ''))
def dec(s): m = re.search(r'\.(\d+)', s); return len(m.group(1)) if m else 0
n = d = skipped = 0
for label, c in rows.items():
    k = KEY.get(label)
    if k not in csvrows: print('no cash CSV row for', label, '(key', k, '): not compared'); skipped += 1; continue
    r = csvrows[k]
    for name, a, b in [('first3', c[1], r['first3']), ('last3', c[2], r['last3']), ('min', re.match(r'[\d.]+', c[4]).group(), r['min']), ('max', re.match(r'[\d.]+', c[5]).group(), r['max']), ('slope', c[6], r['slope_per_decade']), ('sd', c[7], r['volatility_sd_change'])]:
        n += 1
        if abs(val(a) - float(Decimal(b).quantize(Decimal(1).scaleb(-dec(a)), rounding=ROUND_HALF_UP))) > 1e-9: d += 1; print('DIFF', label, name, 'note', a, 'csv', b)
    for name, a, b in [('lowest year', re.search(r'\((\d{4})', c[4]).group(1), r['min_year']), ('highest year', re.search(r'\((\d{4})', c[5]).group(1), r['max_year'])]:
        n += 1
        if a != b: d += 1; print('DIFF', label, name, 'note', a, 'csv', b)
print(f'{n} comparisons, {d} differences, {skipped} rows not compared')
sys.exit(1 if d else 0)
