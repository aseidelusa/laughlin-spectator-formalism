"""Endpoint obstruction for the archived three cylinder emissions.
Run with the checks directory of the original package, including its data.json.
"""
from pathlib import Path
import sys,json
from itertools import combinations
if not __debug__:raise RuntimeError("Enable assertions")
folder=Path(__file__).resolve().parent
for src in [*map(Path,sys.argv[1:2]),folder.parent/'checks',folder.parents[1]/'fermion_cylinder'/'checks',folder.parent/'fermion_cylinder'/'checks']:
    if (src/'middle.py').is_file():
        sys.path.insert(0,str(src));break
else:
    raise SystemExit("Pass the path to the original checks directory.")
import middle as m
from arith import *

PIVOTS=((-3,0,6),(-4,-1,2))
fields,_=m.load()
channels=m.channels([(t,ZERO,v)for t,b,v in fields])

@lru_cache(None)
def physical(R,T):
    """Certify the full three-particle extraction range on the finite support."""
    X=tuple(i for i in range(-R,R+1) if (i+T)%3==0)
    J=[(i+T)//3 for i in X]
    A=[]
    for i,j,k in combinations(J,3):
        if i+j+k==T:
            row=[0]*len(J)
            for u,z in [(i,k-j),(j,i-k),(k,j-i)]:
                row[J.index(u)]=z
            A.append(row)
    rank=0
    for j in range(len(J)):
        i=next((i for i in range(rank,len(A)) if A[i][j]),None)
        if i is None:continue
        A[rank],A[i]=A[i],A[rank]
        for i in range(rank+1,len(A)):
            if A[i][j]:
                a,b=A[rank][j],A[i][j]
                A[i]=[a*y-b*z for y,z in zip(A[i],A[rank])]
        rank+=1
    assert rank==len(J)-3
    return X

@lru_cache(None)
def data(K,R):
    assert 70<=K<=95
    k=rat(K,100)
    def pair(r):
        return m.CONST*k**3*(-k*k*r*r/2).exp()*r*r
    assert (2*pair(17)*1000/999).hi*10**20<BASE
    assert ((-35*k*k/2).exp()*18**2*1000).hi<BASE*17**2
    L=[2*sum((pair(r)for r in range(2-p,17,2)),ZERO)+rat(1,10**20) for p in (0,1)]
    C=[m.correction(k,T,channels)for T in (0,1)]
    # Half of the coefficient of b_l in the trimer.
    H=[[-sum((2*rotation(2,t,j,a)*z/3 for (j,q),z in v.items() if q==a),ZERO)
        for a in m.ACTIVE] for t,b,v in fields]
    E={};piv={}
    exp={i:(-k*k*i*i/12).exp() for i in range(-R,R+1)}
    for T,P in enumerate(PIVOTS):
        for x in physical(R,T):
            e=m.hermites(x,k)
            E[x]=[exp[x]*e[a]for a in m.ACTIVE]
            if x in P:continue
            for p in P:
                i,j=(i for i in P if i!=p)
                val=F(-(x-i)*(x-j)*(x+i+j),(p-i)*(p-j)*(p+i+j))
                piv[p,x]=exp[x]/exp[p]*val.numerator/val.denominator
    return k,L,C,H,E,piv

@lru_cache(None)
def raw(K,a,c):
    k=rat(K,100)
    return -2*m.CONST*k**3*a*c*(-k*k*(a*a+c*c)/4).exp()

def trial(d):
    R,K,J,i,j,sign=(d[q] for q in ('R','k','J','i','j','sign'))
    assert all(type(a)==int for a in (R,K,J,i,j,sign,d['d'],d['floor'],*d['w']))
    assert d['d']>=0 and len(d['w'])==2
    P=10**d['d']
    assert R>=J>=abs(i)>=abs(j) and sign in (1,-1)
    k,L,C,H,E,piv=data(K,R)
    mass=[ZERO]*(R+1)
    S=range(-J,J+1)
    Y={(u,v):ZERO for u in S for v in S}
    H0=Tr=A=ZERO
    h=[ZERO]*3
    l=sq(3)*m.CONST*k/2
    for T,*coords in d['vec']:
        assert T in (0,1) and all(type(q)==int for q in coords)
        P0=PIVOTS[T]
        X=physical(R,T)
        assert len(coords)==len(X)-3
        z={x:rat(j,P)for x,j in zip((x for x in X if x not in P0),coords)}
        for p in P0:z[p]=sum((piv[p,x]*z[x]for x in X if x not in P0),ZERO)
        g=[sum((E[x][r]*z[x]for x in X),ZERO)for r in range(len(m.ACTIVE))]
        for r,a in enumerate(m.ACTIVE):
            H0+=l*g[r]*sum((C[T][a][c]*v for c,v in zip(m.ACTIVE,g)),ZERO)
            for u in range(3):h[u]+=l*H[u][r]*g[r]**2
        for x in X:
            mass[abs(x)]+=z[x]**2
            Tr+=z[x]**2
            for y in X:
                a,c=(x+2*y)//3,(2*x+y)//3
                t=z[x]*z[y]
                A+=t*raw(K,a,c)
                if max(abs(a),abs(c))<=J:
                    Y[a,c]-=t/2;Y[-a,-c]-=t/2
    target=[(j,sign)]
    if d.get('odd'):
        assert (i,j,sign)==(7,4,1)
        target.extend([(5,1),(2,-1)])
    for j,sign in target:
        for u,v in ((i,j),(j,i),(-i,-j),(-j,-i)):Y[u,v]+=rat(sign,4)
    return mass,Y,L,A,Tr,H0,h

def check(d):
    mass,Y,L,A,Tr,H0,h=trial(d)
    w=[rat(q,10**d['d']) for q in d['w']]
    assert min(w[0].lo,w[1].lo)>0
    for n,z in enumerate(mass):
        assert (z-(2-int(n==0))*w[n%2]).hi<0
    J=d['J']
    # Split into reflection eigenspaces in the unnormalized site bases.
    for s in ((-1,) if d.get('odd') else (1,-1)):
        I=range(int(s<0),J+1)
        Z=[[ZERO for v in I]for u in I]
        def col(u):return [(0,1)] if u==0 else [(u,1),(-u,s)]
        for r,u in enumerate(I):
            for q,v in enumerate(I):
                Z[r][q]=sum((Y[i,j]*a*b for i,a in col(u)for j,b in col(v)),ZERO)
            Z[r][r]+=w[u%2]*(1+int(u!=0))
        n=len(I)
        Z=[[a.approx(10**18) for a in row]for row in Z]
        for r in range(n):Z[r][r]-=2*n
        positive(Z)
    defect=H0+sum((b*b for b in h),ZERO)/sum(w,ZERO)+Tr/10**12
    bound=-(A+sum((v*z for v,z in zip(w,L)),ZERO))
    if (d['k'],J,d['i'],d['j'])==(70,7,7,7):
        assert bound.lo*10**10>215006*BASE and defect.hi*10**10<214740*BASE
    if defect.hi>0:bound-=defect
    return bound

if __name__=='__main__':
 tests=json.loads((folder/'support.json').read_text())
 assert len(tests)==30
 assert len({tuple(d[q]for q in ('k','J','i','j')) for d in tests})==30
 for d in tests:
    assert not d.get('odd')
    val=check(d)
    assert val.lo*10**9>BASE*d['floor']>0
    print(*(d[q]for q in ('k','J','i','j','sign','floor')))
 d=json.loads((folder/'odd.json').read_text())
 assert d['odd'] is True and (d['k'],d['R'],d['J'])==(70,24,7)
 assert check(d).lo*10**4>BASE and d['floor']==100000
 print("70 7 odd G74+G75-G72 100000")
