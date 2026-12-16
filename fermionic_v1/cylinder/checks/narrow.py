"""Exact optional replay of the short two-hole estimate; Python standard library."""
from fractions import Fraction as F
from functools import lru_cache
from collections import defaultdict
from math import ceil
if not __debug__:raise SystemExit('Run with assertions enabled.')
b=F(13,32)
blocks=(('one',[5,-7,8,-10,11,-13,14],[43,158,200,71,34,160,230]),('even',[3,6,9,12],[1,1,1,1]),('odd',[9,12],[1,2]))
h={m:F(x,1000) for m,x in enumerate([586,482,272,451,312,30,10,3],7)}

def mix(*terms):
    out=defaultdict(F)
    for factor,k,p in terms:
        for n,c in p.items():out[n+k]+=factor*c
    return {n:c for n,c in out.items() if c}

def plus(*terms):return mix(*[(1,0,q) for q in terms])

def raw(X,Y):
    u,v=(2*X+Y)//3,(X+2*Y)//3
    if not u*v:return {}
    r,s=2-X%2,2-Y%2
    assert 3*u==2*X+Y and 3*v==X+2*Y
    assert (u*u+v*v-r*r-s*s)%4==0 and u*u+v*v>=r*r+s*s
    return {(u*u+v*v-r*r-s*s)//4:-F(u*v,r*s)}

def col(typ,X):
    r=2-X%2;z=[(X,1,0)]
    if typ=='one':
        L=(-1,2,-4)
        for p in L:
            j,k=[i for i in L if i!=p]
            coef=-F(r*(X-j)*(X-k)*(X+j+k),(2-p%2)*(p-j)*(p-k)*(p+j+k))
            n=(X*X+3*r*r-p*p-3*(2-p%2)**2)//12
            z.append((p,coef,n))
    else:
        j=X//3;m=(X*X+3*r*r-12)//12
        z.extend([(3,F(r*(j**3-4*j),3),m),(6,-F(r*(j**3-j),12),m-3)])
    return z

@lru_cache(None)
def entry(typ,X,Y):
    if typ=='even':
        r,s=2-X%2,2-Y%2
        return mix((1,0,raw(X,Y)),(1,0,raw(X,-Y)),(-r,(X*X+3*r*r-12)//12,raw(0,Y)),(-s,(Y*Y+3*s*s-12)//12,raw(0,X)))
    terms=[]
    for i,c,n in col(typ,X):
        for j,d,m in col(typ,Y):
            terms.append((c*d,n+m,raw(i,j)))
            if typ=='odd':terms.append((-c*d,n+m,raw(i,-j)))
    return mix(*terms)


def prefix(p):
    t=F(0)
    for k in sorted(p):
        t+=p[k]*b**k
        if k==min(p):base=abs(t);low=t
        low=min(t,low)
    return low/base

def finite():
    # Off-diagonal absolute values by signs of partial sums at b.
    for typ,ix,w in blocks:
        signs=[];slopes=[];bounds=[]
        for i,X in enumerate(ix):
            q=mix((-1,0,entry(typ,X,X)))
            for j,Y in enumerate(ix):
                if i==j:continue
                p=entry(typ,X,Y)
                assert p and min(p)>=0
                sign=1 if p[min(p)]>0 else -1
                y=mix((sign,0,p))
                lo=prefix(y)
                if i<j:signs.append(sign*int(1000*max(lo,0)))
                if lo<=0:
                    y={n:abs(c) for n,c in p.items()}
                q=mix((1,0,q),(F(w[j],w[i]),0,y))
            deriv={n:(n-1)*c for n,c in q.items() if n!=1}
            lo=prefix(deriv)
            slopes.append(int(1000*max(lo,0)))
            if lo>0:
                top=sum(c*b**k for k,c in q.items())
            else:
                assert typ=='even' and X==9 and min(q)>=1
                top=sum(c*b**k for k,c in q.items() if c>0)
            assert top<=h.get(abs(X),0)
            bounds.append(ceil(10000*top))
        print(typ, 'signed partial sums:',*signs)
        print('slope bounds:',*slopes)
        print('diagonal ceilings in ten-thousandths:',*bounds)

def analytic_tail():
    def u(m):
        r=2-m%2
        return F(m,r)*b**((m*m-r*r)//4)
    rest=2*u(8)/(1-2*b**9)+2*u(9)/(1-2*b**10)
    S=2*sum(u(j) for j in range(1,8))+rest
    assert S<F(531,100) and max(u(m) for m in range(1,10))==1
    for p in [0,1]:
        loss=2*S*rest+2*sum(u(i)*u(j) for i in range(1,8) for j in range(1,8)
                             if j%2==p and max(2*i+j,2*j+i)>14)
        assert loss-2*S*rest < F((383,450)[p],10**5)
        assert loss<F(5,1000)
    assert 2*(b*b/27+b/108+F(1,108))<F(1,25)
    assert 2*(b**3/81+b**3/108+F(1,324))<F(1,25)
    err=125*b**18+20*b**15+2*F(22**3,25)*b**20/(1-F(23,22)**3*b)
    assert err<F(63,10**6) and 2*S*err+err**2<F(67,100000)
    eta=F(2,3)
    for d in (1,2):
        rho=(1+F(2,d))*b**(1+d)+(1+F(4,d))*b**(2*(2+d))/(1-2*b**(5+d))
        assert rho<F(52,100) and max(h[m] for m in (9,10,11,12))<eta*(1-rho*rho)
    for p,c in ((0,max(h[8],h[10]+h[12])+h[14]),(1,max(h[7],h[9]+h[11])+h[13])):
        L=4*b**6 if p==0 else 9*b**4
        assert (6-2*p)*L<2*c
        assert 1+L-2*c-F(5,1000)-F(67,100000)>F(1,24)
    assert 1/(1-4*b**6)<F(5,4)
    assert 1+9*b**4+25*b**12/(1-9*b**4)<F(5,4)
    print("PASS for 0 < x <= 13/32. H'^2 >= H'/24 + D'/3, projector gap >= 1/30.")

if __name__=='__main__':
    finite()
    analytic_tail()
