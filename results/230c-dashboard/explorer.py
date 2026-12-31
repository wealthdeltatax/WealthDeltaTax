"""The explorer of the results dashboard (brief 374c S2, S3): python -I results/230c-dashboard/explorer.py [--page results/230c-dashboard/explorer.html]
One static page from two committed files behind a study switch: the grid of 385c (results/385c-threshold-grid/cells.csv, 228 computed cells) and the schedule study of 397c (results/397c-schedule-authority/cells.csv, 182 computed cells and one that did not converge, listed and not drawn). No model, no network, the same input gives the same bytes.
Each cell is a line across the study's lever axes and three outcome axes, the three failure axes of 382c (severity, persistence, lowest runway from year 50); an outcome axis shows the share of paths in one tier of its failure axis, or in any breach (the author's opening, 2026-12-13); one axis colours the lines, with a legend of the stated bands and four stated share bins.
The page computes no outcome: it reads a column, draws it, filters cells by lever value, and bins a share only to choose a colour. Only computed cells are reachable: a lever value that no remaining cell carries is disabled; there is no interpolation. The two studies have different levers, so each has its own column set; the outcome columns have the same names in both files."""
import argparse, csv, gzip, json, os

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(os.path.join(HERE, '..', '..'))
SRC = 'results/385c-threshold-grid/cells.csv'                                                            # the first study's file (the tests and the checks name it)
ANY = ('breach_pct', 'any breach')                                                                  # the opening tier of every outcome axis (author ruling 2026-12-13): no tier privileged
OUT_COLS = ('breach_pct', 'still_in_breach_at_horizon_pct', 'max_gap_p90_all', 'six_median', 'six_never_pct', 'nine_median', 'nine_never_pct', 'L100_pct_gdp_median', 'maj50_first_year_median', 'seeds', 'paths')
OUT_LAB = {'breach_pct': 'paths in breach, %', 'still_in_breach_at_horizon_pct': 'still in breach at the horizon, %', 'max_gap_p90_all': 'largest shortfall, P90 over all paths, % of GDP', 'six_median': 'six taxes replaced, median year',
           'six_never_pct': 'six not replaced by the horizon, % of paths', 'nine_median': 'nine taxes replaced, median year', 'nine_never_pct': 'nine not replaced by the horizon, % of paths',
           'L100_pct_gdp_median': 'fund over GDP at year 100, median, %', 'maj50_first_year_median': 'majority of households ahead, first year, median', 'seeds': 'seeds', 'paths': 'paths'}
STUDIES = (
    dict(id='grid', name='Threshold grid (385c)', src=SRC, key='thr', on=True,
         levers=(('situation', 'situation'), ('x', 'pace x'), ('levy', 'levy'), ('end_gbp', 'end threshold, GBP an adult'), ('start_gbp', 'descent start, GBP'), ('years', 'descent years'), ('shape', 'descent shape')),
         filters=(('kind', 'run size'),), extra=('path', 'block'), where=None,                          # the four 10,000-path points repeat the lever values of four grid cells: run size is a selector with no axis
         reference=dict(x='10', levy='N1', end_gbp='150000', path='fixed'), dashed=['kind', 'point'],    # drawn as a strong line (OA-20261208-12)
         readout=(('block', 'study block'),) + tuple((k, OUT_LAB[k]) for k in OUT_COLS), blank='fixed (none)',
         kinds={'grid': '3 seeds × 1,000 paths', 'point': '1 seed × 10,000 paths'},
         refnote='The strong line is the reference cell (x 10, N1, the fixed £150,000 threshold); a dashed one is its 10,000-path point.',
         note='A map of computed cells, not a forecast and not a probability. Every cell is a run of the headline model at the settings shown (385c); nothing between cells is estimated. '
              'The outcome axes show the share of paths in one chosen tier of a failure axis; the tiers are stated thresholds, not verdicts, and no tier is the default colour.'),
    dict(id='schedule', name='Schedule authority (397c)', src='results/397c-schedule-authority/cells.csv', key='sch', on=True,
         levers=(('situation', 'situation'), ('kind', 'scored as'), ('target_M2', 'matched to M2'), ('family', 'curve'), ('tau_0', 'anchor tau 0, the rate at the threshold'), ('tau_m', 'ceiling tau m, the top rate'), ('k_ln', 'steepness k'),
                 ('end_gbp', 'end threshold, GBP an adult')),
         filters=(), extra=('status',), where=('status', 'ok'),                                          # the one cell that did not converge has no run: listed, not drawn
         reference=dict(kind='asbuilt', family='logistic_ln', tau_0='0.04', tau_m='0.9', k_ln='1', end_gbp='150000'), dashed=None,
         readout=(('shape', 'cell name'), ('scale', 'scale of the curve (1 as built)'), ('max_rate', 'top effective rate')) + tuple((k, OUT_LAB[k]) for k in OUT_COLS), blank='as built (none)',
         kinds={'asbuilt': 'as built', 'matched': 'matched to M2'},
         refnote='The strong line is the default curve as built (anchor 0.04, ceiling 0.9, steepness 1, the £150,000 threshold). Pace x is 10 in every cell; the council never reacts; the cell name and the curve scale are in the readout.',
         note='A map of computed cells, not a forecast and not a probability. Every cell is the headline model at run 8 settings with the tax schedule of the cell (397c); "as built" is the curve as written, "matched" the same curve scaled so its wealth-tax equivalent is the stated M2. '
              'Flat and ramp curves carry the logistic columns as stored (the report defines each curve). The outcome axes are the same failure axes as the grid.'),
)
E508 = 'results/508c-new-design/export/cells.csv.gz'
MAN508 = json.load(open(os.path.join(ROOT, 'results/508c-new-design/export/manifest.json'), encoding='utf-8'))
PRE_FIX = ' (before lien fix)'                                  # on every figure that reads past year 30 (guru, 2026-12-30)


def lab508(k):
    o = MAN508['outcomes'].get(k)
    if o is None:
        return k
    return o['label'] + (', %' if o['unit'] == '% of paths' else (', ' + o['unit'] if o['unit'] not in ('', 'year') else '')) + (PRE_FIX if o['past_year_30'] else '')


STUDY_508 = dict(id='new', name='New design (508c)', src=E508, key='new', on=True,
    levers=(('arm', 'assessment rule'), ('sit', 'situation'), ('policy', 'council policy'), ('fund_return', "fund's mean real return"), ('levy', 'tranche levy'), ('variant', 'one-lever variant (central = none)')),
    filters=(('scenario', 'scenario'), ('window', 'assessment window'), ('stress', 'stress'), ('lag', 'council lag'), ('res_block', 'block length of the draw'), ('seed', 'seed')),
    extra=(), where=None, anycol='breach_any_year_pct',
    reference=dict(variant='central', policy='fast-T2-band40-80', window='W0', stress='off', fund_return='4.74', res_block='0', lag='1', seed='20261118'), dashed=['arm', 'endpoint'],
    readout=tuple((k, lab508(k)) for k in ('breach_any_year_pct', 'tier1_paths_pct', 'tier2_paths_pct', 'still_in_breach_at_horizon_pct', 'max_gap_p90', 'six_p50', 'never_six_pct', 'nine_p50',
                                           'never_nine_pct', 'fund_pct_gdp_p50_y100', 'maj50_first_year_median')) + (('paths', 'paths'),),
    single=(('tier1_paths_pct', 'tier 1 (lower is better)', 'long reserve paid a refund'), ('tier2_paths_pct', 'tier 2 (lower is better)', 'refund unpaid or draw')),
    values=dict(arm=dict(area='area', endpoint='end-point', control='control')),
    heads=dict(arm='rule', policy='policy', fund_return='return', levy='levy', variant='variant'),
    blank='none', kinds={},
    refnote='The strong lines are the reference cell (banded Fast T2, central scenario at 4.74%, first seed) under each arm: both assessment rules and the control (the end-point rule without the new levers); the dashed one is the end-point rule.',
    note='A map of computed cells, not a forecast and not a probability. One line is one seed of 1,000 paths (508c); nothing between cells is estimated. Both assessment rules are shown, area and end-point; neither is chosen. '
         'Tier 1 is the share of paths where the long reserve had to pay a refund: lower is better. ' + MAN508['lien_note'] + ' On this page that is every outcome axis and every outcome figure.')
STUDIES = STUDIES + (STUDY_508,)
STUDY_ORDER = tuple(d['id'] for d in STUDIES)
SRC_OF = {d['id']: d['src'] for d in STUDIES}
BINS = ((0, 1), (1, 10), (10, 50), (50, 100.0001))                                                  # for the colour only; stated in the legend
TIERS = {
    'severity': ('Severity: the largest shortfall of the replaced revenue, % of GDP, among the paths in breach',
                 (('sev_S1_under5_pct', 'under 5%'), ('sev_S2_5to10_pct', '5 to 10%'), ('sev_S3_10to20_pct', '10 to 20%'), ('sev_S4_20plus_pct', '20% and over'))),
    'persistence': ('Persistence: years in breach (a year with the shortfall above 0.01% of GDP; censored at 300 years)',
                    (('per_P1_1to9_pct', '1 to 9 years'), ('per_P2_10to49_pct', '10 to 49 years'), ('per_P3_50to99_pct', '50 to 99 years'), ('per_P4_100plus_pct', '100 years or more'))),
    'runway': ('Lowest runway from year 50: years the long reserve covers the structural gap, the lowest over the path',
               (('run_R0_30plus_pct', '30 years or more'), ('run_R1_20to30_pct', '20 to 30 years'), ('run_R2_10to20_pct', '10 to 20 years'), ('run_R3_5to10_pct', '5 to 10 years'), ('run_R4_under5_pct', 'under 5 years'))),
}
def load(study):
    path = os.path.join(ROOT, study['src'])
    with (gzip.open if path.endswith('.gz') else open)(path, 'rt', newline='', encoding='utf-8') as fh:
        rows = list(csv.DictReader(fh))
    keep = [k for k, _ in study['levers']] + [k for k, _ in study['filters']] + list(study['extra']) + [study.get('anycol', ANY[0])] + [k for k, *_ in study.get('single', ())] + [k for _, (_, bands) in TIERS.items() for k, _ in bands] + [k for k, _ in study['readout']]
    out, listed = [], []
    for i, r in enumerate(rows):
        row = {k: r[k] for k in dict.fromkeys(keep)}
        if 'anycol' in study:
            row[ANY[0]] = r[study['anycol']]                                                       # the same quantity under the name the outcome axes use
        row['_i'] = str(i)                                                                          # the row of the study's csv, so a printed number names its source cell
        if study['where'] and r[study['where'][0]] != study['where'][1]:
            listed.append({k: row[k] for k in ('_i',) + tuple(k for k, _ in study['levers'])} | {'why': r.get('why', ''), 'status': r[study['where'][0]]})
        else:
            out.append(row)
    return out, listed


TEMPLATE = r'''<!doctype html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>Explorer</title>
<style>
:root{--bg:#fff;--fg:#1b1f24;--mut:#59636e;--line:#d0d7de;--card:#f6f8fa;--acc:#0b5cad;--ref:#111;--c0:#dbe7f3;--c1:#8fb7dd;--c2:#3f83c4;--c3:#0a2f5c;--none:#8a94a0}
@media (prefers-color-scheme:dark){:root:not([data-theme=light]){--bg:#0e1116;--fg:#e6edf3;--mut:#9aa4af;--line:#30363d;--card:#161b22;--acc:#6cb6ff;--ref:#fff;--c0:#27384b;--c1:#3b6a98;--c2:#6fa6d8;--c3:#d4e9fb;--none:#7a8591}}
:root[data-theme=dark]{--bg:#0e1116;--fg:#e6edf3;--mut:#9aa4af;--line:#30363d;--card:#161b22;--acc:#6cb6ff;--ref:#fff;--c0:#27384b;--c1:#3b6a98;--c2:#6fa6d8;--c3:#d4e9fb;--none:#7a8591}
*{box-sizing:border-box}body{margin:0;padding:16px;font:15px/1.45 system-ui,sans-serif;background:var(--bg);color:var(--fg);max-width:1180px;margin-inline:auto}
h1{font-size:20px;margin:0 0 4px}.note{color:var(--mut);margin:0 0 12px;max-width:80ch}
.row{display:flex;flex-wrap:wrap;gap:6px 14px;align-items:center;margin:8px 0}.row>b{min-width:15ch}
button,select{font:inherit;color:var(--fg);background:var(--card);border:1px solid var(--line);border-radius:6px;padding:3px 9px;cursor:pointer}
button[aria-pressed=true]{background:var(--acc);color:var(--bg);border-color:var(--acc)}button:disabled{opacity:.35;cursor:not-allowed}
.card{background:var(--card);border:1px solid var(--line);border-radius:8px;padding:10px 12px;margin:10px 0}
.scroll{overflow-x:auto}svg{display:block;min-width:760px;width:100%;height:auto}svg text{fill:var(--fg);font-size:12px}svg text.mut{fill:var(--mut);paint-order:stroke;stroke:var(--card);stroke-width:3px;stroke-linejoin:round}svg text.na{fill:var(--mut);font-style:italic}svg .ax{stroke:var(--line);stroke-width:1.5}
.legend{display:flex;flex-wrap:wrap;gap:4px 14px;align-items:center}.sw{display:inline-block;width:14px;height:14px;border-radius:3px;border:1px solid var(--line);vertical-align:-2px;margin-right:4px}
#readout dl{display:grid;grid-template-columns:minmax(0,max-content) minmax(0,1fr);gap:2px 14px;margin:6px 0 0}#readout dt{color:var(--mut);overflow-wrap:anywhere}@media (max-width:640px){#readout dl{grid-template-columns:minmax(0,1fr)}#readout dd{margin-bottom:4px}}#readout dd{margin:0;overflow-wrap:anywhere}
table{border-collapse:collapse;width:100%;font-size:13px}th,td{border-bottom:1px solid var(--line);padding:3px 6px;text-align:right}th:first-child,td:first-child{text-align:left}
@media (max-width:640px){body{padding:12px}}
</style></head><body>
<h1>Explorer</h1>
<p class="note" id="note"></p>
<div class="card"><div class="row"><b>Study</b><span id="studies"></span></div></div>
<div class="card" id="levers"></div>
<div class="card"><div class="row"><b>Colour by</b><span id="colorbtns"></span></div><div class="row" id="tiers"></div><div class="legend" id="legend" aria-live="polite"></div></div>
<div class="card"><div class="scroll"><svg id="pc" viewBox="0 0 1100 440" role="img" aria-label="Parallel coordinates of the computed cells"></svg></div><div id="count" class="note" aria-live="polite"></div></div>
<div class="card" id="readout"><b>Cell readout</b><div id="ro">Hover or click a line; when a single cell remains it is pinned.</div></div>
<details class="card"><summary>The matching cells as a table</summary><div id="tbl" class="scroll"></div></details>
<script>
const D=/*DATA:START*/null/*DATA:END*/;
const TIERS=D.tiers,BINS=D.bins,ANY=D.any;
let K=D.order[0],ST,LEV,FIL,SEL,VALS,AX;
const S={f:{},tier:{},color:'none',pin:null,hover:null};
Object.keys(TIERS).forEach(a=>{S.tier[a]=ANY[0]});
const esc=s=>String(s).replace(/[&<>"]/g,c=>({'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;'}[c]));
const num=v=>parseFloat(v);
function setStudy(k){
  K=k;ST=D.studies[k];LEV=ST.levers;FIL=ST.filters;SEL=[...LEV,...FIL];S.f={};S.pin=null;S.hover=null;VALS={};
  SEL.forEach(([q])=>{const v=[...new Set(ST.cells.map(c=>c[q]))];v.sort((a,b)=>a===''?-1:b===''?1:(isNaN(num(a))||isNaN(num(b)))?(a<b?-1:a>b?1:0):num(a)-num(b));VALS[q]=v});
  AX=[...LEV.map(([q,n])=>({k:q,n,t:'lev'})),...Object.keys(TIERS).map(a=>({k:a,n:a,t:'out'})),...ST.single.map(([k,n,d])=>({k,n,d,t:'one'}))];
  document.getElementById('note').textContent=ST.note;
}
const LAB=(k,v)=>v===''?ST.blank:ST.values[k]&&ST.values[k][v]?ST.values[k][v]:k==='end_gbp'||k==='start_gbp'?'£'+Number(v).toLocaleString('en-GB'):k==='x'?'x '+v:k==='years'?v+' years':k==='target_M2'?'M2 '+v:k==='kind'?(ST.kinds[v]||v):v;
const match=(c,skip)=>SEL.every(([k])=>k===skip||S.f[k]==null||c[k]===S.f[k]);
const isRef=c=>Object.keys(ST.reference).every(k=>c[k]===ST.reference[k]);
function studies(){const el=document.getElementById('studies');el.innerHTML=D.order.map(id=>`<button data-s="${id}" aria-pressed="${id===K}">${esc(D.studies[id].name)} · ${D.studies[id].cells.length} computed cells</button>`).join(' ');
  el.querySelectorAll('button').forEach(b=>b.onclick=()=>{if(b.dataset.s!==K){setStudy(b.dataset.s);draw()}})}
function levers(){
  const el=document.getElementById('levers');let h='<b>Levers</b> (only computed cells can be reached; a value no remaining cell carries is disabled)';
  SEL.forEach(([k,name])=>{h+=`<div class="row"><b>${esc(name)}</b><span>`;
    h+=`<button data-k="${k}" data-i="-1" aria-pressed="${S.f[k]==null}">any</button> `;
    VALS[k].forEach((v,i)=>{const ok=ST.cells.some(c=>match(c,k)&&c[k]===v);h+=`<button data-k="${k}" data-i="${i}" aria-pressed="${S.f[k]===v}" ${ok?'':'disabled'}>${esc(LAB(k,v))}</button> `});h+='</span></div>'});
  el.innerHTML=h;el.querySelectorAll('button').forEach(b=>b.onclick=()=>{const k=b.dataset.k,i=+b.dataset.i,v=i<0?null:VALS[k][i];S.f[k]=(v==null||S.f[k]===v)?null:v;S.pin=null;draw()});
}
function controls(){
  document.getElementById('colorbtns').innerHTML=['none',...Object.keys(TIERS)].map(a=>`<button data-c="${a}" aria-pressed="${S.color===a}">${a==='none'?'no colour':a}</button>`).join(' ');
  document.querySelectorAll('#colorbtns button').forEach(b=>b.onclick=()=>{S.color=b.dataset.c;draw()});
  document.getElementById('tiers').innerHTML=Object.keys(TIERS).map(a=>`<label>${a} tier shown on its axis <select data-a="${a}"><option value="${ANY[0]}" ${S.tier[a]===ANY[0]?'selected':''}>${esc(ANY[1])}</option>${TIERS[a].bands.map(([k,l])=>`<option value="${k}" ${S.tier[a]===k?'selected':''}>${esc(l)}</option>`).join('')}</select></label>`).join(' ');
  document.querySelectorAll('#tiers select').forEach(s=>s.onchange=()=>{S.tier[s.dataset.a]=s.value;draw()});
}
const tierLabel=a=>S.tier[a]===ANY[0]?ANY[1]:TIERS[a].bands.find(b=>b[0]===S.tier[a])[1];
const binOf=v=>BINS.findIndex(([lo,hi])=>v>=lo&&v<hi);
const col=c=>S.color==='none'?'var(--none)':'var(--c'+binOf(num(c[S.tier[S.color]]))+')';
const binLab=([lo,hi],i)=>i===0?'under '+hi+'%':i===BINS.length-1?lo+'% and over':lo+'% to under '+hi+'%';
function legend(){
  const el=document.getElementById('legend');
  if(S.color==='none'){el.innerHTML='<span>No colour selected. Choose an axis above; the line colour then shows the share of paths in the tier chosen for that axis.</span>';return}
  el.innerHTML=`<span><b>${esc(TIERS[S.color].title)}</b>; colour = share of paths in the tier “${esc(tierLabel(S.color))}”${esc(ST.prefix)}:</span>`+BINS.map((b,i)=>`<span><span class="sw" style="background:var(--c${i})"></span>${esc(binLab(b,i))}</span>`).join('');
}
const W=1100,H=440,T=60,B=40;
const xp=i=>70+i*(W-140)/(AX.length-1);
function yv(a,c){if(a.t==='lev'){const v=VALS[a.k],i=v.indexOf(c[a.k]);return v.length===1?(T+H-B)/2:T+(H-T-B)*(1-i/(v.length-1))}return T+(H-T-B)*(1-num(c[a.t==='one'?a.k:S.tier[a.k]])/100)}
function pc(){
  const svg=document.getElementById('pc');let s='';
  AX.forEach((a,i)=>{const x=xp(i);s+=`<line class="ax" x1="${x}" x2="${x}" y1="${T}" y2="${H-B}"/><text x="${x}" y="${T-34}" text-anchor="middle">${esc(a.t==='lev'?ST.heads[a.k]||a.n.split(',')[0].split(' (')[0]:a.t==='one'?a.n.split(' (')[0]:a.n+' tier')}</text>`;
    if(a.t!=='lev'&&ST.prefix)s+=`<text class="mut" data-prefix="1" x="${x}" y="${H-B+20}" text-anchor="middle">before lien fix</text>`;
    if(a.t==='lev')VALS[a.k].forEach((v,j,arr)=>{const y=arr.length===1?(T+H-B)/2:T+(H-T-B)*(1-j/(arr.length-1));s+=`<text class="${v===''?'na':'mut'}" x="${x}" y="${y+4}" text-anchor="${i===0?'end':'start'}" dx="${i===0?-6:6}">${esc(LAB(a.k,v))}</text>`});
    else{s+=`<text class="mut" x="${x}" y="${T-20}" text-anchor="middle">${esc(a.t==='one'?'lower is better':tierLabel(a.k))}</text><text class="mut" x="${x+6}" y="${T+4}">100%</text><text class="mut" x="${x+6}" y="${H-B+4}">0%</text>`}});
  const ms=ST.cells.filter(c=>match(c)),other=ST.cells.filter(c=>!match(c));
  const path=c=>AX.map((a,i)=>(i?'L':'M')+xp(i).toFixed(1)+' '+yv(a,c).toFixed(1)).join(' ');
  s+='<g fill="none">'+other.map(c=>`<path d="${path(c)}" stroke="var(--line)" stroke-width="1" opacity=".5"/>`).join('')+'</g>';
  s+='<g fill="none" id="lines">'+ms.map(c=>{const id=ST.cells.indexOf(c),on=S.pin===id||S.hover===id;return `<path data-i="${id}" d="${path(c)}" stroke="${on?'var(--ref)':col(c)}" stroke-width="${on?3.2:1.6}" opacity="${on?1:.6}"/>`}).join('')+'</g>';
  s+='<g fill="none" id="refs">'+ms.filter(isRef).map(c=>`<path data-ref="1" d="${path(c)}" stroke="var(--ref)" stroke-width="3" ${ST.dashed&&c[ST.dashed[0]]===ST.dashed[1]?'stroke-dasharray="7 4"':''} pointer-events="none"/>`).join('')+'</g>';
  svg.innerHTML=s;
  svg.querySelectorAll('#lines path').forEach(p=>{p.style.cursor='pointer';p.onmouseenter=()=>{S.hover=+p.dataset.i;ro()};p.onmouseleave=()=>{S.hover=null;ro()};p.onclick=()=>{S.pin=+p.dataset.i;draw()}});
  document.getElementById('count').textContent=`${ms.length} of ${ST.cells.length} computed cells match; the other cells are drawn faint. ${ST.refnote} Lever axes list only the values this study computed; an outcome axis is a share of paths, 0 to 100%.`+(ST.listed.length?` Not drawn: ${ST.listed.length} cell${ST.listed.length>1?'s':''} that did not converge, listed under the table.`:'');
  return ms;
}
function ro(){
  const ms=ST.cells.filter(c=>match(c)),i=S.hover!=null?S.hover:(S.pin!=null?S.pin:(ms.length===1?ST.cells.indexOf(ms[0]):null));
  const el=document.getElementById('ro');if(i==null){el.textContent='Hover or click a line; when a single cell remains it is pinned.';return}
  const c=ST.cells[i],cell=(k,txt)=>`<dd data-src="${ST.key}|${c._i}|${k}" data-v="${esc(c[k])}">${esc(txt==null?c[k]:txt)}</dd>`;
  let h='<dl>';SEL.forEach(([k,n])=>h+=`<dt>${esc(n)}</dt>${cell(k,LAB(k,c[k]))}`);
  Object.keys(TIERS).forEach(a=>{h+=`<dt>${esc(TIERS[a].title+ST.prefix)}</dt><dd>${TIERS[a].bands.map(([k,l])=>esc(l)+': <span data-src="'+ST.key+'|'+c._i+'|'+k+'" data-v="'+esc(c[k])+'">'+esc(c[k])+'</span>%').join('; ')}</dd>`});
  ST.readout.forEach(([k,n])=>h+=`<dt>${esc(n)}</dt>${cell(k)}`);el.innerHTML=h+'</dl>';
}
function table(ms){
  const cols=SEL.map(([k,n])=>[k,n]).concat(Object.keys(TIERS).map(a=>[S.tier[a],a+': '+tierLabel(a)+ST.prefix])).concat(ST.single.map(([k,n])=>[k,n+ST.prefix]));
  document.getElementById('tbl').innerHTML='<table><thead><tr>'+cols.map(c=>`<th>${esc(c[1])}</th>`).join('')+'</tr></thead><tbody>'+ms.slice(0,60).map(c=>'<tr>'+cols.map(([k],j)=>`<td>${esc(j<SEL.length?LAB(k,c[k]):c[k]+'%')}</td>`).join('')+'</tr>').join('')+'</tbody></table>'+(ms.length>60?`<p class="note">${ms.length-60} more cells match; narrow the levers to list them.</p>`:'')+(ST.listed.length?`<p class="note" id="listed">Not computed: ${ST.listed.map(l=>esc(LEV.map(([k])=>LAB(k,l[k])).join(', ')+' ('+l.status+'; '+l.why+')')).join('; ')}</p>`:'');
}
function draw(){studies();levers();controls();legend();const ms=pc();ro();table(ms)}
setStudy(K);draw();
</script></body></html>
'''


def build(page=None):
    studies = {}
    for st in STUDIES:
        cells, listed = load(st)
        studies[st['id']] = dict(name=st['name'], key=st['key'], levers=[list(x) for x in st['levers']], filters=[list(x) for x in st['filters']], reference=st['reference'], dashed=st['dashed'], blank=st['blank'], kinds=st['kinds'],
                                 refnote=st['refnote'], note=st['note'], values=st.get('values', {}), heads=st.get('heads', {}), single=[list(x) for x in st.get('single', ())], prefix=PRE_FIX if 'single' in st else '', cells=cells, listed=listed, readout=[list(r) for r in st['readout'] if r[0] not in {k for k, _ in st['levers']} | {k for k, _ in st['filters']}])
    data = dict(order=list(STUDY_ORDER), studies=studies, any=list(ANY), bins=[list(b) for b in BINS], tiers={a: dict(title=t, bands=[list(b) for b in bands]) for a, (t, bands) in TIERS.items()})
    html = TEMPLATE.replace('/*DATA:START*/null/*DATA:END*/', json.dumps(data, sort_keys=True, ensure_ascii=True, separators=(',', ':')))
    if page:
        os.makedirs(os.path.dirname(os.path.abspath(page)), exist_ok=True)
        with open(page, 'w', encoding='utf-8', newline='\n') as fh:
            fh.write(html)
    return html


if __name__ == '__main__':
    ap = argparse.ArgumentParser()
    ap.add_argument('--page', default=os.path.join(HERE, 'explorer.html'))
    A = ap.parse_args()
    h = build(A.page)
    print(f'{A.page}: {len(h):,} bytes, ' + ', '.join(f'{len(load(st)[0])} cells from {st["src"]}' for st in STUDIES))
