"""525c: headless check of the 3D explorer: python -I results/464c-3d-explorer/check_headless.py [--shots DIR]
Opens the committed page in Chromium, desktop and phone, light and dark, every study and arm. Fails on a console or page error, a point count that is not the
page's own selection, a point whose values are not the mean of its export rows, a missing lien mark or rule on 508c, or sideways scroll."""
import csv, gzip, json, os, sys
from pathlib import Path
from playwright.sync_api import sync_playwright

HERE = Path(__file__).resolve().parent
SHOTS = sys.argv[sys.argv.index('--shots') + 1] if '--shots' in sys.argv else None
with gzip.open(HERE.parent / '508c-new-design' / 'export' / 'cells.csv.gz', 'rt', newline='') as fh:
    ROWS = list(csv.DictReader(fh))
RULES = json.loads((HERE.parent / '508c-new-design' / 'export' / 'manifest.json').read_text())['merge_arms']['values']
for r in ROWS:
    r['rule'] = RULES[r['arm']]
fails = []


def check(ok, msg):
    print(('ok   ' if ok else 'FAIL ') + msg)
    if not ok:
        fails.append(msg)


with sync_playwright() as pw:
    b = pw.chromium.launch()
    for width, dev in ((1100, 'desktop'), (390, 'phone')):
        for scheme in ('light', 'dark'):
            tag = f'3D {dev} {scheme}'
            pg = b.new_page(viewport={'width': width, 'height': 900}, color_scheme=scheme)
            errs = []
            pg.on('console', lambda m: errs.append(m.text) if m.type == 'error' else None)
            pg.on('pageerror', lambda e: errs.append(str(e)))
            pg.goto('file://' + str(HERE / 'explorer.html'))
            studies = pg.eval_on_selector_all('#study option', 'os=>os.map(o=>o.textContent)')
            check(studies == ['442c-run11', '508c-new-design'], f'{tag}: both studies are offered ({studies})')
            for i, label in enumerate(studies):
                pg.select_option('#study', str(i))
                for arm in pg.eval_on_selector_all('#arm option', 'os=>os.map(o=>o.value)'):
                    pg.select_option('#arm', arm)
                    n = pg.evaluate('selected(D,st).length')
                    check(n > 0 and pg.locator('#s3 .p').count() == n and pg.locator('#tbl tbody tr').count() == n, f'{tag}: {label} {arm}: {n} cells drawn and listed')
            pg.select_option('#study', '1')
            pts = pg.evaluate('selected(D,st).map(c=>({lv:c.lv,seeds:c.seeds,v:value(c,fieldByKey(D,st,st.axes.z))}))')
            bad = 0
            for p in pts:
                vals = [float(r['breach_any_year_pct']) for r in ROWS if r['seed'] in p['seeds'] and all(
                    (r[k] == v if isinstance(v, str) else float(r[k]) == v) for k, v in p['lv'].items() if k in r and k != 'seed')]
                bad += len(vals) != len(p['seeds']) or abs(sum(vals) / len(vals) - p['v']) > 1e-9
            check(pts and not bad, f'{tag}: {len(pts)} points equal their export rows ({bad} bad)')
            check({p['lv']['rule'] for p in pts} >= {'area rule', 'end-point rule'}, f'{tag}: both assessment rules are on the opening view')
            check("before 554c's lien fix" in pg.inner_text('#note') and 'before lien fix' in pg.text_content('#s3'), f'{tag}: the lien mark is shown')
            check(not errs, f'{tag}: no console error {errs[:2]}')
            check(pg.evaluate('document.documentElement.scrollWidth<=window.innerWidth+1'), f'{tag}: no sideways scroll')
            if SHOTS:
                os.makedirs(SHOTS, exist_ok=True)
                pg.screenshot(path=os.path.join(SHOTS, f'525c-3d-{dev}-{scheme}.png'), full_page=True)
            pg.close()
    b.close()
print('FAILED' if fails else 'all checks passed')
sys.exit(1 if fails else 0)
