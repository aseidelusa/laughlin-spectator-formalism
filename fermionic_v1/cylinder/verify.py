#!/usr/bin/env python3
"""Run all finite certificate checks for the full fermionic V1 cylinder gap.
Python 3.9+ standard library. Run with assertions enabled.
"""
import sys
from fractions import Fraction as F
from math import factorial as fact
from pathlib import Path
if not __debug__:
    raise SystemExit("Assertions must be enabled. Omit -O and -OO.")
sys.path.insert(0, str(Path(__file__).resolve().parent / "checks"))
import arith, read_data, quartet, frame, wide, middle, tail_bounds, narrow, short_checks


def constants():
    def exp_lb(x,n=30):
        return sum(x**j/fact(j) for j in range(n+1))
    pi=F(31415,10000)
    assert arith.PI.lo > pi*arith.BASE and arith.PI.hi < F(22,7)*arith.BASE
    K=F(95,100)
    assert exp_lb(K**2,6)>F(32,13)
    y=F(109,10)
    assert (pi/K)**2>y
    assert 2*y/exp_lb(y/2)/(1-4/exp_lb(3*y/2)) < F(1,10)
    x=F(13,32)
    assert 45*x**4<3
    assert 16*x**3<((1-4*x**6)*(1+9*x**4))**2
    assert (1+1/K**2)**3<16
    assert F(9,20)*F(2062,1000) < 1-F(7,100)
    # Holomorphic circle and the degree-60 cardinal interpolation
    c,r,h=F(825,1000),F(44,100),F(1,8)
    z=c+r
    assert c*c/2-r*r>F(1,7) and 1-2*(r/c)**2>F(2,5)
    assert (r/c)**2/(1-(r/c)**2)<F(5,7)**2
    assert F(3,2)*z*z/(pi*F(35,36))<16
    # Maximum of (X+6)^3 exp(-(X^2-36)/84) for X>=6
    # occurs at X(X+6)=126, hence X<9.
    assert 9*15>126 and 15**3<27*200
    a=(z*z-F(4,5))*100/24
    assert (1-a/1000)**1000*30>1
    assert (1+r/h)**2<21
    assert (30*601)**2*(21*5100*4*6**16+2*z**3*31**2+84)<10**30
    n=60
    assert 2**n*n**n<10**45*fact(n)
    assert r*r-h*h>F(421,1000)**2
    eps=10**30*r/(r-h)*F(fact(n),4)*(2*h/(n*F(421,1000)))**(n+1)
    assert eps<F(2,10**11)
    rounded=F(2*10**45+1,10**62)+F(1,10**12)
    assert rounded < F(11,10**13)
    assert 18*(eps+rounded)<F(1,10**6)
    assert F(263,10**6)-eps-rounded>F(26,100000)
    # Comparison with the repeated-pair weighted square
    assert (pi/F(7,10))**2>20
    assert 40/exp_lb(F(10))/(1-4/exp_lb(F(30)))<F(1,200)
    assert F(10347,10**6)/F(201,200)>F(102,10000)
    assert F(1,100)+F(25,10**5)/F(11,10)>F(102,10000)
    assert (1+F(10,7)**2)**3<64/F(22,7)*2
    print("PASS for constants, interpolation errors and gap comparison")


def main():
    constants()
    short_checks.thin_root()
    short_checks.smooth()
    fields,nodes=read_data.load()
    assert quartet.check(fields)==23
    print("PASS for all 23 quartet pivots")
    frame.main()
    wide.check()
    tail_bounds.check()
    narrow.finite()
    narrow.analytic_tail()
    bound=middle.band(fields,nodes,n=60,pieces=1)
    assert bound*10**6//middle.Q==263
    print("PASS for all 122 intermediate Bernstein matrices and both scalar budgets")
    print("All finite checks passed.")


if __name__=="__main__":
    main()
