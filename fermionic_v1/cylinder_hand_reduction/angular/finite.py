"""Check the low Hermite orders by scaled real recurrence in integer arithmetic."""
from fractions import Fraction as Q
from arith import rat
H=Q(23,25)**2/6
GRID=10**44
NORM=10**12

def finite(X,B,limit=295000):
    # Check after rescaling Hermite vectors by order-dependent constants.
    assert limit==295000 and 4*limit>=1080**2
    h=[H*x*x for x in X]
    a=[(2*y).numerator for y in h]; b=[(2*y).denominator for y in h]
    assert all(0<=z<=69 and (z==0 or z>Q(1,10))for z in h)
    assert all(abs(c)<NORM for row in B for c in row)
    assert len(X)<=15
    den=GRID**2*NORM
    lowest=den
    def check(v):
        assert max(map(abs,v))<=100*GRID
        return sum(x*sum(a*y for a,y in zip(row,v))for x,row in zip(v,B))
    E=[rat(-z.numerator,2*z.denominator).exp()for z in h]
    y=[Q(1)]*len(X);g=y[:]
    def entry(v,e):
        return (e*v.numerator/v.denominator).approx(GRID)
    for m in range(129):
        Y=[entry(v,e) for v,e in zip(y,E)]
        G=[entry(v,e) for v,e in zip(g,E)]
        if m:lowest=min(lowest,check(Y))
        if m>1:lowest=min(lowest,check([x*g for x,g in zip(X,G)]))
        y=[r-2*z*w for r,z,w in zip(y,h,g)]
        g=[(r+(2*m+2)*w)/(2*m+3)for r,w in zip(y,g)]
    for m in range(128,limit):
        Y=[r-s*w//t for r,s,w,t in zip(Y,a,G,b)]
        G=[(r+(2*m+2)*w)//(2*m+3)for r,w in zip(Y,G)]
        lowest=min(lowest,check(Y),check([x*g for x,g in zip(X,G)]))
    assert lowest>den//10**18
    print('Hermite signs through',2*limit+1,'minimum in 10^-18 units',lowest*10**18//den)
