"""Outward rational intervals on a fixed decimal grid. No floating point."""
from fractions import Fraction as F
from math import factorial as fac, comb, isqrt
from functools import lru_cache

if not __debug__:
    raise SystemExit("Use Python without -O.")
BASE = 10**100


class Ball:
    __slots__ = ('lo', 'hi')
    def __init__(self, lo, hi):
        self.lo, self.hi = lo, hi

    def __add__(self, o):
        if type(o) is int:
            return Ball(self.lo+BASE*o, self.hi+BASE*o)
        return Ball(self.lo+o.lo, self.hi+o.hi)
    __radd__ = __add__

    def __neg__(self):
        return Ball(-self.hi, -self.lo)

    def __sub__(self, o):
        return self + (-o)

    def __rsub__(self, o):
        return o + (-self)

    def __mul__(self, o):
        if type(o) is int:
            return (Ball(o*self.lo,o*self.hi) if o>=0 else Ball(o*self.hi,o*self.lo))
        p,q,r,s = self.lo*o.lo,self.lo*o.hi,self.hi*o.lo,self.hi*o.hi
        return Ball(min(p,q,r,s)//BASE, -(-max(p,q,r,s)//BASE))
    __rmul__ = __mul__

    def inv(self):
        assert self.lo>0
        return Ball(BASE**2//self.hi, -(-BASE**2//self.lo))

    def __truediv__(self,o):
        if type(o) is int:
            assert o>0
            return Ball(self.lo//o, -(-self.hi//o))
        return self*o.inv()

    def __rtruediv__(self,o):
        return self.inv()*o

    def __pow__(self,n):
        assert n>=0
        if n==0:
            return ONE
        if n==1:
            return self
        z=self**(n//2)
        return z*z if n%2==0 else z*z*self

    def sqrt(self):
        assert self.lo>=0
        return Ball(isqrt(self.lo*BASE),isqrt(self.hi*BASE)+1)

    def exp(self):
        # Argument reduction to |u|<=1/4 and a geometric majorant.
        n=max(0, (4*max(abs(self.lo),abs(self.hi))//BASE).bit_length())
        u=self/2**n
        assert 4*max(abs(u.lo),abs(u.hi))<=BASE
        v=ONE
        for k in range(59,0,-1):
            v=1+v*u/k
        assert 2*BASE < 4**60*fac(60)
        v=Ball(v.lo-1,v.hi+1)
        for _ in range(n):
            v=v*v
        return v

    def floor(self,g):
        return self.lo*g//BASE

    def approx(self,g):
        x=self.floor(g)
        assert self.hi*g <= (x+2)*BASE
        return x


def rat(n,d=1):
    assert d>0
    return Ball(n*BASE//d,-(-n*BASE//d))


def atani(k):
    a=sum(F((-1)**i,(2*i+1)*k**(2*i+1)) for i in range(80))
    assert k**161>BASE
    v=rat(a.numerator,a.denominator)
    return Ball(v.lo,v.hi+1)


PI=16*atani(5)-4*atani(239)
ONE=rat(1)
ZERO=rat(0)


def sq(n,d=1):
    return rat(n,d).sqrt()


def choose(n,k):
    return comb(n,k) if 0<=k<=n else 0


@lru_cache(None)
def rotation(M,p,j,a):
    """Normalized oscillator rotation U_M(p,j;a)."""
    if a<0 or a>p+j:
        return ZERO
    k=sum((-1)**i*choose(p,i)*choose(j,a-i)*M**(a-i) for i in range(min(p,a)+1))
    n=comb(p+j,p)*M**max(0,p-a)
    d=comb(p+j,a)*(1+M)**(p+j)*M**max(0,a-p)
    return sq(n,d)*k


def outer(x,y):
    return [[a*b for b in y] for a in x]


def positive(A):
    """Fraction-free symmetric elimination, all integer pivots positive."""
    A=[list(row) for row in A]
    assert all(A[i][j]==A[j][i] for i in range(len(A)) for j in range(i))
    d=1
    for i,r in enumerate(A):
        p=r[i]
        if p<=0:
            raise ArithmeticError("nonpositive pivot at %s of %s" % (i+1,len(A)))
        for j in range(i+1,len(A)):
            for k in range(j,len(A)):
                v,rem=divmod(A[j][k]*p-r[j]*r[k],d)
                assert rem==0
                A[j][k]=v
        d=p
    return d
