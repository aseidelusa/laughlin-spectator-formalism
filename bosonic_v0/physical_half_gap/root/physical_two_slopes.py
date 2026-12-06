"""Cross two independent effective local comparisons. Python standard library."""
from fractions import Fraction as F
from pathlib import Path
from exact_physical import validated_record

base = Path(__file__).resolve().parents[1]/"gram_next"/"successor"
d = F(7854815069,14700000000)
def compare(stem):
    paths=[base/(stem+".out"),base/"portable"/(stem+".out")]
    z=validated_record(next(p for p in paths if p.exists()))
    assert z["physical"] and z["e1"]==z["odd"]==0 and z["elliptic"]
    r,t,eta,c,alpha,u=[F(z[k]) for k in ("r","t","eta","c","alpha","u")]
    assert (r,t)==(F(".91"),F(".86"))
    b=3*r/(2+r); b2=2*t/(1+t)
    assert F(1,2)<=b2<1 and 2*b2**2>=1
    one=(3*alpha/(2+r)/(1-b**2), 3*alpha/(2*(1-r)), alpha/(2*r))
    pair=(2*u/(1+t)*b2**2/((1-b2**2)*(1-b2**4)),
          u*((1+t)/(1-t)**2-1/((1+t)*(1-b2**2))),
          u*(3/(2*b2*(1-b2))-1/(2*b2**2))/(1+t))
    intercept,slope=1-c,1-eta
    for (cp,cf,sf),theta in zip((one,pair),(F(3,20),F(11,40))):
        a=cp/cf
        assert 0<theta<(1-a)/a
        p=cp*(1+theta); q=(1-a)*(1+1/theta)
        assert q*cf>=p
        intercept-=p
        slope-=q*sf+(q*cf-p)/d
    return intercept,slope

i0,s0=compare("eff14b"); i1,s1=compare("effHalf12a")
assert i0>i1 and s0<0<s1
v=(i0-i1)/(s1-s0)
assert v>0
h=i0+s0*v
assert h==i1+s1*v
assert h == F(9672673393811621593703786856741139517110727,
              18088151258379465809011639049600472000000000)
assert h > F(1, 2)
for label,x in (("zero-contact intercept 1",i0),("contact slope 1",s0),
                ("zero-contact intercept 2",i1),("contact slope 2",s1),
                ("intersection contact",v),("uniform floor",h)):
    print(label,x,float(x))

