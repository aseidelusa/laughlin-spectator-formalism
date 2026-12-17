"""Finite exact spot check of the flow, not a proof of its uniform bounds.
No dependencies. Coefficients are evaluated at t=1/2 as rational numbers.
The signs use the increasing Slater convention. The test computes the
commutator directly, independently of its normal ordered formula.
"""
from fractions import Fraction as F
from itertools import combinations
from functools import lru_cache
from collections import defaultdict
from math import comb

if not __debug__:
    raise SystemExit("Run without -O")
t = F(1, 2)
box = tuple(range(-4, 6))

def act(k, operations):
    # applications in time order, -1 for remove, +1 for insert
    items = list(k)
    sign = 1
    for action, x in operations:
        idx = sum(v < x for v in items)
        sign *= (-1)**idx
        if action == -1:
            if x not in items:
                return 0, ()
            items.pop(idx)
        else:
            if x in items:
                return 0, ()
            items.insert(idx, x)
    return sign, tuple(items)

@lru_cache(None)
def C(k, derivative=False):
    out = {}
    for x, y in combinations(k, 2):
        s, r = x+y, y-x
        h = 2-s%2
        d = (r*r-h*h)//4
        sg, rest = act(k, ((-1,x),(-1,y)))
        out[s,rest] = sg*F(r,h)*t**d*(d/t if derivative else 1)
    return out

@lru_cache(None)
def X(k):
    out = defaultdict(F)
    for x, y in combinations(k, 2):
        for l in range(1,(y-x+1)//2):
            sg, rest = act(k, ((-1,x),(-1,y),(1,y-l),(1,x+l)))
            if sg:
                out[rest] -= sg*6*l*t**(l*(y-x-l)-1)
    return out

def residual(k):
    out = defaultdict(F,C(k,True))
    for a,x in X(k).items():
        for key,c in C(a).items():
            out[key] += c*x
    for (s,a),c in C(k).items():
        for b,x in X(a).items():
            out[s,b] -= x*c
    return {key:v for key,v in out.items() if v}

def bad(k):
    return any(y-x < 3 for x,y in zip(k,k[1:]))

# Per total sum, choose one shortest-pair pivot for each bad triple.
# Compute Z on each marked input (sum r, single spectator k).
Z = {}
badtriples = [k for k in combinations(box,3) if bad(k)]
for a in sorted(badtriples,key=lambda k:sum(x*x for x in k)):
    x,y = next((i,j) for i,j in zip(a,a[1:]) if j-i < 3)
    key = (x+y,(sum(a)-x-y,))
    co = C(a)[key]
    assert abs(co)==1 and key not in Z
    vals = defaultdict(F,residual(a))
    for src,c in C(a).items():
        if src==key or src not in Z:
            continue
        assert abs(c) != 1 or not c
        for dst,z in Z[src].items():
            vals[dst] -= c*z
    Z[key] = {d:v/co for d,v in vals.items() if v}
assert len(Z)==comb(len(box),3)-comb(len(box)-4,3)
print('Box',box[0],box[-1],'t =', t)
print(len(Z),'pivots,',sum(map(len,Z.values())),'nonzero marked coefficients')

def lift(k):
    out = defaultdict(F)
    for (r,rest),c in C(k).items():
        for i in rest:
            for (s,(j,)),z in Z.get((r,(i,)),{}).items():
                assert r+i==s+j
                sg, b = act(rest,((-1,i),(1,j)))
                if sg:
                    out[s,b] += c*z*sg
    return {key:v for key,v in out.items() if v}

for n in (2,3,4,5):
    tested = 0
    for k in combinations(box,n):
        assert residual(k)==lift(k), k
        tested += 1
    print('C prime + C X - X C equals Z C on all',tested,'columns for N =',n)

# Independently solve W' = X W on all allowed classical columns at t=1/2.
# A squeeze loses l(R-l) in half the sum of orbital squares. Every path
# to the same output has the same total power, so the integral multiplies
# the incoming right-hand side by t/(accumulated degree).
def moment(k):
    return sum(i*i for i in k)

for n in (2,3,4):
    states = sorted(combinations(box,n),key=moment,reverse=True)
    roots = [a for a in states if not bad(a)]
    assert len(roots)==comb(len(box)-2*(n-1),n)
    for root in roots:
        f = defaultdict(F,{root:F(1)})
        contacts = defaultdict(F)
        for a in states:
            if not f.get(a):
                continue
            for dst,x in X(a).items():
                d2 = moment(root)-moment(dst)
                assert d2>0 and d2%2==0
                f[dst] += 2*t*f[a]*x/d2
            for dst,c in C(a).items():
                contacts[dst] += c*f[a]
        assert f[root]==1 and not any(contacts.values())
    print('Evolved',len(roots),'admissible patterns for N =',n,'with zero pair residuals')
