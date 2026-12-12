"""Uniform finite-head certificates by polynomial interpolation in reciprocal flux.

Uses only Python's standard library and the frozen-witness reader in
gram.py. Run without -O.  Optional --workers sets the local CPU count.
"""
import argparse
from collections import defaultdict
from fractions import Fraction as F
from math import comb, isqrt
import multiprocessing as mp
from pathlib import Path
import sys

HERE=Path(__file__).resolve().parent
import gram as cert
from spin_head import coupling

if not __debug__:
    raise SystemExit("Assertions must be enabled.")
BITS=224
GRID=1<<BITS
cert.GRID=GRID
cert.BITS=BITS
ROOT2=isqrt(2*GRID**2)
HEADS=[]
# These inputs are inherited by forked read-only node evaluators.
PROFILE={}


def floorq(x):
    return x.numerator*GRID//x.denominator


def sphere_row(Q,m,L,q,d,s):
    j,p=s
    if Q==0:
        return cert.coeff1(L,q,s) if m==1 else cert.coeff2(L,q,d,s)
    if m==1:
        return coupling(2*Q,Q,q,j,p[0],BITS)
    a,b=p
    if a+b<d:
        return 0
    x=coupling(Q,Q,d,a,b,BITS)
    y=coupling(2*Q,2*Q-2*d,q-d,j,a+b-d,BITS)
    x,y=x*y,ROOT2 if a!=b else GRID
    return (-1 if x<0 else 1)*(abs(x)*y//GRID**2)


def construct_heads(witness):
    global PROFILE
    HEADS.clear()
    D,W,c,H1,H2,occ=cert.gram_sources(HERE.parent/"certificate"/(witness+".json.gz"))
    PROFILE = cert.effective_profile(D,W)
    PROFILE.update(D=D, W=W)
    assert c<=PROFILE["c"]
    for m,H in ((1,H1),(2,H2)):
        byL=defaultdict(list)
        for j in range(W+1):
            for p in occ[m]:
                byL[j+sum(p)].append((j,p))
        blocks=[]
        for L,states in sorted(byL.items()):
            B=[[cert.norm_raw(*H.get((s,t),(0,0))) for t in states] for s in states]
            # Includes outward rounding of each sqrt2 coefficient.
            assert max(sum(map(abs,row))+len(row) for row in B)<=GRID
            assert all(B[i][j]==B[j][i] for i in range(len(B)) for j in range(len(B)))
            blocks.append((states,B))
        HEADS.append(blocks)


def evaluate(Q):
    """Return scaled symmetric head entries on retained rows, in stable order."""
    entries=[]
    for m,blocks in enumerate(HEADS,1):
        K=len(blocks)-1
        mats=[{} for q in range(K+1)]
        for L,(states,B) in enumerate(blocks):
            if Q==0:
                # This is the finite common-oscillator partial trace.
                num=3
            else:
                num=3*Q
            for q in range(L+1):
                if m==1 and q==1: continue
                ds=list(range(2*(q%2),q+1,2)) if m==2 else [0]
                rows=[[sphere_row(Q,m,L,q,d,s) for s in states] for d in ds]
                assert all(abs(x)<=GRID for row in rows for x in row)
                rows=[[(i,x) for i,x in enumerate(row) if x] for row in rows]
                den=(m+2) if Q==0 else ((m+2)*Q-2*q+1)
                for i,u in enumerate(rows):
                    y=[sum(r*B[a][j] for a,r in u) for j in range(len(B))]
                    for d,v in zip(ds[i:],rows[i:]):
                        value=sum(r*y[a] for a,r in v)
                        key=ds[i],d
                        mats[q][key]=mats[q].get(key,0)+(num*value)//(den*GRID**2)
        for q,M in enumerate(mats):
            if m==1 and q!=1:
                exchange=2*(-1)**q*(F(1,2)**q if Q==0 else F(comb(Q,q),comb(2*Q,q)))
                M[0,0]-=floorq(exchange)
            if m==2 and q%2==0:
                M[0,0]-=floorq(PROFILE["eta"])
            entries.extend(M[key] for key in sorted(M))
    assert max(map(abs,entries))<5*GRID
    coupling.cache_clear()
    return entries


def descriptor():
    D,W=PROFILE["D"],PROFILE["W"]
    for m,K in ((1,W+D),(2,W+2*D)):
        for q in range(K+1):
            if m==1 and q==1: continue
            ds=list(range(2*(q%2),q+1,2)) if m==2 else [0]
            if ds: yield m,q,ds


def multiply_linear(poly,a,b):
    return [(a*poly[i-1] if i else 0)+(b*poly[i] if i<len(poly) else 0) for i in range(len(poly)+1)]


def bernstein_weights(fluxes,q_min):
    """Fixed-point enclosure of inverse polynomial evaluation in Bernstein basis."""
    n=len(fluxes)-1
    nodes=[F(q_min,Q) if Q else F(0) for Q in fluxes]
    assert nodes==sorted(set(nodes))
    assert nodes[0]==0 and nodes[-1]==1
    columns=[]
    for a,t in enumerate(nodes):
        poly=[1]
        denom=F(1)
        for j,u in enumerate(nodes):
            if j==a:continue
            poly=multiply_linear(poly,u.denominator,-u.numerator)
            denom*=u.denominator*t-u.numerator
        coeff=[F(x,comb(n,j))/denom for j,x in enumerate(poly)]
        column=[sum(coeff[j]*comb(k,j) for j in range(k+1)) for k in range(n+1)]
        columns.append(column)
    weights=list(map(list,zip(*columns)))
    assert all(sum(row)==1 for row in weights)
    for k,row in enumerate(weights):
        assert sum(w*t for w,t in zip(row,nodes))==F(k,n)
    return [[floorq(w) for w in row] for row in weights],nodes


def analytic_error(nodes,q_min):
    rho=F(1,1024)
    x0=F(1,q_min)
    K=41
    # Each stripped site/fused falling factor lies in |f-1| <= 3K*rho <1/8.
    assert 3*K*rho < F(1,8)
    # Column bound squared, upper bounded uniformly by (9/7)^(4K)4^K.
    envelope=2*(K+1)*(K//2+1)*F(9,7)**(4*K)*4**K+3
    assert envelope<2**160
    # All nodes occur within 1e-4 of the equispaced locations k/n.
    n=len(nodes)-1
    assert n%2==0
    assert all(abs(t-F(i,n))<=F(1,10000) for i,t in enumerate(nodes))
    # For symmetric node pairs (s,1-s), |(t-s)(t-(1-s))|<=1/4.
    # Moving both by <=1e-4 changes this product by <=2e-4+1e-8.
    assert F(1,4)+F(2,10000)+F(1,10000)**2<F(51,100)**2
    return (2**160*rho/(rho-x0))*(F(51,100)*x0/(rho-x0))**(n+1)


def verify_polynomial(samples,weights,nodes,q_min,inflation):
    e=analytic_error(nodes,q_min)
    print("interpolation operator error <",float(e)*1.000001,flush=True)
    assert e<F(1,10**11)
    worst_round=0
    r,t=F(".91"),F(".86")
    b=2*t/(1+t)
    for k,row in enumerate(weights):
        # Per-sample entry error <= 2^36 units. Inspecting the Gram arrays
        # establishes |raw X|<=1 and |nodal entry|<=5.
        rounding=((sum(map(abs,row))+len(row))*2**36+GRID-1)//GRID + 6*len(row)+1
        worst_round=max(worst_round,rounding)
        entries=iter(zip(*samples))
        for m,q,ds in descriptor():
            matrix=[[0]*len(ds) for d in ds]
            for i,d in enumerate(ds):
                for j in range(i,len(ds)):
                    values=next(entries)
                    estimate=sum(w*v for w,v in zip(row,values))//GRID
                    entry=-estimate
                    if i==j:
                        cost=inflation*(PROFILE["alpha"]*r**q if m==1 else PROFILE["u"]*b**d*t**(q-d))
                        entry+=floorq(cost-e)-len(ds)*rounding
                    matrix[i][j]=matrix[j][i]=entry
            assert cert.pd(matrix),(k,m,q)
        assert next(entries,None) is None
    print("all degree",len(nodes)-1,"Bernstein matrices pass; max coefficient entry error <",float(F(worst_round,GRID))*1.000001)


def main():
    ap=argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--workers",type=int,default=1)
    ap.add_argument("--case", choices=["all","half","endpoint"], default="all")
    args=ap.parse_args()
    assert args.workers>=1
    cases=[]
    if args.case in ("all","half"):
        cases.append(("eff14b",10000,50,11))
    if args.case in ("all","endpoint"):
        cases.extend((w,10**8,12,1) for w in ("eff14b","effHalf12a"))
    for witness,q_min,degree,inflation in cases:
        fluxes=[0]+[(degree*q_min+i//2)//i for i in range(1,degree+1)]
        weights,nodes=bernstein_weights(fluxes,q_min)
        assert analytic_error(nodes,q_min)<F(1,10**11)
        construct_heads(witness)
        if args.workers>1:
            with mp.get_context("fork").Pool(args.workers) as workers:
                samples=list(workers.imap(evaluate,fluxes))
        else:
            samples=[evaluate(Q) for Q in fluxes]
        print(witness,"direct 224-bit enclosures at",len(fluxes),"nodes completed",flush=True)
        verify_polynomial(samples,weights,nodes,q_min,inflation)
        print("PASS",witness,"for all fluxes >=",q_min,"at price multiplier",inflation,flush=True)


if __name__=="__main__":
    main()
