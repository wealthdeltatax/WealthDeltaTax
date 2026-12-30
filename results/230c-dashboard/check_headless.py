"""Headless check of the dashboard (brief 373c): python -I results/230c-dashboard/check_headless.py [PAGE] [--shots DIR]
Opens the page in Chromium (Playwright), at desktop and phone width, in light and dark, visits every view (and both situations) and fails on a console or page error, a term without a glossary entry,
a number on the page (an element with data-v) that is not the cell of its source file, a view without content, or a page wider than the phone screen. Runs on Actions only (AGENTS.md).
With --shots it saves a screenshot of each view. Prints one line per check and exits 1 on a failure.
The explorer (brief 374c S2 and S3, explorer.html, or --explorer PAGE; --only-explorer skips the index page) is checked the same way, once for each study behind its switch (the grid of 385c, the schedule study of 397c and the new design of 508c), at desktop and phone width in light and dark: no console error, every cell drawn, the opening on "any breach" with no colour, every lever button enabled exactly when some remaining computed cell carries its value (computed here from cells.csv) and a disabled one does nothing, the colour switch and its legend of four stated bins, the reference cell drawn strong, each number of the readout equal to its cell of cells.csv, and no sideways scroll of the page."""
import csv, gzip, importlib.util, json, os, re, sys
from playwright.sync_api import sync_playwright

HERE = os.path.dirname(os.path.abspath(__file__))
PAGE = next((a for a in sys.argv[1:] if not a.startswith('--') and a.endswith('.html')), os.path.join(HERE, 'index.html'))
SHOTS = sys.argv[sys.argv.index('--shots') + 1] if '--shots' in sys.argv else None
EXPLORER = sys.argv[sys.argv.index('--explorer') + 1] if '--explorer' in sys.argv else os.path.join(HERE, 'explorer.html')
ONLY_EXPLORER = '--only-explorer' in sys.argv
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


def index_page():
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
              check(len(names) == 10, f'{dev} {scheme}: ten views ({names})')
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


STUDIES = {
    'grid': dict(name='Threshold grid', file=db.FILES['thr'], key='thr', lev=('situation', 'x', 'levy', 'end_gbp', 'start_gbp', 'years', 'shape', 'kind'), n=228, refs=4, where=None,
                 chain=(('x', '5'), ('levy', 'N2'), ('situation', 'b'), ('end_gbp', '150000'), ('start_gbp', '10000000'))),
    'schedule': dict(name='Schedule authority', file='results/397c-schedule-authority/cells.csv', key='sch', lev=('situation', 'kind', 'target_M2', 'family', 'tau_0', 'tau_m', 'k_ln', 'end_gbp'), n=182, refs=2, where=('status', 'ok'),
                     chain=(('kind', 'matched'), ('situation', 'a'), ('family', 'logistic_ln'), ('end_gbp', '150000'), ('k_ln', '1'))),
    'new': dict(name='New design', file='results/508c-new-design/export/cells.csv.gz', key='new', lev=('arm', 'sit', 'policy', 'fund_return', 'levy', 'variant', 'scenario', 'window', 'stress', 'lag', 'res_block', 'seed'), n=1301, refs=6, where=None,
                axes=11, chain=(('arm', 'endpoint'), ('sit', 'a'), ('policy', 'fast-T2-band40-80'), ('variant', 'central'), ('stress', 'off'))),
}


def study_rows(path):
    if not path.endswith('.gz'):
        return db.read_csv(path)
    with gzip.open(os.path.join(db.ROOT, path), 'rt', newline='', encoding='utf-8') as fh:
        return list(csv.DictReader(fh))


def explorer():
    """The explorer (374c S2, S3): each study checked against its own csv."""
    with sync_playwright() as pw:
        b = pw.chromium.launch()
        for width, dev in ((1300, 'desktop'), (390, 'phone')):
            for scheme in ('light', 'dark'):
                pg = b.new_page(viewport={'width': width, 'height': 900}, color_scheme=scheme)
                errs = []
                pg.on('console', lambda m: errs.append(m.text) if m.type == 'error' else None)
                pg.on('pageerror', lambda e: errs.append(str(e)))
                pg.goto('file://' + os.path.abspath(EXPLORER))
                check(pg.eval_on_selector_all('#studies button', 'bs=>bs.map(b=>[b.dataset.s,b.disabled])') == [['grid', False], ['schedule', False], ['new', False]], f'explorer {dev} {scheme}: the study switch offers the three studies, none disabled')
                for sid, st in STUDIES.items():
                    all_rows = study_rows(st['file'])
                    rows = [r for r in all_rows if not st['where'] or r[st['where'][0]] == st['where'][1]]
                    LEV = st['lev']
                    vals = {k: sorted({r[k] for r in rows}) for k in LEV}
                    tag = f'explorer {sid} {dev} {scheme}'

                    def enabled(f, k):
                        return {v for v in vals[k] if any(r[k] == v and all(f.get(q) in (None, r[q]) for q in LEV if q != k) for r in rows)}
                    pg.click(f'#studies button[data-s="{sid}"]')
                    check(pg.eval_on_selector('#studies button[aria-pressed=true]', 'b=>b.dataset.s') == sid, f'{tag}: the switch selects the study')
                    check(pg.evaluate('document.querySelectorAll("#lines path").length') == len(rows) == st['n'], f'{tag}: all {len(rows)} computed cells are drawn')
                    check(pg.eval_on_selector_all('#tiers select', 'ss=>ss.map(s=>s.value)') == ['breach_pct'] * 3, f'{tag}: every outcome axis opens on any breach')
                    check(pg.eval_on_selector_all('#colorbtns button[aria-pressed=true]', 'bs=>bs.map(b=>b.textContent)') == ['no colour'], f'{tag}: no colour at the start')
                    check(pg.evaluate('document.querySelectorAll("#refs path").length') == st['refs'], f'{tag}: the reference cell is drawn strong ({st["refs"]} lines)')
                    check(pg.eval_on_selector_all('#pc line.ax', 'ls=>ls.length') == st.get('axes', len(st['lev']) - (1 if sid == 'grid' else 0) + 3), f'{tag}: one axis per lever and three outcome axes')
                    if sid == 'schedule':
                        check(len(all_rows) - len(rows) == 1 and 'did not converge' in pg.inner_text('#count'), f'{tag}: the one unconverged cell is named, not drawn')
                    if sid == 'new':
                        text = pg.inner_text('#note') + pg.text_content('#pc').lower()
                        check('lower is better' in text and 'before lien fix' in text and pg.evaluate('document.querySelectorAll("#pc [data-prefix]").length') == 5, f'{tag}: the tiers read lower is better and every outcome axis is marked before the lien fix')
                        check({'area', 'end-point'} <= set(pg.eval_on_selector_all('#levers button', 'bs=>bs.map(b=>b.textContent)')), f'{tag}: both assessment rules are offered')
                    # reachability: after each choice, a lever button is enabled exactly when some remaining computed cell carries its value
                    f = {}
                    for k, v in st['chain']:
                        if v not in enabled(f, k):
                            check(False, f'{tag}: {k}={v} is not reachable after {f}'); continue
                        pg.evaluate(f'(()=>{{const i=VALS["{k}"].indexOf("{v}");document.querySelector(\'button[data-k="{k}"][data-i="\'+i+\'"]\').click()}})()')
                        f[k] = v
                        bad = []
                        for q in LEV:
                            want = enabled(f, q)
                            got = set(pg.evaluate(f'VALS["{q}"].filter((v,i)=>!document.querySelector(\'button[data-k="{q}"][data-i="\'+i+\'"]\').disabled)'))
                            if got != want:
                                bad.append((q, sorted(got ^ want)))
                        n = sum(all(f.get(q) in (None, r[q]) for q in LEV) for r in rows)
                        check(not bad, f'{tag}: after {f} every lever button is enabled exactly when a computed cell carries its value' + (f' (bad {bad[:2]})' if bad else ''))
                        check(pg.inner_text('#count').startswith(f'{n} of {st["n"]}'), f'{tag}: after {f} the count is {n} of {st["n"]}')
                        check(len(pg.eval_on_selector_all('#lines path', 'ps=>ps.map(p=>p.dataset.i)')) == n, f'{tag}: after {f} {n} cells are drawn')
                    # a disabled value does nothing
                    dis = pg.evaluate('(()=>{const b=[...document.querySelectorAll("#levers button:disabled")][0];if(!b)return null;const before=document.getElementById("count").textContent;b.click();return before===document.getElementById("count").textContent})()')
                    check(dis is None or dis is True, f'{tag}: a disabled value does nothing')
                    # the colour switch and the legend of four stated bins
                    for a in ('severity', 'persistence', 'runway'):
                        pg.click(f'#colorbtns button[data-c="{a}"]')
                        check(pg.evaluate('document.querySelectorAll("#legend .sw").length') == 4 and a in pg.inner_text('#legend').lower(), f'{tag}: colour by {a} shows a legend of four stated bins')
                    pg.click('#colorbtns button[data-c="none"]')
                    check('No colour selected' in pg.inner_text('#legend'), f'{tag}: the colour can be switched off')
                    # the readout: each number equals its cell of the study's csv
                    pg.evaluate('(()=>{for(const [k] of SEL)S.f[k]=null;S.pin=5;draw()})()')
                    pairs = pg.eval_on_selector_all('#ro [data-v]', 'es=>es.map(e=>[e.dataset.src,e.dataset.v])')
                    bad = [(s2, v2) for s2, v2 in pairs if s2.split('|')[0] != st['key'] or not same(str(all_rows[int(s2.split('|')[1])][s2.split('|')[2]]), v2)]
                    check(len(pairs) > 25 and not bad, f'{tag}: {len(pairs)} readout numbers equal their source cell' + (f' (bad {bad[:3]})' if bad else ''))
                check(not errs, f'explorer {dev} {scheme}: no console error' + (f' ({errs[:2]})' if errs else ''))
                check(pg.evaluate('document.documentElement.scrollWidth<=window.innerWidth+1'), f'explorer {dev} {scheme}: no sideways scroll of the page')
                if SHOTS:
                    os.makedirs(SHOTS, exist_ok=True)
                    pg.screenshot(path=os.path.join(SHOTS, f'374c-explorer-{dev}-{scheme}.png'), full_page=(dev == 'phone'))
                pg.close()
        b.close()


if not ONLY_EXPLORER:
    index_page()
if os.path.exists(EXPLORER):
    explorer()
else:
    check(False, f'the explorer page {EXPLORER} exists')

print('FAILED' if fails else 'all checks passed')
sys.exit(1 if fails else 0)
