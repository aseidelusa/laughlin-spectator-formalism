"""Scalar checks in the elementary thin proof and the two limiting regimes."""
from fractions import Fraction as F


def thin_root():
    b=F(3,20)
    z1=F(601,100)
    z0=F(401,100)
    assert 6/(1-2*b**4)<z1 and 4/(1-2*b**5)<z0
    assert z0*b<z1
    assert 4*z1+(2+z1*b**2)*(z1+z0*b)<F(382,10)
    # Reconstruct the two root matrices without inserting their signs.
    raw={}
    for a in (-2,-1,1,2):
        for c in (-2,-1,1,2):
            raw[2*a-c,2*c-a]=1 if a*c<0 else -1
    assert {p:q for p,q in raw.items() if p[0]%3==2}=={(-1,-1):-1,(2,2):-1,(-4,5):1,(5,-4):1}
    assert {p:q for p,q in raw.items() if p[0]%3==0}=={
        (-6,6):1,(6,-6):1,(-3,0):-1,(-3,3):1,(0,-3):-1,(0,3):-1,(3,-3):1,(3,0):-1}
    assert all(raw[-i,-j]==v for (i,j),v in raw.items())
    for P,free,root,target in [
        ((-1,2,-4),(5,-7),{(-4,5):1},{2:6,3:2,4:9}),
        ((-3,0,6),(3,-6,-9,9),{(-3,3):1,(0,3):-1,(6,-6):1},{3:6,6:19})]:
        mass={}
        for X in free:
            for i in P:
                j,k=[r for r in P if r!=i]
                c=F(-(2-X%2)*(X-j)*(X-k)*(X+j+k),(2-i%2)*(i-j)*(i-k)*(i+j+k))
                n=X*X-i*i+3*((2-X%2)**2-(2-i%2)**2)
                assert n%12==0
                if n==0:assert c==root.get((i,X),0)
                elif c:mass[n//12]=mass.get(n//12,0)+abs(c)
        assert mass==target
    assert 2*(b*b/27+b/108+F(1,108))<F(1,40)
    assert 2*(b**3/81+b**3/108+F(1,324))<F(1,40)
    assert F(15,14)**3*b<F(1,5)
    assert 9+F(14**3,40)*F(5,4)<95
    assert 2*F(18**3,40)*F(5,4)<365
    assert 6+19*b**3+365*b**6<7
    assert F(382,10)+2*b**2*(6+2*b+95*b*b)**2+49*b**4<42
    assert (1-F(42,100))*(1-F(9,10000))>F(1,2)
    print("PASS for the thin-limit root expansion and its analytic constants")


def smooth():
    b=F(13,32)
    a=F(3,20)
    assert (1-b*b)**200<F(1,10**5)
    assert (1-a*a)**200<F(1,80)
    assert F(1,100)+F(1,80)<F(1,30)
    assert F(1,100)+F(1,10**5)<F(102,10000)
    assert F(99,100)*(1-F(1,80))/a**2>43>42+9*a*a
    print("PASS for the analytic bound in the main text")
