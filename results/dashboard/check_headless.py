"""Headless check of the dashboard (brief 373c): python -I results/dashboard/check_headless.py [PAGE] [--shots DIR]
Opens the page in Chromium (Playwright), at desktop and phone width, in light and dark, visits every view (and both situations) and fails on a console or page error, a term without a glossary entry,
a number on the page (an element with data-v) that is not the cell of its source file, a view without content, or a page wider than the phone screen. Runs on Actions only (AGENTS.md).
With --shots it saves a screenshot of each view. Prints one line per check and exits 1 on a failure."""
import csv, importlib.util, json, os, re, sys
from playwright.sync_api import sync_playwright

HERE = os.path.dirname(os.path.abspath(__file__))
PAGE = next((a for a in sys.argv[1:] if not a.startswith('--') and a.endswith('.html')), os.path.join(HERE, 'index.html'))
SHOTS = sys.argv[sys.argv.index('--shots') + 1] if '--shots' in sys.argv else None
sp = importlib.util.spec_from_file_location('dash_build', os.path.join(HERE, 'build.py')); db = importlib.util.module_from_spec(sp); sp.loader.exec_module(db)
EXPECT = dict(map=db.read_csv(db.FILES['map']), fund=db.read_csv(db.FILES['fund']), cap=db.read_csv(db.FILES['cap']))
DIFFS, _ = db.sizes(json.load(open(os.path.join(db.ROOT, db.FILES['sizes']))))
EXPECT.update(comp=db.read_csv(db.FILES['comp']), fan=db.read_csv(db.FILES['fan']), rib=db.read_csv(db.FILES['rib']), cmpc=db.read_csv(db.FILES['cmpc']), cmpr=db.read_csv(db.FILES['cmpr']), thr=db.read_csv(db.FILES['thr']))
SEV, PRED = db.sev_cells(db.FILES['sev']), db.predictions(db.FILES['rec'])
AXES = db.axes_cells(db.FILES['sev'])
fails = []


def check(ok, msg):
    print(('ok   ' if ok else 'FAIL ') + msg)
    if not ok:
        fails.append(msg)


def same(a, b):
    """Equal as text, or as numbers (the page prints 0 where json and python print 0.0)."""
    try:
        return a == b or float(a) == float(b)
    except ValueError:
        return False


def expected(src):
    """The value a data-src names, from the source file itself (not from the page's own data)."""
    p = src.split('|')
    if p[0] in ('comp', 'fan', 'rib', 'map', 'fund', 'cap', 'cmpc', 'cmpr', 'thr'):
        return str(EXPECT[p[0]][int(p[1])][p[2]])
    if p[0] == 'pred':
        return PRED[int(p[1])][p[2]]
    if p[0] == 'sev':                                                           # sev|situation|x|levy|dotted.path
        return str(__import__('functools').reduce(lambda o, q: o[q], p[4].split('.'), SEV['|'.join(p[1:4])]))
    if p[0] == 'axes':                                                          # axes|situation|x|levy|measure.band (388c)
        return str(AXES['|'.join(p[1:4])][p[4].split('.')[0]][p[4].split('.', 1)[1]])
    if p[0] == 'diffs':
        return str(DIFFS[int(p[1])]['d'][p[2]][int(p[3])][1])
    raise ValueError('unknown source ' + src)


with sync_playwright() as pw:
    b = pw.chromium.launch()
    for width, dev in ((1300, 'desktop'), (390, 'phone')):
        for scheme in ('light', 'dark'):
            pg = b.new_page(viewport={'width': width, 'height': 900}, color_scheme=scheme)
            errs = []
            pg.on('console', lambda m: errs.append(m.text) if m.type == 'error' else None)
            pg.on('pageerror', lambda e: errs.append(str(e)))
            pg.goto('file://' + os.path.abspath(PAGE))
            names = pg.eval_on_selector_all('#nav button', 'bs=>bs.map(b=>b.textContent)')
            glos = set(pg.evaluate('Object.keys(DATA.glossary)'))
            check(len(names) == 9, f'{dev} {scheme}: nine views ({names})')
            for sit in ('a', 'b'):
                for i, v in enumerate(names):
                    pg.evaluate(f'st.sit="{sit}";st.view={i};render()')
                    tag = f'{dev} {scheme} ({sit}) {v}'
                    check(len(pg.inner_text('#view').strip()) > 40, f'{tag}: the view has content')
                    keys = set(pg.eval_on_selector_all('[data-g]', 'es=>es.map(e=>e.dataset.g)'))
                    check(not (keys - glos), f'{tag}: every term has an entry' + (f' (missing {sorted(keys - glos)})' if keys - glos else ''))
                    check(all(pg.eval_on_selector_all('[data-g]', 'es=>es.map(e=>!!e.dataset.def)')), f'{tag}: every term carries its definition')
                    pairs = pg.eval_on_selector_all('[data-v]', 'es=>es.map(e=>[e.dataset.src,e.dataset.v])')
                    bad = [(s, v2) for s, v2 in pairs if not same(expected(s), v2)]
                    check(not bad, f'{tag}: {len(pairs)} numbers equal their source cell' + (f' (bad {bad[:3]})' if bad else ''))
                    check(not errs, f'{tag}: no console error' + (f' ({errs[:2]})' if errs else ''))
                    if dev == 'phone':
                        check(pg.evaluate('document.documentElement.scrollWidth<=window.innerWidth+1'), f'{tag}: no sideways scroll of the page')
                    if SHOTS and sit == 'a':
                        os.makedirs(SHOTS, exist_ok=True)
                        pg.screenshot(path=os.path.join(SHOTS, f'373c-{dev}-{scheme}-{re.sub("[^a-z]+", "-", v.lower())}.png'), full_page=False)
            pg.click('#glb')
            check(pg.is_visible('#gl') and pg.inner_text('#gl').count('\n') > 3, f'{dev} {scheme}: the glossary panel opens')
            pg.keyboard.press('Escape')
            check(not pg.is_visible('#gl'), f'{dev} {scheme}: Escape closes the glossary')
            pg.close()
    b.close()
print('FAILED' if fails else 'all checks passed')
sys.exit(1 if fails else 0)
