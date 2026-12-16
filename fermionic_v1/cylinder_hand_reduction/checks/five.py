"""Columns of the physical five-point basis. Each nonzero entry
is rational times an exponential. Pure integer and interval operations."""
from arith import *

def columns(k,X,block):
    # block 0 is the self-reflecting fiber, even part
    # block 1 is its odd part; block 2 is the fiber T=1
    s=(1,2,3)[block]
    W=sorted((x for x in X if block==2 or x>=block),key=abs)
    V=[]
    for j,x in enumerate(W[s:],s):
        P=W[:min(j,5)]
        col={x:ONE}
        for p in P:
            a=F(-1)
            for r in P:
                if p!=r:a*=F(x-r,p-r)
                if p!=r and block==1 and j==2:a*=F(x+r,p+r)
            if block==2 and j==3:
                a*=F(x+sum(P)-p,sum(P))
            if block==1:a*=F(x,p)
            if block==0 and p==0:a*=2
            col[p]=(k*k*(p*p-x*x)/12).exp()*a.numerator/a.denominator
        if block!=2:
            col.update({-p:(1-2*block)*v for p,v in col.items() if p})
        V.append(col)
    return V
