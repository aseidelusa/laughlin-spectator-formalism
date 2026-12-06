"""Independent rigorous verifier for the two all-degree neutral effective witnesses.

Only the first two JSON declarations (the window and integer square factors)
are consumed from the JavaScript file. No JavaScript code is executed.
Python standard library. Supply eff14b.js and/or effHalf12a.js as arguments.
"""
from collections import defaultdict
from fractions import Fraction as F
from itertools import combinations_with_replacement
from math import comb, factorial, isqrt
from pathlib import Path
import argparse
import json
import sys

if sys.flags.optimize:
    raise SystemExit("Use Python without -O so every certificate assertion is checked.")

BITS = 92
GRID = 1 << BITS
SCALE = 1 << 50
# Preserve exact integer coefficients of 1 and sqrt(2), measuring operators in 2^-50.
def add(h, key, a, b=0):
    x,y=h.get(key,(0,0))
    h[key]=(x+a,y+b)

def prod(u,v):
    a,b=u
    c,d=v
    return a*c+2*b*d, a*d+b*c

def action(p,a,b):
    if a==-1:return p,(1,0)
    l=list(p)
    if b not in l:return None,None
    k=l.count(b);l.remove(b); k*=l.count(a)+1;l.append(a)
    if k==2: return tuple(sorted(l)),(0,1)
    if k in (1,4): return tuple(sorted(l)),(isqrt(k),0)
    raise ValueError("not a zero/one/two-particle action")

def sqrt_floor(n,d):
    assert n>=0 and d>0
    return isqrt(n*GRID**2//d)

def norm_raw(a,b):
    root=isqrt(2*b*b*(GRID//SCALE)**2)
    return a*(GRID//SCALE)+(root if b>=0 else -root)

def coeff1(L,q,p):
    j,(a,)=p
    s=0
    for i in range(max(0,a-L+q),min(q,a)+1):
        k=L-q-a+2*i
        assert k>=0
        s+=(-1)**(q-i)*comb(q,i)*comb(L-q,a-i)*(1<<(k//2))
    k=(L-q-a)%2
    val=sqrt_floor(s*s*2**k*factorial(a)*factorial(j),3**L*factorial(q)*factorial(L-q))
    return val if s>=0 else -val

def coefficient(top,bot):
    return comb(top,bot) if 0<=bot<=top else 0

def coeff2(L,q,r,p):
    j,(a,b)=p
    if L-r<j:return 0
    s1=sum((-1)**h*coefficient(q-r,h)*coefficient(L-q,j-h) for h in range(j+1))
    s2=sum((-1)**(r-i)*comb(r,i)*coefficient(L-r-j,a-i) for i in range(r+1))
    s=s1*s2
    num=s*s*(1+(a!=b))*factorial(a)*factorial(b)*factorial(j)*2**(r+j)
    den=2**(2*L)*factorial(r)*factorial(q-r)*factorial(L-q)
    val=sqrt_floor(num,den)
    return val if s>=0 else -val

def pd(M):
    P=1
    for i in range(len(M)):
        d=M[i][i]
        if d<=0:return False
        for j in range(i+1,len(M)):
            for k in range(i+1,len(M)):
                v=d*M[j][k]-M[j][i]*M[i][k]
                q,rem=divmod(v,P)
                if rem:raise ValueError("non-exact pivot arithmetic")
                M[j][k]=q
        P=d
    return True

def effective_profile(D,W):
    common=dict(r=F(".91"),t=F(".86"))
    rows={(14,13):("1",".998",".464938430",".000011168",".00000563",376711),
          (12,12):(".5",".499",".471290326",".000011402",".00000723",207704)}
    if (D,W) not in rows:raise ValueError("unknown effective witness window")
    beta,eta,c,alpha,u,count=rows[D,W]
    common.update(beta=F(beta),eta=F(eta),c=F(c),alpha=F(alpha),u=F(u),count=count)
    return common

def validated_record(path):
    """Require exact frozen comparison prices in either consumer of the local checks."""
    y=json.loads(Path(path).read_text())
    m=effective_profile(y["D"],y["W"])
    assert y["physical"] is True and y["elliptic"] is True and y["e1"]==y["odd"]==0
    assert y["localChecks"]==y["localWords"]==0 and all(F(y[k])==v for k,v in m.items())
    r,t,alpha,u=m["r"],m["t"],m["alpha"],m["u"]
    a=1-m["c"]-3*alpha/(2*(1-r))-u*(1+t)/(1-t)**2
    s=m["beta"]-m["eta"]-alpha/r-u*(1+t)/(t*(1-t))
    assert F(y["constantQ"])==a and F(y["slopeQ"])==s
    return y

def gram_sources(path):
    with path.open() as f:
        h=json.loads(next(f).strip().removeprefix("const header=")[:-1])
        fac=json.loads(next(f).strip().removeprefix("const factors=")[:-1])
    assert not h["localSeeds"] and not h.get("subRows")
    assert h["physical"] and h["elliptic"] and h["e1"]==0 and h["odd"]==0
    m=effective_profile(h["D"],h["W"])
    assert F(str(h["beta"]))==m["beta"] and F(str(h["eta"]))==m["eta"]
    assert sum(x[1]**2 for x in h["blocks"])==m["count"]
    D,W=h["D"],h["W"]
    rows=defaultdict(list)
    for j in range(W+1):
        rows[j].append((j,-1,-1))
        for a in range(D+1):
            for b in range(D+1):
                rows[j+b-a].append((j,a,b))
    raws=[defaultdict(tuple) for _ in range(3)]
    occ=[list(combinations_with_replacement(range(D+1),m)) for m in range(3)]
    seen=set()
    for _,size,ch,g in h["blocks"]:
        assert ch==0 and g not in seen and len(rows[g])==size
        seen.add(g)
        L=fac["0,"+str(g)]
        assert len(L)==size*size and all(type(x) is int for x in L)
        rr=[L[i*size:(i+1)*size] for i in range(size)]
        cols=[j for j in range(size) if any(r[j] for r in rr)]
        r0=[[r[j] for j in cols] for r in rr]
        G=[[sum(a*b for a,b in zip(u,v)) for v in r0] for u in r0]
        for m in range(3):
            byout=defaultdict(list)
            for i,(j,a,b) in enumerate(rows[g]):
                for p in occ[m]:
                    q,c=action(p,a,b)
                    if q is not None:byout[q].append((i,(j,p),c))
            for terms in byout.values():
                for i,u,c in terms:
                    for k,v,d in terms:
                        w=G[i][k]
                        if w:
                            a,b=prod(c,d)
                            add(raws[m],(u,v),w*a,w*b)
    assert {"0,"+str(g) for g in seen}==set(fac)
    H0,H1,H2=raws
    for ((j,_),(k,_)),(a,b) in H0.items():
        for m,H in ((1,H1),(2,H2)):
            for p in occ[m]:
                add(H,((j,p),(k,p)),-a,-b)
    for ((j,(a,)),(k,(b,))),coef in H1.items():
        if not any(coef):continue
        for p in occ[2]:
            q,c=action(p,a,b)
            if q is not None:
                x,y=prod(c,coef)
                add(H2,((j,q),(k,p)),-x,-y)
    assert all(j==k or (a==0 and b==0) for ((j,_),(k,_)),(a,b) in H0.items())
    c=sum(F(3*a,2*SCALE) for ((j,_),(k,_)),(a,b) in H0.items() if j==k)
    assert all(b==0 for a,b in H0.values())
    return D,W,c,H1,H2,occ

def rel_tail(D,W,H,occ,m):
    blocks=defaultdict(list)
    for j in range(W+1):
        for p in occ[m]:blocks[sum(p)+j].append((j,p))
    maxL=m*D+W
    out=[[[0]*(q//2+1) for _ in range(q//2+1)] if m==2 else [[0]] for q in range(maxL+1)]
    charges=[0]*(maxL+1)
    for L,states in sorted(blocks.items()):
        N=len(states)
        head=[[norm_raw(*H.get((s,t),(0,0))) for t in states] for s in states]
        assert all(head[i][j]==head[j][i] for i in range(N) for j in range(i+1,N))
        sumabs=sum(sum(map(abs,row)) for row in head)
        for s in states:
            assert sum(s[1])+s[0]==L
        for q in range(L+1):
            ds=range(0,q+1,2) if m==2 else [q]
            R=[[coeff2(L,q,d,s) if m==2 else coeff1(L,q,s) for s in states] for d in ds]
            assert all(abs(x)<=GRID for row in R for x in row)
            nonzero=[[(i,x) for i,x in enumerate(row) if x] for row in R]
            for i,u in enumerate(nonzero):
                y=[sum(r*head[k][j] for k,r in u) for j in range(N)]
                for j in range(i,len(nonzero)):
                    v=sum(x*y[k] for k,x in nonzero[j])
                    v=(3*v)//(4*GRID**2) if m==2 else v//GRID**2
                    out[q][i][j]+=v
                    if i!=j:out[q][j][i]+=v
            # For a single raw (a,b), |R| and |R_exact| are at most 1.
            # The grid error in each entry is <1. In grid units each term's
            # error is <=1+2|H_grid|/GRID. Add one for final rounding.
            charges[q]+=N*N+(2*sumabs+GRID-1)//GRID+1
    for (s,t),coeff in H.items():
        assert not any(coeff) or sum(s[1])+s[0]==sum(t[1])+t[0]
    return out,charges

def floorq(x):
    return (x.numerator*GRID)//x.denominator

def main(path):
    D,W,c,H1,H2,occ=gram_sources(path)
    print("constructed exact raw Fock actions and the unique irreducible kernels",flush=True)
    K,e1=rel_tail(D,W,H1,occ,1);T,e2=rel_tail(D,W,H2,occ,2)
    print("maximum independent enclosure errors",max(e1),max(e2),"times 2^-"+str(BITS),flush=True)
    m=effective_profile(D,W)
    print("head witness",path.stem,"window",D,W,flush=True)
    assert c<=m["c"]
    alpha,u,r,t,eta=(m[k] for k in ("alpha","u","r","t","eta"))
    e=2*t/(1+t)
    for q in range(len(K)):
        if q==1:continue
        assert K[q][0][0]+e1[q]<=floorq(2*F(-1,2)**q+alpha*r**q)
    q=len(K)
    if q%2==0:q+=1
    assert 2/(2*r)**q<=alpha and 2*r>1
    for q,B in enumerate(T):
        dims=[i for i in range(len(B)) if i or q%2==0]
        d=len(dims);E=e2[q]
        lower=[[(floorq(u*(e**(2*i))*t**(q-2*i)+(eta if i==0 else 0))-d*E if i==j else 0)-B[i][j] for j in dims] for i in dims]
        assert pd(lower),str(q)
    # For q>2D+W the two-body normal kernel is zero. The elliptic heat and eta
    # are both positive on those shells. For the single tail the odd ratios
    # strictly decrease and even target entries are positive.
    a=1-m["c"]-3*alpha/(2*(1-r))-u*(1+t)/(1-t)**2
    s=m["beta"]-eta-alpha/r-u*(1+t)/(t*(1-t))
    record=validated_record(path.with_suffix(".out"))
    assert F(record["constantQ"])==a and F(record["slopeQ"])==s
    print("Twirl marker exact",c, "intercept",a,"slope",s,flush=True)
    if (D,W)==(14,13):
        assert a==F(7854815069,14700000000) and s==F(74376441,39130000000)
    else:
        assert a>F(".527833528") and s>F(".000875777")
    print("independent exact physical comparison passed",path.stem,flush=True)
    return a,s
if __name__=="__main__":
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument("witness",type=Path,nargs="+")
    for path in p.parse_args().witness:main(path)
