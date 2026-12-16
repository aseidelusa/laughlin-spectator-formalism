"""Exact polynomial determinants and summation by parts for the three-fermion test."""
from collections import defaultdict
from fractions import Fraction as F
from itertools import accumulate
from math import comb

if not __debug__:
    raise RuntimeError("Enable assertions.")

def entry(X,Y,kind):
    # Row X of the restriction to the even or odd sector is evaluated on
    # a vector specified by its values on nonnegative, or positive, sites.
    p=defaultdict(int)
    for y,sign in [(Y,1)]+([(-Y,kind)] if kind and Y else []):
        a,c=(2*X+y)//3,(X+2*y)//3
        assert 2*a-c==X and 2*c-a==y
        if not a*c:
            continue
        r,s=2-X%2,2-y%2
        m=a*a+c*c-r*r-s*s
        assert m>=0 and not m%4
        p[m//4]-=sign*400*a*c//(r*s)
    if X==Y:
        r=2-X%2
        p[0]+=188
        p[2+2*r]+=188*(r+2)**2//(r*r)
    return p

def determinant(rows):
    # Laplace expansion in the last row of each initial-row minor.
    minors=[{0:1}]
    for mask in range(1,1<<len(rows)):
        J=[j for j in range(len(rows)) if mask>>j&1]
        v=defaultdict(int)
        for k,j in enumerate(reversed(J)):
            for a,r in rows[len(J)-1][j].items():
                for b,s in minors[mask^(1<<j)].items():
                    v[a+b]+=(-1)**k*r*s
        minors.append({j:c for j,c in v.items() if c})
    return minors[-1]

def verify():
    # kind = 0 means a nonzero residue, +1 and -1 give the two reflection blocks.
    for kind,X,degree,neg,m in [
            (1,list(range(0,16,3)),124,1,1),
            (-1,list(range(3,16,3)),121,2,2),
            (0,list(range(-13,15,3)),185,3,6)]:
        coeff=determinant([[entry(i,j,kind) for j in X] for i in X])
        assert max(coeff)==2*degree and all(k%2==0 for k in coeff)
        assert (-1)**neg*coeff[0]>0
        d=[F(coeff.get(2*j,0),coeff[0])*F(4,9)**j for j in range(degree+1)]
        ends=[]
        for n in range(m):
            d=list(accumulate(d))
            assert d[-1]>0
            ends.append(d[-1]//comb(degree+n,n))
        ratios=[v/comb(j+m-1,m-1) for j,v in enumerate(d)]
        assert min(ratios)>0
        print("kind",kind,"degree",degree,"negative index at zero",neg,
              "minimum *1000 floor",min(ratios)*1000//1,
              "at",ratios.index(min(ratios)),"end floors",ends)
    assert F(49,100)-F(5,1000)/F(44,100)>F(47,100)
    print("PASS. All three determinants keep their signs through x = 2/3.")

if __name__=='__main__':
    verify()
