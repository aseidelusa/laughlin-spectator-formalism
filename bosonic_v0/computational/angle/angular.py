"""Independent exact scalar-angular and budget verification; Python >=3.9."""
from fractions import Fraction as F
from math import isqrt
from functools import lru_cache
from pathlib import Path
import json
import sys

here = Path(__file__).resolve().parent
sys.path[:0] = [str(here.parent/'record'), str(here)]
from record import read_record, heat

if not __debug__:
    raise RuntimeError('Run without -O. This verifier uses exact assertions.')

SCALE = 1 << 256
def ceil_div(a,b):
    return -((-a)//b)

class Ball:
    """Closed interval with integer endpoints in units 2^-256."""
    def __init__(self, lo, hi):
        self.lo, self.hi = lo,hi
        if lo > hi:
            raise ValueError("out-of-order interval bounds")
    def __add__(self,other):
        b=iv(other)
        return Ball(self.lo+b.lo,self.hi+b.hi)
    __radd__ = __add__
    def __neg__(self):
        return Ball(-self.hi,-self.lo)
    def __sub__(self,b):
        return self+(-iv(b))
    def __rsub__(self,a):
        return iv(a)+(-self)
    def __mul__(self,b):
        b=iv(b)
        terms=[x*y for x in (self.lo,self.hi) for y in (b.lo,b.hi)]
        return Ball(min(terms)//SCALE,ceil_div(max(terms),SCALE))
    __rmul__=__mul__
    def __truediv__(self,b):
        b=iv(b)
        if b.lo<=0:
            raise ValueError("need a strictly positive divisor")
        return self * Ball(SCALE**2//b.hi,ceil_div(SCALE**2,b.lo))
    def __rtruediv__(self,a):
        return iv(a)/self
    def sqrt(self):
        if self.lo<0:
            raise ValueError("square root of negative interval")
        hi=isqrt(self.hi*SCALE)
        return Ball(isqrt(self.lo*SCALE),hi+int(hi**2!=self.hi*SCALE))

def iv(f):
    if isinstance(f,Ball):
        return f
    f=F(f)*SCALE
    return Ball(f.numerator//f.denominator,ceil_div(f.numerator,f.denominator))

@lru_cache(None)
def exponential_data(y):
    assert 0<y<184
    t=[F(1)]
    for k in range(1,183):
        t.append(t[-1]*y/k)
    err=t[-1]*y/183/(1-y/184)
    return t,sum(t),err

@lru_cache(None)
def pm(q,y):
    t,s,e=exponential_data(F(y))
    return Ball(iv(t[q]/(s+e)).lo,iv(t[q]/s).hi)

@lru_cache(None)
def residues(y,d):
    t,s,e=exponential_data(F(y))
    return [Ball(iv(sum(t[r::d])/(s+e)).lo,iv((sum(t[r::d])+e)/s).hi)
            for r in range(d)]

def moment_arms(q,y,d,a,root):
    w=residues(y,d)
    for l in range(d):
        v, t= w[l], y*w[(l-1)%d]
        t2=y*y*w[(l-2)%d]+t
        yield (q+l)%d, v,(a*t-q*v)/root,(a*a*t2-2*a*q*t+q*q*v)/(root*root)

def prices(q,rec):
    g,g0=rec
    d,x=g['d'],F(g['x'])
    w=residues(x,d)
    root=iv(2*x).sqrt()
    S=iv(0)
    for r,v,t,t2 in moment_arms(q,x/3,d,2,root):
        i=(r-1)%d
        S+=g['W'][0][r]*v/w[r]+g['W'][1][i]*t2/w[i]+2*g['o'][r]*t/(w[r]*w[i]).sqrt()
    S=F(2,3)*pm(q,2*x/3)*S
    C=iv(0)
    for r,v,t,t2 in moment_arms(q,x,d,1,root):
        i=(r-1)%d
        C+=g['alpha'][0][r]*v+g['alpha'][1][i]*t2
        C+=g['theta'][0][r]*(v+2*t+t2)+g['theta'][1][r]*(v-2*t+t2)
    C=pm(q,x)*C
    d0,x0=g0['d'],F(g0['x'])
    w0=residues(x0,d0)
    wfree=residues(x0/3,d0)
    S0=F(2,3)*pm(q,2*x0/3)*sum(g0['W'][0][r]*wfree[(r-q)%d0]/w0[r] for r in range(d0))
    C0=pm(q,x0)*sum(g0['alpha'][0][r]*w0[(r-q)%d0] for r in range(d0))
    return S+g0['v']*S0,C+g0['v']*C0

def extrema_entry(q,x,places=18):
    """Readable outward enclosure, expressed as rational endpoints."""
    den=10**places
    return {'q':q,'lower':str(F(x.lo*den//SCALE,den)), 'upper':str(F(ceil_div(x.hi*den,SCALE),den))}

def demand_lower(x,y):
    assert F(x.lo,SCALE)>=y,(str(F(x.lo,SCALE)),str(y))

def tail(rec,Q,ce,kappa):
    g,g0=rec
    x,x0=F(g['x']),F(g0['x'])
    w=F(1,32)
    assert all(F(b.lo,SCALE)>=w for b in residues(x,g['d']))
    assert all(t>=0 for t in g0['W'][0]) # secondary singleton has no adverse part
    assert all(t>=0 for row in g['alpha']+g['theta'] for t in row)
    z=x/3
    D1=(sum(map(abs,g['W'][0])) + ((Q+2*z)**2+4*z)/(2*x)*sum(map(abs,g['W'][1]))
        +2*(Q+2*z)/iv(2*x).sqrt()*sum(map(abs,g['o'])))/w
    b1=(Q+x)/iv(2*x).sqrt()
    b2=((Q+x)**2+x)/(2*x)
    D2=sum(g['alpha'][0])+b2*sum(g['alpha'][1])+(1+2*b1+b2)*sum(map(sum,g['theta']))
    D=F(1,2**(Q-1))+F(2,3)*pm(Q,2*x/3)*D1
    E=pm(Q,x)*D2+g0['v']*pm(Q,x0)*max(g0['alpha'][0])
    s=min(s for s,t in heat())
    assert F(1,2)<=s and (2*x/3)*(Q+1)/Q**2<=s and x*(Q+1)/Q**2<=1 and x0/(Q+1)<=1
    hQ=sum(t*s**Q for s,t in heat())
    demand_lower(iv(hQ)-D,0)
    demand_lower(iv(ce)-E-kappa,0)
    return {'negative_majorant_at_Q':extrema_entry(Q,D,34),
            'pair_majorant_plus_heat_at_Q':extrema_entry(Q,E+kappa),
            'heat_at_Q':extrema_entry(Q,iv(hQ))}

def check():
    rec=read_record()
    jstar=F('0.155580618177')
    ce,co=F('1.000000004559'),F('1.006274862845')
    kappa=sum(t*3/(2*(2+s)) for s,t in heat())
    B=sum(group['v']*sum(group['h']) for group in rec)+sum(t*3/(2*(1-s)) for s,t in heat())
    delta=F(1,10**8)
    gamma=(1-B-delta)/(1+delta)
    assert gamma==F(93351712607753,340787203407872)
    assert gamma>F('0.2739296302') and ce<=1+delta
    singleton,pair=[],[]
    for q in range(89):
        S,C=prices(q,rec)
        K=2*F(-1,2)**q+int(q==1)
        h=sum(t*s**q for s,t in heat())
        low=K+S+h
        up=C+kappa
        demand_lower(low,-jstar if q==1 else 0)
        demand_lower((co if q%2 else ce)-up,0)
        singleton.append(low)
        pair.append(up)
    qmin=min((q for q in range(89) if q!=1),key=lambda q:singleton[q].lo)
    qeven=max(range(0,89,2), key=lambda q:pair[q].hi)
    qodd=max(range(1,89,2), key=lambda q:pair[q].hi)
    assert all(singleton[qmin].hi < singleton[q].lo for q in range(89) if q not in (qmin,1))
    assert all(pair[qeven].lo > pair[q].hi for q in range(0,89,2) if q!=qeven)
    assert all(pair[qodd].lo > pair[q].hi for q in range(1,89,2) if q!=qodd)
    return {'angular_modes_directly_checked':89,'dyadic_precision_bits':256,
            'singleton_min_outside_q1':extrema_entry(qmin,singleton[qmin]),
            'singleton_q1':extrema_entry(1,singleton[1]),'pair_peak_even':extrema_entry(qeven,pair[qeven]),
            'pair_peak_odd':extrema_entry(qodd,pair[qodd]),'tail':tail(rec,89,ce,kappa),
            'b0':str(sum(group['v']*sum(group['h']) for group in rec)),
            'heat_cost':str(sum(t*3/(2*(1-s)) for s,t in heat())),
            'kappa':str(kappa),'B':str(B),'delta':str(delta),'gamma':str(gamma),
            'strict_rounding_margin_vs_0.2739296302':str(gamma-F('0.2739296302'))}

if __name__=='__main__':
    print(json.dumps(check(),indent=2))
