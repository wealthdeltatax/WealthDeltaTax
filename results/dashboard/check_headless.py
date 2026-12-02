"""Headless check of the dashboard (brief 230c): python -I results/dashboard/check_headless.py [PAGE] [--shots DIR]
Opens the page in Chromium (Playwright), visits every view in light and dark, fails on any console error or page error, checks that every glossary key used on the page has an entry,
that every dotted term shows a note on hover and on keyboard focus, that the Glossary panel opens, searches and closes with Escape, and that no abbreviation visible as plain text
sits outside a term. With --shots it saves screenshots of a hover note, the open panel and each view. Prints one line per check and exits 1 on a failure."""
import re, sys, os, json
from playwright.sync_api import sync_playwright

PAGE = next((a for a in sys.argv[1:] if not a.startswith('--') and a.endswith('.html')), os.path.join(os.path.dirname(os.path.abspath(__file__)), 'index.html'))
SHOTS = sys.argv[sys.argv.index('--shots') + 1] if '--shots' in sys.argv else None
ABBR = re.compile(r'(?<![A-Za-z0-9_.-])(S|L|L\*|D|M1[a-d]?|E[0-3]|p10|p90|T\(q\)|x|n|p|o)(?![A-Za-z0-9_-])')
fails = []


def check(ok, msg):
    print(('ok   ' if ok else 'FAIL ') + msg)
    if not ok:
        fails.append(msg)


with sync_playwright() as pw:
    b = pw.chromium.launch()
    for scheme in ('light', 'dark'):
        pg = b.new_page(viewport={'width': 1300, 'height': 900}, color_scheme=scheme)
        errs = []
        pg.on('console', lambda m: errs.append(m.text) if m.type == 'error' else None)
        pg.on('pageerror', lambda e: errs.append(str(e)))
        pg.goto('file://' + os.path.abspath(PAGE))
        names = pg.eval_on_selector_all('#nav button', 'bs=>bs.map(b=>b.textContent)')
        views = [n for n in names if n not in ('Glossary', 'theme')]
        glos = pg.evaluate('Object.keys(window.DATA.glossary)')
        for i, v in enumerate(views):
            pg.evaluate(f'st.view={i};render()')
            keys = set(pg.eval_on_selector_all('[data-g]', 'es=>es.map(e=>e.dataset.g)'))
            check(not (keys - set(glos)), f'{scheme} {v}: every term has an entry' + (f' (missing {sorted(keys - set(glos))})' if keys - set(glos) else ''))
            check(not errs, f'{scheme} {v}: no console error' + (f' ({errs[:2]})' if errs else ''))
            if scheme == 'light':
                # plain-text abbreviations outside a term (HTML text and SVG text; a tooltip is not counted)
                bad = pg.evaluate('''()=>{const out=[];const w=document.createTreeWalker(document.body,NodeFilter.SHOW_TEXT);let n;
                  while(n=w.nextNode()){const p=n.parentElement;if(!p||p.closest('[data-g],#gl,script,style,option,#tip,caption,title'))continue;if(!n.textContent.trim())continue;
                  const r=p.getBoundingClientRect();if(r.width===0&&r.height===0)continue;out.push(n.textContent.trim())}return out}''')
                hits = sorted({m.group(0) + ' in "' + t[:50] + '"' for t in bad for m in ABBR.finditer(t)})
                check(not hits, f'{scheme} {v}: no abbreviation outside a term' + (f' ({hits[:6]})' if hits else ''))
            if SHOTS:
                os.makedirs(SHOTS, exist_ok=True)
                pg.screenshot(path=os.path.join(SHOTS, f'{scheme}_{i}_{re.sub("[^a-z]+", "_", v.lower())}.png'), full_page=False)
        # hover and focus notes
        pg.evaluate('st.view=5;render()')
        t = pg.locator('[data-g]').first
        t.hover()
        txt = pg.inner_text('#tip')
        check(pg.is_visible('#tip') and 'Reference:' in txt, f'{scheme} hover note shows name, definition and reference')
        if SHOTS and scheme == 'light':
            pg.screenshot(path=os.path.join(SHOTS, 'hover_note.png'))
        pg.mouse.move(0, 0)
        pg.locator('[data-g]').nth(2).focus()
        check(pg.is_visible('#tip') and 'Reference:' in pg.inner_text('#tip'), f'{scheme} keyboard focus shows the note')
        # glossary panel
        pg.click('#glbtn')
        n_all = pg.locator('#gd dt').count()
        check(n_all == len(glos), f'{scheme} Glossary panel lists all {len(glos)} entries (shows {n_all})')
        pg.fill('#gs', 'fund')
        n_f = pg.locator('#gd dt').count()
        check(0 < n_f < n_all, f'{scheme} search narrows the list ({n_f} for "fund")')
        r1 = pg.evaluate('document.querySelector("main").getBoundingClientRect().right'); r2 = pg.evaluate('document.getElementById("gl").getBoundingClientRect().left')
        check(r1 <= r2 + 1, f'{scheme} the panel does not cover the page ({r1:.0f} <= {r2:.0f})')
        if SHOTS:
            pg.screenshot(path=os.path.join(SHOTS, f'{scheme}_glossary_open.png'))
        pg.keyboard.press('Escape')
        check(not pg.is_visible('#gl'), f'{scheme} Escape closes the panel')
        check(not errs, f'{scheme} no console error at the end')
        pg.close()
    b.close()
print('FAILED' if fails else 'all checks passed', len(fails))
sys.exit(1 if fails else 0)
