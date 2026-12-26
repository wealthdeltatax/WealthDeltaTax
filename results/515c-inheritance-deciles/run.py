"""515c: inheritance against today across the wealth distribution. Uses 510c's hand.py (kernel and rates) unchanged."""
import csv
import importlib.util
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]
spec = importlib.util.spec_from_file_location('hand510', ROOT / 'results' / '510c-rate-rules' / 'hand.py')
H = importlib.util.module_from_spec(spec)
spec.loader.exec_module(H)
K = H.K
RULES = {'area': H.COLUMNS[next(n for n in H.COLUMNS if 'area' in n)], 'end-point': H.COLUMNS[next(n for n in H.COLUMNS if 'end' in n.lower())]}
NRB, RNRB, TAPER, IHT = 0.325, 0.175, 2.0, 0.4  # GBP m; GOV.UK thresholds, 2026-27 to 2030-31


def total(book):
    return H.one(book.family_true()) + H.one(book.pen) + H.one(K.unit_value(book))


def rise(start, end, rule):
    """What a holder keeps after one year's rise from `start` to `end`."""
    fn, kw = RULES[rule]
    book = K.Book(1, {'C': start}, **kw)
    K.step_year(book, fn, 1.0, end / start - 1.0, 0.0, t=1)
    return total(book)


def receive(amount, own, rule):
    """What an heir with `own` wealth ends with after receiving `amount` (both GBP m)."""
    if own:
        return rise(own, own + amount, rule)
    fn, kw = RULES[rule]
    book = K.Book(1, {'C': amount}, **kw)
    K.step_death(book, fn, 1.0)
    return total(book)


def wdt_single(level, heirs, rule, grows=True):
    estate = rise(level / 2, level, rule) if grows else level
    return heirs * receive(estate / heirs, 0.0, rule)


def wdt_couple(level, heirs, rule, to_spouse, grows=True):
    half = level / 2
    each = rise(half / 2, half, rule) if grows else half
    if not to_spouse:  # both halves reach the heirs (whenever each dies, the area rule adds up to one receipt)
        return heirs * receive(2 * each / heirs, 0.0, rule)
    survivor = receive(each, each, rule)
    return heirs * receive(survivor / heirs, 0.0, rule)


def today(level, home, couple):
    """Estate passed to direct descendants; spouse exempt and both bands transferred for a couple. `home`: home value (GBP m) for the residence band."""
    n = 2 if couple else 1
    band = min(n * RNRB, home)
    band = max(band - max(level - TAPER, 0.0) / 2, 0.0)
    return level - IHT * max(level - n * NRB - band, 0.0)


def today_pension_out(level, home, couple, share):
    """Law until 5 April 2027: unused pension funds are outside the estate (income tax on drawing them ignored)."""
    estate = level * (1 - share)
    return level - (estate - today(estate, home, couple))


def read(path):
    with open(ROOT / 'data' / path) as f:
        return list(csv.DictReader(f))


def pensions():
    return {f"{r['decile']} mean": float(r['value']) / 100 for r in read('country-packs/GBR/decile_composition.csv') if r['class'] == 'pension'}


def levels():
    """(name, GBP m held, GBP m of it in property or None, source)."""
    was = {(r['variable'], r['band']): float(r['value']) for r in read('country-packs/GBR/wealth_distribution.csv')}
    prop = {r['decile']: float(r['value']) / 100 for r in read('country-packs/GBR/decile_composition.csv') if r['class'] == 'property'}
    out = []
    for i in range(1, 11):
        d = f'D{i}'
        w = was['wealth_total', d] / was['households', d]  # GBP bn / thousand households = GBP m a household
        out.append((f'{d} mean', w, max(prop[d], 0.0) * w, 'WAS'))
    wid = {r['series_key']: float(r['value']) / 1e6 for r in read('wid/wid_long.csv') if r['country'] == 'GB' and r['year'] == '2024'}
    out += [(n, wid[f'ahweal_{k}_992_j'], None, 'WID') for n, k in (('top 1% average', 'p99p100'), ('top 0.1% average', 'p99.9p100'))]
    return out + [('510c top holder', 200.0, None, '510c')]


def main():
    lv, pen = levels(), pensions()
    out = []
    for name, w, home, src in lv:
        h = RNRB * 2 if home is None else home  # top levels: assume a home worth at least both bands (tapered away anyway)
        for who in ('single', 'couple'):
            if name == '510c top holder' and who == 'couple':
                continue
            for heirs in (1, 2):
                hm = 0.0 if name == '510c top holder' else h
                t_home = today(w, hm, who == 'couple')
                t_none = today(w, 0.0, who == 'couple')
                routes = [('to the children', None)] if who == 'single' else [('to the children', False), ('to the spouse first', True)]
                for route, sp in routes:
                    d = {'level': name, 'source': src, 'wealth_m': w, 'home_m': hm, 'who': who, 'route': route, 'heirs': heirs,
                         'today_home_m': t_home, 'today_no_home_m': t_none,
                         'today_pension_out_m': today_pension_out(w, hm, who == 'couple', pen[name]) if name in pen else ''}
                    for rule in RULES:
                        for grows, tag in ((True, ''), (False, ' flat')):
                            key = f'wdt_{rule}{tag}_m'
                            d[key] = wdt_single(w, heirs, rule, grows) if who == 'single' else wdt_couple(w, heirs, rule, sp, grows)
                    out.append(d)

    # acceptance: the top-holder row is 510c's
    top = next(d for d in out if d['level'] == '510c top holder' and d['heirs'] == 1)
    case = next(c for c in H.CASES if c['name'] == 'top holder 100 to 200, keeps')
    for rule in RULES:
        want = H.wdt(dict(case, dies=True), *RULES[rule])
        assert abs(top[f'wdt_{rule}_m'] - want) < 1e-6, (rule, top[f'wdt_{rule}_m'], want)
    assert abs(top['today_no_home_m'] - H.inherited(H.present(case), False)) < 1e-9

    with open(HERE / 'rows.csv', 'w', newline='') as f:
        wr = csv.DictWriter(f, fieldnames=list(out[0]), lineterminator='\n')
        wr.writeheader()
        wr.writerows(out)
    (HERE / 'tables.md').write_text(tables(out, H.inherited(H.present(case), True)))
    print((HERE / 'tables.md').read_text())


def money(m):
    p = round(m * 1e6, -3 if abs(m) >= 1 else -2) + 0.0
    return f'£{p / 1e6:,.1f}m' if abs(p) >= 1e7 else f'£{p:,.0f}'


def cell(d, kept):
    tax = d['wealth_m'] - kept
    return f'{money(tax)} ({100 * tax / d["wealth_m"]:.0f}%)'


def verdict(d, key, base='today_home_m'):
    extra = d[base] - d[key]
    if abs(extra) < 0.00005:
        return 'same'
    return f'WDT by {money(extra)}' if extra > 0 else f'today by {money(-extra)}'


def table(rows, heads, fn):
    return ['| ' + ' | '.join(heads) + ' |', '|' + '---|' * len(heads)] + ['| ' + ' | '.join(fn(d)) + ' |' for d in rows]


def tables(out, br):
    md = ['# 515c tables', '', '`run.py`. Tax over holding and passing, GBP, with the share of the level. "pension outside" is the law until 5 April 2027, with unused pension funds left out of the estate. The level is what the household holds at death, having doubled from half; "flat" is a holding that never rose. "Higher" names the system that takes more (area rule against today). Today: no capital gains tax at death, inheritance tax with the residence band where there is a home.']
    for who, routes in (('single', ['to the children']), ('couple', ['to the children', 'to the spouse first'])):
        for route in routes:
            for heirs in (1, 2):
                rs = [d for d in out if d['who'] == who and d['route'] == route and d['heirs'] == heirs]
                md += ['', f'## {who.capitalize()}, {route}, {heirs} heir' + ('s' if heirs > 1 else ''), '']
                md += table(rs, ['level', 'held at death', 'home', 'WDT area', 'WDT end-point', 'today, with home', 'today, no home', 'higher (with home)', 'today, pension outside', 'higher, pension outside', 'area, flat holding', 'higher, flat'],
                            lambda d: [d['level'], money(d['wealth_m']), money(d['home_m']) if d['source'] == 'WAS' else ('none' if d['source'] == '510c' else 'yes'),
                                       cell(d, d['wdt_area_m']), cell(d, d['wdt_end-point_m']), cell(d, d['today_home_m']), cell(d, d['today_no_home_m']),
                                       verdict(d, 'wdt_area_m'),
                                       cell(d, d['today_pension_out_m']) if d['source'] == 'WAS' else '-', verdict(d, 'wdt_area_m', 'today_pension_out_m') if d['source'] == 'WAS' else '-', cell(d, d['wdt_area flat_m']), verdict(d, 'wdt_area flat_m')])
    md += ['', f'510c top holder with business relief today: {money(200 - br)} ({100 * (200 - br) / 200:.0f}%) of tax.']
    return '\n'.join(md) + '\n'


if __name__ == '__main__':
    main()
