"""Exact two-column tests for the high Hermite orders."""
from math import factorial, comb
from fractions import Fraction as Q
NORM=10**12
H=Q(23,25)**2/6
D=H**3/36
EPS=Q(11,1000)
ALPHA=Q(35,10000)
CUTOFF=1080

def times(p,s):return [x*s for x in p]
def add(p,q):return [x+y for x,y in zip(p+[0]*max(0,len(q)-len(p)),q+[0]*max(0,len(p)-len(q)))]
def mul(p,q):
    y=[0]*(len(p)+len(q)-1)
    for i,a in enumerate(p):
        for j,b in enumerate(q):y[i+j]+=a*b
    return y
def dot(f,B,g):
    out=[0];n=len(f)
    for i in range(n):
        r=[0]
        for j in range(n):r=add(r,times(g[j],B[i][j]))
        out=add(out,mul(r,f[i]))
    return out
def norm(f):
    y=[0]
    for p in f:y=add(y,mul(p,p))
    return y
def cheb(n,sin):
    if n<0:return times(cheb(-n,sin),-1 if sin else 1)
    a,b=([0],[1])if sin else ([1],[0,1])
    for _ in range(n):a,b=b,add([0]+times(b,2),times(a,-1))
    return a

def prove(p):
    # power basis on [-1,1] to Bernstein coefficients times d!
    d=len(p)-1
    r=[2**i*sum(comb(j,i)*p[j]*(-1)**(j-i)for j in range(i,d+1)) for i in range(d+1)]
    b=[sum(comb(j,i)*factorial(i)*factorial(d-i)*r[i]for i in range(j+1)) for j in range(d+1)]
    def split(b,depth):
        if min(b)>0:return 1
        assert depth<22 and b[0]>0 and b[-1]>0,(depth,b[0],b[-1])
        L=[];R=[]
        while b:
            z=2**(len(b)-1)
            L.append(z*b[0]);R.append(z*b[-1])
            b=[x+y for x,y in zip(b,b[1:])]
        return split(L,depth+1)+split(R[::-1],depth+1)
    return split(b,0)

def high(X,B):
    # Verify error terms with rational inequalities. z^2 = H x^2.
    d=[]
    for x in X:
        if not x:d.append(0);continue
        h=H*x*x
        assert h**3<570**2
        # exp(570/(3*1080)) < 1.20
        a=abs(h/4-h**3/72); b=abs(6*(1/(4*h)-h/15+h**3/1296))
        err=abs(h/4-h**3/72)+Q(6*120,100)*(Q(19,48)+11*h**2/720+h**4/15552)*(9)/1080
        if a>=b:err+=b*b/(2*a)
        else:err+=b
        d.append(err/CUTOFF**2)
    assert sum(Q(570,3*CUTOFF)**i/factorial(i)for i in range(8))+Q(570,3*CUTOFF)**8*2/factorial(8)<Q(120,100)
    p=sum((Q(z,NORM)*e)**2 for r in B for z,e in zip(r,d))
    assert max(d)<Q(1,100)
    assert 9*p<EPS**2
    # factor 2 sqrt(2) + d < 3
    step=3 if 0 in X else 1
    for par in [0,1]:
        f=[cheb(x//step,par)for x in X]
        g=[times(cheb(x//step,1-par),x**3)for x in X]
        # Matrix certificate divided by sine powers.
        aa=add(dot(f,B,f),times(norm(f),-(EPS+ALPHA)*NORM))
        bb=add(dot(g,B,g),times(norm(g),-EPS*NORM))
        cc=dot(f,B,g)
        boost=times(norm(f),NORM*ALPHA*CUTOFF**2/D)
        det=add(mul(aa,bb),times(mul(cc,cc),-1))
        extra=mul(aa,boost)
        if par:extra=mul(extra,[1,0,-1])
        else:det=mul(det,[1,0,-1])
        det=add(det,extra)
        print('large-order polynomial pieces',par,prove(aa),prove(det))
