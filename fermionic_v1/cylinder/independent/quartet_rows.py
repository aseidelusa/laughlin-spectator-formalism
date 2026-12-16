"""Row-sum proof using just the field table printed in the paper. Python 3.9+."""
from math import isqrt, factorial as f, comb as C
from fractions import Fraction as F
from pathlib import Path
import re

if not __debug__:
    raise RuntimeError("Please enable assertions.")

# Rows act on the unnormalized polynomials in ascending column order.
rows = {
    9: [(1,0),(3,-1)],
    11: [(23,-2,-2),(12,-1,-1),(19,-1,-2)],
    13: [(10,2,2,-2),(2,2,3,-2),(9,-1,-5,2),(14,-2,-3,1)],
    14: [(2,1,-1),(1,0,0),(4,2,0)],
    15: [(8,-4,1,0,0),(11,-1,-1,-2,1),(5,-3,7,-3,0),(12,-3,4,-4,1),(6,0,-5,0,1)]
}

def poly(d):
    eps=(d-5)%2
    m=(d-5-3*eps)//2
    basis=[]
    for i in [0]+list(range(2,m+1)):
        p=[1]
        for factor in ([(-2,1)]*(1+2*eps)+[(0,4,1)]*(2+i)+
                       [(1,1)]*eps+[(2,0,1)]*(m-i)):
            out=[0]*(len(p)+len(factor)-1)
            for a,x in enumerate(p):
                for b,y in enumerate(factor):
                    out[a+b]+=x*y
            p=out
        assert len(p)==d+1
        basis.append(p)
    if d not in rows:
        return basis
    assert len(basis)==len(rows[d]) and all(len(r)==len(basis) for r in rows[d])
    return [[sum(x*y for x,y in zip(r,col)) for col in zip(*basis)] for r in rows[d]]

def fields(grid):
    path=Path(__file__).resolve().parents[1]/"fermion_cylinder.tex"
    raw=path.read_text().split(r"\section{Integer data for the certificate}")[1]
    raw=raw.split(r"\begin{verbatim}")[1].split(r"\end{verbatim}")[0]
    fields=[]
    for line in raw.split("t=")[1:]:
        t,b,*v=map(int,line.split())
        J=range(2-t,9-t//2)
        indices=[(j,a) for j in J for a in range(2,t+j+1) if a!=3]
        assert len(indices)==len(v)
        rho={}
        for (j,a),x in zip(indices,v):
            if x==0:
                continue
            r=F(x*x*f(t)*f(j)*2**a*3**(t+j),10**12*f(a)*f(t+j-a)*2**t)
            q=isqrt(grid**2*r.numerator//r.denominator)
            rho[j,a]=F(q if x>0 else -q,grid)
        fields.append((t,J,rho))
    assert [t for t,J,rho in fields]==[0,2,2]
    return fields

def K(p,k,n):
    return sum((-1)**a*C(p,a)*C(k,n-a)*3**(n-a)
               for a in range(max(0,n-k),min(n,p)+1))

def check(d,fields,grid):
    P=poly(d)
    A=range(d+1)
    I=range(len(P))
    W=[F(2**a,C(d,a)) for a in A]
    T=[F(sum(2**a*(3*a-2*d)*p[a] for a in A),d) for p in P]
    G=[[F(9*d,40*3**d)*x*y-sum(w*a*b for w,a,b in zip(W,p,q))/40000
        for y,q in zip(T,P)] for x,p in zip(T,P)]
    E=[[F(0) for l in I] for i in I]
    for t,J,rho in fields:
        def z(j,k,p):
            h=[(W[a]*p[a]*K(t+j-a,k,d-a),rho[j,a]) for a in A if (j,a) in rho]
            return sum(c*r for c,r in h),sum((abs(c) for c,r in h),F(0))/grid
        for j in J:
            for k in J:
                if t+j+k<d:
                    continue
                w=F(2**t*f(d)*f(t+j+k-d),3**d*4**(t+j+k)*f(t)*f(j)*f(k))
                for i,(x,e) in enumerate(z(j,k,p) for p in P):
                    for l,(y,h) in enumerate(z(k,j,q) for q in P):
                        G[i][l]+=w*x*y
                        E[i][l]+=w*(abs(x)*h+abs(y)*e+e*h)
    assert all(G[i][l]==G[l][i] and E[i][l]==E[l][i] for i in I for l in I)
    return G,E

def run(places=4):
    grid=10**places
    v=fields(grid)
    for d in [5]+list(range(7,16)):
        G,E=check(d,v,grid)
        L=[g[i]-sum(abs(x) for j,x in enumerate(g) if i!=j)-sum(e)
           for i,(g,e) in enumerate(zip(G,E))]
        print(d,[x//1 for x in L])
        assert min(L)>0

if __name__=="__main__":
    run()
