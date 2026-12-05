/* ---- 258c: the study tabs and the full-run slot. Source: results/dashboard/studies.js, inlined by build.py between the STUDIES markers.
   Every number comes from D.studies, which build.py copies from the csv of each study (studies.py checks every cell against the file). A number in a table carries data-t (table), data-c (column) and data-v (the file's value) so the headless check can compare. ---- */
const ZD=D.studies||{tables:{},runs:[]},ZC={},Zt=id=>ZC[id]||(ZC[id]=ZD.tables[id].rows.map(r=>{const o={};ZD.tables[id].cols.forEach((c,i)=>o[c]=r[i]);return o}));
const ZS={src:'ct',gs:50,adv:'none',x:5,ccode:1,hx:5,p2x:5,ix:5,ldx:'base',cr:null,cc:'council',ca:'none',a:null,b:null,rk:'rev',rsch:'S_central',rhz:'short'};
const ZPAL=[COL,C2,C3,C4,'var(--fg)','var(--mut)','var(--bad)','#8a6d00'],ZDASH=['','7 4','2 3','9 3 2 3'];
const Zpc=v=>v==null?'–':(100*v).toFixed(1),Zf=v=>v==null?'–':(Math.abs(v)>=100?v.toFixed(0):v.toPrecision(3)),Zg=v=>v==null?'–':(v<0?'−':'')+Math.abs(v).toFixed(2),Zp0=v=>v==null?'–':(100*v).toFixed(0);
const Zn=(t,c,v,f,a)=>({t,c,v,txt:(v==null?'–':(f||Zf)(v))+(v!=null&&a?a:'')});
const Zuniq=a=>[...new Set(a)],Zs=v=>v==null?'–':Number.isInteger(v)?String(v):v.toFixed(1);
const Zorder=cs=>{const o=Object.keys(ZCASEN);return cs.slice().sort((a,b)=>(o.indexOf(a)<0?99:o.indexOf(a))-(o.indexOf(b)<0?99:o.indexOf(b))||(a<b?-1:1))};
function Znote(par,s){return note(par,s)}
function Zbadge(par,kind){const p=document.createElement('p');p.className='lab';p.textContent={d200:'200 paths, one seed (20261118): directional only',m3000:'3,000 paths (three seeds of 1,000)',mix:'200 paths, one seed, unless the table says 1,000 paths',rule:'200 paths, one seed: directional only',legend:'paths and seeds as each series says: 200 paths of one seed (directional) or three seeds of 1,000'}[kind];par.appendChild(p)}
function Zgrid(par){const g=document.createElement('div');g.className='zgrid';par.appendChild(g);return g}
function Zcard(par,title,badge){const c=cardH(par,title);if(badge)Zbadge(c,badge);return c}
function Zsel(par,label,opts,val,fn){const s=document.createElement('div');s.className='sel';const l=document.createElement('span');l.className='lab';H(l,'span',label);s.append(l,' ');seg(s,opts,val,fn);par.appendChild(s);return s}
/* a table: head is a list of text, terms written as a key and a text between braces; a row is a list of text, nodes or Zn cells (a number with its table and column) */
function Ztab(par,head,rows,cls){const w=document.createElement('div');w.className='tw '+(cls||'');w.style.maxHeight='none';const t=document.createElement('table');let tr=document.createElement('tr');
 for(const h of head){const c=document.createElement('th');H(c,'span',h);if(h===head[0])c.style.textAlign='left';tr.appendChild(c)}t.appendChild(tr);
 for(const r of rows){tr=document.createElement('tr');r.forEach((x,i)=>{const c=document.createElement('td');if(i===0||(typeof x==='string'&&!/^[-−–]?[\d.]+$/.test(x)&&x!=='–'))c.style.textAlign='left';
  if(x&&x.t){c.textContent=x.txt;c.dataset.t=x.t;c.dataset.c=x.c;c.dataset.v=x.v==null?'':String(x.v)}else if(x instanceof Node)c.appendChild(x);else c.append(x==null?'–':String(x));tr.appendChild(c)});t.appendChild(tr)}
 w.appendChild(t);par.appendChild(w);return w}
/* a chart of lines or points: series [{label,col,dash,pts:[[x,y,lo,hi,extra]]}], o {xl,yl,fmty,fmtx,ymin,ymax,xmin,xmax,hline,hlab,dots}. Hover shows the nearest point of any series. */
function Zline(host,series,o){
 const W=o.W||420,Ht=o.h||230,L=o.L||50,R=10,T=8,B=34,svg=el('svg',{viewBox:`0 0 ${W} ${Ht}`,role:'img'}),fy=o.fmty||Zf,fx=o.fmtx||(v=>v);
 let xl=Infinity,xh=-Infinity,yl=Infinity,yh=-Infinity;
 for(const s of series)for(const p of s.pts){if(p[1]==null)continue;xl=Math.min(xl,p[0]);xh=Math.max(xh,p[0]);for(const v of [p[1],p[2],p[3]])if(v!=null){yl=Math.min(yl,v);yh=Math.max(yh,v)}}
 if(!isFinite(xl)){xl=0;xh=1;yl=0;yh=1}
 if(o.xmin!=null)xl=o.xmin;if(o.xmax!=null)xh=o.xmax;if(o.ymin!=null)yl=o.ymin;if(o.ymax!=null)yh=o.ymax;
 const yt=nice(yl,yh,4);yl=yt[0];yh=yt[yt.length-1];const xt=o.xt||nice(xl,xh,6).filter(v=>v>=xl-1e-9&&v<=xh+1e-9);
 const X=v=>L+(v-xl)/((xh-xl)||1)*(W-L-R),Y=v=>T+(1-(Math.min(yh,Math.max(yl,v))-yl)/((yh-yl)||1))*(Ht-T-B);
 for(const v of yt){el('line',{x1:L,x2:W-R,y1:Y(v),y2:Y(v),stroke:'var(--grid)'},svg);el('text',{x:L-4,y:Y(v)+4,'text-anchor':'end'},svg,fy(v))}
 for(const v of xt)el('text',{x:X(v),y:Ht-B+14,'text-anchor':'middle'},svg,fx(v));
 el('text',{x:(L+W-R)/2,y:Ht-4,'text-anchor':'middle'},svg,o.xl||'');el('text',{x:9,y:(T+Ht-B)/2,transform:`rotate(-90 9 ${(T+Ht-B)/2})`,'text-anchor':'middle'},svg,o.yl||'');
 if(o.hline!=null&&o.hline>=yl&&o.hline<=yh){el('line',{x1:L,x2:W-R,y1:Y(o.hline),y2:Y(o.hline),stroke:'var(--fg)','stroke-dasharray':'2 3','stroke-width':1},svg);if(o.hlab)termSvg(el('text',{x:W-R-2,y:Y(o.hline)-3,'text-anchor':'end'},svg,o.hlab),o.hterm||'75% line')}
 const all=[];
 for(const s of series){const ps=s.pts.filter(p=>p[1]!=null);
  if(ps.length>1&&ps.every(p=>p[2]!=null&&p[3]!=null)){const d=ps.map((p,i)=>(i?'L':'M')+X(p[0]).toFixed(1)+' '+Y(p[2]).toFixed(1)).join('')+ps.slice().reverse().map(p=>'L'+X(p[0]).toFixed(1)+' '+Y(p[3]).toFixed(1)).join('')+'Z';el('path',{d,fill:s.col,opacity:.16},svg)}
  if(ps.length>1&&!o.dots)el('path',{d:ps.map((p,i)=>(i?'L':'M')+X(p[0]).toFixed(1)+' '+Y(p[1]).toFixed(1)).join(''),fill:'none',stroke:s.col,'stroke-width':2,'stroke-dasharray':s.dash||''},svg);
  for(const p of ps){if(ps.length<=40)el('circle',{cx:X(p[0]),cy:Y(p[1]),r:ps.length>14?2:3.5,fill:s.col,stroke:'var(--bg)','stroke-width':1.2},svg);all.push([X(p[0]),Y(p[1]),s,p])}}
 const ov=el('rect',{x:L,y:T,width:W-L-R,height:Ht-T-B,fill:'transparent'},svg);
 ov.addEventListener('mousemove',e=>{const r=svg.getBoundingClientRect(),px=(e.clientX-r.left)/r.width*W,py=(e.clientY-r.top)/r.height*Ht;let b=null,bd=1e12;for(const a of all){const d=(a[0]-px)**2+((a[1]-py)*.6)**2;if(d<bd){bd=d;b=a}}
  if(b){const p=b[3];showTip(b[2].label+'\n'+(o.xl||'x')+' '+fx(p[0])+': '+fy(p[1])+(p[2]!=null?'  (95% '+fy(p[2])+' to '+fy(p[3])+')':'')+(p[4]?'\n'+p[4]:''),e)}});
 ov.addEventListener('mouseleave',()=>tip.style.display='none');
 host.appendChild(svg)}
const Zxy=(rows,xk,yk,f,lo,hi)=>rows.filter(r=>r[xk]!=null).slice().sort((a,b)=>a[xk]-b[xk]).map(r=>[r[xk],r[yk]==null?null:(f?f(r[yk]):r[yk]),lo&&r[lo]!=null?(f?f(r[lo]):r[lo]):null,hi&&r[hi]!=null?(f?f(r[hi]):r[hi]):null]);
const Zleg=(par,ser)=>legend(par,ser.map((s,i)=>[s.label,s.col,s.dash]));
const Zco=i=>({col:ZPAL[i%ZPAL.length],dash:ZDASH[Math.floor(i/ZPAL.length)%4]});
function Zchart(par,title,badge,series,o,cap){const c=Zcard(par,title,badge);if(cap)note(c,cap);if(!Zchart.shared)Zleg(c,series);Zline(c,series,o);return c}
const GROWTH_NOTE='Every result is placed by the realised growth of payer wealth over GDP (a year, median over paths), not by the share of the yield reinvested, {reinvestment share|s}. Where a study used the 247c override with s of 50 and 85, those stand for about 0.4 to 0.5% and 1.5 to 1.6% a year once the overlap with saving is removed (254c); the studies that measured their own growth show that.';
const shdr=()=>'<b>studies of 246c to 258c</b> · household arm (approximate: the state\'s class returns are replaced by the fund\'s asset return, 216c) · every study is placed by <b>realised wealth growth over GDP</b> · a result on 200 paths or one seed is marked directional · each table cell is a cell of the study\'s csv · nothing here reruns the model';

/* ---- (a) the boundary by growth and reading ---- */
function Zjoin(a,b,k){return Zt(a).map(r=>Object.assign({},r,Zt(b).find(q=>q[k]===r[k])||{}))}
function vBg(v){
 H(v,'p',GROWTH_NOTE).className='note';
 const hc=Zjoin('hc_boundary','hc_growth','s'),h2=Zjoin('h247_boundary','h247_growth','s'),wg=Zt('wg').filter(r=>['flat','g0.3','match25','g0.7','central','g1.6'].includes(r.key)),ri=Zt('ri'),dc=Zt('dc');
 const gap=Zt('gap'),af=gap.find(r=>r.case==='all_flat'),fp=gap.find(r=>r.case==='finpen');
 const g=Zgrid(v);
 const ptsHc=rows=>rows.filter(r=>r.boundary_x!=null).map(r=>[r.growth_median_pct,r.boundary_x,r.ci_lo,r.ci_hi,r.years_to_replace_a_tax!=null?'years to replace a tax at the boundary: '+r.years_to_replace_a_tax:null]);
 const sA=[{label:'all four classes, flat extra gain (237c, 200 paths)',...Zco(0),pts:Zxy(wg.filter(r=>r.boundary_x_interpolated!=null),'realised_growth_pct','boundary_x_interpolated')},
  {label:'all four classes, corrected run (three seeds)',...Zco(1),pts:ptsHc(hc.filter(r=>/all four|no extra/.test(r.case)))},
  {label:'all four classes at 1.07% (252c)',...Zco(2),dash:'',pts:[[af.realised_growth_pct,af.boundary_x]]}];
 Zchart(g,'Boundary x by growth: gain reaches all four classes','legend',sA,{xl:'growth % a year',yl:'boundary x (%)',ymin:0,ymax:10,fmty:v=>v},'The 75% line is crossed at this yearly cut {x|x}. A band is the 95% interval of the boundary; a point alone has no interval (200 paths).');
 const sB=[{label:'247c override, s 0 to 100 (200 paths)',...Zco(0),pts:Zxy(ri,'realised_growth_pct','boundary_x_interpolated')},
  {label:'247c override at s 50 and 85, three seeds',...Zco(1),pts:ptsHc(h2)},
  {label:'overlap removed, low reading (254c)',...Zco(2),pts:Zxy(dc.filter(r=>r.case==='low'),'growth_pct','boundary_x')},
  {label:'overlap removed, high reading (254c)',...Zco(3),pts:Zxy(dc.filter(r=>r.case==='high'),'growth_pct','boundary_x')},
  {label:'corrected run at 1.1% and 2.1% (three seeds)',...Zco(4),pts:ptsHc(hc.filter(r=>/net financial|no extra/.test(r.case)))},
  {label:'net financial and pension at 1.07% (252c)',...Zco(5),pts:[[fp.realised_growth_pct,fp.boundary_x]]}];
 Zchart(g,'Boundary x by growth: gain reaches net financial and pension only','legend',sB,{xl:'growth % a year',yl:'boundary x (%)',ymin:0,fmty:v=>v},'Same axes. The 247c override double counts the overlap with saving (254c): its points are real realised growth but too generous a way to reach it; the overlap-removed runs and the corrected run are the honest reading of 1.1% and 2.1%.');
 const c=Zcard(v,'Boundary and years to replace a tax, by growth and reading','legend');
  const rows=[],rows2=[];
 for(const r of hc)rows.push([r.case,'three seeds, 3,000 paths',Zn('hc_growth','growth_median_pct',r.growth_median_pct,Zg,' ('+Zg(r.growth_p10_pct)+' to '+Zg(r.growth_p90_pct)+')'),r.boundary_x!=null?Zn('hc_boundary','boundary_x',r.boundary_x,Zg):'above 10 (no crossing)',r.boundary_x!=null?Zg(r.ci_lo)+' to '+Zg(r.ci_hi):'–',r.years_to_replace_a_tax!=null?Zn('hc_boundary','years_to_replace_a_tax',r.years_to_replace_a_tax,Zf,' ('+r.years_to_replace_ci+')'):'–']);
 for(const r of h2)rows.push(['net financial and pension, 247c override at s '+r.s,'three seeds, 3,000 paths',Zn('h247_growth','growth_median_pct',r.growth_median_pct,Zg,' ('+Zg(r.growth_p10_pct)+' to '+Zg(r.growth_p90_pct)+')'),Zn('h247_boundary','boundary_x',r.boundary_x,Zg),Zg(r.ci_lo)+' to '+Zg(r.ci_hi),Zn('h247_boundary','years_to_replace_a_tax',r.years_to_replace_a_tax,Zf,' ('+r.years_to_replace_ci+')')]);
 for(const r of wg)rows2.push(['all four classes, extra gain '+r.case,'one seed, 200 paths',Zn('wg','realised_growth_pct',r.realised_growth_pct,Zg),Zn('wg','boundary_x_interpolated',r.boundary_x_interpolated,Zg),'–','–']);
 for(const r of ri)rows2.push(['net financial and pension, 247c override at s '+r.s_pct,'one seed, 200 paths',Zn('ri','realised_growth_pct',r.realised_growth_pct,Zg),Zn('ri','boundary_x_interpolated',r.boundary_x_interpolated,Zg),'–','–']);
 for(const r of dc)rows2.push(['net financial and pension, overlap removed ('+r.case+' reading), s '+Zs(r.s_true_pct)+(/^to_/.test(r.run)?' (solved for '+String(r.run).split('_').pop()+'%)':''),'one seed, 200 paths',Zn('dc','growth_pct',r.growth_pct,Zg),Zn('dc','boundary_x',r.boundary_x,Zg),'–','–']);
 const H6=['reading','paths','growth % a year, median (p10 to p90)','boundary {x|x}','95% interval','years to replace a tax at the boundary'];
 Ztab(c,H6,rows);
 const dt=document.createElement('details');const sm=document.createElement('summary');sm.textContent='One-seed screens of 200 paths ('+rows2.length+' rows): 237c, 247c and 254c';dt.appendChild(sm);Ztab(dt,H6,rows2);c.appendChild(dt);
 note(c,'At the same 1.07% growth the boundary is '+Zg(af.boundary_x)+' if the gain reaches all four classes and '+Zg(fp.boundary_x)+' if it reaches net financial and pension only (252c): the choice of reading moves the boundary by about '+Zg(af.boundary_x-fp.boundary_x)+' points of {x|x}. A boundary under 2 or over 10 lies outside the grid; "above 10" is shown where no crossing exists.')}

/* ---- (b) success and fund failure against x ---- */
function vSuc(v){
 H(v,'p',GROWTH_NOTE).className='note';
 const hg=Zt('hc_growth'),hx=Zt('hc_by_x'),sers=(key,f,lo,hi)=>hg.map((r,i)=>({label:r.case+', '+Zg(r.growth_median_pct)+'%',...Zco(i),pts:Zxy(hx.filter(q=>q.s===r.s),'x',key,f,lo,hi)}));Zleg(v,sers('success'));Zchart.shared=true;const g=Zgrid(v);
 Zchart(g,'Political success against the yearly cut x, by growth','m3000',sers('success',v=>100*v,'success_lo','success_hi'),{xl:'x (%)',yl:'political success (%)',ymin:0,ymax:100,fmty:v=>v,hline:75,hlab:'75'},'Share of paths with no unmet committed replacement in any year. The band is the 95% interval.');
 Zchart(g,'Fund failure against x, by growth','m3000',sers('fund_failure',v=>100*v,'fund_lo','fund_hi'),{xl:'x (%)',yl:'fund failure (%)',ymin:0,fmty:v=>v},'Separate from political failure: the short reserve empty or a refund left unpaid.');
 const h2=Zt('h247_by_x'),g2=Zt('h247_growth');Zchart.shared=false;
 Zchart(g,'The 247c override at s 50 and 85: success, by realised growth','m3000',g2.map((r,i)=>({label:'s '+r.s+', realised '+Zg(r.growth_median_pct)+'%',...Zco(i),pts:Zxy(h2.filter(q=>q.s===r.s),'x','success',v=>100*v,'success_lo','success_hi')})),{xl:'x (%)',yl:'political success (%)',ymin:0,ymax:100,fmty:v=>v,hline:75,hlab:'75'},'Measured growth of these runs is 1.08% and 2.14% a year (the override reaches them by double counting, so they are not the same as the corrected 1.1% and 2.1% reading).');
 const wg=Zt('wg').filter(r=>['flat','match25','central','g1.6','high'].includes(r.key)),xs=[1,2,3,4,5,6,7,8,9,10];
 Zchart(g,'All four classes, extra gain ladder (237c): success','d200',wg.map((r,i)=>({label:Zg(r.realised_growth_pct)+'% a year',...Zco(i),pts:xs.map(x=>[x,100*(1-r['fail_x'+x])])})),{xl:'x (%)',yl:'political success (%)',ymin:0,ymax:100,fmty:v=>v,hline:75,hlab:'75'});
 const c=Zcard(v,'Failing paths at one x (P14a to P14d, over the paths that fail politically)','m3000');
 Zsel(c,'x (%)',Zuniq(hx.map(r=>r.x)).sort((a,b)=>a-b).map(x=>[x,String(x)]),ZS.hx,x=>{ZS.hx=x;render()});
 Ztab(c,['growth, reading','{political success|success} %','{fund failure|fund failure} %','{fill year|fill year} p10/med/p90','share failing','{P14a|P14a} years unmet','{P14b|P14b} share of years unmet','{P14c|P14c} shortfall, % of GDP-years','{P14d|P14d} first unmet year','{P14d|P14d} share of last 30 years unmet'],
  hg.map(r=>{const q=hx.find(w=>w.s===r.s&&w.x===ZS.hx);return q?[r.case+', '+Zg(r.growth_median_pct)+'%',Zn('hc_by_x','success',q.success,Zpc),Zn('hc_by_x','fund_failure',q.fund_failure,Zpc),Zn('hc_by_x','fill_year_p10_med_p90',q.fill_year_p10_med_p90,v=>v),Zn('hc_by_x','failing_share',q.failing_share,Zpc),Zn('hc_by_x','P14a_unmet_years_failing_p10_med_p90',q['P14a_unmet_years_failing_p10_med_p90'],v=>v),Zn('hc_by_x','P14b_unmet_share_failing_p10_med_p90',q['P14b_unmet_share_failing_p10_med_p90'],v=>v),Zn('hc_by_x','P14c_cum_shortfall_pct_gdp_years_failing_p10_med_p90',q['P14c_cum_shortfall_pct_gdp_years_failing_p10_med_p90'],v=>v),Zn('hc_by_x','P14d_first_unmet_year_failing_p10_med_p90',q['P14d_first_unmet_year_failing_p10_med_p90'],v=>v),Zn('hc_by_x','P14d_share_last30_unmet_failing_p10_med_p90',q['P14d_share_last30_unmet_failing_p10_med_p90'],v=>v)]:[r.case,'–']}));
 note(c,'The three numbers in a P14 cell are the p10, median and p90 over the failing paths, as the study holds them. A growth with no failing path shows dashes.')}

/* ---- (c) the council ---- */
const ZCASEN={P0:'P0 passive',G1:'G1 pace governor',G2k2:'G2 slope rule, 2 years',G2k3:'G2 slope rule, 3 years',G3:'G3 stronger target',G4:'G4 release the surplus',G4G1:'G4 + G1',G5:'G5 G1 + rate rule'};
const ZCASEK={P0:'P0',G1:'G1',G2k2:'G2',G2k3:'G2',G3:'G3',G4:'G4',G4G1:'G4',G5:'G5'};
function Zcouncil2(v){
 const T=Zt('ct'),gs=ZS.gs,adv=ZS.adv,cases=Zorder(Zuniq(T.map(r=>r.case))),xs=Zuniq(T.map(r=>r.x)).sort((a,b)=>a-b);
 Zsel(v,'growth',[[50,'about 0.4 to 0.5% a year (run as s 50)'],[85,'about 1.5 to 1.6% a year (run as s 85)']],gs,x=>{ZS.gs=x;render()});
 Zsel(v,'adverse scenario',[['none','none'],['A1','A1: zero growth years 30 to 49'],['A2','A2: 30% valuation fall in year 40']],adv,x=>{ZS.adv=x;render()});
 note(v,'Source 253c: seed 20261118, 200 paths, household arm, schedule 217c, n 3, p 0.75, o 20 bp. The growth shown is the 254c estimate for the share used (s 50 and 85 run through the 247c override, which double counts). {G4|G4} releases the surplus above three times {L*|L*} as extra replacement: it is the limit case, not a designed rule.');
 const ser=(k,f)=>cases.map((c,i)=>({label:ZCASEN[c]||c,...Zco(i),pts:Zxy(T.filter(r=>r.case===c&&r.s===gs&&r.adverse===adv),'x',k,f)}));Zleg(v,ser('political_success'));Zchart.shared=true;const g=Zgrid(v);
 Zchart(g,'Political success against x, by case','d200',ser('political_success',v=>100*v),{xl:'x (%)',yl:'political success (%)',ymin:0,ymax:100,fmty:v=>v,hline:75,hlab:'75'});
 Zchart(g,'Delivered replacement: share of the six taxes replaced by year 30','d200',ser('phi6_mean_y30',v=>100*v),{xl:'x (%)',yl:'six taxes replaced (%)',ymin:0,ymax:100,fmty:v=>v},'Beside every success figure: {phi6|delivered replacement}, mean over paths.');
 Zchart(g,'Reversals per path','d200',ser('reversals_per_path'),{xl:'x (%)',yl:'reversals per path',ymin:0},'A {reversals|reversal} is a stop after a step was made while taxes remain open.');
 Zchart(g,'Fund failure against x','d200',ser('fund_failure',v=>100*v),{xl:'x (%)',yl:'fund failure (%)',ymin:0,fmty:v=>v});
 Zchart.shared=false;
 const c=Zcard(v,'Every case at one x: success beside delivered replacement and reversals','d200');
 Zsel(c,'x (%)',xs.map(x=>[x,String(x)]),ZS.x,x=>{ZS.x=x;render()});
 const rows=cases.map(k=>{const r=a=>T.find(q=>q.case===k&&q.s===gs&&q.x===ZS.x&&q.adverse===a);if(!r('none'))return null;const q=r('none');
  return [(ZCASEN[k]||k),Zn('ct','political_success',q.political_success,Zpc),Zn('ct','political_success',(r('A1')||{}).political_success,Zpc),Zn('ct','political_success',(r('A2')||{}).political_success,Zpc),Zn('ct','fund_failure',q.fund_failure,Zpc),Zn('ct','phi6_mean_y30',q.phi6_mean_y30,Zpc),Zn('ct','phi6_mean_y50',q.phi6_mean_y50,Zpc),
   Zn('ct','area_ratio_median',q.area_ratio_median,v=>v.toFixed(2)),Zn('ct','years_to_complete_six_median',q.years_to_complete_six_median,Zf),Zn('ct','reversals_per_path',q.reversals_per_path,v=>v.toFixed(2)),Zn('ct','L_zero_y100',q.L_zero_y100,Zpc)]}).filter(Boolean);
 Ztab(c,['case','success %','success % under {A1|A1}','success % under {A2|A2}','{fund failure|fund failure} %','six replaced by year 30 %','by year 50 %','area against schedule','years to complete the six','reversals per path','{L|L} empty at year 100 %'],rows);
 note(c,'{G5|G5} ran at x of 3, 5 and 8 only. The area against schedule is the replaced area over the schedule\'s own (1.00 means on schedule).')}
function Zcouncil3(v){
 const T=Zt('cc'),codes=[[1,'1.1% a year'],[2,'2.1% a year'],[0,'none: no extra gain (about 0%)']],code=ZS.ccode,adv=ZS.adv,x=ZS.x;
 Zsel(v,'growth',codes,code,c=>{ZS.ccode=c;render()});
 Zsel(v,'adverse scenario',[['none','none'],['A1','A1'],['A2','A2']],adv,c=>{ZS.adv=c;render()});
 note(v,'Source 255c: net financial and pension reinvested at the corrected s (68.64% for 1.1%, 98.17% for 2.1%). Stage 1 is 200 paths at x of 2 to 8; stage 2 is 1,000 paths for P0 and G1 at the three x nearest the boundary (the paths column).');
 const sub=T.filter(r=>r.code===code&&r.scenario===adv),keys=Zuniq(sub.map(r=>r.case+'|'+r.paths)),g=Zgrid(v);
 const ser=(k,f)=>keys.map((kp,i)=>{const [c,p]=kp.split('|');return {label:(ZCASEN[c]||c)+(p==='1000'?' (1,000 paths)':''),...Zco(Zuniq(sub.map(r=>r.case)).indexOf(c)),dash:p==='1000'?'2 3':'',pts:Zxy(sub.filter(r=>r.case===c&&String(r.paths)===p),'x',k,f,k==='success'?'success_lo':null,k==='success'?'success_hi':null)}});
 Zleg(v,ser('success'));Zchart.shared=true;{const g0=g;g0.remove();v.appendChild(g0)}
 Zchart(g,'Political success against x','mix',ser('success',v=>100*v),{xl:'x (%)',yl:'political success (%)',ymin:0,ymax:100,fmty:v=>v,hline:75,hlab:'75'});
 Zchart(g,'Delivered replacement: six taxes replaced by year 30','mix',ser('phi6_y30',v=>100*v),{xl:'x (%)',yl:'six taxes replaced (%)',ymin:0,ymax:100,fmty:v=>v},'Beside every success figure.');
 Zchart(g,'Reversals per path','mix',ser('reversals_per_path'),{xl:'x (%)',yl:'reversals per path',ymin:0});
 Zchart(g,'Fund failure','mix',ser('fund_failure',v=>100*v),{xl:'x (%)',yl:'fund failure (%)',ymin:0,fmty:v=>v});
 Zchart.shared=false;
 const c=Zcard(v,'Every case at one x (both scenarios beside)','mix');
 Zsel(c,'x (%)',Zuniq(T.map(r=>r.x)).sort((a,b)=>a-b).map(z=>[z,String(z)]),x,z=>{ZS.x=z;render()});
 const rows=[];for(const kp of Zuniq(T.filter(r=>r.code===code&&r.x===x).map(r=>r.case+'|'+r.paths))){const [cs,p]=kp.split('|'),r=a=>T.find(q=>q.code===code&&q.case===cs&&String(q.paths)===p&&q.x===x&&q.scenario===a);const q=r('none');if(!q)continue;
  rows.push([(ZCASEN[cs]||cs),p,Zn('cc','success',q.success,Zpc,' ('+Zpc(q.success_lo)+' to '+Zpc(q.success_hi)+')'),Zn('cc','success',(r('A1')||{}).success,Zpc),Zn('cc','success',(r('A2')||{}).success,Zpc),Zn('cc','fund_failure',q.fund_failure,Zpc),Zn('cc','phi6_y30',q.phi6_y30,Zpc),Zn('cc','phi6_y50',q.phi6_y50,Zpc),Zn('cc','years_to_complete_six_med',q.years_to_complete_six_med,Zf),Zn('cc','reversals_per_path',q.reversals_per_path,v=>v.toFixed(2))])}
 Ztab(c,['case','paths','success % (95% interval)','success % under {A1|A1}','success % under {A2|A2}','{fund failure|fund failure} %','six replaced by year 30 %','by year 50 %','years to complete the six','reversals per path'],rows);
 const B=Zt('cc_boundary'),c2=Zcard(v,'Boundary x at the 75% line, 200 paths (stage 1)','d200');Ztab(c2,['growth','case','boundary {x|x}'],B.map(r=>[r.reinvestment,r.case,Zn('cc_boundary','boundary_x_75_stage1_200paths',r.boundary_x_75_stage1_200paths,Zg)]))}
function Zcouncil1(v){
 const T=Zt('cr'),cases=Zuniq(T.map(r=>r.case)),xs=Zuniq(T.map(r=>r.x)).sort((a,b)=>a-b);
 note(v,'Source 249c: the stylised rate rule and slow start, at the 217c base with no extra wealth growth (realised about 0%, a year of -0.07%). Case names are the study\'s own (see its report). Political success, %.');
 const c=Zcard(v,'Political success by 249c case and x','rule');
 Ztab(c,['case',...xs.map(x=>'x '+x),'{fund failure|fund failure} % at x 5','years to replace six taxes to 0.9, median, at x 5','{L|L} empty at year 100 %, x 5'],cases.map(k=>[k,...xs.map(x=>{const r=T.find(q=>q.case===k&&q.x===x);return r?Zn('cr','political_success',r.political_success,Zpc):'–'}),(r=>r?Zn('cr','fund_failure',r.fund_failure,Zpc):'–')(T.find(q=>q.case===k&&q.x===5)),(r=>r?Zn('cr','T_six_0.9_p50',r['T_six_0.9_p50'],Zf):'–')(T.find(q=>q.case===k&&q.x===5)),(r=>r?Zn('cr','L_zero_year100',r.L_zero_year100,Zpc):'–')(T.find(q=>q.case===k&&q.x===5))]))}
function vCouncil(v){
 Zsel(v,'study',[['ct','253c: 2 by 2 at about 0.4 to 0.5% and 1.5 to 1.6%'],['cc','255c: at 1.1% and 2.1%'],['cr','249c: rate rule, no extra growth']],ZS.src,s=>{ZS.src=s;render()});
 H(v,'p','The council changes the pace or the targets with {L|L}, {L*|L*}, {n|n} and {p|p}; {G1|G1} slows the schedule when the forecast shows {L|L} falling short. Every success figure sits beside {phi6|delivered replacement} and {reversals|reversals}.').className='note';
 if(ZS.src==='ct')Zcouncil2(v);else if(ZS.src==='cc')Zcouncil3(v);else Zcouncil1(v)}

/* ---- (d) phase two ---- */
function vPhase(v){
 const T=Zt('p2'),cases=Zuniq(T.map(r=>r.case)),xs=Zuniq(T.map(r=>r.x)).sort((a,b)=>a-b),P=ZD.p2_cases;
 H(v,'p','Source 246c: does {phase two|phase two} drive the {L|L} drain? Growth: none extra (realised about 0%, -0.07% a year). Cases: as now, the six phase-one taxes only, half pace, gated, double pace.').className='note';
 Zsel(v,'x (%) for the tables',xs.map(x=>[x,String(x)]),ZS.p2x,x=>{ZS.p2x=x;render()});
 const g=Zgrid(v),ser=(k,f)=>cases.map((c,i)=>({label:P[c]||c,...Zco(i),pts:Zxy(T.filter(r=>r.case===c),'x',k,f)}));
 Zchart(g,'Political success against x, by case','d200',ser('political_success',v=>100*v),{xl:'x (%)',yl:'political success (%)',ymin:0,ymax:100,fmty:v=>v,hline:75,hlab:'75'});
 Zchart(g,'Share of paths with L empty at year 100','d200',ser('L_zero_at_year100_share',v=>100*v),{xl:'x (%)',yl:'L empty (%)',ymin:0,fmty:v=>v});
 Zchart(g,'Years until six taxes reach 0.9 replaced (median)','d200',ser('T_six_0p9_med'),{xl:'x (%)',yl:'years',ymin:0});
 const c=Zcard(v,'Replaced share at the end of 100 years, by case, at one x','d200');
 Ztab(c,['case','political success %','{fund failure|fund failure} %','nine taxes replaced %','six taxes replaced %','phase two taxes replaced %','years to 0.5 of the six, median','years to 0.9, median','never reach 0.9 %'],cases.map(k=>{const r=T.find(q=>q.case===k&&q.x===ZS.p2x);return r?[P[k]||k,Zn('p2','political_success',r.political_success,Zpc),Zn('p2','fund_failure',r.fund_failure,Zpc),Zn('p2','nine_replaced_end_pct',r.nine_replaced_end_pct,Zf),Zn('p2','six_replaced_end_pct',r.six_replaced_end_pct,Zf),Zn('p2','phase_two_replaced_end_pct',r.phase_two_replaced_end_pct,Zf),Zn('p2','T_six_0p5_med',r.T_six_0p5_med,Zf),Zn('p2','T_six_0p9_med',r.T_six_0p9_med,Zf),Zn('p2','T_six_0p9_never',r.T_six_0p9_never,Zpc)]:[P[k]||k,'–']}));
 const S=Zt('p2_series').filter(r=>r.series==='L_pct_gdp'&&r.x===ZS.p2x),c2=Zcard(v,'{L|L}, median, % of GDP, at one x','d200');
 Ztab(c2,['case','year 10','year 25','year 50','year 100'],cases.map(k=>{const r=S.find(q=>q.case===k);return r?[P[k]||k,...['y10_med','y25_med','y50_med','y100_med'].map(f=>Zn('p2_series',f,r[f],Zf))]:[P[k]||k,'–','–','–','–']}));
 const c3=Zcard(v,'Boundary x at the 75% line','d200');Ztab(c3,['case','boundary {x|x}'],Zt('p2_boundary').map(r=>[r.label,Zn('p2_boundary','boundary_x_linear',r.boundary_x_linear,Zg)]));
 const m=document.createElement('div');m.className='ph';m.textContent='Not in the study, so not shown: the share of the nine taxes replaced year by year. 246c saved the end values and the years to 0.5 and 0.9 only; no brief supplies the yearly series yet.';v.appendChild(m)}

/* ---- (e) the schedule index and receipts ---- */
function vIndex(v){
 const S=Zt('idx_success'),F=Zt('idx_fund'),R=Zt('idx_rate'),cases=Zuniq(S.map(r=>r.case)),I=ZD.idx_cases,B=Zt('idx_boundary'),xs=Zuniq(S.map(r=>r.x)).sort((a,b)=>a-b);
 H(v,'p','Source 248c: does the schedule\'s index explain the falling rate? Growth: none extra (realised about 0%, -0.07% a year); cases differ in how the threshold moves. Receipts are the wealth tax {M1a|M1a}, % of GDP.').className='note';
 Zsel(v,'x (%)',xs.map(x=>[x,String(x)]),ZS.ix,x=>{ZS.ix=x;render()});
 const g=Zgrid(v),ser=(rows,xk,k,f)=>cases.map((c,i)=>({label:c+': '+(I[c]||c),...Zco(i),pts:Zxy(rows.filter(r=>r.case===c&&r.x===ZS.ix),xk,k,f)}));
 Zchart(g,'Political success against x, by index case','d200',cases.map((c,i)=>({label:c+': '+(I[c]||c),...Zco(i),pts:Zxy(S.filter(r=>r.case===c),'x','political_success',v=>100*v)})),{xl:'x (%)',yl:'political success (%)',ymin:0,ymax:100,fmty:v=>v,hline:75,hlab:'75'});
 Zchart(g,'Receipts, wealth tax M1a, % of GDP, by decade','d200',ser(F,'decade','M1a'),{xl:'decade',yl:'% of GDP',ymin:0},'At the x chosen above.');
 Zchart(g,'Average rate on gains, wealth-weighted, by year','d200',ser(R,'year','wealth_wtd_rate'),{xl:'year',yl:'rate',ymin:0});
 Zchart(g,'Long reserve L, median, % of GDP, by decade','d200',ser(F,'decade','L_pct_gdp_median'),{xl:'decade',yl:'% of GDP',ymin:0});
 const c=Zcard(v,'Boundary x at the 75% line, by index case','d200');
 Ztab(c,['case','index','boundary {x|x}','{M1a|M1a} decade 1','decade 10 (at x chosen)'],B.map(r=>{const f=a=>F.find(q=>q.case===r.case&&q.x===ZS.ix&&q.decade===a);return [r.case,I[r.case]||'',Zn('idx_boundary','x_at_75',r.x_at_75,Zg),f(1)?Zn('idx_fund','M1a',f(1).M1a,Zf):'–',f(10)?Zn('idx_fund','M1a',f(10).M1a,Zf):'–']}));
 note(c,'Only no indexation holds receipts against GDP; an index that moves with GDP or wealth does not restore the rate (248c).')}

/* ---- (f) the L drain diagnostics ---- */
function vDrain(v){
 const L=Zt('ld_L'),cases=Zuniq(L.map(r=>r.case)),C=Zt('ld_cases'),Br=Zt('ld_bridge'),Rt=Zt('ld_return'),Tg=Zt('ld_target');
 H(v,'p','Source 244c: why {L|L} drains, five diagnostics at x 5% (x 1% beside). Growth: none extra (realised about 0%, -0.07% a year). Real depletion, not a denominator effect: from its peak to zero, {L|L} is spent on committed replacement.').className='note';
 const g=Zgrid(v);
 Zchart(g,'Long reserve L, median, % of GDP, by year (x 5%)','d200',cases.map((c,i)=>({label:c,...Zco(i),pts:Zxy(L.filter(r=>r.case===c),'year','L_pct_gdp_median')})),{xl:'year',yl:'% of GDP',ymin:0},'Cases of the study: the base run and its variants of the fund\'s return.');
 const c=Zcard(v,'Fund return against growth: cases at x 5%','d200');
 Ztab(c,['case','x (%)','fund return minus GDP growth, pp','political failure %','{L|L} empty at year 100 %','median {L|L} year 40, % of GDP','year 100'],C.map(r=>[r.case,String(r.x),Zn('ld_cases','fund_return_minus_gdp_growth_pp',r.fund_return_minus_gdp_growth_pp,Zf),Zn('ld_cases','political_failure',r.political_failure,Zpc),Zn('ld_cases','L_zero_at_100_share',r.L_zero_at_100_share,Zpc),Zn('ld_cases','L_pct_gdp_median_y40',r.L_pct_gdp_median_y40,Zf),Zn('ld_cases','L_pct_gdp_median_y100',r.L_pct_gdp_median_y100,Zf)]));
 const c2=Zcard(v,'Where the long reserve goes between its peak and zero (points of GDP)','d200');
 const keys=['fund_return','refunds','running_cost','S_restoration','replacement','refill','planned_cut','held_above_target','gdp_growth_denominator'];
 Ztab(c2,['case','paths draining','years peak to zero',...keys.map(k=>k.replace(/_/g,' '))],Br.filter(r=>r.unit==='pct_gdp').map(r=>[r.case+' (x '+r.x+')',Zn('ld_bridge','paths_draining',r.paths_draining,Zf),Zn('ld_bridge','years_peak_to_zero_mean',r.years_peak_to_zero_mean,Zf),...keys.map(k=>Zn('ld_bridge',k,r[k],Zf))]));
 const c3=Zcard(v,'Do the fund and the base share a downside?','d200');
 Ztab(c3,['fund return','paths','political failure %','median {L|L} at year 30, % of GDP','year 60'],Rt.map(r=>[r.case+' (x '+r.x+')',r.subset,Zn('ld_return','political_failure',r.political_failure,Zpc),Zn('ld_return','L_pct_gdp_median_y30',r.L_pct_gdp_median_y30,Zf),Zn('ld_return','L_pct_gdp_median_y60',r.L_pct_gdp_median_y60,Zf)]));
 const c4=Zcard(v,'Pauses: target growth or asset loss?','d200');
 Ztab(c4,['x','{n|n}','share of paths paused %','target only %','assets only %','either alone %','together only %','political failure %'],Tg.map(r=>[String(r.x),String(r.n),Zn('ld_target','paused_path_share',r.paused_path_share,Zpc),Zn('ld_target','share_target_only',r.share_target_only,Zpc),Zn('ld_target','share_assets_only',r.share_assets_only,Zpc),Zn('ld_target','share_either_alone',r.share_either_alone,Zpc),Zn('ld_target','share_together_only',r.share_together_only,Zpc),Zn('ld_target','political_failure',r.political_failure,Zpc)]))}

/* ---- (g) from s to growth ---- */
function vMap(v){
 const ri=Zt('ri'),dc=Zt('dc'),hg=Zt('hc_growth');
 H(v,'p','Why the page labels by growth: the 247c override credits the share {reinvestment share|s} of the yield on top of what saving already retains, and counts the overlap twice (254c). The same s therefore gives much less growth once the overlap is removed.').className='note';
 const g=Zgrid(v);
 Zchart(g,'Realised growth against s','d200',[{label:'247c override',...Zco(0),pts:Zxy(ri,'s_pct','realised_growth_pct')},{label:'overlap removed, low reading',...Zco(1),pts:Zxy(dc.filter(r=>r.case==='low'&&!/^to_/.test(r.run)),'s_true_pct','growth_pct')},{label:'overlap removed, high reading',...Zco(2),pts:Zxy(dc.filter(r=>r.case==='high'&&!/^to_/.test(r.run)),'s_true_pct','growth_pct')}],{xl:'s (% of the yield reinvested)',yl:'growth % a year',ymin:-0.5,fmty:v=>v});
 const c=Zcard(v,'The share s that gives 1.1% and 2.1% growth','d200');
 Ztab(c,['reading','target growth %','s %','realised growth %','boundary {x|x}','success % at x 5'],[...dc.filter(r=>/^to_/.test(r.run)).map(r=>['overlap removed, '+r.case+' reading',String(r.run).split('_').pop(),Zn('dc','s_true_pct',r.s_true_pct,Zs),Zn('dc','growth_pct',r.growth_pct,Zg),Zn('dc','boundary_x',r.boundary_x,Zg),Zn('dc','success_x5',r.success_x5,Zpc)]),...hg.filter(r=>r.target_pct!=null&&/net financial/.test(r.case)).map(r=>['corrected run (three seeds), '+r.case,Zn('hc_growth','target_pct',r.target_pct,Zf),'solved',Zn('hc_growth','growth_median_pct',r.growth_median_pct,Zg),'–','–'])]);
 const c2=Zcard(v,'What s of 50 and 85 stand for','d200');
 Ztab(c2,['s %','reading','realised growth %, overlap removed','247c override at the same s, growth %','247c s that gives the same growth'],dc.filter(r=>!/^to_/.test(r.run)).map(r=>[Zs(r.s_true_pct),r.case,Zn('dc','growth_pct',r.growth_pct,Zg),(q=>q?Zn('ri','realised_growth_pct',q.realised_growth_pct,Zg):'–')(ri.find(w=>w.s_pct===r.s_true_pct)),Zn('dc','s247_same_growth',r.s247_same_growth,Zf)]));
 note(c2,'s of 50 gives about 0.4 to 0.5% a year and s of 85 about 1.5 to 1.6%; the 247c override gives 1.07% and about 2.1% at those s. The overlap is 34 to 39% of s times the yield at s 100 in year 1, and 52 to 61% at s 50.')}

/* ---- (h) the class decomposition of the 237c and 247c gap ---- */
function vGap(v){
 const G_=Zt('gap'),sh=Zt('gap_shares'),fa=Zt('gap_factors');
 H(v,'p','Source 252c: why the 237c and 247c boundaries differ at the same growth. 237c adds the extra gain to all four classes; 247c to net financial and pension only. Matched on realised growth (1.07% a year), the whole gap is a class effect.').className='note';
 const c=Zcard(v,'Boundary at 1.07% growth by class that receives the gain','d200'),mx=Math.max(...G_.map(r=>r.boundary_x||0));
 Ztab(c,['case','group','classes','who','boundary {x|x}','',"success % at x 5",'{fund failure|fund failure} % at x 5'],G_.map(r=>{const b=document.createElement('span');b.style.cssText='display:inline-block;height:8px;background:var(--a1);width:'+Math.round(100*(r.boundary_x||0)/mx)+'px';return [r.case,r.group,r.classes,r.who,Zn('gap','boundary_x',r.boundary_x,Zg),b,Zn('gap','success_x5',r.success_x5,Zpc),Zn('gap','fund_failure_x5',r.fund_failure_x5,Zpc)]}));
 const c2=Zcard(v,'Which hypothesis explains how much of the gap','d200');
 Ztab(c2,['hypothesis','case a','case b','boundary a','boundary b','difference in x','share of the gap'],sh.map(r=>[r.hypothesis,r.case_a,r.case_b,Zn('gap_shares','boundary_a',r.boundary_a,Zg),Zn('gap_shares','boundary_b',r.boundary_b,Zg),Zn('gap_shares','delta_x',r.delta_x,Zg),Zn('gap_shares','share_of_gap',r.share_of_gap,Zf)]));
 const c3=Zcard(v,'The four factors of receipts: log ratio, all classes over net financial and pension, by decade','d200');
 Ztab(c3,['decade','ln ratio of {M1a|M1a}','ln F1','ln F2','ln F3','ln F4 (net settlement)'],fa.filter(r=>r.a==='all_flat'&&r.b==='finpen').map(r=>[String(r.decade),Zn('gap_factors','ln_M1a_ratio',r.ln_M1a_ratio,Zf),Zn('gap_factors','ln_F1',r.ln_F1,Zf),Zn('gap_factors','ln_F2',r.ln_F2,Zf),Zn('gap_factors','ln_F3',r.ln_F3,Zf),Zn('gap_factors','ln_F4',r.ln_F4,Zf)]));
 note(c3,'{M1a|M1a} is the product of four factors (235c); the net settlement, F4, carries the difference between the two readings.')}

/* ---- the slot for the full runs: every outputs.json under results/final-run found at build time ---- */
const ZRK=[['rev','revenue M1 and its parts (O1)'],['m2','burden, share of wealth M2 (O2)'],['m2b','burden, share of income M2b (O2b)'],['m7','tolerant-zone measure M7 (O7)'],['m7cd','declaration curve M7c and M7d (OD1)'],['m15b','liquidity timing M15b (OW3)']];
const Zrun=f=>ZD.runs.find(r=>r.folder===f);
function Zrmeta(par,r,tag){
 const c=document.createElement('div');c.className='aorun';
 const flag={yes:'the baseline for main',reproduces:'reproduces the baseline; not a replacement',no:'NOT A BASELINE',unlisted:'not listed in the README: status unknown'}[r.baseline];
 c.innerHTML='<b>'+tag+' · '+r.folder+'</b> · brief '+(r.brief||'–')+' · run id '+(r.run_id||'–')+' · commit '+(r.commit||'–')+' · size '+r.size+' · '+r.paths+' paths · seed '+r.seed+' · '+(r.run_date||'run date not in file')+' · '+(r.gains||'gains not labelled')+' · '+(r.met||'')+'<br>file '+r.file+' · '+r.bytes+' bytes · sha256 '+r.sha256;
 par.appendChild(c);
 const st_=document.createElement('div');st_.className=r.baseline==='no'||r.baseline==='unlisted'?'ban':'aorun';
 const v=r.record,sha=v.sha_stated?(v.sha_stated===r.sha256?'the record\'s sha256 equals the file\'s':'the record states a different sha256 ('+v.sha_stated+')'):'the record states no sha256';
 st_.innerHTML='<b>'+flag+'</b>'+(r.readme_status?' ('+r.readme_status+')':'')+' · validator: '+(v.validator||(v.has_validation?'no verdict found in validation.md':'no validation.md in the folder'))+' · '+sha+(r.failed.length?'<br>failed grid points: '+r.failed.map(s=>s.split(':')[0]).join(', '):'');
 par.appendChild(st_)}
/* 268c: the council-scenario runs, labelled, below the model's full runs. Cells are the record's own numbers (results/final-run/<folder>/council.json). */
const ZCC={council:'council',P0:'passive base',G1:'pace governor alone',P0par:'passive, all taxes at once'},ZCA={none:'base',A1:'zero growth, years 30 to 49',A2:'30% fall, year 40',A3:'slow growth, years 20 to 59',A4:'two 20% falls'};
const ZCM={years_six:'years to replace the six taxes',years_nine:'years to replace the nine taxes',calendar_year_six:'reform year the six are done',calendar_year_nine:'reform year the nine are done',L_pct_gdp:'long reserve, % of GDP',L_over_Lstar:'long reserve over its target',replaced_six:'share of the six replaced',replaced_nine:'share of the nine replaced',D_pct_gdp:'revenue replaced, % of GDP',receipts_pct_gdp:'receipts, % of GDP',receipts_x_income_tax:'receipts, multiple of income tax today',replaced_x_income_tax:'revenue replaced, multiple of income tax today',hold_share:'share of years the stall hold is on',P14_unmet_years:'unmet years',P14_unmet_share:'unmet share of committed',P14_unmet_pct_gdp_years:'shortfall, % of GDP times years',P14_first_unmet_year:'first unmet year',P14_unmet_last30_share:'share of the last 30 years unmet',P14_committed_pct_gdp_years:'committed, % of GDP times years',M2:'wealth-tax equivalent, % of wealth, by decade',M2b:'income-tax equivalent, % of income, by decade',median_payer:'median payer, % of wealth, by decade',M2_short:'wealth-tax equivalent, % of wealth, short horizon',M2b_short:'income-tax equivalent, % of income, short horizon',median_payer_short:'median payer, % of wealth, short horizon',revenue_pct_wealth:'receipts as a share of wealth, %',wealth_growth_pct:'wealth growth, % a year'};
const Zcm=k=>{if(ZCM[k])return ZCM[k];const m=/^M4([bc])_y(\d+)_(\w+)$/.exec(k);return m?'non-payer saving, '+(m[1]==='b'?'% of income, decile '+m[3].slice(1):'pounds a month, percentile '+m[3].slice(1))+', year '+m[2]:k};
function Zcouncilruns(v){
 const R=ZD.council||[];if(!R.length)return;
 const c=Zcard(v,'Council-scenario runs');
 note(c,'A separate study, not the model\'s full run: its own measures, 10,000 paths each. One tax retired at a time, with a pace governor and a stall hold. Success is the share of paths with no unmet committed replacement. Report: results/council-scenario/report.md.');
 if(!R.some(r=>r.folder===ZS.cr))ZS.cr=R[0].folder;
 Zsel(c,'run',R.map(r=>[r.folder,r.label]),ZS.cr,x=>{ZS.cr=x;render()});
 const r=R.find(q=>q.folder===ZS.cr);
 note(c,r.folder+' · run '+(r.run_id||'not listed')+' · commit '+(r.commit||'not listed')+' · seed '+r.seed+' · '+r.paths+' paths · yearly cut '+r.x+'% of one tax · file sha256 '+r.sha256.slice(0,16));
 const sh=(cs,a,m)=>r.shares.find(q=>q[0]===cs&&q[1]===a&&q[2]===m),cell=(key,val,txt)=>({t:'council',c:r.folder+'|'+key,v:val,txt});
 const pc=v=>(100*v).toFixed(1);
 Ztab(c,['case','scenario','paths with no unmet year, % (95% interval)','fund failure, % (95% interval)'],Object.keys(ZCC).flatMap(cs=>Object.keys(ZCA).map(a=>{const p=sh(cs,a,'political_failure'),f=sh(cs,a,'fund_failure');
  return [ZCC[cs],ZCA[a],cell(cs+'|'+a+'|ok',p[3],pc(1-p[3])+' ('+pc(1-p[5])+' to '+pc(1-p[4])+')'),cell(cs+'|'+a+'|fund',f[3],pc(f[3])+' ('+pc(f[4])+' to '+pc(f[5])+')')]})));
 Zsel(c,'case',Object.entries(ZCC),ZS.cc,x=>{ZS.cc=x;if(x!=='council')ZS.ca='none';render()});
 if(ZS.cc==='council')Zsel(c,'scenario',Object.entries(ZCA),ZS.ca,x=>{ZS.ca=x;render()});
 const fv=x=>x==null?'–':x===0?'0':Math.abs(x)>=1000?Math.round(x).toLocaleString('en-GB'):x.toPrecision(3);
 Ztab(c,['measure','year','tenth percentile','median','mean','ninetieth percentile','paths where not reached or not defined, %'],(r.rows[ZS.cc+'|'+ZS.ca]||[]).map(q=>{const k=ZS.cc+'|'+ZS.ca+'|'+q[0]+'|'+(q[1]==null?'':q[1]);
  return [Zcm(q[0]),q[1]==null?'':String(q[1]),...[2,3,4,5].map(j=>cell(k+'|'+j,q[j],fv(q[j]))),cell(k+'|6',q[6],q[6]==null?'–':(100*q[6]).toFixed(0))]}));
}
function vRuns(v){
 const R=ZD.runs;if(!R.length){note(v,'No results/final-run/*/outputs.json in this build.');Zcouncilruns(v);return}
 H(v,'p','Every full run found in results/final-run when the page was built. Pick one or two; a run that is not the baseline is flagged. A new run needs only a new folder with its outputs.json (and, for the record, run-record.md and validation.md), then a rebuild of the page; no code changes.').className='note';
 const base=R.find(r=>r.baseline==='yes')||R[0];if(!ZS.init){ZS.a=base.folder;const last=R[R.length-1].folder;ZS.b=last!==base.folder?last:null;ZS.init=1}if(!Zrun(ZS.a))ZS.a=base.folder;if(ZS.b&&!Zrun(ZS.b))ZS.b=null
 const s=document.createElement('div');s.className='sel';const mk=(lab,key,none)=>{const l=document.createElement('label');l.textContent=lab+' ';const sel=document.createElement('select');if(none){const o=document.createElement('option');o.value='';o.textContent='none';sel.appendChild(o)}for(const r of R){const o=document.createElement('option');o.value=r.folder;o.textContent=r.folder+(r.baseline==='yes'?' (baseline)':r.baseline==='no'?' (not a baseline)':'');sel.appendChild(o)}sel.value=ZS[key]||'';sel.onchange=()=>{ZS[key]=sel.value||null;render()};l.appendChild(sel);s.appendChild(l)};
 mk('run A','a');mk('run B','b',1);v.appendChild(s);
 const A=Zrun(ZS.a),B=ZS.b?Zrun(ZS.b):null,runs=B?[A,B]:[A];
 Zrmeta(v,A,'A');if(B)Zrmeta(v,B,'B');
 const c0=Zcard(v,'The grid points of the run, and whether each met its calibration target');
 const pts=Zuniq([...A.targets.map(t=>t.point),...(B?B.targets.map(t=>t.point):[]),...A.failed.map(f=>f.split(':')[0]),...(B?B.failed.map(f=>f.split(':')[0]):[])]);
 Ztab(c0,['grid point',...runs.map(r=>r.folder)],pts.map(p=>[p,...runs.map(r=>{const t=r.targets.find(q=>q.point===p),f=r.failed.find(q=>q.split(':')[0]===p);return f?'failed (not in the file)':t?(t.status+(t.shortfalls.length?' ('+t.shortfalls.join(', ')+')':'')):'not in the run'})]));
 const c=Zcard(v,'Headline cells, side by side');
 Zsel(c,'measure',ZRK,ZS.rk,k=>{ZS.rk=k;render()});
 const sch=Zuniq(runs.flatMap(r=>r.schedules)),hz=Zuniq(runs.flatMap(r=>r.horizons));
 if(!sch.includes(ZS.rsch))ZS.rsch=sch[0];if(!hz.includes(ZS.rhz))ZS.rhz=hz.includes('short')?'short':hz[0];
 Zsel(c,'schedule',sch.map(x=>[x,x]),ZS.rsch,x=>{ZS.rsch=x;render()});Zsel(c,'horizon',hz.map(x=>[x,x]),ZS.rhz,x=>{ZS.rhz=x;render()});
 const key=r=>[r[2],r[3],r[4]].map(x=>x==null?'':x).join('|'),rowsOf=r=>((r.cells[ZS.rk]||{rows:[]}).rows).filter(q=>q[0]===ZS.rsch&&q[1]===ZS.rhz);
 const keys=Zuniq(runs.flatMap(r=>rowsOf(r).map(key)));
 const miss=runs.filter(r=>!r.cells[ZS.rk]).map(r=>r.folder+': '+(r.missing.find(m=>m.key===ZS.rk)||{why:'no cells'}).why);
 if(miss.length)note(c,'Not in the file: '+miss.join('; ')+'.');
 const fv=x=>typeof x==='number'?(x===0?'0':Math.abs(x)<1e-6?x.toExponential(2):x.toPrecision(4)):x==null?'–':String(x);
 const rows=keys.map(k=>{const parts=k.split('|'),cells=[];let diff=false;const raw=runs.map(r=>rowsOf(r).find(q=>key(q)===k));
  runs.forEach((r,i)=>{const q=raw[i];for(const j of [5,6,7])cells.push(q?{t:'runs',c:r.folder+'|'+ZS.rk+'|'+k+'|'+j,v:q[j],txt:fv(q[j])}:'–')});
  if(B&&raw[0]&&raw[1])diff=[5,6,7].some(j=>raw[0][j]!==raw[1][j]);const r0=[parts[0]||'(whole)',parts[1]||'',...cells,B?(raw[0]&&raw[1]?(diff?'differs':'same'):'one run only'):''];return r0});
 const head=['line','dimension',...runs.flatMap((r,i)=>(((r.cells[ZS.rk]||{}).fields)||['field 1','field 2','field 3']).map(h=>(i?'B ':'A ')+h)),B?'compare':''];
 Ztab(c,head,rows);
 note(c,'Cells are as the file holds them (four significant digits shown). The columns are the file\'s three summary fields for the measure; where a field holds a word (no_central, for example) the file holds a status instead of a number. The range is across the five grid points, not across paths.');
 Zcouncilruns(v)}

const STUDY_VFN={'Boundary by growth':vBg,'Success and failure':vSuc,'Council':vCouncil,'Phase two':vPhase,'Index and receipts':vIndex,'Reserve drain':vDrain,'Growth map':vMap,'Class gap':vGap,'Full runs':vRuns};
