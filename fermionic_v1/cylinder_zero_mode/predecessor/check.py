"""Small exact checks for DERIVATION.md and OBSTRUCTION.md. Standard library only.
The proofs use the full center rows. No Gram truncation or spectral estimates by sampling.
"""
from fractions import Fraction as F
from itertools import combinations
if not __debug__:
    raise SystemExit("Enable assertions.")

def exp_lower(x, degree=20):
    assert x > 0
    term = total = F(1)
    for i in range(1, degree+1):
        term *= x/i
        total += term
    return total

# 3.14 < pi < 22/7. Poisson estimate in the inherited Sec. 8.
k0, k1 = F(7,10), F(19,20)
y = F(109,10)
assert (F(314,100)/k1)**2 > y
e = exp_lower(y/2)
assert 2*y/e/(1-4/e**3) < F(1,10)
assert F(82,100)**2 > F(2,3)
assert 2*F(82,100)*k1**3 / F(9,10) < F(4,3)**2
assert k0**2/4 > F(3,25)
ratio = F(8,7)**3 / exp_lower(F(9,5))
assert 0 < ratio < 1
assert F(8,3)*7**3 / exp_lower(F(147,25)) / (1-ratio) < 4
assert (F(71,10)-F(4,49))**2 > 4*12
assert (140-4)**2 > 4*2*sum(j**4 for j in range(1,7))
B, nu = 1024, 80
assert F(71,10)*140 < B and 2*36+4 <= nu
print("Pair-scale, Gaussian and marked second-moment bounds pass.")

# Worst case R=32 after division by R. All remaining R dependence decreases.
R = F(32)
assert F(4*B+4*nu,256**2) < F(7,100)
assert F(4*nu,256**2) < F(1,200)
assert (F(1,800)+1/(200*R))/(F(1,2)-F(7,100)) < F(1,256)
assert 1/R + 16*F(22,7) < 52
assert F(nu,2*B) == F(5,128)
gate = 208*((2+F(5,128))/256+F(5,128)/R)
assert gate < 2
assert F(10347,10**6)/F(11,10) > 1/R**2
print("First-crossing capture ceiling", gate, "< 2.")

# Signed Slater coefficients freshly computed by removing in occupation order.
# Units are the common sqrt(2) * orbital prefactor, with L and Gaussian
# stripped. These checks concern algebraic signs and exponents only.
def contact(state, s):
    terms = []
    for i,j in combinations(state,2):
        if i+j != s:
            continue
        after = [k for k in state if k != i]
        sign = (-1)**(state.index(i)+after.index(j))
        terms.append((sign*(i-j), (i-j)**2, tuple(k for k in after if k != j)))
    return terms

for j in (-3,1,2):
    st = tuple(sorted((0,j)))
    sign = (-1)**(j<0)
    assert contact(st,j)==[(-sign*j, j*j, ())]
for j in (1,2,4,16):
    # c_0^* | -j,j > = -| -j,0,j > .
    for s in (-j,j):
        assert contact((-j,0,j),s)==[(-j,j*j,(-s,))]
for r,s in [(-2,1),(-1,1),(0,2),(1,2),(4,16)]:
    st=tuple(sorted((-s,-r,r+s)))
    if len(set(st)) < 3:
        assert (s+2*r)*(2*s+r)==0
        continue
    a,ea,ra = contact(st,r)[0]
    b,eb,rb = contact(st,s)[0]
    assert (ra,rb)==((-r,),(-s,))
    assert a*b == -(s+2*r)*(2*s+r)
    assert ea+eb==(s+2*r)**2+(2*s+r)**2
    terms=[(q,contact(st,q)[0]) for q in (-k for k in st)]
    assert sum(h for q,(h,t,w) in terms)==0
    assert len(set(3*q*q+t for q,(h,t,w) in terms))==1
print("Two- and three-particle CAR signs, full off-diagonal overlaps and moment samples pass.")

# Analytic lower bound (E). No floating inversion of the near-singular Gram.
assert F(11,9)*20**2 < exp_lower(3*k0**2*9/4)**2
assert (F(19,20)**2 * F(9,11)/2) > F(3,5)**2
assert F(3,5)*exp_lower(F(45,4)*k0**2*4**2,150) > 10**38
print("Band amplification exceeds 10^38 already at m=4, uniformly in the interval.")
# Uniform additive error from the separate two-pair parents, m>=1.
assert exp_lower(15*k0**2)>4
assert (F(19,20)*4)**2 * F(79,100)*k0**3 / F(11,10)>1
assert F(79,100)**2 < 2/F(22,7)
print("Uniform additive-error prefactor is at least one.")
