"""Exact trimer and pair checks for the three rounded cylinder fields."""
from fractions import Fraction as F
from math import comb, factorial as fac, isqrt, prod
from pathlib import Path
import json

if not __debug__:
    raise SystemExit("Assertions must be enabled.")

# Use positive rational Taylor sums throughout.
GRID = 1<<160
DEN = 10**6
CHANNELS = (2,4,5,6,7,8,9,10)
Cs = len(CHANNELS)
ROOTS=(0,2,4,5,7,8,13,14,22,23)


def choose(i,j):
    return comb(i,j) if 0<=j<=i else 0


def sqrt_floor(x):
    return F(isqrt(x.numerator*GRID**2//x.denominator),GRID)


def read_fields():
    data=json.loads(Path(__file__).with_name("data.json").read_text())
    fields=[]
    for t,cols in zip((0,2),data["q"]):
        indices=[(j,a) for j in range(2-t,(16-t)//2+1)
                 for a in CHANNELS if a<=t+j]
        for col in cols:
            assert len(col)==1+len(indices)
            fields.append((t,F(col[0],DEN),dict(zip(indices,[F(w,DEN) for w in col[1:]]))))
    assert tuple(t for t,_,_ in fields)==(0,2,2)
    return fields


def star():
    return [sum((-1)**(j-i)*comb(j,i)*F(-4)*prod(F(i-r,1-r) for r in ROOTS)
                for i in range(j+1)) for j in range(len(ROOTS)+1)]


def residual(fields,g):
    e=[F(4,3)*sum(g[j]*choose(j,a)*2**a/3**j for j in range(a,len(g)))
       for a in CHANNELS]
    for t,b,v in fields:
        for (j,a),w in v.items():
            K=sum((-1)**l*choose(t,l)*choose(j,a-l)*2**(a-l)
                  for l in range(min(t,a)+1))
            sq=F(comb(t+j,t),comb(t+j,a))*F(2)**(t-a)*F(K**2,3**(t+j))
            sign=(K>0)-(K<0)
            # The full +/-1 GRID unit covers either sign of the cross coefficient.
            Uhat=sign*sqrt_floor(sq)
            e[CHANNELS.index(a)]-=F(2,3)*(w*w+2*b*w*Uhat+abs(2*b*w)/GRID)
    return e


def exp_bounds(x):
    assert 0 <= x < 100
    n = 160
    term = total = F(1)
    for j in range(1, n+1):
        term *= x/j
        total += term
    return total, total + term * x/(n+1)/(1-x/(n+2))


def sqrt_up(x):
    den = 10**12
    n = isqrt(x.numerator*den**2//x.denominator)
    return F(n+1,den)


def ceil_milli(x):
    return F(-(-1000*x//1),1000)


def monic_laguerre(j,x):
    a,b=F(1),x-1
    for i in range(1,j):
        a,b=b,(x-2*i-1)*b-i*i*a
    return b


def check():
    x,q=F(161,4), F(8,13)
    assert 2*F('3.1415')**2>F('.70')**2*x
    data=[(t,F(b0,10000),v) for (t,b,v),b0 in zip(read_fields(),[7870,5296,0])]
    s=residual(data,star())
    s=[F(z*10**6//1,10**6) for z in s]
    y=x/3
    assert x>=8*(q+1/q)**2
    assert (1-F(1,3))**2*x >= 32*q*q # logarithmic slope in x at least 1/6
    H=monic_laguerre(8,x)/fac(8)/exp_bounds(x/2)[0]
    Hup=F(-(-10**5*H//1),10**5)
    f=[ceil_milli(q**(8-j)*sqrt_up(F(fac(8),fac(j)*8**(8-j)))) for j in range(8)]+[F(1)]
    h=[]
    lower=[]
    for c in range(8):
        psi=c*(c-9)//2+5
        a=y/4-psi/y
        em,ep=exp_bounds(a)
        h.append(ceil_milli(sqrt_up(y**c/fac(c))/em))
        lower.append(y**c/fac(c)/ep**2)
    assert y**2-9*y-40>0
    assert all(lower[c]*lower[d]>1 for c in range(8) for d in range(8) if c+d>=10)
    assert [int(z*10**6) for z in s]==[1157474,513490,1739,9786,1625,1547,54,9239]
    assert [int(z*1000) for z in f]==[2,5,16,40,92,189,355,616,1000]
    assert [int(z*1000) for z in h]==[51,138,286,521,885,1449,2334,3751]
    assert Hup==F(4060,100000)
    t_price=[]
    for t,b,v in data:
        column=dict.fromkeys(CHANNELS,F(0))
        for (j,a),vj in v.items():
            column[a]+=f[j]*abs(vj)*h[t+j-a]
        t_price.append(F(4,3)*Hup*sum(column[a]**2/m for a,m in zip(CHANNELS,s)))
    trimer=sum(t_price)/(1-1/exp_bounds(x/2)[0])
    assert trimer<1
    print('x0', x, 'q',q, 'b in millionths',[int(b*10**6) for t,b,v in data])
    print('planar slacks in millionths',[int(a*10**6) for a in s])
    print('f,h in thousandths',[int(a*1000) for a in f],[int(a*1000) for a in h])
    print('H88 in hundred-thousandths',int(Hup*10**5))
    print('rounded per-field prices in thousandths', [int(ceil_milli(r)*1000) for r in t_price])
    assert [int(ceil_milli(r)*1000) for r in t_price]==[614,213,32]
    assert F(859,1000)/(1-1/exp_bounds(x/2)[0])<1
    print('relative alias price in thousandths <=',int(1000*ceil_milli(trimer)))
    g=star()
    assert all((-1)**i*v>=0 for i,v in enumerate(g))
    # Both terms have nonnegative sign before their subtraction.
    # Their upper envelopes decay at logarithmic rate >=1/5.
    assert F(1,4)-1/(x-2)>=F(1,5)
    assert F(3,4)-11/x>=F(1,5)
    A=2*(x/2-1)/exp_bounds(x/4)[0]
    B=4/exp_bounds(3*x/4)[0]*sum(abs(v)*x**i/fac(i) for i,v in enumerate(g))
    assert B<F(1311,10**6)<F(1631,10**6)<2*(x/2-1)/exp_bounds(x/4)[1]
    price=max(A,B)/(1-1/exp_bounds(3*x/5)[0])
    intercept=1-2-2*sum(g)-sum(b*b for t,b,v in data)
    print('pair loss in millionths <',-(-10**6*price//1),'remaining in millionths >',(intercept-price)*10**6//1)
    assert price<F(1632,1000000)
    assert intercept==F(56654850619,4729725000000)
    assert intercept-price > F('0.010347')
    print("PASS for trimer and pair margins on 0 < kappa <= .70.")

if __name__=="__main__":
    check()
