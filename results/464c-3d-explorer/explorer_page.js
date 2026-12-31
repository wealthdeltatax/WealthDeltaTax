// 464c: the page's DOM code. Uses the functions of explorer_core.js (mean, fieldsOf, points, tableRows, swap ...), inlined before this file.
'use strict';
const ALL = JSON.parse(document.getElementById('data').textContent).studies;
let D = ALL[0], st = defaultState(D);
const $ = id => document.getElementById(id), NS = 'http://www.w3.org/2000/svg';
const esc = s => String(s).replace(/[&<>"]/g, c => ({'&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;'}[c]));
const fmt = v => typeof v === 'number' ? (Math.abs(v) >= 1e4 || (v !== 0 && Math.abs(v) < 1e-2) ? v.toExponential(2) : String(+v.toPrecision(4))) : String(v);
const flab = f => f.label + (f.unit ? ' (' + f.unit + ')' : '') + (f.mark ? ', ' + f.mark : '');
const W = 460, H = 350;

function optionList(F, cur) {
  const grp = (t, fs) => fs.length ? `<optgroup label="${t}">` + fs.map(f => `<option value="${esc(f.key)}"${f.key === cur ? ' selected' : ''}>${esc(f.label)}</option>`).join('') + '</optgroup>' : '';
  return grp('levers', F.filter(f => f.src === 'lever')) + grp('outcomes', F.filter(f => f.src === 'outcome' && f.headline)) + grp('other outcome columns', F.filter(f => f.src === 'outcome' && !f.headline));
}

function controls() {
  const F = fieldsOf(D, st.arm), names = {x: 'x', y: 'y', z: 'z', c: 'colour'};
  $('arm').innerHTML = D.arms.map(a => `<option value="${esc(a.name)}"${a.name === st.arm ? ' selected' : ''}>${esc(a.label)}</option>`).join('');
  $('axes').innerHTML = 'xyzc'.split('').map(a => {
    const f = fieldByKey(D, st, st.axes[a]);
    const sc = f.type === 'num' ? `<select id="sc-${a}" aria-label="${names[a]} scale">${['lin', 'log', 'symlog'].map(m => `<option${st.scale[a] === m ? ' selected' : ''}>${m}</option>`).join('')}</select>` : '';
    return `<label>${names[a]} <select id="ax-${a}">${optionList(F, st.axes[a])}</select></label>${sc}`;
  }).join('');
  $('filters').innerHTML = F.filter(f => f.src === 'lever').map(f => {
    const rv = remainingValues(D, st, f.key).sort((a, b) => f.type === 'num' ? a - b : String(a).localeCompare(String(b)));
    return `<label>${esc(f.label)} <select id="fl-${f.key}"><option value="">all</option>${rv.map(v => `<option value="${esc(v)}"${String(st.filters[f.key]) === String(v) ? ' selected' : ''}>${esc(v)}</option>`).join('')}</select></label>`;
  }).join('');
  const sx = st.slice.x || st.axes.x, sy = st.slice.y || st.axes.z, hd = st.slice.hold || st.axes.y, hf = fieldByKey(D, st, hd);
  const hv = hf.src === 'lever' ? hf.values.filter(v => selectedAny(hd, v)) : [];
  $('slicectl').innerHTML = `<label>x <select id="sl-x">${optionList(F, sx)}</select></label><label>y <select id="sl-y">${optionList(F, sy)}</select></label><label>third <select id="sl-h">${optionList(F, hd)}</select></label>` +
    (hf.src === 'lever' ? `<label>at <select id="sl-at"><option value="">all</option>${hv.map(v => `<option value="${esc(v)}"${String(st.slice.at) === String(v) ? ' selected' : ''}>${esc(v)}</option>`).join('')}</select></label>` : '<span class="mut">an outcome is not held at a value; all cells are drawn</span>');
}
const selectedAny = (k, v) => selected(D, st).some(c => String(c.lv[k]) === String(v));

const mk = (tag, attrs, txt) => { const e = document.createElementNS(NS, tag); for (const k in attrs) e.setAttribute(k, attrs[k]); if (txt !== undefined) e.textContent = txt; return e; };
const CAT = ['--k0', '--k1', '--k2', '--k3', '--k4', '--k5', '--k6', '--k7'];

function colourOf(p, cf, ex) {
  if (cf.type === 'cat') return `var(${CAT[cf.values.indexOf(p.raw.c) % CAT.length]})`;
  const t = ex.hi === ex.lo ? .5 : (p.raw.c - ex.lo) / (ex.hi - ex.lo);
  return `color-mix(in srgb, var(--c4) ${Math.round(t * 100)}%, var(--c0))`;
}

function marker(svg, x, y, p, fill) {
  const tip = `${p.id}\nx ${fmt(p.raw.x)}, y ${fmt(p.raw.y)}, z ${fmt(p.raw.z)}`;
  const e = p.sit === 'b' ? mk('rect', {x: x - 3.8, y: y - 3.8, width: 7.6, height: 7.6}) : mk('circle', {cx: x, cy: y, r: 4.2});
  e.setAttribute('class', 'p' + (st.pick === p.id ? ' pick' : '')); e.style.fill = fill; e.dataset.id = p.id;
  e.appendChild(mk('title', {}, tip)); e.addEventListener('click', () => pickCell(p.id)); svg.appendChild(e);
}

function axisInfo(a) {
  const f = fieldByKey(D, st, st.axes[a]), ex = extent(D, st, f), sc = scaler(f, ex, st.scale[a]);
  const ticks = f.type === 'cat' ? f.values.map(v => [sc(v), String(v)]) : niceTicks(ex.lo, ex.hi, sc.mode).map(v => [sc(v), fmt(v)]);
  return {f, ex, sc, ticks, label: flab(f) + (sc.mode === 'symlog' ? ', symmetric log axis' : sc.mode === 'log' ? ', log axis' : '')};
}

function draw3d() {
  const svg = $('s3'); svg.innerHTML = ''; const A = {x: axisInfo('x'), y: axisInfo('y'), z: axisInfo('z')};
  const cx = W / 2 - 14, cy = H / 2 + 8, s = 178, P = (u, v, w) => { const q = project(u, v, w, st.az, st.el); return [cx + q.x * s, cy - q.y * s]; };
  const L = (a, b, cls) => { const [x1, y1] = P(...a), [x2, y2] = P(...b); svg.appendChild(mk('line', {class: cls, x1, y1, x2, y2})); };
  const C = [[0, 0, 0], [1, 0, 0], [1, 1, 0], [0, 1, 0], [0, 0, 1], [1, 0, 1], [1, 1, 1], [0, 1, 1]];
  for (const [i, j] of [[0, 1], [1, 2], [2, 3], [3, 0], [4, 5], [5, 6], [6, 7], [7, 4], [0, 4], [1, 5], [2, 6], [3, 7]]) L(C[i], C[j], 'g');
  L([0, 0, 0], [1, 0, 0], 'ax'); L([0, 0, 0], [0, 1, 0], 'ax'); L([0, 0, 0], [0, 0, 1], 'ax');
  const T = (p, dx, dy, txt, anc, cls = 'k') => { const big = cls === 'l', x = big ? Math.max(75, Math.min(W - 75, p[0] + dx)) : p[0] + dx; svg.appendChild(mk('text', {class: cls, x, y: p[1] + dy, 'text-anchor': big ? 'middle' : anc}, txt)); };
  for (const [t, l] of A.x.ticks) T(P(t, 0, 0), 0, 11, l, 'middle');
  for (const [t, l] of A.y.ticks) T(P(0, t, 0), -4, 10, l, 'end');
  for (const [t, l] of A.z.ticks) T(P(0, 0, t), -5, 3, l, 'end');
  const sh = a => { const n = a.f.mark ? 24 : 34, l = a.label; return (l.length > n ? l.slice(0, n - 1) + '…' : l) + (a.f.mark ? ' (' + a.f.mark + ')' : ''); };
  T(P(.5, 0, 0), 0, 32, 'x: ' + sh(A.x), 'middle', 'l'); T(P(0, 1, 0), 0, 14, 'y: ' + sh(A.y), 'middle', 'l'); T(P(0, 0, 1), 0, -8, 'z: ' + sh(A.z), 'middle', 'l');
  const cf = fieldByKey(D, st, st.axes.c), cex = extent(D, st, cf);
  const pts = points(D, st).map(p => Object.assign(p, {q: project(...p.pos, st.az, st.el)})).sort((a, b) => a.q.depth - b.q.depth);
  for (const p of pts) { const [x, y] = P(...p.pos), [fx, fy] = P(p.pos[0], p.pos[1], 0); svg.appendChild(mk('line', {class: 'f', x1: x, y1: y, x2: fx, y2: fy})); }
  for (const p of pts) { const [x, y] = P(...p.pos); marker(svg, x, y, p, colourOf(p, cf, cex)); }
  svg.setAttribute('aria-label', `3D projection of ${pts.length} computed cells: x ${A.x.label}, y ${A.y.label}, z ${A.z.label}, colour ${cf.label}`);
  legend(cf, cex);
}

function legend(cf, ex) {
  $('legend').innerHTML = `<b>colour</b> ${esc(flab(cf))}: ` + (cf.type === 'cat'
    ? cf.values.map((v, i) => `<i style="background:var(${CAT[i % CAT.length]})"></i>${esc(v)}`).join(' ')
    : `${fmt(ex.lo)} <i class="ramp"></i> ${fmt(ex.hi)}`) + ' &nbsp; circle: situation a, square: situation b (never pooled)';
}

function draw2d() {
  const svg = $('s2'); svg.innerHTML = '';
  const F = fieldsOf(D, st.arm), kx = st.slice.x || st.axes.x, ky = st.slice.y || st.axes.z, kh = st.slice.hold || st.axes.y;
  const fx = F.find(f => f.key === kx), fy = F.find(f => f.key === ky), fh = F.find(f => f.key === kh);
  const ex = extent(D, st, fx), ey = extent(D, st, fy), mx = st.scale.x, my = st.scale.z;
  const sx = scaler(fx, ex, fx.key === st.axes.x ? st.scale.x : 'lin'), sy = scaler(fy, ey, fy.key === st.axes.z ? st.scale.z : 'lin');
  const l = 46, r = W - 14, t = 16, b = H - 44, X = u => l + u * (r - l), Y = v => b - v * (b - t);
  const tk = (f, e, s) => f.type === 'cat' ? f.values.map(v => [s(v), String(v)]) : niceTicks(e.lo, e.hi, s.mode).map(v => [s(v), fmt(v)]);
  for (const [v, lab] of tk(fy, ey, sy)) { svg.appendChild(mk('line', {class: 'g', x1: l, y1: Y(v), x2: r, y2: Y(v)})); svg.appendChild(mk('text', {class: 'k', x: l - 4, y: Y(v) + 3, 'text-anchor': 'end'}, lab)); }
  for (const [v, lab] of tk(fx, ex, sx)) { svg.appendChild(mk('line', {class: 'g', x1: X(v), y1: t, x2: X(v), y2: b})); svg.appendChild(mk('text', {class: 'k', x: X(v), y: b + 12, 'text-anchor': 'middle'}, lab)); }
  svg.appendChild(mk('text', {class: 'l', x: (l + r) / 2, y: H - 8, 'text-anchor': 'middle'}, flab(fx)));
  svg.appendChild(mk('text', {class: 'l', x: 12, y: (t + b) / 2, 'text-anchor': 'middle', transform: `rotate(-90 12 ${(t + b) / 2})`}, fy.mark ? (fy.label.length > 30 ? fy.label.slice(0, 29) + '…' : fy.label) + ' (' + fy.mark + ')' : flab(fy)));
  const cf = fieldByKey(D, st, st.axes.c), cex = extent(D, st, cf);
  const cells = selected(D, st).filter(c => fh.src !== 'lever' || st.slice.at === '' || String(c.lv[kh]) === String(st.slice.at));
  for (const c of cells) {
    const p = {id: c.id, sit: c.lv.sit, raw: {x: value(c, fx), y: value(c, fy), z: value(c, fy), c: value(c, cf)}};
    marker(svg, X(sx(p.raw.x)), Y(sy(p.raw.y)), p, colourOf(p, cf, cex));
  }
  $('s2note').textContent = `${cells.length} cells` + (fh.src === 'lever' && st.slice.at !== '' ? `, ${fh.label} = ${st.slice.at}` : `, ${fh.label}: all values`);
  svg.setAttribute('aria-label', `2D slice of ${cells.length} computed cells: x ${fx.label}, y ${fy.label}`);
}

function drawTable() {
  const rows = tableRows(D, st), keys = Object.keys(rows[0] ? rows[0].vals : {}).filter(k => fieldByKey(D, st, k).src === 'outcome'), F = fieldsOf(D, st.arm), lev = F.filter(f => f.src === 'lever');
  $('count').textContent = `${rows.length} cells selected`;
  $('tbl').innerHTML = '<thead><tr>' + lev.map(f => `<th>${esc(f.key)}</th>`).join('') + keys.map(k => `<th>${esc(fieldByKey(D, st, k).label)} (seeds; mean)</th>`).join('') + '</tr></thead><tbody>' +
    rows.map(r => `<tr data-id="${esc(r.id)}" tabindex="0"${st.pick === r.id ? ' class="pick"' : ''}>` + lev.map(f => `<td>${esc(r.lv[f.key])}</td>`).join('') +
      keys.map(k => { const v = r.vals[k]; return `<td>${v.seeds.length > 1 ? v.seeds.map(fmt).join('; ') + ' (mean ' + fmt(v.mean) + ')' : fmt(v.mean)}</td>`; }).join('') + '</tr>').join('') + '</tbody>';
  for (const tr of $('tbl').querySelectorAll('tbody tr')) { tr.addEventListener('click', () => pickCell(tr.dataset.id)); tr.addEventListener('keydown', e => { if (e.key === 'Enter' || e.key === ' ') { e.preventDefault(); pickCell(tr.dataset.id); } }); }
}

function pickCell(id) {
  st.pick = st.pick === id ? null : id;
  const c = D.cells.find(c => c.id === id);
  $('readout').textContent = st.pick ? `${c.id}: seeds ${c.seeds.join(', ')}` : 'Click a point or a table row for its cell.';
  for (const e of document.querySelectorAll('[data-id]')) e.classList.toggle('pick', e.dataset.id === st.pick);
}

function title() {
  const n = a => fieldByKey(D, st, st.axes[a]).label;
  $('title').textContent = `x ${n('x')}; y ${n('y')}; z ${n('z')}; colour ${n('c')}`;
  $('note').textContent = D.note || '';
  $('arminfo').textContent = (D.arms.find(a => a.name === st.arm) || {}).note || '';
}

function render() { controls(); title(); draw3d(); draw2d(); drawTable(); wire(); }

function wire() {
  $('arm').onchange = e => { st = defaultState(D, e.target.value); render(); };
  for (const a of 'xyzc') {
    $('ax-' + a).onchange = e => { st.axes[a] = e.target.value; const f = fieldByKey(D, st, e.target.value); if (a !== 'c' && f.type === 'num') st.scale[a] = f.src === 'outcome' && /gdp|base|fund/.test(f.key) ? 'symlog' : 'lin'; render(); };
    const s = $('sc-' + a); if (s) s.onchange = e => { st.scale[a] = e.target.value; render(); };
  }
  for (const f of fieldsOf(D, st.arm).filter(f => f.src === 'lever')) $('fl-' + f.key).onchange = e => { st.filters[f.key] = e.target.value || null; render(); };
  $('sl-x').onchange = e => { st.slice.x = e.target.value; render(); }; $('sl-y').onchange = e => { st.slice.y = e.target.value; render(); };
  $('sl-h').onchange = e => { st.slice.hold = e.target.value; st.slice.at = ''; render(); };
  if ($('sl-at')) $('sl-at').onchange = e => { st.slice.at = e.target.value; render(); };
}

function doSwap(a, b) { st = swap(st, a, b); render(); }
for (const [id, a, b] of [['sw-xy', 'x', 'y'], ['sw-xz', 'x', 'z'], ['sw-yz', 'y', 'z']]) $(id).onclick = () => doSwap(a, b);
$('reset').onclick = () => { st.az = -55; st.el = 27; draw3d(); };
$('s3').addEventListener('keydown', e => {
  const k = e.key, m = {ArrowLeft: () => st.az -= 5, ArrowRight: () => st.az += 5, ArrowUp: () => st.el = Math.min(89, st.el + 5), ArrowDown: () => st.el = Math.max(-89, st.el - 5), Home: () => { st.az = -55; st.el = 27; }};
  if (m[k]) { e.preventDefault(); m[k](); draw3d(); } else if (k === '1') doSwap('x', 'y'); else if (k === '2') doSwap('x', 'z'); else if (k === '3') doSwap('y', 'z');
});
let drag = null;
$('s3').addEventListener('pointerdown', e => { drag = [e.clientX, e.clientY, st.az, st.el]; });
addEventListener('pointerup', () => { drag = null; });
addEventListener('pointermove', e => { if (!drag) return; st.az = drag[2] + (e.clientX - drag[0]) * .5; st.el = Math.max(-89, Math.min(89, drag[3] + (e.clientY - drag[1]) * .5)); draw3d(); });
function setStudy(i) {
  D = ALL[i]; st = defaultState(D);
  $('readout').textContent = 'Click a point or a table row for its cell.';
  $('notdrawn').innerHTML = D.notDrawn.map(n => `<li><b>${esc(n.arm)}</b> (${n.rows} rows): ${esc(n.reason)}</li>`).join('');
  render();
}
$('study').innerHTML = ALL.map((s, i) => `<option value="${i}">${esc(s.label)}</option>`).join('');
$('study').onchange = e => setStudy(+e.target.value);
setStudy(0);
