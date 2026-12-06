"""Rational arithmetic for the hard-core thermal refinement of frozen Gram witnesses.
Python 3 standard library; run in this directory or a successor package.
"""
from fractions import Fraction as F
from pathlib import Path
from exact_physical import validated_record

here = Path(__file__).resolve().parent
folder = here.parent/"gram_next"/"successor"
d0 = F(7854815069, 14700000000)

def refined(d, theta, fgoal, sgoal):
    data = validated_record(folder / "eff14b.out")
    r,t,c,eta,alpha,u,beta = [F(data[k]) for k in ("r","t","c","eta","alpha","u","beta")]
    b1,b2 = 3*r/(2+r), 2*t/(1+t)
    assert F(1,2)<=b2<1 and 0<b1<1
    cp = 3*alpha/(2+r)/(1-b1**2) + 2*u/(1+t)*b2**2/((1-b2**2)*(1-b2**4))
    cf = 3*alpha/(2*(1-r)) + u*((1+t)/(1-t)**2-1/((1+t)*(1-b2**2)))
    sf = alpha/(2*r) + F(3,4)*u*(1+t)/(t*(1-t))
    # A further positive saving is possible in sf. The values below use the
    # simpler estimate, which suffices for the displayed rational floors.
    assert 0<cp<cf and sf>0
    print("eff14b initial intercept and slope", float(1-c-cf), float(beta-eta-sf))
    a = cp/cf
    theta = F(theta)
    assert 0<theta<(1-a)/a
    p,q=(1+theta)*cp,(1-a)*(1+1/theta)
    assert q*cf>=p
    outfloor = 1-c-p
    outslope = beta-eta-q*sf-(q*cf-p)/d
    assert outfloor>F(fgoal) and outslope>F(sgoal)
    print("staircase intercept and slope",float(outfloor),float(outslope))
    return F(fgoal)

d1=refined(d0,".537",".53470960",".00000094")
refined(d1,".5365",".53470972",".00000039")
