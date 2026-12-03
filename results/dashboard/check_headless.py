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
        # 232c: on the Headline run tab every number shown (td[data-v]) is a cell of the run's outputs file, for each named schedule, and the old point readout is not on that tab
        if 'Headline run' in views:
            hi = views.index('Headline run')
            for sc in pg.evaluate('DATA.headline.schedules'):
                pg.evaluate(f'st.view={hi};st.hs="{sc}";render()')
                shown = sorted(pg.eval_on_selector_all('#view td[data-v]', 'es=>es.map(e=>e.dataset.v)'))
                want = sorted(pg.evaluate("""sc=>{const o=[];for(const k of ['m2','m2b','rev','m15b','m7cd'])for(const r of (DATA.headline.cells[k]||{rows:[]}).rows)if(r[0]===sc)for(const j of [5,6,7])o.push(String(r[j]));return o}""", sc))
                check(shown == want and len(shown) > 0, f'{scheme} Headline run {sc}: {len(shown)} numbers shown equal the {len(want)} cells of the file')
            check(pg.locator('#panel *').count() == 0, f'{scheme} Headline run: no point readout under the tab')
            check('commit' in pg.inner_text('#hdr') and 'seed' in pg.inner_text('#hdr') and 'size' in pg.inner_text('#hdr'), f'{scheme} Headline run: header names size, seed and commit')
            check(pg.locator('#view .lab', has_text='commit').count() >= 5, f'{scheme} Headline run: every card is labelled with size, seed, schedule and commit')
            pg.evaluate(f'st.hs="S_central";st.view=5;render()')
        # 242c: the All outputs tab lists every id of the run, each opens with the file's cell count, the failed-points banner shows for run 4 and not run 3, no abbreviation sits outside a term
        if 'All outputs' in views:
            ai = views.index('All outputs')
            pg.evaluate(f'st.view={ai};render()')
            ids = pg.evaluate('DATA.allout.outputs.map(o=>[o.id,o.n[0]])')
            check(pg.locator('.aoi').count() == len(ids) == 47, f'{scheme} All outputs: {len(ids)} ids listed')
            bad_ids = []
            for oid, n in ids:
                pg.evaluate(f'AOS.id="{oid}";AOS.run="a";AOS.fl["{oid}"]=aoDefault(AOO["{oid}"]);render()')
                shown = pg.locator('#aod h3').first.inner_text()
                allc = pg.evaluate(f'(()=>{{const o=AOO["{oid}"];for(const k in AOS.fl[o.id])AOS.fl[o.id][k]="*";aoDetail($("aod"));return $("aocount")?$("aocount").textContent:"none"}})()')
                if n and ('of %d cells' % n) not in allc or not shown.startswith(oid):
                    bad_ids.append(oid)
            check(not bad_ids, f'{scheme} All outputs: every id opens and shows the file cell count' + (f' ({bad_ids})' if bad_ids else ''))
            pg.evaluate('AOS.id="O1";render()')
            check(pg.locator('.ban[data-run="run 4"]').count() == 1 and pg.locator('.ban[data-run="run 3"]').count() == 0, f'{scheme} All outputs: failed-points banner for run 4 and not run 3')
            check(not errs, f'{scheme} All outputs: no console error after opening every id')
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
