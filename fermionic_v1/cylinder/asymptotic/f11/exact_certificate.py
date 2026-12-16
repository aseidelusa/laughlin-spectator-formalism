"""Standard-library exact verifier for the physical-range spectator comparison.

No numerical nullspace, optimizer, eigenvalue tolerance, or Gao certificate
is used. All finite checks use Fraction arithmetic and rational congruences.
"""
from fractions import Fraction as F
from math import comb,factorial
from functools import lru_cache
from pathlib import Path
import json,sys,time

def choose(n,k):return comb(n,k) if 0<=k<=n else 0
def annih(mask,m):
    if not mask>>m&1:return None,0
    return mask^(1<<m),(-1)**((mask&((1<<m)-1)).bit_count())
def factmask(mask):return factorial_product(tuple(i for i in range(mask.bit_length()) if mask>>i&1))
@lru_cache(None)
def factorial_product(t):
    out=1
    for a in t:out*=factorial(a)
    return out
def remove_pair(mask,a,b):
    mm,s=annih(mask,a)
    if not s:return None,0
    mm,t=annih(mm,b)
    return mm,s*t
def wg(M,P):return [[(m,p) for p in range(P+1) for m in range(M+1) if m+p==T] for T in range(M+P+1)]
def rg(M,P):return [[(ell,p) for p in range(P+1) for ell in range(M) if ell+p==T] for T in range(M+P)]
def w2(m,p):return F(factorial(m)*factorial(p)*2**p)
def r2(ell,p):return F(factorial(ell)*factorial(p))*F(2)**(p-ell)
def U(v,q,T,p):
    return sum((-1)**(q-h)*choose(q,h)*choose(T-q,p-h)*v**(p-h)
               for h in range(max(0,p+q-T),min(p,q)+1))
def quad(A,v):return sum(A[i][j]*v[i]*v[j] for i in range(len(v)) for j in range(len(v)))
def singleton(QW,M,P,q):
    out=F(0)
    for T,g in enumerate(wg(M,P)):
        if T<q:continue
        v=[F(U(2,q,T,p),2**p) for m,p in g]
        out+=F(2,3)*F(2)**q/F(3**T*factorial(q)*factorial(T-q))*quad(QW[T],v)
    return out
def pair_symbol(QR,M,P,q):
    out=F(0)
    for T,g in enumerate(rg(M,P)):
        if T<q:continue
        v=[F(U(1,q,T,p),2**p) for ell,p in g]
        out+=F(1,2*factorial(q)*factorial(T-q))*quad(QR[T],v)
    return out
def outer_add(A,v,w,c):
    if not c:return
    for i,a in v.items():
        for j,b in w.items():A[i][j]+=c*a*b

def block_matrix(M,P,k,D,QW,QR,h):
    # Raw Slater vectors have norm squared product(m!); raw tag is
    # (sqrt(2)b)^p, norm squared 2^p p!. The pair lift is rational.
    originals=[mask for mask in range(1<<(M+1)) if mask.bit_count()==k+2
               and sum(i for i in range(M+1) if mask>>i&1)==D+1]
    if not originals:return []
    size=len(originals);lift={}
    for col,mask in enumerate(originals):
        for p in range(P+1):
            for a in range((p+2)//2):
                b=p+1-a
                mm,s=remove_pair(mask,a,b)
                if s:lift.setdefault((mm,p),{})[col]=F(s*(a-b),2**p)
    if not lift:return []
    A=[[F(0) for j in range(size)] for i in range(size)]
    for (mask,p),v in lift.items():outer_add(A,v,v,h[p]*factmask(mask)*factorial(p)*2**p)
    one={};two={}
    for (mask,p),v in lift.items():
        occ=[i for i in range(M+1) if mask>>i&1]
        for m in occ:
            rem,s=annih(mask,m);key=(m+p,rem)
            target=one.setdefault(key,{}).setdefault((m,p),{})
            for j,c in v.items():target[j]=target.get(j,F(0))+s*c
        for j,a in enumerate(occ):
            for b in occ[j+1:]:
                ell=a+b-1
                if ell>=M:continue
                rem,s=remove_pair(mask,a,b);key=(ell+p,rem)
                target=two.setdefault(key,{}).setdefault((ell,p),{})
                for jj,c in v.items():target[jj]=target.get(jj,F(0))+s*(a-b)*c
    Wg=wg(M,P);Rg=rg(M,P)
    for (T,rem),vs in one.items():
        idx={x:i for i,x in enumerate(Wg[T])};fac=factmask(rem)
        for a,v in vs.items():
            for b,w in vs.items():outer_add(A,v,w,-fac*QW[T][idx[a]][idx[b]])
    for (T,rem),vs in two.items():
        idx={x:i for i,x in enumerate(Rg[T])};fac=factmask(rem)
        for a,v in vs.items():
            for b,w in vs.items():outer_add(A,v,w,fac*QR[T][idx[a]][idx[b]])
    return A

def rational_psd(A):
    # Symmetric Gaussian congruence, including exact zero pivots.
    n=len(A);rank=0
    for i in range(n):
        for j in range(i):
            if A[i][j]!=A[j][i]:return False,rank,'nonsymmetric'
    for i in range(n):
        d=A[i][i]
        if d<0:return False,rank,'negative pivot '+str(i)
        if not d:
            if any(A[i][j] for j in range(i+1,n)):return False,rank,'nonzero zero-pivot row'
            continue
        rank+=1
        for j in range(i+1,n):
            for k in range(j,n):
                A[j][k]-=A[i][j]*A[i][k]/d
                A[k][j]=A[j][k]
    return True,rank,''

def tail(cut,last=101):
    start=cut+1 if cut%2==0 else cut+2
    out=sum(F(3,2)*F(3*q-1,2**q)*F(3**q,comb(q,(q+1)//3)*2**(q-(q+1)//3))
            for q in range(start,last+1,2))
    z=last+2
    out+=F(3,2**(z+1))*((3*z-1)*(z+1)*F(4,3)+(12*z+4)*F(4,9)+12*F(20,27))
    return out

# Entry point for this investigation: verify_compact.py.
