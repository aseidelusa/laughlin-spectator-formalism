"""Exact dual for the discrete diagonal-plus-star comparison with full spectator energy."""
from fractions import Fraction as F
from itertools import combinations
from math import gcd
from pathlib import Path
import json,sys
if not __debug__:raise SystemExit('Run with assertions enabled.')
L=14
XMAX=F(1,2)
LAM=(F(1063,1000),F(1569,1000))

def prod(z):
    y=1
    for h in z:y*=h
    return y

def pd(M):
    den=1
    for row in M:
        for v in row:den=den*v.denominator//gcd(den,v.denominator)
    A=[[int(z*den) for z in row] for row in M];last=1
    for k in range(len(A)):
        piv=A[k][k]
        if piv<=0:return False
        for i in range(k+1,len(A)):
            for j in range(i,len(A)):
                A[i][j],r=divmod(piv*A[i][j]-A[k][i]*A[k][j],last)
                assert not r
        last=piv
    return True

def coefficients(T,values,den,beta):
    I=[i for i in range(-L,L+1) if i%3==-T%3]; piv=(-3,0,6) if T==0 else (-1,2,-4)
    free=[i for i in I if i not in piv];assert len(free)==len(values)
    f={i:F(v,den) for i,v in zip(free,values)}
    def m(i):return (i*i+3*(2-i%2)**2)//12
    for a in piv:
        j,k=[z for z in piv if z!=a];c=F(0)
        for i in free:
            val=-F((2-i%2)*(i-j)*(i-k)*(i+j+k),(2-a%2)*(a-j)*(a-k)*(a+j+k))
            c+=val*XMAX**(m(i)-m(a))*f[i]*beta**(i%2-a%2)
        f[a]=c
    # The three exact constraints in the extraction with weights beta on even pairs.
    for k in (0,1,3):
        assert not sum(i**k*(2-i%2)*XMAX**m(i)*t/beta**(1-i%2) for i,t in f.items())
    return f

def trimer_rank(T):
    J=[i for i in range(-L,L+1) if abs(3*i-T)<=L];A=[]
    for a,b,c in combinations(J,3):
        if a+b+c!=T:continue
        q=[F(0)]*len(J)
        for j,h in ((a,c-b),(b,a-c),(c,b-a)):q[J.index(j)]=h
        A.append(q)
    rank=0
    for j in range(len(J)):
        piv=next((i for i in range(rank,len(A)) if A[i][j]),None)
        if piv is None:continue
        A[piv],A[rank]=A[rank],A[piv];p=A[rank][j]
        for i in range(rank+1,len(A)):
            t=F(A[i][j],p);A[i]=[a-t*b for a,b in zip(A[i],A[rank])]
        rank+=1
    assert rank==len(J)-3
    return rank

def check(data,show=True):
    beta=F(data['alpha']);den=data['denominator'];assert data['L']==L and F(data['x'])==XMAX
    gamma=[[F(0) for c in range(2*L+1)] for a in range(2*L+1)]
    mass=[F(0)]*(L+1);poly=[F(0)]*3
    for T,values in data['vectors']:
        f=coefficients(T,values,den,beta)
        for i,fi in f.items():
            mass[abs(i)]+=fi*fi
            for j,fj in f.items():
                a,c=(2*i+j)//3,(i+2*j)//3
                for s in (-1,1):gamma[s*a+L][s*c+L]+=fi*fj/2
                if not a*c:continue
                r,s=2-i%2,2-j%2
                n=(a*a+c*c-r*r-s*s)//4
                k=2-i%2-j%2
                poly[k]-=F(a*c,r*s)*XMAX**n*fi*fj/beta**k
    configs=[(p,I,F(t,den)) for p,I,t in data['fock'] if t]
    for p,I,w in configs:
        assert w>=0 and len(set(I))==len(I) and all(i%2==p for i in I)
        for i in I:mass[abs(i)]-=w
    # Rounding repair: fill each missing occupation with a one-site test. A vacant
    # test of each parity supplies a strict buffer in the bounded star Gram.
    for m,val in enumerate(mass):
        if val>0:configs.append((m%2,[m],val))
    for p in (0,1):configs.append((p,[],F(1,10000)))
    weight=[F(0),F(0)]
    for p,I,w in configs:
        weight[p]+=w
        poly[2*(1-p)]+=w*LAM[p]/beta**(2*(1-p))
        for i,j in combinations(I,2):
            d=abs(i-j)//2;r=2-d%2;k=2-p-d%2
            poly[k]+=w*F(d*d,r*r)*XMAX**((d*d-r*r)//2)/beta**(2*(1-p))
    # The reflected moment density and the star price have two parity-under-
    # reflection blocks. No square root is needed in this basis.
    Z=[[ (weight[a%2] if a==c else 0)-gamma[a+L][c+L] for c in range(-L,L+1)] for a in range(-L,L+1)]
    for s in (-1,1):
        cols=[ {i:1,-i:s} if i else {0:1} for i in range(int(s<0),L+1)]
        M=[[sum(u*v*Z[i+L][j+L] for i,u in A.items() for j,v in B.items()) for B in cols] for A in cols]
        assert pd(M),('star failure',beta,s)
    if show:print('reference parity scale',str(beta),'quadratic deficit coefficient bounds in 1e-6 units',*[int(-(-u*10**6//1)) for u in poly])
    return poly

def normalization():
    for p in (0,1):
        def shell(h):return F((1+(1+p)*h)**2)*XMAX**(2*h*(h+2-p))
        # For h>=2 the ratio is at most 4 x^(2*(2h+3-p)) <= 1/1000.
        assert sum(shell(h) for h in range(2))+shell(2)/(1-F(1,1000))<LAM[p]

if __name__=='__main__':
    normalization()
    print('physical incidence ranks:',trimer_rank(0),trimer_rank(1))
    cert=json.loads(Path(__file__).with_name('obstruction.json').read_text())
    ends=[F(0),F(4,5),F(23,20),F(3,2),F(2),F(7,2),None]
    assert len(cert)+1==len(ends)
    for data,lo,hi in zip(cert,ends,ends[1:]):
        q=check(data)
        def val(t): return q[0]+q[1]*t+q[2]*t*t
        assert val(lo)<0
        if hi is not None: assert q[2]>=0 and val(hi)<0
        else: assert q[2]<0 and q[1]+2*lo*q[2]<0
    print('PASS: no separated trimer-star and diagonal-contact estimate at x=1/2 for any positive parity scaling.')
