"""Incompatibility of the odd-star shortcut with the five-point row test."""
from separation import *
from five import columns
def odd(c,kind):
    R,K,J=c['R'],c['K'],c['J']
    k,L,C,H,E,piv=data(K,R)
    r=sq(3)*m.CONST*k/2
    w=[rat(a,c['m']) for a in c['w']]
    assert min(z.lo for z in w)>0
    F0=A=ZERO
    h=[ZERO]*3
    phi={}
    for l,T in enumerate((0,0,1)):
        X=physical(R,T)
        V=columns(k,X,l)
        Y=[[rat(a,c['m']) for a in row] for row in c['B'][l]]
        assert len(Y)==len(V) and c['B'][l]==list(map(list,zip(*c['B'][l])))
        for i,row in enumerate(Y):
            assert row[i].lo>0
            for j,v in enumerate(row[:i]):
                assert (row[i]*Y[j][j]-v*v).lo>0
        Z=congruence([[col.get(x,ZERO)for col in V]for x in X],Y)
        for i,x in enumerate(X):
            for j,y in enumerate(X):
                z=Z[i][j]
                for u,v in ((x,y),(-x,-y)):phi[u,v]=phi.get((u,v),ZERO)+z/2
                A+=z*raw(K,(x+2*y)//3,(2*x+y)//3)
                for a,alpha in enumerate(m.ACTIVE):
                    F0+=r*z*E[x][a]*sum(C[T][alpha][beta]*ey for beta,ey in zip(m.ACTIVE,E[y]))
                    for q in range(3):h[q]+=r*z*H[q][a]*E[x][a]*E[y][a]
    assert max(max(a.hi,-a.lo)for a in phi.values())<=100*BASE
    def B(x,y):return phi.get((x,y),ZERO)
    def gamma(u,v):return B(2*v-u,2*u-v)
    for x in range(-R,R+1):
        assert (w[x%2]-B(x,x)).lo>=0
        for delta in ((),(4,),(2,4))[c['pay']]:
            assert (w[x%2]-B(x,x)-B(x+delta,x+delta)).lo>=0
    U=range(1,J+1)
    M=[[gamma(u,-v)-gamma(u,v)+(w[u%2] if u==v else ZERO)for v in U]for u in U]
    definite(M)
    if kind!='odd':
        def col(u):return [(0,1)]if not u else [(u,1),(-u,1)]
        I=range(J+1)
        M=[[-sum(a*b*gamma(i,j) for i,a in col(u) for j,b in col(v))for v in I]for u in I]
        for u in I:M[u][u]+=w[u%2]*len(col(u))
        definite(M)
    gap=-A-sum(u*l for u,l in zip(w,L))
    fee=F0+sum(t*t for t in h)/sum(w)+rat(100,10**12)
    if kind=='fixed':
        b=[z for t,z,v in m.load()[0]]
        fee=F0+2*sum(a*t for a,t in zip(b,h))-sum(a*a for a in b)*sum(w)+rat(100,10**12)
    if fee.hi>0:gap-=fee
    print(kind,R,J,c['pay'],'deficit in millionths',gap.floor(10**6),'field fee upper',-(-fee).floor(10**6))
    assert gap.lo>BASE//10000
if __name__=='__main__':
    for kind in ('odd','all6','all7','fixed'):odd(json.loads((root/(kind+'.json')).read_text()),kind)
