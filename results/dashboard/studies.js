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
function Zbadge(par,kind){const p=document.createElement('p');p.className='lab';p.textContent={d200:'200 paths, one seed (20261118): directional only',m3000:'3,000 paths (three seeds of 1,000)',mix:'200 paths, one seed, unless the table says 1,000 paths',rule:'200 paths, one seed: directional only',legend:'paths and seeds as each series says: 200 paths of one seed (directional) or three seeds of 1,000',wc:'20,000 paths (10,000 in the revenue sweep): a stand-alone taxpayer model, not a model v3 run',lit:'literature values and arithmetic: no paths'}[kind];par.appendChild(p)}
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
const shdr=()=>'<b>studies of 246c to 281c</b> · household arm (approximate: the state\'s class returns are replaced by the fund\'s asset return, 216c) · every study is placed by <b>realised wealth growth over GDP</b> · a result on 200 paths or one seed is marked directional · each table cell is a cell of the study\'s csv · nothing here reruns the model';

/* ---- (a) the boundary by growth and reading ---- */
function Zjoin(a,b,k){return Zt(a).map(r=>Object.assign({},r,Zt(b).find(q=>q[k]===r[k])||{}))}
function vBg(v){
 Zsup(v,['Superseded in part. The 247c override (the curves that run through s 50 and 85) double counts the overlap with saving (254c); the corrected run of 255c at 1.1% and 2.1% replaces it, and 252c shows the gap between 237c and 247c at equal growth is a class effect (tab Class gap). Nothing is deleted: read the corrected rows first.']);H(v,'p',GROWTH_NOTE).className='note';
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
 Zsup(v,['Superseded in part. The 247c override (the curves that run through s 50 and 85) double counts the overlap with saving (254c); the corrected run of 255c at 1.1% and 2.1% replaces it, and 252c shows the gap between 237c and 247c at equal growth is a class effect (tab Class gap). Nothing is deleted: read the corrected rows first.']);H(v,'p',GROWTH_NOTE).className='note';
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
 if(ZS.src==='ct')Zsup(v,['Superseded in part. 253c was run through the 247c override (s 50 and 85), which double counts the overlap with saving (254c); 255c reruns the council at the corrected shares (the second study above) and replaces it. Nothing is deleted.']);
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
 const flag={yes:'the baseline for main',reproduces:'reproduces the baseline; not a replacement',no:'NOT A BASELINE',unlisted:'not listed in the README: status unknown'}[r.baseline];const flag2=flag+(/run5$/.test(r.folder)?' · provisional: 0 of 5 targets met':'');
 c.innerHTML='<b>'+tag+' · '+r.folder+'</b> · brief '+(r.brief||'–')+' · run id '+(r.run_id||'–')+' · commit '+(r.commit||'–')+' · size '+r.size+' · '+r.paths+' paths · seed '+r.seed+' · '+(r.run_date||'run date not in file')+' · '+(r.gains||'gains not labelled')+' · '+(r.met||'')+'<br>file '+r.file+' · '+r.bytes+' bytes · sha256 '+r.sha256;
 par.appendChild(c);
 const st_=document.createElement('div');st_.className=r.baseline==='no'||r.baseline==='unlisted'?'ban':'aorun';
 const v=r.record,sha=v.sha_stated?(v.sha_stated===r.sha256?'the record\'s sha256 equals the file\'s':'the record states a different sha256 ('+v.sha_stated+')'):'the record states no sha256';
 st_.innerHTML='<b>'+flag2+'</b>'+(r.readme_status?' ('+r.readme_status+')':'')+' · validator: '+(v.validator||(v.has_validation?'no verdict found in validation.md':'no validation.md in the folder'))+' · '+sha+(r.failed.length?'<br>failed grid points: '+r.failed.map(s=>s.split(':')[0]).join(', '):'');
 par.appendChild(st_)}
/* 268c: the council-scenario runs, labelled, below the model's full runs. Cells are the record's own numbers (results/final-run/<folder>/council.json). */
const ZCC={council:'council',P0:'passive base',G1:'pace governor alone',P0par:'passive, all taxes at once'},ZCA={none:'base',A1:'zero growth, years 30 to 49',A2:'30% fall, year 40',A3:'slow growth, years 20 to 59',A4:'two 20% falls'};
const ZCM={years_six:'years to replace the six taxes',years_nine:'years to replace the nine taxes',calendar_year_six:'reform year the six are done',calendar_year_nine:'reform year the nine are done',L_pct_gdp:'long reserve, % of GDP',L_over_Lstar:'long reserve over its target',replaced_six:'share of the six replaced',replaced_nine:'share of the nine replaced',D_pct_gdp:'revenue replaced, % of GDP',receipts_pct_gdp:'receipts, % of GDP',receipts_x_income_tax:'receipts, multiple of income tax today',replaced_x_income_tax:'revenue replaced, multiple of income tax today',hold_share:'share of years the stall hold is on',P14_unmet_years:'unmet years',P14_unmet_share:'unmet share of committed',P14_unmet_pct_gdp_years:'shortfall, % of GDP times years',P14_first_unmet_year:'first unmet year',P14_unmet_last30_share:'share of the last 30 years unmet',P14_committed_pct_gdp_years:'committed, % of GDP times years',M2:'wealth-tax equivalent, % of wealth, by decade',M2b:'income-tax equivalent, % of income, by decade',median_payer:'median payer, % of wealth, by decade',M2_short:'wealth-tax equivalent, % of wealth, short horizon',M2b_short:'income-tax equivalent, % of income, short horizon',median_payer_short:'median payer, % of wealth, short horizon',revenue_pct_wealth:'receipts as a share of wealth, %',wealth_growth_pct:'wealth growth, % a year'};
const Zcm=k=>{if(ZCM[k])return ZCM[k];const m=/^M4([bc])_y(\d+)_(\w+)$/.exec(k);return m?'non-payer saving, '+(m[1]==='b'?'% of income, decile '+m[3].slice(1):'pounds a month, percentile '+m[3].slice(1))+', year '+m[2]:k};
function Zcouncilruns(v){
 const R=ZD.council||[];if(!R.length)return;
 const c=Zcard(v,'Council-scenario runs');
 note(c,'Runs 6 and 7 are council runs (brief 268c, situations (a) and (b)), not baselines and not model full runs; they have no outputs.json. Run 5 (above, in the list of full runs) is provisional: all 5 points present, 0 of 5 met the target.');
 note(c,'A separate study, not the model\'s full run: its own measures, 10,000 paths each. One tax retired at a time, with a pace governor and a stall hold. Success is the share of paths with no unmet committed replacement. Report: results/council-scenario/report.md.');
 if(!R.some(r=>r.folder===ZS.cr))ZS.cr=R[0].folder;
 Zsel(c,'run',R.map(r=>[r.folder,'run '+(r.folder.match(/run(\d+)/)||[0,'?'])[1]+' · situation '+(/run6$/.test(r.folder)?'(a) ':/run7$/.test(r.folder)?'(b) ':'')+r.label]),ZS.cr,x=>{ZS.cr=x;render()});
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

/* ---- 282c, block 1: the tabs of the studies after 258c (256c to 263c). Each tab opens with a strip: the study's brief, its run id and commit, what it says, and what to read with care (D.studies.meta, written in studies.py from the study's report). Tables are csv of results/<study>/ as they stand. ---- */
const ZM=ZD.meta||{};
function Zstrip(v,tab){const m=ZM[tab];if(!m)return;
 H(v,'div','study '+m.brief+' · study run '+m.run+' · commit '+m.commit+' · paths: '+m.paths+' · files in results/'+m.folder).className='aorun';
 H(v,'p','What the study says. '+m.says).className='note';
 for(const c of m.caveats)H(v,'div','Read with care. '+c).className='cav';
 for(const t of m.superseded||[])H(v,'div',t).className='cav sup'}
const Zsup=(v,texts)=>{for(const t of texts)H(v,'div',t).className='cav sup'};
const Zbx=v=>typeof v==='string'?v:Zg(v),Zbp=v=>v==null?'–':(v<0?'−':'')+Math.abs(1e4*v).toFixed(0);
const Zv=(t,c,v)=>v==null?'–':typeof v==='number'?Zn(t,c,v,Zf):Zn(t,c,v,x=>x);
const Zord=(keys,names)=>{const o=Object.keys(names);return keys.slice().sort((a,b)=>(o.indexOf(a)<0?99:o.indexOf(a))-(o.indexOf(b)<0?99:o.indexOf(b))||(a<b?-1:1))};
const ZADV=[['none','none'],['A1','A1: zero growth, years 30 to 49'],['A2','A2: 30% fall, year 40'],['A3','A3: 0.5% growth, years 20 to 59'],['A4','A4: two 20% falls, years 30 and 60']];
const ZSRN={P0:'P0 passive',G1:'G1 pace governor',S1:'S1 stall detector holds cuts',S1G1:'S1 with G1',S1L:'S1L ten-year detector',S1LG1:'S1L with G1',S2:'S2 receipts-slope hold',S2G1:'S2 with G1',S3:'S3 reserve first, phase two frozen',S4:'S4 = G1 + S1 + S3',S5:'S5 smoothed pace'};
const ZFRN={P0:'P0 passive',G1:'G1 pace governor',FR1:'FR1 cover over 10 years, margin 1.2',FR2:'FR2 cover over 20 years, margin 1.2',FR3:'FR3 cover over 20 years, margin 1.5',FR4:'FR4 cover with growth cut by one deviation',FR5:'FR5 = FR2 with G1',FR2_H10:'FR2, 10 years',FR2_H30:'FR2, 30 years',FR2_d0:'FR2, discount 0',FR2_d3:'FR2, discount 3%',FR2_hair:'FR2, haircut','FR2_m1.0':'FR2, margin 1.0','FR2_m1.5':'FR2, margin 1.5','FR2_m2.0':'FR2, margin 2.0',FR2_win10:'FR2, 10-year window',FR2_win3:'FR2, 3-year window'};
const ZGR=[[1,'1.1% a year'],[2,'2.1% a year']];
/* a council-rule study: success, delivered replacement, reversals and fund failure against x, by rule, and every rule at one x. o: key of ZS, tables, names, columns */
function Zrules(v,o){
 const T=Zt(o.T),S=ZS[o.k],B=Zt(o.B),code=S.c,adv=S.a,x=S.x,sub=T.filter(r=>r.code===code&&r.scenario===adv);
 Zsel(v,'growth',ZGR,code,c=>{S.c=c;render()});Zsel(v,'scenario',ZADV,adv,c=>{S.a=c;render()});
 const keys=Zuniq(sub.map(r=>r.case+'|'+r.paths)),cases=Zord(Zuniq(sub.map(r=>r.case)),o.names),main=cases.filter(c=>!o.minor||!o.minor.test(c));
 const ser=(k,f,lo,hi)=>keys.filter(kp=>main.includes(kp.split('|')[0])).map(kp=>{const [c,p]=kp.split('|');return {label:(o.names[c]||c)+(p==='1000'?' (1,000 paths)':''),...Zco(cases.indexOf(c)),dash:p==='1000'?'2 3':'',pts:Zxy(sub.filter(r=>r.case===c&&String(r.paths)===p),'x',k,f,lo,hi)}});
 Zleg(v,ser('success'));Zchart.shared=true;const g=Zgrid(v);
 Zchart(g,'Success against x, by rule','mix',ser('success',v=>100*v,'success_lo','success_hi'),{xl:'x (%)',yl:'success (%)',ymin:0,ymax:100,fmty:v=>v,hline:75,hlab:'75'},'Share of paths with no unmet committed replacement. Read beside the next chart: a rule that holds steps lowers what it has to deliver.');
 Zchart(g,'Delivered replacement: six taxes replaced by year 30','mix',ser(o.p30,v=>100*v),{xl:'x (%)',yl:'six taxes replaced (%)',ymin:0,ymax:100,fmty:v=>v},'Mean over paths: the cost a rule pays for its success.');
 Zchart(g,'Reversals per path','mix',ser('reversals_per_path'),{xl:'x (%)',yl:'reversals per path',ymin:0},'A {reversals|reversal} is a stop after a step was made while taxes remain open.');
 Zchart(g,'Fund failure against x','mix',ser('fund_failure_pct'),{xl:'x (%)',yl:'fund failure (%)',ymin:0,fmty:v=>v},'At 200 paths a zero means below about 1%; at 1,000 paths below about 0.4%.');
 Zchart.shared=false;
 const c=Zcard(v,'Every rule at one x: success in each scenario, then the chosen scenario in full','mix');
 Zsel(c,'x (%)',Zuniq(T.map(r=>r.x)).sort((a,b)=>a-b).map(z=>[z,String(z)]),x,z=>{S.x=z;render()});
 const co=Object.keys(o.names),pairs=Zuniq(T.filter(r=>r.code===code&&r.x===x).map(r=>r.case+'|'+r.paths)).sort((p,q)=>{const a=p.split('|'),b=q.split('|'),ia=co.indexOf(a[0]),ib=co.indexOf(b[0]);return (ia<0?99:ia)-(ib<0?99:ib)||(a[0]<b[0]?-1:a[0]>b[0]?1:0)||(+a[1])-(+b[1])}),rows=[];
 for(const kp of pairs){const [cs,p]=kp.split('|'),r=a=>T.find(q=>q.code===code&&q.case===cs&&String(q.paths)===p&&q.x===x&&q.scenario===a),q=r(adv);
  rows.push([(o.names[cs]||cs),p,...ZADV.map(a=>{const w=r(a[0]);return w?Zn(o.T,'success',w.success,Zpc):'–'}),q?Zn(o.T,'success',q.success,Zpc,' ('+Zpc(q.success_lo)+' to '+Zpc(q.success_hi)+')'):'–',q?Zn(o.T,'fund_failure_pct',q.fund_failure_pct,Zf):'–',q?Zn(o.T,o.p30,q[o.p30],Zpc):'–',q?Zn(o.T,o.p50,q[o.p50],Zpc):'–',q?(o.yrs?Zn(o.T,o.yrs,q[o.yrs],Zf):Zn(o.T,'six_never_share',q.six_never_share,Zpc)):'–',q?Zn(o.T,'reversals_per_path',q.reversals_per_path,v=>v.toFixed(2)):'–'])}
 Ztab(c,['rule','paths','success % none','A1','A2','A3','A4','chosen scenario: success % (95% interval)','{fund failure|fund failure} %','six replaced by year 30 %','by year 50 %',o.yrs?'years to complete the six, median':'six never done in 100 years %','reversals per path'],rows);
 note(c,'The chosen scenario is '+adv+'. A blank cell: the rule was not run at that x or scenario.');
 const c2=Zcard(v,'Boundary x at the 75% line, by rule (stage 1, 200 paths)','d200');
 Ztab(c2,['growth','rule','boundary {x|x}'],B.map(r=>[r.reinvestment,o.names[r.case]||r.case,Zn(o.B,'boundary_x_75_stage1_200paths',r.boundary_x_75_stage1_200paths,Zbx)]));
 note(c2,'">8" means the line is not crossed up to the largest x run (8). A rule that holds steps lifts the x at which 75% holds because the pace it realises is slower, not because it delivers the same replacement.')}
ZS.sr={c:1,a:'none',x:3};ZS.fr={c:1,a:'none',x:3};
function vStall(v){Zstrip(v,'Stall rules');Zrules(v,{k:'sr',T:'sr_all',B:'sr_boundary',names:ZSRN,p30:'phi6_y30',p50:'phi6_y50',yrs:'years_to_complete_six_med'})}
function vFrp(v){Zstrip(v,'Funding-ratio pace');Zrules(v,{k:'fr',T:'fr_all',B:'fr_boundary',names:ZFRN,p30:'phi6_y30_mean',p50:'phi6_y50_mean',yrs:null,minor:/^FR2_/});
 const T=Zt('fr_all').filter(r=>/^FR2_/.test(r.case)),c=Zcard(v,'One-at-a-time variants of FR2 (the study\'s sensitivity runs)','d200');
 Ztab(c,['variant','growth','x (%)','scenario','paths','success %','{fund failure|fund failure} %','six replaced by year 30 %','six never done %','reversals per path'],T.map(r=>[ZFRN[r.case]||r.case,r.code===1?'1.1%':'2.1%',String(r.x),r.scenario,String(r.paths),Zn('fr_all','success',r.success,Zpc),Zn('fr_all','fund_failure_pct',r.fund_failure_pct,Zf),Zn('fr_all','phi6_y30_mean',r.phi6_y30_mean,Zpc),Zn('fr_all','six_never_share',r.six_never_share,Zpc),Zn('fr_all','reversals_per_path',r.reversals_per_path,v=>v.toFixed(2))]))}
/* 259c: the taxpayer's cost under each system, at equal expected revenue */
const ZWSYS={flat:'flat symmetric WDT',flat_env:'flat WDT with lifetime envelope',prog:'progressive symmetric WDT',inc0:'income tax, no loss offset',incCF:'income tax, losses carried forward',cgt0:'CGT, full deferral',cgt3:'CGT, 3% realised a year',cgt10:'CGT, 10% realised a year',stock:'stock wealth tax',cons:'consumption tax'};
const ZWC={g0:'no extra growth',g11:'1.1% a year',g21:'2.1% a year'};
ZS.wc={kind:'ln',level:'model',disc:'rf1',gamma:2,cd:'g11/rf1'};
function vWelfare(v){Zstrip(v,'Welfare check');
 const T=Zt('wc_head'),S=Zt('wc_sweep'),W=ZS.wc;
 Zsel(v,'returns',[['ln','lognormal, independent years'],['hist','historical block bootstrap, UK 1947 to 2019']],W.kind,x=>{W.kind=x;render()});
 Zsel(v,'revenue level',[['model','the model\'s own level, 0.476% of wealth a year'],['paper2pct','the old paper\'s 2% a year']],W.level,x=>{W.level=x;render()});
 Zsel(v,'receipts valued',[['rf1','at a safe 1%'],['rfm','at the asset\'s own mean return'],['q','at market price: the state\'s risk priced']],W.disc,x=>{W.disc=x;render()});
 Zsel(v,'risk aversion gamma',[[1,'1'],[2,'2'],[4,'4']],W.gamma,x=>{W.gamma=x;render()});
 const rowsOf=cs=>T.filter(r=>r.kind===W.kind&&r.level===W.level&&r.discount===W.disc&&r.gamma===W.gamma&&r.case===cs);
 const c=Zcard(v,'The taxpayer\'s cost over 30 years at equal expected revenue (basis points of certainty-equivalent wealth, 95% interval)','wc');
 note(c,'More negative is worse for the taxpayer. The interval is a paired path bootstrap; the revenue level is set so that every system raises the same expected present value of receipts. The solved rate is the tax rate (for the progressive schedule, its scale) in the file\'s own unit.');
 const rows=Object.keys(ZWSYS).map(sy=>{const cells=[];for(const cs of ['g0','g11','g21']){const q=rowsOf(cs).find(r=>r.system===sy);
   cells.push(q?{t:'wc_head',c:'cew',v:q.cew,txt:Zbp(q.cew)+' ['+Zbp(q.ci_lo)+', '+Zbp(q.ci_hi)+']'}:'–');cells.push(q?Zn('wc_head','rate',q.rate,Zf):'–')}return [ZWSYS[sy],...cells]});
 Ztab(c,['system','no extra growth','solved rate','1.1% a year','solved rate','2.1% a year','solved rate'],rows);
 const keys=Object.keys(ZWSYS),cd=W.cd;
 Zsel(v,'sweep: case and valuation',Zuniq(S.map(r=>r.case_discount)).map(k=>{const [a,b]=k.split('/');return [k,ZWC[a]+', '+({rf1:'safe 1%',rfm:'own mean return',q:'market price'})[b]]}),cd,x=>{W.cd=x;render()});
 const sw=keys.map((sy,i)=>({label:ZWSYS[sy],...Zco(i),pts:S.filter(r=>r.case_discount===cd&&String(r.gamma)===String(W.gamma)&&r.system===sy&&r.cew!=null).map(r=>[r.revenue_level,1e4*r.cew]).sort((a,b)=>a[0]-b[0])}));
 Zleg(v,sw);Zchart.shared=true;Zchart(Zgrid(v),'Cost against the revenue level, basis points of certainty-equivalent wealth','wc',sw,{xl:'revenue, % of wealth a year',yl:'cost (bp)',fmtx:v=>(100*v).toFixed(2),fmty:v=>v.toFixed(0)},'Gamma '+W.gamma+'. The sweep runs from 0.5 to 6 times the model\'s own revenue level (0.476% of wealth a year); read the high-revenue end as direction, not size.');Zchart.shared=false;
 const c3=Zcard(v,'The sweep as a table, at the revenue levels run','wc'),lv=Zuniq(S.map(r=>r.revenue_level)).sort((a,b)=>a-b);
 Ztab(c3,['system',...lv.map(l=>'revenue '+(100*l).toFixed(2)+'%')],keys.map(sy=>[ZWSYS[sy],...lv.map(l=>{const q=S.find(r=>r.case_discount===cd&&String(r.gamma)===String(W.gamma)&&r.system===sy&&r.revenue_level===l);return q&&q.cew!=null?Zn('wc_sweep','cew',q.cew,Zbp):'–'})]));
 note(c3,'Cells are the file\'s certainty-equivalent cost (a fraction of wealth) shown in basis points; a dash is a cell the file leaves empty.')}
/* 260c: replacing the six and then the nine taxes */
ZS.nt={g:'no extra gain',m:null,sg:0,tau:0.04,ratio:0.5};
function vNine(v){Zstrip(v,'Nine taxes');
 const T=Zt('nt_t'),N=ZS.nt,gs=Zuniq(T.map(r=>r.growth)),ms=Zuniq(T.map(r=>r.m)).sort((a,b)=>a-b),xs=Zuniq(T.map(r=>r.x)).sort((a,b)=>a-b);
 Zsel(v,'growth',gs.map(g=>[g,g]),N.g,x=>{N.g=x;render()});
 const sub=T.filter(r=>r.growth===N.g);
 const ser=ms.map((m,i)=>({label:'phase two at m '+m,...Zco(i),pts:Zxy(sub.filter(r=>r.m===m),'x','success',v=>100*v,'success_lo','success_hi')}));Zleg(v,ser);Zchart.shared=true;const g=Zgrid(v);
 Zchart(g,'Success against x (the six first, then phase two at m a year)','m3000',ser,{xl:'x (%)',yl:'success (%)',ymin:0,ymax:100,fmty:v=>v,hline:75,hlab:'75'},'The 217c schedule; m is the yearly step of each phase-two tax (0.1 slow, 1.0 as fast as phase one).');
 Zchart(g,'Years until the nine taxes are fully replaced, where a median path gets there','m3000',ms.map((m,i)=>({label:'m '+m,...Zco(i),pts:Zxy(sub.filter(r=>r.m===m&&r.nine_t100!=null),'x','nine_t100')})),{xl:'x (%)',yl:'years',ymin:0},'Missing points: the nine are not fully replaced within 100 years in the median path. The analytic years if fully funded are in the table below.');
 Zchart.shared=false;
 const c=Zcard(v,'The six and the nine: success, years to 50%, 90% and 100% replaced, and the share that never gets there','m3000');
 Ztab(c,['x (%)','m','success % (95% interval)','{fund failure|fund failure} %','six: years to 50%','90%','100%','six never %','nine: years to 50%','90%','100%','nine never at 100% %','analytic years for the nine, fully funded'],sub.map(r=>[String(r.x),String(r.m),Zn('nt_t','success',r.success,Zpc,' ('+Zpc(r.success_lo)+' to '+Zpc(r.success_hi)+')'),Zn('nt_t','fund_failure',r.fund_failure,Zpc),Zn('nt_t','six_t50',r.six_t50,Zf),Zn('nt_t','six_t90',r.six_t90,Zf),Zn('nt_t','six_t100',r.six_t100,Zf),Zn('nt_t','six_never',r.six_never,Zpc),Zn('nt_t','nine_t50',r.nine_t50,Zf),Zn('nt_t','nine_t90',r.nine_t90,Zf),Zn('nt_t','nine_t100',r.nine_t100,Zf),Zn('nt_t','nine_never_100',r.nine_never_100,Zpc),Zn('nt_t','analytic_nine',r.analytic_nine,Zf)]));
 note(c,'Years are the median over paths where the share is reached; "–" means the median path does not reach it within 100 years. The never-share counts paths that do not reach it.');
 const A=Zt('nt_analytic'),c2=Zcard(v,'Years if fully funded: 100 over x for the six, 100 over (m times x) for the three phase-two taxes','legend');
 Ztab(c2,['x (%)','m','the six','phase two','the nine'],A.map(r=>[String(r.x),String(r.m),Zn('nt_analytic','six_years',r.six_years,Zf),Zn('nt_analytic','phase_two_years',r.phase_two_years,Zf),Zn('nt_analytic','nine_years',r.nine_years,Zf)]));
 const Bn=Zt('nt_burden'),dc=['dec1','dec2','dec3','dec4','dec5','dec6','dec7','dec8','dec9','dec10'],c3=Zcard(v,'What the schedule asks of the wealth tax, by decade (217c)','legend');
 Ztab(c3,['growth','measure',...dc.map((d,i)=>'decade '+(i+1))],Bn.map(r=>[r.growth,r.measure,...dc.map(d=>Zn('nt_burden',d,r[d],Zf))]));
 const SW=Zt('nt_sweep'),c4=Zcard(v,'The schedule sweep: which schedules reach the six in 20 years (200 paths, one seed)','d200');
 Zsel(c4,'growth',Zuniq(SW.map(r=>r.g)).sort((a,b)=>a-b).map(g=>[g,(T.find(r=>r.g===g)||{growth:String(g)}).growth]),N.sg,x=>{N.sg=x;render()});
 Zsel(c4,'tau 0',Zuniq(SW.map(r=>r.tau0)).sort((a,b)=>a-b).map(x=>[x,String(x)]),N.tau,x=>{N.tau=x;render()});
 Zsel(c4,'ratio',Zuniq(SW.map(r=>r.ratio)).sort((a,b)=>a-b).map(x=>[x,String(x)]),N.ratio,x=>{N.ratio=x;render()});
 Ztab(c4,['x (%)','m','success %','{fund failure|fund failure} %','{M2|M2} short horizon, % of wealth a year','growth % a year','six: median years to 100%','nine: median years to 100%','nine never %'],SW.filter(r=>r.g===N.sg&&r.tau0===N.tau&&r.ratio===N.ratio).map(r=>[String(r.x),String(r.m),Zn('nt_sweep','success',r.success,Zpc),Zn('nt_sweep','fund_failure',r.fund_failure,Zpc),Zn('nt_sweep','M2_short',r.M2_short,Zf),Zn('nt_sweep','growth_pct',r.growth_pct,Zg),Zn('nt_sweep','six_t100_med',r.six_t100_med,Zf),Zn('nt_sweep','nine_t100_med',r.nine_t100_med,Zf),Zn('nt_sweep','nine_never',r.nine_never,Zpc)]));
 note(c4,'Ratio 0.1 of the brief could not be built, so 0.15 is the lowest ratio. The grid of schedules is the study\'s; the page lists the cells it has.');
 const Cp=Zt('nt_caps'),c5=Zcard(v,'The 2% cap on the wealth-tax equivalent, by x: how many schedules stay inside it','legend');
 Ztab(c5,['cap, % of wealth a year','sweep schedules inside the cap','map: inside','map: feasible','named schedules'],Cp.map(r=>[String(r.cap),Zn('nt_caps','sweep_schedules_inside',r.sweep_schedules_inside,Zf),Zn('nt_caps','map_inside',r.map_inside,Zf),Zn('nt_caps','map_feasible',r.map_feasible,Zf),r.named]))}
/* 261c: the efficiency literature, a table of sources */
function vEff(v){Zstrip(v,'Efficiency table');
 const P=Zt('ef_tax'),c=Zcard(v,'The nine taxes: what the literature gives per tax','lit');
 Ztab(c,['tax','measure','low','central','high','unit','year','source','read at','note'],P.map(r=>[r.tax,r.metric,Zv('ef_tax','low',r.low),Zv('ef_tax','central',r.central),Zv('ef_tax','high',r.high),r.unit||'–',r.year==null?'–':String(r.year),r.source||'–',r.read||'–',r.note||'–']));
 note(c,'A blank means no number was found; the study did not guess. Marginal excess burden is the welfare cost of one more pound of revenue from that tax; every figure is as its source states it, often for another country.');
 const E=Zt('ef_wte'),c2=Zcard(v,'Avoidance, evasion and emigration under wealth taxes (evidence)','lit');
 Ztab(c2,['study','country','finding','number','source','read at'],E.map(r=>[r.study,r.country,r.finding,r.number||'–',r.source||'–',r.read||'–']));
 const Sg=Zt('ef_scen'),c3=Zcard(v,'The arithmetic of the scenario table (replaced revenue against sourced burdens)','lit');
 Ztab(c3,['scenario','replaced revenue, % of GDP','case','excess burden of the replaced taxes, per £1','excess burden of the WDT, per £1','upper scale of the marginal basis, % of GDP (not an estimate)'],Sg.map(r=>[r.scenario,Zn('ef_scen','replaced_revenue_pct_gdp',r.replaced_revenue_pct_gdp,Zf),r.MEB_replaced_case||'–',Zn('ef_scen','MEB_replaced',r.MEB_replaced,Zf),Zn('ef_scen','MEB_wdt',r.MEB_wdt,Zf),Zn('ef_scen','marginal_basis_upper_scale_pct_gdp_NOT_AN_ESTIMATE',r.marginal_basis_upper_scale_pct_gdp_NOT_AN_ESTIMATE,Zf)]));
 note(c3,'Not a result: the study says the sign of the efficiency effect depends on the cost side of the WDT, which the literature cannot pin down. The growth effect it derives (about -0.004 to +0.02 percentage points a year) is arithmetic in its report, not a cell here.')}
/* 262c: settle the pension lien in cash */
const ZSEC={0:'no extra gain',1:'net financial and pension, 1.1% a year',2:'net financial and pension, 2.1% a year'};
ZS.se={c:1,x:5};
function vSettle(v){Zstrip(v,'Settle in cash');
 const D_=Zt('se_designs'),B=Zt('se_boundary'),U=Zt('se_stress'),S=ZS.se;
 const c=Zcard(v,'The 75% boundary, today\'s settlement against settling in the year (three seeds of 1,000 paths pooled)','m3000');
 Ztab(c,['reading','design','boundary {x|x}','95% interval','seed 1','seed 2','seed 3'],B.map(r=>[r.label,r.design,Zn('se_boundary','boundary_x',r.boundary_x,Zg),Zg(r.ci_lo)+' to '+Zg(r.ci_hi),Zn('se_boundary','seed1',r.seed1,Zg),Zn('se_boundary','seed2',r.seed2,Zg),Zn('se_boundary','seed3',r.seed3,Zg)]));
 note(c,'f is the share of the pension lien settled in the year it arises: f = 0 carries it to death or the horizon (today), f = 1 settles all of it from the pension at once. No settlement design was run for the case with no extra gain.');
 Zsel(v,'reading',Object.entries(ZSEC).filter(e=>D_.some(r=>r.case===+e[0])).map(e=>[+e[0],e[1]]),S.c,x=>{S.c=x;render()});
 const ds=Zuniq(D_.filter(r=>r.case===S.c).map(r=>r.design)),ser=ds.map((d,i)=>({label:d,...Zco(i),pts:Zxy(D_.filter(r=>r.case===S.c&&r.design===d),'x','success',v=>100*v,'success_lo','success_hi')}));Zleg(v,ser);Zchart.shared=true;const g=Zgrid(v);
 Zchart(g,'Success against x, by design','m3000',ser,{xl:'x (%)',yl:'success (%)',ymin:0,ymax:100,fmty:v=>v,hline:75,hlab:'75'},'The two curves lie within each other\'s interval: settling in the year does not move success.');
 Zchart(g,'Fund failure against x, by design','m3000',ds.map((d,i)=>({label:d,...Zco(i),pts:Zxy(D_.filter(r=>r.case===S.c&&r.design===d),'x','fund_failure',v=>100*v,'fund_lo','fund_hi')})),{xl:'x (%)',yl:'fund failure (%)',ymin:0,fmty:v=>v.toFixed(1)});Zchart.shared=false;
 const c2=Zcard(v,'The same x, as a table','m3000');
 Ztab(c2,['design','x (%)','success % (95% interval)','{fund failure|fund failure} % (95% interval)','realised growth % a year'],D_.filter(r=>r.case===S.c).map(r=>[r.design,String(r.x),Zn('se_designs','success',r.success,Zpc,' ('+Zpc(r.success_lo)+' to '+Zpc(r.success_hi)+')'),Zn('se_designs','fund_failure',r.fund_failure,Zpc,' ('+Zpc(r.fund_lo)+' to '+Zpc(r.fund_hi)+')'),r.realised_growth_pct==null?'–':Zn('se_designs','realised_growth_pct',r.realised_growth_pct,Zg)]));
 const c3=Zcard(v,'What the lien looks like, by decade (x 5%, one case and design at a time)','m3000');
 const st=U.filter(r=>r.case===S.c);
 Ztab(c3,['design','decade','share of paths with a lien','share drawing from the pension','share unsettled','draw over pension: p10','median','mean','p90','mean draw, £ thousand'],st.map(r=>[r.design,String(r.decade),Zn('se_stress','share_lien',r.share_lien,Zpc),Zn('se_stress','share_draw',r.share_draw,Zpc),Zn('se_stress','share_unsettled',r.share_unsettled,Zpc),Zn('se_stress','draw_over_pension_p10',r.draw_over_pension_p10,Zf),Zn('se_stress','draw_over_pension_median',r.draw_over_pension_median,Zf),Zn('se_stress','draw_over_pension_mean',r.draw_over_pension_mean,Zf),Zn('se_stress','draw_over_pension_p90',r.draw_over_pension_p90,Zf),Zn('se_stress','mean_draw_kpounds',r.mean_draw_kpounds,Zf)]))}
/* 282c block 2: 265c trim, 267c tolerant zone, 269c valve, 270c levy */
const ZRTN={none:'no trim (passive)',T1_2:'T1: trim 2% a year',T1_5:'T1: trim 5% a year',T2:'T2: trim by the gap',T3_2:'T3: trim 2%, with a floor on cover',T3_5:'T3: trim 5%, with a floor on cover'};
ZS.rt={c:1,a:'none',b:'G1'};
function vTrim(v){Zstrip(v,'Rate trim');const T=Zt('rt_all'),C=Zt('rt_cmp'),S=ZS.rt;
 Zsel(v,'growth',ZGR,S.c,c=>{S.c=c;render()});Zsel(v,'scenario',[['none','no stall'],['A1L','A1L late stall'],['A2L','A2L late stall']],S.a,c=>{S.a=c;render()});Zsel(v,'council base',[['G1','G1 pace governor'],['P0','P0 passive']],S.b,c=>{S.b=c;render()});
 const sub=T.filter(r=>r.code===S.c&&r.scenario===S.a&&r.base===S.b),rules=Zuniq(sub.map(r=>r.rule));
 const ser=(k,f)=>rules.map((q,i)=>({label:ZRTN[q]||q,...Zco(i),pts:Zxy(sub.filter(r=>r.rule===q),'x',k,f)}));
 Zleg(v,ser('success'));Zchart.shared=true;const g=Zgrid(v);
 Zchart(g,'Success against x, by trim rule','d200',ser('success',v=>100*v),{xl:'x (%)',yl:'success (%)',ymin:0,ymax:100,fmty:v=>v,hline:75,hlab:'75'},'Share of paths with no unmet committed replacement.');
 Zchart(g,'Fund failure against x','d200',ser('fund_failure_pct'),{xl:'x (%)',yl:'fund failure (%)',ymin:0,fmty:v=>v},'At 200 paths one path is 0.5%.');
 Zchart(g,'Reserve over its target, median after year 80','d200',ser('ratio80_median'),{xl:'x (%)',yl:'median L over L*',ymin:0,fmty:v=>v.toFixed(0)},'A trim that worked would bring this down to about 1. It stays above 10.');
 Zchart(g,'Share of paths with the rate multiplier at its floor, year 100','d200',ser('mu_share_at_floor_year100',v=>100*v),{xl:'x (%)',yl:'at the 0.25 floor (%)',ymin:0,ymax:100,fmty:v=>v});Zchart.shared=false;
 const c=Zcard(v,'The chosen cell in full','d200');
 Ztab(c,['rule','x (%)','success %','{fund failure|fund failure} %','six complete, median year','L over L*, median after year 80','share of years 91 to 100 in the band %','share above 3 %','band ever reached %','multiplier at year 100, median','at floor %','top rate in years 91 to 100, median','WTE % of wealth, median','M1a % of GDP, median'],sub.map(r=>[ZRTN[r.rule]||r.rule,String(r.x),Zn('rt_all','success',r.success,Zpc),Zn('rt_all','fund_failure_pct',r.fund_failure_pct,Zf),Zn('rt_all','six_complete_year_median',r.six_complete_year_median,Zf),Zn('rt_all','ratio80_median',r.ratio80_median,Zf),Zn('rt_all','share_in_band_years91_100',r.share_in_band_years91_100,Zpc),Zn('rt_all','share_above3_years91_100',r.share_above3_years91_100,Zpc),Zn('rt_all','band_reached_share',r.band_reached_share,Zpc),Zn('rt_all','mu_end_median',r.mu_end_median,Zf),Zn('rt_all','mu_share_at_floor_year100',r.mu_share_at_floor_year100,Zpc),Zn('rt_all','top_rate_y91_100_median',r.top_rate_y91_100_median,Zf),Zn('rt_all','wte_pct_y91_100_median',r.wte_pct_y91_100_median,Zf),Zn('rt_all','M1a_pct_gdp_y91_100_median',r.M1a_pct_gdp_y91_100_median,Zf)]));
 const c2=Zcard(v,'Each trim against the same council with no trim','d200');
 Ztab(c2,['rule','council base','x (%)','scenario','success % with trim','without','fund failure % with trim','without','L over L* with trim','without','worse than passive'],C.filter(r=>r.code===S.c).map(r=>[ZRTN[r.rule]||r.rule,r.base,String(r.x),r.scenario,Zn('rt_cmp','success',r.success,Zpc),Zn('rt_cmp','success_passive',r.success_passive,Zpc),Zn('rt_cmp','fund_failure_pct',r.fund_failure_pct,Zf),Zn('rt_cmp','fund_failure_pct_passive',r.fund_failure_pct_passive,Zf),Zn('rt_cmp','ratio80_median',r.ratio80_median,Zf),Zn('rt_cmp','ratio80_median_passive',r.ratio80_median_passive,Zf),r.worse_than_passive?'yes':'no']));
 note(c2,'"Without" is the same council and x with no trim. Success is lower with a trim in most rows.')}
ZS.tz={g:'g0',b:'V20',s:'217c'};
function vTolerant(v){Zstrip(v,'Tolerant zone');const T=Zt('tz'),S=ZS.tz;
 Zsel(v,'growth',[['g0','no extra gain'],['gconst','constant growth'],['g1','1.1% a year'],['g2','2.1% a year']],S.g,c=>{S.g=c;render()});Zsel(v,'band',[['V1','V1'],['V5','V5'],['V20','V20']],S.b,c=>{S.b=c;render()});Zsel(v,'schedule',[['217c','217c schedule'],['stronger','stronger'],['weaker','weaker']],S.s,c=>{S.s=c;render()});
 const c=Zcard(v,'Declared share of true value, the lower and upper edge of the zone where net tax changes by under 2 points (1,000 paths)','m3000');
 Ztab(c,['variant','route C share','denominator','edge','mean','p10','median','p90','share at the end of the grid %','share where the zone is under one step %'],T.filter(r=>r.growth===S.g&&r.band===S.b&&r.schedule===S.s).map(r=>[r.variant,String(r.q_route_C),r.denominator,r.edge,Zn('tz','mean',r.mean,Zf),Zn('tz','p10',r.p10,Zf),Zn('tz','p50',r.p50,Zf),Zn('tz','p90',r.p90,Zf),Zn('tz','share_at_grid_end',r.share_at_grid_end,Zpc),Zn('tz','share_zone_under_one_step',r.share_zone_under_one_step,Zpc)]));
 note(c,'A value of 1 is a true declaration. Zone edges are shares of the true value declared. "asis" is the model as run; the other variants change one setting at a time.')}
const ZRVN={P0:'P0 passive',G1:'G1 pace governor',V1r25:'V1, restore 25%',V1r50:'V1, restore 50%',V2r25:'V2, restore 25%',V2r50:'V2, restore 50%',V3r25:'V3, restore 25%',V3r50:'V3, restore 50%',G1V1r50:'G1 with V1, restore 50%'};
ZS.rv={c:1,a:'none',x:4};
function vValve(v){Zstrip(v,'Re-entry valve');const T=Zt('rv_all'),F=Zt('rv_fa'),S=ZS.rv;
 Zsel(v,'growth',ZGR,S.c,c=>{S.c=c;render()});Zsel(v,'scenario',[['none','no stall'],['A1','A1'],['A2','A2'],['A3','A3'],['A4','A4']],S.a,c=>{S.a=c;render()});
 Zsel(v,'x (%)',Zuniq(T.map(r=>r.x)).sort((a,b)=>a-b).map(z=>[z,String(z)]),S.x,z=>{S.x=z;render()});
 const sub=T.filter(r=>r.code===S.c&&r.scenario===S.a&&r.x===S.x);
 const c=Zcard(v,'Each valve at the chosen growth, scenario and x','mix');
 Ztab(c,['case','paths','success A % (95% interval)','success B %','{fund failure|fund failure} % (95% interval)','valve fired %','could not fire %','reversals, model','reversals with valve','six never done %'],sub.map(r=>[ZRVN[r.case]||r.case,String(r.paths),Zn('rv_all','success_A',r.success_A,Zpc,' ('+Zpc(r.success_A_lo)+' to '+Zpc(r.success_A_hi)+')'),Zn('rv_all','success_B',r.success_B,Zpc),Zn('rv_all','fund_failure',r.fund_failure,Zpc,' ('+Zpc(r.fund_lo)+' to '+Zpc(r.fund_hi)+')'),Zn('rv_all','fired_share',r.fired_share,Zpc),Zn('rv_all','cannot_fire_share',r.cannot_fire_share,Zpc),Zn('rv_all','reversals_model',r.reversals_model,v=>v.toFixed(2)),Zn('rv_all','reversals_incl_valve',r.reversals_incl_valve,v=>v.toFixed(2)),Zn('rv_all','six_final_never',r.six_final_never,Zpc)]));
 note(c,'Success A counts a valve use as a restoration; success B counts it as a failure. The valve column "fired" is the share of paths that used it at least once. Fund failure is a share of paths, not of the 200: at 1,000 paths the interval is about 0.4 points near zero.');
 const c2=Zcard(v,'False alarms: how often the valve fires when there is no stall','mix');
 Ztab(c2,['valve','growth','x (%)','paths','fired in a no-stall path %','uses per path: p10 / median / mean / p90','could not fire %'],F.filter(r=>r.code===S.c).map(r=>[ZRVN[r.case]||r.case,r.code===1?'1.1%':'2.1%',String(r.x),String(r.paths),Zn('rv_fa','fired_share_none',r.fired_share_none,Zpc),r.uses_p10_p50_mean_p90_none,Zn('rv_fa','cannot_fire_share_none',r.cannot_fire_share_none,Zpc)]));
 note(c2,'The brief\'s limit was 10%. Most valves exceed it at every x run.')}
const ZLF={a:'a: a constant levy from the start',b:'b: phased in from retirement of corporation tax',c:'c: grows with GDP to the power eps'};
ZS.cl={g:'1.1%'};
function vLevy(v){Zstrip(v,'Corporate levy');const T=Zt('cl'),S=ZS.cl;
 Zsel(v,'growth',[['1.1%','1.1% a year'],['2.1%','2.1% a year']],S.g,c=>{S.g=c;render()});
 const sub=T.filter(r=>r.growth===S.g),c=Zcard(v,'The 75% boundary x, by levy form and size (L is the levy as % of GDP)','d200');
 Ztab(c,['form','L % of GDP','eps','b','boundary, 200 paths','boundary, 1,000 paths','95% interval','success % at x 5','fund failure % at x 5','realised growth % a year','six complete %','years to complete: p10','median','mean','p90'],sub.map(r=>[ZLF[r.form]||r.form,String(r.L),String(r.eps),String(r.b),Zn('cl','boundary_200',r.boundary_200,x=>typeof x==='string'?x:Zf(x)),Zn('cl','boundary_1000',r.boundary_1000,x=>typeof x==='string'?x:Zf(x)),(r.ci_low==null||typeof r.ci_low==='string')?(r.ci_low||'–'):Zg(r.ci_low)+' to '+Zg(r.ci_high),Zn('cl','success_x5',r.success_x5,Zpc),Zn('cl','fund_failure_x5',r.fund_failure_x5,Zpc),Zn('cl','realised_growth_pct',r.realised_growth_pct,Zf),Zn('cl','six_complete_share_x5',r.six_complete_share_x5,Zpc),Zn('cl','six_years_p10',r.six_years_p10,Zf),Zn('cl','six_years_median',r.six_years_median,Zf),Zn('cl','six_years_mean',r.six_years_mean,Zf),Zn('cl','six_years_p90',r.six_years_p90,Zf)]));
 note(c,'"<2" means the line already holds at the smallest x run (2). The boundary at 1,000 paths is the one to read; the 200-path one finds where to look. A single seed.')}
/* 282c block 3: a plain table from a stored csv; cols [header, key, format]; text and booleans pass through */
const Zv2=f=>x=>typeof x==='string'||typeof x==='boolean'?String(x):(f||Zf)(x);
function Zgen(par,title,badge,tid,rows,cols){const c=Zcard(par,title,badge);Ztab(c,cols.map(k=>k[0]),rows.map(r=>cols.map(k=>{const x=r[k[1]];return x==null?'–':k[3]?String(x):Zn(tid,k[1],x,Zv2(k[2]))})));return c}
const ZSYS2={flat:'flat symmetric WDT',flat_env:'flat WDT with lifetime envelope',prog:'progressive symmetric WDT',inc0:'income tax, no loss offset',incCF:'income tax, losses carried forward',cgt0:'CGT, full deferral',cgt3:'CGT, 3% realised a year',cgt10:'CGT, 10% realised a year',stock:'stock wealth tax',cons:'consumption tax'};
const ZGC={g0:'no extra growth',g11:'1.1% a year',g21:'2.1% a year'};
const ZROV={par:'par: equal percentage, parallel'};
ZS.ro={c:1};
function vRetire(v){Zstrip(v,'Retirement order');const B=Zt('ro_boundary'),K=Zt('ro_curves'),E=Zt('ro_break'),S=ZS.ro;
 Zsel(v,'growth',ZGR,S.c,c=>{S.c=c;render()});
 const vs=Zuniq(K.filter(r=>r.code===S.c).map(r=>r.variant)),ser=vs.map((q,i)=>({label:q,...Zco(i),pts:Zxy(K.filter(r=>r.code===S.c&&r.variant===q&&r.paths===200),'x','success',v=>100*v,'lo','hi')}));Zleg(v,ser);Zchart.shared=true;const g=Zgrid(v);
 Zchart(g,'Success against x, by retirement variant (200 paths)','d200',ser,{xl:'x (%)',yl:'success (%)',ymin:0,ymax:100,fmty:v=>v,hline:75,hlab:'75'},'par is the model\'s rule; M variants hand the same pounds to one tax at a time and equal par; S variants take a fixed step of one tax at a time.');Zchart.shared=false;
 Zgen(v,'The 75% boundary by variant','mix','ro_boundary',B.filter(r=>r.code===S.c),[['variant','variant',null,1],['paths','paths',null,1],['boundary x','boundary_x',Zg],['lower 95%','lo95',Zg],['upper 95%','hi95',Zg],['share of resamples with a boundary %','share_of_resamples_with_a_boundary',Zpc],['years to complete the six at the boundary','years_to_complete_six_at_boundary']]);
 const c=Zgen(v,'Break-even: how much extra growth ascending needs to match par','d200','ro_break',E.filter(r=>r.code===S.c),[['variant','variant',null,1],['window of x','window_x',null,1],['growth gamma (pp)','gammas_pp',null,1],['boundary by gamma','boundary_by_gamma',null,1],['ascending at gamma 0','boundary_asc_gamma0'],['gamma needed to reach ascending (pp)','gamma_needed_to_reach_ascending_pp']]);
 note(c,'At equal pound pace every M and M2 variant equals par exactly (0 paths with a different success); the order only matters at a fixed share step.')}
ZS.wr={c:'g11',m:1,p:0};
function vWrisk(v){Zstrip(v,'Welfare risk');const F=Zt('wr_flips'),W=Zt('wr_sweep'),S=ZS.wr;
 Zsel(v,'growth',Object.entries(ZGC),S.c,c=>{S.c=c;render()});Zsel(v,'revenue multiple',[[1,'1x the model level'],[2,'2x'],[3,'3x']],S.m,c=>{S.m=c;render()});
 const sub=W.filter(r=>r.case===S.c&&r.revenue_multiple===S.m),sy=Zuniq(sub.map(r=>r.system)),ser=sy.map((q,i)=>({label:ZSYS2[q]||q,...Zco(i),pts:sub.filter(r=>r.system===q&&r.cew_bp!=null).map(r=>[r.price_of_risk,r.cew_bp]).sort((a,b)=>a[0]-b[0])}));
 Zleg(v,ser);Zchart.shared=true;const g=Zgrid(v);Zchart(g,'Cost to the taxpayer against the price of risk','wc',ser,{xl:'theta, the share of the market price of risk charged',yl:'cost, bp of certainty-equivalent wealth (negative is worse)'},'Higher is cheaper for the taxpayer. Systems that cross change rank at that price.');Zchart.shared=false;
 Zgen(v,'The price at which each system overtakes the flat WDT (flip price)','wc','wr_flips',F.filter(r=>r.case===S.c&&r.revenue_multiple===S.m),[['versus','versus',null,1],['flat leads at theta 0','flat_leads_at_theta0',null,1],['flip theta, certainty equivalent','flip_theta_cew',Zg],['flip theta, with the reserve carried','flip_theta_with_reserve',Zg]]);
 Zgen(v,'Every price and system','wc','wr_sweep',sub.filter(r=>[0,0.2,0.5,1].includes(r.price_of_risk)),[['theta','price_of_risk',Zg],['system','system',null,1],['rate','rate',Zf],['cost, bp','cew_bp',Zf],['cost with the reserve carried, bp','total_bp_p95_o20',Zf]])}
function vDetect(v){Zstrip(v,'Stall detector');const D=Zt('sd_det'),T=Zt('sd_trade'),S2=Zt('sd_s2');
 Zgen(v,'The trade-off: false alarms against fund failure (efficient points marked)','d200','sd_trade',T,[['detector','detector',null,1],['ever fires in a no-stall path %','false_alarm_share_ever_fired',Zpc],['hold on in no-stall path-years %','false_alarm_active_path_year_share',Zpc],['fund failure % under a stall, mean','fund_failure_pct_stall_mean',Zf],['years to complete the six, no stall','years_to_complete_six_none',Zf],['efficient','efficient',null,1]]);
 Zgen(v,'All 34 detectors (200 paths): false alarms, success, misses','d200','sd_det',D,[['detector','detector',null,1],['family','family',null,1],['ever fires %','false_alarm_share_ever_fired',Zpc],['on in path-years %','false_alarm_active_path_year_share',Zpc],['fund failure % no stall','fund_failure_pct_none',Zf],['fund failure % stall mean','fund_failure_pct_stall_mean',Zf],['success % no stall','success_none',Zpc],['success % stall mean','success_stall_mean',Zpc],['years, no stall','years_to_complete_six_none',Zf],['A1 missed %','A1_missed_share',Zpc],['A2 missed %','A2_missed_share',Zpc],['A3 missed %','A3_missed_share',Zpc],['A4 missed %','A4_missed_share',Zpc]]);
 Zgen(v,'Stage 2: the best detectors at 1,000 paths','m3000','sd_s2',S2,[['case','case',null,1],['growth','code',x=>x===1?'1.1%':'2.1%'],['x (%)','x'],['scenario','scenario',null,1],['paths','paths'],['success %','success',Zpc],['lower','success_lo',Zpc],['upper','success_hi',Zpc],['fund failure %','fund_failure_pct',Zf],['hold on in path-years %','active_path_year_share',Zpc],['falls missed %','missed_share',Zpc],['years to complete the six, median','years_to_complete_six_med',Zf]])}
ZS.np={r:'A'};
function vNonpay(v){Zstrip(v,'Non-payers');const T=Zt('np_x'),S=ZS.np;
 Zsel(v,'reading',[['A','A: extra growth on all wealth'],['B','B: on net financial and pension']],S.r,c=>{S.r=c;render()});
 const sub=T.filter(r=>r.reading===S.r),cs=Zuniq(sub.map(r=>r.case+'|'+r.life_cycle_weight)),ser=cs.map((k,i)=>{const [c,w]=k.split('|');return {label:(ZGC[c]||c)+(+w?', gross':', net'),...Zco(i),pts:Zxy(sub.filter(r=>r.case===c&&String(r.life_cycle_weight)===w),'year','added_base_pct_of_payer_wealth')}});
 Zleg(v,ser);Zchart.shared=true;const g=Zgrid(v);Zchart(g,'Wealth the crossers add, % of payer wealth','wc',ser,{xl:'year',yl:'added base (%)',ymin:0},'Net is growth alone; gross adds the age gradient and is an upper bound.');Zchart.shared=false;
 Zgen(v,'Crossings by year','wc','np_x',sub.filter(r=>r.year%5===0),[['growth','case',null,1],['life-cycle weight','life_cycle_weight'],['year','year'],['non-payers at or above W_min %','cross_share_of_nonpayers',Zpc],['crossers, millions','crossers_m',Zf],['added base, % of payer wealth','added_base_pct_of_payer_wealth',Zf],['added tax weight, %','added_taxweight_pct',Zf]])}
function vPhase2(v){Zstrip(v,'Phase-two pace');const T=Zt('p2');
 Zgen(v,'Success by n (the whole years per phase-one tax), situation and rule','m3000','p2',T,[['situation','situation',null,1],['case','case',null,1],['n','n'],['success %','success',Zpc],['Wilson lower','wilson_lo',Zpc],['Wilson upper','wilson_hi',Zpc],['fund failure %','fund_failure',Zpc]]);
 note(Zcard(v,'How to read'),'Success is no political failure in 100 years. Compare asc-fast with asc-matched for the phase-two pace, and asc-matched with par for the order. The 75% line is first reached at: (a) asc-fast n 5, asc-matched n 3, par n 4 (n 3 is 74.7%); (b) asc-fast n 3, asc-matched and par n 1 or below.')}
ZS.we={c:'g11',m:1,pr:'one_price'};
function vWext(v){Zstrip(v,'Welfare extension');const F=Zt('we_flips'),Bt=Zt('we_betas'),W=Zt('we_sweep'),S=ZS.we;
 Zsel(v,'growth',Object.entries(ZGC),S.c,c=>{S.c=c;render()});Zsel(v,'revenue multiple',[[1,'1x'],[2,'2x'],[3,'3x']],S.m,c=>{S.m=c;render()});Zsel(v,'pricing',[['one_price','one price of risk'],['own_beta','each system\'s own market risk']],S.pr,c=>{S.pr=c;render()});
 const sub=W.filter(r=>r.case===S.c&&r.revenue_multiple===S.m&&r.pricing===S.pr),sy=Zuniq(sub.map(r=>r.system)),ser=sy.map((q,i)=>({label:ZSYS2[q]||q,...Zco(i),pts:Zxy(sub.filter(r=>r.system===q&&r.cew_bp!=null),'theta','cew_bp',null,'cew_lo','cew_hi')}));
 Zleg(v,ser);Zchart.shared=true;const g=Zgrid(v);Zchart(g,'Cost to the taxpayer against the price of risk','wc',ser,{xl:'theta',yl:'cost, bp of certainty-equivalent wealth (negative is worse)'},'A missing point means the system cannot raise the revenue at any rate below 99%.');Zchart.shared=false;
 Zgen(v,'Flip prices against each system','wc','we_flips',F.filter(r=>r.case===S.c&&r.revenue_multiple===S.m&&r.pricing===S.pr),[['versus','versus',null,1],['flat leads at theta 0','flat_leads_at_theta0',null,1],['flip theta','flip_theta',Zg],['last theta both are reachable','last_theta_both_reachable',Zg]]);
 Zgen(v,'Each system\'s market beta, and per unit of revenue against the flat WDT','wc','we_betas',Bt.filter(r=>r.case===S.c&&r.revenue_multiple===S.m),[['system','system',null,1],['market','market',null,1],['beta','beta',Zf],['lower','lo',Zf],['upper','hi',Zf],['ratio to flat','ratio_to_flat',Zf]]);
 Zgen(v,'The sweep at four prices','wc','we_sweep',sub.filter(r=>[0,0.2,0.5,1].includes(r.theta)),[['theta','theta',Zg],['system','system',null,1],['rate','rate',Zf],['cost, bp','cew_bp',Zf],['lower','cew_lo',Zf],['upper','cew_hi',Zf],['gap to flat WDT, bp','gap_flat_bp',Zf]])}
/* the studies with no table to show: one line each */
function vNoTable(v){
 H(v,'p','Studies that came after the 258c dashboard and have no csv to show: their finding in one line, with the run that made it. A study joins a tab as soon as it writes a csv.').className='note';
 const c=Zcard(v,'Recently retired, no table');
 Ztab(c,['study','brief','study run','commit','finding','why no table'],(ZD.notable||[]).map(r=>[r.study,r.brief,r.run,r.commit,r.finding,r.why]))}

const STUDY_VFN={'Boundary by growth':vBg,'Success and failure':vSuc,'Council':vCouncil,'Phase two':vPhase,'Index and receipts':vIndex,'Reserve drain':vDrain,'Growth map':vMap,'Class gap':vGap,'Stall rules':vStall,'Welfare check':vWelfare,'Nine taxes':vNine,'Efficiency table':vEff,'Settle in cash':vSettle,'Funding-ratio pace':vFrp,'Rate trim':vTrim,'Tolerant zone':vTolerant,'Re-entry valve':vValve,'Corporate levy':vLevy,'Retirement order':vRetire,'Welfare risk':vWrisk,'Stall detector':vDetect,'Non-payers':vNonpay,'Phase-two pace':vPhase2,'Welfare extension':vWext,'Retired, no table':vNoTable,'Full runs':vRuns};
