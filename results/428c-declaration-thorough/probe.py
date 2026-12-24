"""428c S1 probe (not a study): one Route C line, V0 20m, 217c, no extra growth, 1,000 paths, seed 20261118; every value is a ratio to the honest declaration (alpha 1).
TW the family's terminal true wealth; CE gN its certainty equivalent at gamma N; credited the net tax in credited pounds (M7's Net); value the true value the state received, net of refunds; state the state's holding at the horizon;
pv_* credited pounds discounted at 1%, 4.7% and the path's returns. "opening basis" is Book alpha0: at alpha (what declaration_runs does) or honest (1, then alpha from year 1). Nothing under model/ changes.
Run from the repo root:  NPY_DISABLE_CPU_FEATURES=X86_V4 python -I results/428c-declaration-thorough/probe.py"""
import sys, json, importlib.util
sys.path.insert(0,'model')
_a, sys.argv = sys.argv, ['x','--arm','household']
s=importlib.util.spec_from_file_location('sw','results/217c-screening/sweep.py'); sw=importlib.util.module_from_spec(s); sys.modules['sw']=sw; s.loader.exec_module(sw)
import numpy as np
from model_v3.core import kernel as K, schedule as sc, support as U
from model_v3.runner import runner as R
ctx,th,gr,gd=sw.setup('household',1000)
b=R.shaped(ctx,th,0.5); rate=sc.rate_function(1.0,0.04,0.9,b.w_min,'logistic_ln')
g=gr[:31]; N,P=30,g.shape[1]; AL=np.array([0.1,0.5,0.78,0.9,1.0,1.1,1.25,2.0,3.0]); i1=4; V0=20.0
gm=np.tile(g,(1,len(AL))); a=np.repeat(AL,P)
def run(open_honest, c, lam):
    n=len(a)
    book=K.Book(n,{'C':V0},alpha0={'C':1.0 if open_honest else a,'D':1.0},has_cv=lam>0)
    paid=[]
    for t in range(N+1):
        aC = a if t<N else 1.0
        before=book.paid-book.refunded
        ops=K.step_year(book,rate,1.0,gm[t],c if t<N else 0.0,aC,1.0,lam if t<N else 0.0)
        tax=sum(sum(f.value.values()) for k,f in ops if k=='tax' and f.value)
        paid.append((book.paid-book.refunded-before, tax+np.zeros(n)))
    sh=lambda x: np.asarray(x).reshape(len(AL),P)
    cred=np.array([p[0] for p in paid]); val=np.array([p[1] for p in paid])
    out=dict(tw=sh(book.family_true()), state=sh(book.state_true()), credited=sh(cred.sum(0)), value=sh(val.sum(0)))
    disc=lambda x,r: sh((x/np.cumprod(np.full((N+1,1),1+r),axis=0)).sum(0))
    out['pv_safe']=disc(cred,0.01); out['pv_fund']=disc(cred,0.047)
    pvg=(cred/np.cumprod(1+gm,axis=0)).sum(0); out['pv_path']=sh(pvg)
    return out
ce=U.crra_ce
for oh in (False,True):
  for nm,c,lam in (('asis',0,0),('both',0.035,0.05)):
    o=run(oh,c,lam)
    print(f'--- opening basis {"honest" if oh else "at alpha"}, {nm}')
    print('alpha      '+' '.join(f'{x:7g}' for x in AL))
    row=lambda k,v: print(f'{k:11s}'+' '.join(f'{x:7.3f}' for x in v))
    for k in ('credited','value','state','pv_safe','pv_fund','pv_path'): row(k, o[k].mean(1)/o[k].mean(1)[i1])
    row('TW', o['tw'].mean(1)/o['tw'][i1].mean())
    for gam in (1,2,4): row(f'CE g{gam}', ce(o['tw'],gam)/ce(o['tw'][i1:i1+1],gam))
    row('sh TW>hon', (o['tw']>o['tw'][i1]).mean(1))
