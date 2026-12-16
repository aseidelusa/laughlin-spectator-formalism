"""Exact dual tests for physical-site and physical-coordinate block cones."""
import sys,json
from pathlib import Path
root=Path(__file__).resolve().parent
sys.path.insert(0,str(root.parent/'dual'))
from check import data,PIVOTS,physical,raw,m
from arith import *
from itertools import combinations

def definite(A):
    n=len(A)
    Z=[[a.approx(10**16)for a in row] for row in A]
    for i in range(n):Z[i][i]-=2*n
    positive(Z)

def mm(A,B):
    assert len(A[0])==len(B)
    return [[sum((a*b for a,b in zip(row,col)),ZERO)for col in zip(*B)]for row in A]

def congruence(A,Y):
    return mm(mm(A,Y),list(zip(*A)))

def trial(c):
    R,K,D,S=c['R'],c['K'],c['D'],c['S']
    k,L,C,H,E,piv=data(K,R)
    P=PIVOTS[1]
    I=physical(R,1)
    J=[x for x in I if x not in P]
    w=[rat(a,c['m']) for a in c['w']]
    assert min(z.lo for z in w)>0
    V=[[piv[x,y] if x in P else rat(int(x==y)) for y in J]for x in I]
    Y=[[rat(a,c['m']) for a in row] for row in c['B']]
    assert len(Y)==len(J) and c['B']==list(map(list,zip(*c['B'])))
    Z=congruence(V,Y)
    mode=c['mode']
    if mode=='four':
        # old variables equal U times new variables, U=I+N, N^2=0
        # since only the row at 5 changes. Multiply by inverse I-N.
        W=[[rat(int(x==y)) for y in J]for x in J]
        for j,x in enumerate(J):
            if x==5: continue
            a=F(1)
            for p in P:a*=F(x-p,5-p)
            W[J.index(5)][j]=(k*k*(25-x*x)/12).exp()*a.numerator/a.denominator
        Y=congruence(W,Y)
    elif mode=='raw':Y=Z;J=I
    else: assert mode=='plain'
    core=[i for i,x in enumerate(J) if abs(x)<=D]
    outside=[i for i,x in enumerate(J) if abs(x)>D]
    count=0
    for T in combinations(outside,S):
        indices=core+list(T)
        definite([[Y[i][j]for j in indices]for i in indices])
        count+=1
    assert count
    # Embed with half weight on T=1 and on the reflected fiber T=-1.
    phi={(x,y):Z[i][j]/2 for i,x in enumerate(I) for j,y in enumerate(I)}
    phi.update({(-x,-y):z for (x,y),z in list(phi.items())})
    def B(x,y):return phi.get((x,y),ZERO)
    def gamma(u,v):return B(2*v-u,2*u-v)
    for x in range(-R,R+1):
        assert (w[x%2]-B(x,x)).lo>=0
        for delta in ((),(4,),(2,4))[c['pay']]:
            assert (w[x%2]-B(x,x)-B(x+delta,x+delta)).lo>=0
    for parity in (1,-1):
        U=range(int(parity==-1),R+1)
        # Unsigned and signed reflection subspaces, using e_u +/- e_-u.
        def col(u):return [(0,1)] if not u else [(u,1),(-u,parity)]
        M=[[-sum(a*b*gamma(i,j) for i,a in col(u) for j,b in col(v)) for v in U]for u in U]
        for i,u in enumerate(U):M[i][i]+=w[u%2]*len(col(u))
        definite(M)
    r=sq(3)*m.CONST*k/2
    F0=A=ZERO
    h=[ZERO]*3
    zmax=ZERO
    for i,x in enumerate(I):
        for j,y in enumerate(I):
            z=Z[i][j]
            assert max(z.hi,-z.lo)<=100*BASE
            A+=z*raw(K,(x+2*y)//3,(2*x+y)//3)
            for a,alpha in enumerate(m.ACTIVE):
                F0+=r*z*E[x][a]*sum(C[1][alpha][beta]*ey for beta,ey in zip(m.ACTIVE,E[y]))
                for l in range(3):h[l]+=r*z*H[l][a]*E[x][a]*E[y][a]
    gap=-A-sum(u*l for u,l in zip(w,L))
    fee=-F0-sum(t*t for t in h)/sum(w)-rat(100,10**12)
    print(mode,R,D,S,c['pay'],count,'deficits in millionths',gap.floor(10**6),fee.floor(10**6))
    assert gap.lo>BASE//100 and fee.lo>BASE//10**6

if __name__=="__main__":
    for c in json.loads((root/'cases.json').read_text()):trial(c)
