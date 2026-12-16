"""Exact dual test for angular-diagonal reductions. Standard library, Python 3.9+.
Give path to parent cylinder package as first argument if it is not adjacent.
"""
from pathlib import Path
import sys,json
from fractions import Fraction as Q
from itertools import combinations

if not __debug__:
    raise SystemExit("Enable assertions")
here=Path(__file__).resolve().parent
pkg=Path(sys.argv[1]) if len(sys.argv)>1 else here.parents[1]/'fermion_cylinder'
sys.path.insert(0,str(pkg/'checks'))
import middle as core
from arith import BASE,rat,ZERO,PI,positive,rotation
R=22
K=rat(23,25)
T,D0,D1=json.loads((here/'witness.json').read_text())
charges=[rat(T,10**10),rat(10**10-T,10**10)]
const=(2/PI).sqrt()*K**3
M=10**12

def support(t):return [x for x in range(-R,R+1) if (x+t)%3==0]

def reach(t):
    J=[(x+t)//3 for x in support(t)]
    B=[]
    for i,j,k in combinations(J,3):
        if i+j+k!=t:continue
        z={i:k-j,j:i-k,k:j-i}
        row=[Q(z.get(u,0))for u in J]
        for u,v in B:
            row=[x-row[u]*y for x,y in zip(row,v)]
        if any(row):
            u=next(i for i,a in enumerate(row)if a)
            B.append((u,[y/row[u]for y in row]))
    assert len(B)==len(J)-3
    print('physical rank',t,len(B))

def form(t):
    X=support(t);P=((-3,0,6),(-4,-1,2))[t]
    F=[x for x in X if x not in P]
    src=iter((D0,D1)[t]); table={}
    for i,x in enumerate(F):
        for y in F[:i+1]:
            table[x,y]=table[y,x]=rat(next(src),10**10)
    assert not list(src)
    for p in P:
        i,j=[r for r in P if p!=r]
        L={x:rat((x-i)*(x-j)*(x+i+j)*(-1 if (p-i)*(p-j)*(p+i+j)<0 else 1),abs((p-i)*(p-j)*(p+i+j)))*
           (K**2*(p*p-x*x)/12).exp() for x in F}
        for y in X:
            if y not in F and y not in P[:P.index(p)+1]:continue
            if y==p:continue
            table[p,y]=table[y,p]=-sum(L[x]*table[x,y] for x in F)
        table[p,p]=-sum(L[x]*table[x,p] for x in F)
    if t==0:table={(x,y):(v+table[-x,-y])/2 for (x,y),v in table.items()}
    return table

def setup():
    A={}
    for t in (0,1):
        reach(t)
        Z=form(t)
        A.update(Z);A.update({(-x,-y):v for (x,y),v in Z.items()})
    assert all(A[x,x].lo>=0 for x in range(-R,R+1))
    assert all(-BASE<=v.lo and v.hi<=BASE for v in A.values())
    U=range(-R,R+1)
    def star(u,v):
        return (charges[u%2] if u==v else ZERO)-A.get((2*u-v,2*v-u),ZERO)
    m=[[star(u,v).approx(M) for u in U]for v in U]
    for i in range(len(m)):m[i][i]-=2*len(m)
    positive(m)
    print('star and diagonal signs passed')
    def pair(p):
        # Tail from |r|>=25 bounded by 10^-50 using exp(1)>2 and ratio <1/2
        return 2*const*sum(i*i*(-K**2*i*i/2).exp() for i in range(2-p,25,2))+rat(1,10**50)
    assert Q(23,25)**2*625/2>260 and 4*625<2**260//10**50
    p=sum(charges[i]*pair(i)for i in range(2))
    for (x,y),a in A.items():
        r=(x+2*y)//3;s=(2*x+y)//3
        p-=2*const*r*s*(-K**2*(r*r+s*s)/4).exp()*a
    print('raw dual upper bound in millionths',-((-p).floor(10**6)))
    assert 10**6*p.hi < -384*BASE
    fields=[(t,ZERO,v)for t,b,v in core.load()[0]]
    ch=core.channels(fields)
    c=[ZERO]*3
    d=ZERO
    sigma=(rat(3,2)/PI).sqrt()*K
    E={x:[u*(-K**2*x*x/12).exp() for u in core.hermites(x,K)]for x in U}
    for t in (0,1):
        X=support(t)
        V=core.correction(K,t,ch)
        Z=[[sigma*(1+int(t==1))*sum(A[x,y]*E[x][i]*E[y][j] for x in X for y in X)
             for j in range(10)] for i in range(10)]
        for I in ((2,4),(5,7,8),(7,8,9),(5,9)):
            n=len(I)
            positive([[Z[i][j].approx(M)-2*n*(i==j) for i in I] for j in I])
        d+=sum(V[i][j]*Z[i][j] for i in range(10)for j in range(10))
        for r,(order,_,w) in enumerate(fields):
            c[r]-=2*sum(z*rotation(2,order,j,a)*Z[a][a]for (j,a),z in w.items())/3
    print('allowed mixed blocks passed')
    field=d+sum(z*z for z in c)+rat(1,10**12)
    print('field dual upper bound in millionths',-((-field).floor(10**6)))
    assert 10**6*field.hi < -40*BASE
    return A

def lower_matrix(t,A):
    X=support(t)
    val=[[A[x,y].approx(M)-2*len(X)*(x==y)for y in X]for x in X]
    return X,val

if __name__=='__main__':
    A=setup()
    from asymptote import high
    from finite import finite
    for t in (0,1):
        X,B=lower_matrix(t,A)
        high(X,B)
        finite(X,B)
    print('PASS. Scalar oscillator reductions with four mixed blocks, all orders, fail at kappa=23/25.')
