"""374c S1: a mock of the interactive scenario explorer on real data. python -I results/dashboard/explorer_mock.py [--page results/dashboard/explorer-mock.html]
One static page from one committed file, results/threshold-grid/cells.csv (385c: 228 computed cells, three seeds of 1,000 paths for 224 and one seed of 10,000 for four, the headline settings). No model, no network, the same input gives the same bytes.
Each cell is a line across five lever axes (situation, pace x, levy, end threshold, descent) and three outcome axes, the three failure axes of 382c (severity, persistence, lowest runway from year 50); an outcome axis shows the share of paths in one tier of its failure axis, as the file holds it.
The page computes no outcome: it reads a column, draws it, filters cells by lever value, and bins a share only to choose a colour (the bins are stated in the legend). Only computed cells are reachable: a lever value that no remaining cell carries is disabled; there is no interpolation."""
import argparse, csv, json, os

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(os.path.join(HERE, '..', '..'))
SRC = 'results/threshold-grid/cells.csv'
LEVERS = (('situation', 'situation'), ('x', 'pace x'), ('levy', 'levy'), ('end_gbp', 'end threshold, GBP an adult'), ('path', 'descent'))
TIERS = {
    'severity': ('Severity: the largest shortfall of the replaced revenue, % of GDP, among the paths in breach',
                 (('sev_S1_under5_pct', 'under 5%'), ('sev_S2_5to10_pct', '5 to 10%'), ('sev_S3_10to20_pct', '10 to 20%'), ('sev_S4_20plus_pct', '20% and over'))),
    'persistence': ('Persistence: years in breach (a year with the shortfall above 0.01% of GDP; censored at 300 years)',
                    (('per_P1_1to9_pct', '1 to 9 years'), ('per_P2_10to49_pct', '10 to 49 years'), ('per_P3_50to99_pct', '50 to 99 years'), ('per_P4_100plus_pct', '100 years or more'))),
    'runway': ('Lowest runway from year 50: years the long reserve covers the structural gap, the lowest over the path',
               (('run_R0_30plus_pct', '30 years or more'), ('run_R1_20to30_pct', '20 to 30 years'), ('run_R2_10to20_pct', '10 to 20 years'), ('run_R3_5to10_pct', '5 to 10 years'), ('run_R4_under5_pct', 'under 5 years'))),
}
READOUT = (('breach_pct', 'paths in breach, %'), ('still_in_breach_at_horizon_pct', 'still in breach at the horizon, %'), ('max_gap_p90_all', 'largest shortfall, P90 over all paths, % of GDP'), ('six_median', 'six taxes replaced, median year'), ('six_never_pct', 'six not replaced by the horizon, % of paths'),
           ('nine_median', 'nine taxes replaced, median year'), ('nine_never_pct', 'nine not replaced by the horizon, % of paths'), ('L100_pct_gdp_median', 'fund over GDP at year 100, median, %'), ('maj50_first_year_median', 'majority of households ahead, first year, median'),
           ('seeds', 'seeds'), ('paths', 'paths'), ('kind', 'kind of cell'), ('block', 'study block'))
BINS = ((0, 1), (1, 10), (10, 25), (25, 50), (50, 75), (75, 100.0001))                                  # for the colour only; stated in the legend
NOTE = ('A map of computed cells, not a forecast and not a probability. Every cell is a run of the headline model at the settings shown (385c); nothing between cells is estimated. '
        'The outcome axes show the share of paths in one chosen tier of a failure axis; the tiers are stated thresholds, not verdicts, and no tier is the default colour.')


def load():
    with open(os.path.join(ROOT, SRC), newline='', encoding='utf-8') as fh:
        rows = list(csv.DictReader(fh))
    keep = [k for k, _ in LEVERS] + [k for _, (_, bands) in TIERS.items() for k, _ in bands] + [k for k, _ in READOUT]
    return [{k: r[k] for k in dict.fromkeys(keep)} for r in rows]


TEMPLATE = r'''<!doctype html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>Scenario explorer, a mock</title>
<style>
:root{--bg:#fff;--fg:#1b1f24;--mut:#59636e;--line:#d0d7de;--card:#f6f8fa;--acc:#0b5cad;--ref:#111;--c0:#e8edf2;--c1:#bcd3ea;--c2:#7fb0de;--c3:#3f83c4;--c4:#1d5a9e;--c5:#0a2f5c;--none:#8a94a0}
:root:not([data-theme=light]){}
@media (prefers-color-scheme:dark){:root:not([data-theme=light]){--bg:#0e1116;--fg:#e6edf3;--mut:#9aa4af;--line:#30363d;--card:#161b22;--acc:#6cb6ff;--ref:#fff;--c0:#222a33;--c1:#2c4560;--c2:#3b6a98;--c3:#5693c9;--c4:#8ec0ec;--c5:#d4e9fb;--none:#7a8591}}
:root[data-theme=dark]{--bg:#0e1116;--fg:#e6edf3;--mut:#9aa4af;--line:#30363d;--card:#161b22;--acc:#6cb6ff;--ref:#fff;--c0:#222a33;--c1:#2c4560;--c2:#3b6a98;--c3:#5693c9;--c4:#8ec0ec;--c5:#d4e9fb;--none:#7a8591}
*{box-sizing:border-box}body{margin:0;padding:16px;font:15px/1.45 system-ui,sans-serif;background:var(--bg);color:var(--fg);max-width:1180px;margin-inline:auto}
h1{font-size:20px;margin:0 0 4px}.note{color:var(--mut);margin:0 0 12px;max-width:80ch}
.row{display:flex;flex-wrap:wrap;gap:6px 14px;align-items:center;margin:8px 0}.row b{min-width:11ch}
button,select{font:inherit;color:var(--fg);background:var(--card);border:1px solid var(--line);border-radius:6px;padding:3px 9px;cursor:pointer}
button[aria-pressed=true]{background:var(--acc);color:var(--bg);border-color:var(--acc)}button:disabled{opacity:.35;cursor:not-allowed}
.card{background:var(--card);border:1px solid var(--line);border-radius:8px;padding:10px 12px;margin:10px 0}
svg{width:100%;height:auto;display:block}svg text{fill:var(--fg);font-size:12px}svg .mut{fill:var(--mut)}svg .ax{stroke:var(--line);stroke-width:1.5}svg text.mut{paint-order:stroke;stroke:var(--card);stroke-width:3px;stroke-linejoin:round}
.legend{display:flex;flex-wrap:wrap;gap:4px 14px;align-items:center}.sw{display:inline-block;width:14px;height:14px;border-radius:3px;border:1px solid var(--line);vertical-align:-2px;margin-right:4px}
#readout dl{display:grid;grid-template-columns:max-content 1fr;gap:2px 14px;margin:6px 0 0}#readout dt{color:var(--mut)}#readout dd{margin:0}
table{border-collapse:collapse;width:100%;font-size:13px}th,td{border-bottom:1px solid var(--line);padding:3px 6px;text-align:right}th:first-child,td:first-child{text-align:left}
@media (max-width:640px){body{padding:12px}}
</style></head><body>
<h1>Scenario explorer, a mock on real data</h1>
<p class="note" id="note"></p>
<div class="card" id="levers"></div>
<div class="card"><div class="row"><b>Colour by</b><span id="colorbtns"></span></div><div class="row" id="tiers"></div><div class="legend" id="legend" aria-live="polite"></div></div>
<div class="card"><svg id="pc" viewBox="0 0 1000 440" role="img" aria-label="Parallel coordinates of the computed cells"></svg><div id="count" class="note" aria-live="polite"></div></div>
<div class="card" id="readout"><b>Cell readout</b><div id="ro">Hover or click a line; when a single cell remains it is pinned.</div></div>
<details class="card"><summary>The matching cells as a table</summary><div id="tbl" style="overflow-x:auto"></div></details>
<script>
const D=/*DATA:START*/null/*DATA:END*/;
const LEV=D.levers,TIERS=D.tiers,BINS=D.bins;
const S={f:{},tier:{},color:'none',pin:null,hover:null};
Object.keys(TIERS).forEach(a=>{S.tier[a]=TIERS[a].bands[TIERS[a].bands.length===5?4:3][0]});
const esc=s=>String(s).replace(/[&<>"]/g,c=>({'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;'}[c]));
const num=v=>parseFloat(v);
const VALS={};LEV.forEach(([k])=>{const v=[...new Set(D.cells.map(c=>c[k]))];v.sort((a,b)=>(isNaN(num(a))||isNaN(num(b)))?(a<b?-1:a>b?1:0):num(a)-num(b));VALS[k]=v});
const LAB=(k,v)=>k==='end_gbp'?'£'+Number(v).toLocaleString('en-GB'):k==='x'?'x '+v:v;
const match=(c,skip)=>LEV.every(([k])=>k===skip||S.f[k]==null||c[k]===S.f[k]);
function levers(){
  const el=document.getElementById('levers');let h='<b>Levers</b> (only computed cells can be reached; a value no remaining cell carries is disabled)';
  LEV.forEach(([k,name])=>{h+=`<div class="row"><b>${esc(name)}</b><span>`;
    h+=`<button data-k="${k}" data-v="" aria-pressed="${S.f[k]==null}">any</button> `;
    VALS[k].forEach(v=>{const ok=D.cells.some(c=>match(c,k)&&c[k]===v);h+=`<button data-k="${k}" data-v="${esc(v)}" aria-pressed="${S.f[k]===v}" ${ok?'':'disabled'}>${esc(LAB(k,v))}</button> `});h+='</span></div>'});
  el.innerHTML=h;el.querySelectorAll('button').forEach(b=>b.onclick=()=>{const k=b.dataset.k,v=b.dataset.v;S.f[k]=(v===''||S.f[k]===v)?null:v;S.pin=null;draw()});
}
function controls(){
  document.getElementById('colorbtns').innerHTML=['none',...Object.keys(TIERS)].map(a=>`<button data-c="${a}" aria-pressed="${S.color===a}">${a==='none'?'no colour':a}</button>`).join(' ');
  document.querySelectorAll('#colorbtns button').forEach(b=>b.onclick=()=>{S.color=b.dataset.c;draw()});
  document.getElementById('tiers').innerHTML=Object.keys(TIERS).map(a=>`<label>${a} tier shown on its axis <select data-a="${a}">${TIERS[a].bands.map(([k,l])=>`<option value="${k}" ${S.tier[a]===k?'selected':''}>${esc(l)}</option>`).join('')}</select></label>`).join(' ');
  document.querySelectorAll('#tiers select').forEach(s=>s.onchange=()=>{S.tier[s.dataset.a]=s.value;draw()});
}
const binOf=v=>BINS.findIndex(([lo,hi])=>v>=lo&&v<hi);
const col=c=>S.color==='none'?'var(--none)':'var(--c'+binOf(num(c[S.tier[S.color]]))+')';
function legend(){
  const el=document.getElementById('legend');
  if(S.color==='none'){el.innerHTML='<span>No colour selected. Choose an axis above; the line colour then shows the share of paths in the tier chosen for that axis.</span>';return}
  const t=TIERS[S.color],bl=t.bands.find(b=>b[0]===S.tier[S.color])[1];
  el.innerHTML=`<span><b>${esc(t.title)}</b>; colour = share of paths in the tier “${esc(bl)}”:</span>`+BINS.map(([lo,hi],i)=>`<span><span class="sw" style="background:var(--c${i})"></span>${i===BINS.length-1?lo+'% to 100%':(i===0?'under 1%':lo+'% to under '+hi+'%')}</span>`).join('');
}
const W=1000,H=440,T=50,B=40,AX=[...LEV.map(([k,n])=>({k,n,t:'lev'})),...Object.keys(TIERS).map(a=>({k:a,n:a,t:'out'}))];
const xp=i=>60+i*(W-120)/(AX.length-1);
function yv(a,c){if(a.t==='lev'){const v=VALS[a.k],i=v.indexOf(c[a.k]);return v.length===1?(T+H-B)/2:T+(H-T-B)*(1-i/(v.length-1))}return T+(H-T-B)*(1-num(c[S.tier[a.k]])/100)}
function pc(){
  const svg=document.getElementById('pc');let s='';
  AX.forEach((a,i)=>{const x=xp(i);s+=`<line class="ax" x1="${x}" x2="${x}" y1="${T}" y2="${H-B}"/><text x="${x}" y="${T-26}" text-anchor="middle">${esc(a.t==='lev'?a.n:a.n+' tier')}</text>`;
    if(a.t==='lev')VALS[a.k].forEach((v,j,arr)=>{const y=arr.length===1?(T+H-B)/2:T+(H-T-B)*(1-j/(arr.length-1));s+=`<text class="mut" x="${x}" y="${y+4}" text-anchor="${i===0?'end':'start'}" dx="${i===0?-6:6}">${esc(LAB(a.k,v).replace('10m_','£10m ').replace('1m_','£1m ').replace('2m_','£2m ').replace(/_/g,' '))}</text>`});
    else{s+=`<text class="mut" x="${x}" y="${T-12}" text-anchor="middle">${esc(TIERS[a.k].bands.find(b=>b[0]===S.tier[a.k])[1])}</text><text class="mut" x="${x+6}" y="${T+4}">100%</text><text class="mut" x="${x+6}" y="${H-B+4}">0%</text>`}});
  const ms=D.cells.filter(c=>match(c)),other=D.cells.filter(c=>!match(c));
  const path=c=>AX.map((a,i)=>(i?'L':'M')+xp(i).toFixed(1)+' '+yv(a,c).toFixed(1)).join(' ');
  s+='<g fill="none">'+other.map(c=>`<path d="${path(c)}" stroke="var(--line)" stroke-width="1" opacity=".5"/>`).join('')+'</g>';
  s+='<g fill="none" id="lines">'+ms.map(c=>{const id=D.cells.indexOf(c),on=S.pin===id||S.hover===id;return `<path data-i="${id}" d="${path(c)}" stroke="${on?'var(--ref)':col(c)}" stroke-width="${on?3.2:1.6}" opacity="${on?1:.6}"/>`}).join('')+'</g>';
  svg.innerHTML=s;
  svg.querySelectorAll('#lines path').forEach(p=>{p.style.cursor='pointer';p.onmouseenter=()=>{S.hover=+p.dataset.i;ro()};p.onmouseleave=()=>{S.hover=null;ro()};p.onclick=()=>{S.pin=+p.dataset.i;draw()}});
  document.getElementById('count').textContent=`${ms.length} of ${D.cells.length} computed cells match; the other cells are drawn faint. Lever axes list only the values the grid computed; an outcome axis is a share of paths, 0 to 100%.`;
  return ms;
}
function ro(){
  const ms=D.cells.filter(c=>match(c)),i=S.hover!=null?S.hover:(S.pin!=null?S.pin:(ms.length===1?D.cells.indexOf(ms[0]):null));
  const el=document.getElementById('ro');if(i==null){el.textContent='Hover or click a line; when a single cell remains it is pinned.';return}
  const c=D.cells[i];let h='<dl>';LEV.forEach(([k,n])=>h+=`<dt>${esc(n)}</dt><dd>${esc(LAB(k,c[k]))}</dd>`);
  Object.keys(TIERS).forEach(a=>{h+=`<dt>${esc(TIERS[a].title)}</dt><dd>${TIERS[a].bands.map(([k,l])=>esc(l)+': '+(+(+c[k]).toFixed(1))+'%').join('; ')}</dd>`});
  D.readout.forEach(([k,n])=>h+=`<dt>${esc(n)}</dt><dd>${esc(c[k])}</dd>`);el.innerHTML=h+'</dl>';
}
function table(ms){
  const cols=LEV.map(([k,n])=>[k,n]).concat(Object.keys(TIERS).map(a=>[S.tier[a],a+': '+TIERS[a].bands.find(b=>b[0]===S.tier[a])[1]]));
  document.getElementById('tbl').innerHTML='<table><thead><tr>'+cols.map(c=>`<th>${esc(c[1])}</th>`).join('')+'</tr></thead><tbody>'+ms.slice(0,60).map(c=>'<tr>'+cols.map(([k],j)=>`<td>${esc(j<LEV.length?LAB(k,c[k]):(+(+c[k]).toFixed(1))+'%')}</td>`).join('')+'</tr>').join('')+'</tbody></table>'+(ms.length>60?`<p class="note">${ms.length-60} more cells match; narrow the levers to list them.</p>`:'');
}
function draw(){levers();controls();legend();const ms=pc();ro();table(ms)}
document.getElementById('note').textContent=D.note;
document.documentElement.dataset.theme=document.documentElement.dataset.theme||'';
draw();
</script></body></html>
'''


def build(page=None):
    rows = load()
    data = dict(note=NOTE, levers=[[k, n] for k, n in LEVERS], cells=rows, bins=[list(b) for b in BINS], readout=[list(r) for r in READOUT],
                tiers={a: dict(title=t, bands=[list(b) for b in bands]) for a, (t, bands) in TIERS.items()})
    html = TEMPLATE.replace('/*DATA:START*/null/*DATA:END*/', json.dumps(data, sort_keys=True, ensure_ascii=True, separators=(',', ':')))
    if page:
        os.makedirs(os.path.dirname(os.path.abspath(page)), exist_ok=True)
        with open(page, 'w', encoding='utf-8', newline='\n') as fh:
            fh.write(html)
    return html


if __name__ == '__main__':
    ap = argparse.ArgumentParser()
    ap.add_argument('--page', default=os.path.join(HERE, 'explorer-mock.html'))
    A = ap.parse_args()
    h = build(A.page)
    print(f'{A.page}: {len(h):,} bytes, {len(load())} cells from {SRC}')
