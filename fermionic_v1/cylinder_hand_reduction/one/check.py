"""Exact continuous proof for one odd star on the middle band.
Python 3 standard library. See the accompanying paper for analytic bounds."""
from pathlib import Path
import sys
root=Path(__file__).resolve().parent
sys.path.insert(0,str(root.parent/'checks'))
import middle as m
from arith import *
import json
def lin(t,controls,den):
    assert den>0 and 1<=len(controls)<=3
    n=len(controls)-1
    return sum((comb(n,j)*t**j*(1-t)**(n-j)*a/den for j,a in enumerate(controls)), ZERO)
def point(k,f,chs,d):
    t=(k*100-70)/25
    tau=lin(t,d['tau'],d['t'])
    a=[lin(t,controls,d['m']) for controls in zip(*d['g'])]
    assert len(a)==7
    G=outer([-x for x in a[::-1]]+[ZERO]+a,[-x for x in a[::-1]]+[ZERO]+a)
    h=[lin(t,controls,d['h'])+rat(d['add'],10**6) for controls in zip(*d['d'])]
    h.extend([rat(d['add'],10**6)]*(32-len(h)))
    prices=[]
    for p in (0,1):
        L=2*m.CONST*k**3*sum(((-k*k*u*u/2).exp()*(u*u)) for u in range(2-p,13,2))
        val=L*9999/10000-tau*sum(b*b for t,b,v in f)-2*sum(v*v for v in a[1-p::2])-sum((2-(i==0))*h[i] for i in range(p,32,2))
        prices.append(val.approx(m.Q))
    return [prices]+[m.head(k,T,[[tau*r for r in row]for row in m.correction(k,T,chs)],G,h)for T in (0,1)]
def check(d,n=60):
    assert all(len(v)==7 and sum(2*i*i for i in v)<d['m']**2 for v in d['g'])
    assert all(0<=z<=d['t']for z in d['tau'])
    assert all(len(v)==len(d['d'][0])<=32 and all(0<=j<=d['h']for j in v) for v in d['d'])
    assert 0<=d['add']<=1000
    fields,_=m.load()
    chs=m.channels(fields)
    V=list(zip(*(point(rat(70*n+25*j,100*n),fields,chs,d)for j in range(n+1))))
    budgets=[m.Q]*2
    for i,(w,s) in enumerate(m.interpolation(n)):
        assert sum(w)==s and sum(map(abs,w))<s*10**45
        def coefficients(vals):
            return [sum(x*y for x,y in zip(w,row))//s for row in zip(*vals)]
        for p,a in enumerate(coefficients(V[0])):
            budgets[p]=min(budgets[p],a)
        for t,group in enumerate(V[1:]):
            mat=[[0]*18 for _ in range(18)]
            it=iter(coefficients(group))
            for p in range(18):
                for q in range(p+1):
                    mat[p][q]=mat[q][p]=next(it)//10**50
                mat[p][p]-=10**6
            assert next(it,None)==None
            try:positive(mat)
            except ArithmeticError:raise ArithmeticError((i,t))
    print('122 positive matrices, budget coefficients in millionths',*[a//10**56 for a in budgets])
    assert min(budgets)>=20*10**56
if __name__=='__main__':
    check(json.loads((root/(sys.argv[1]if len(sys.argv)>1 else 'single.json')).read_text()))
