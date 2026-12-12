"""Independent exact spot checks of spin extraction and the conditional heat formula.

The basis consists of ordinary (unnormalized) homogeneous spin monomials.
Projectors here are polynomials in the Casimir, so this check does not use
any coupled-vector coefficients to compute the reference spin projections.
"""
from collections import defaultdict
from fractions import Fraction as F
from itertools import combinations, combinations_with_replacement, permutations, product
from math import comb, factorial, prod
import sys


def casimir4(degrees, sites, state):
    """Apply 4 J^2 = 4 J_- J_+ + (2 J_z)(2 J_z+2) on selected sites."""
    result = defaultdict(F)
    degree = sum(degrees[i] for i in sites)
    for key, value in state.items():
        magnetic = degree - 2 * sum(key[i] for i in sites)
        result[key] += magnetic * (magnetic + 2) * value
        for i in sites:
            if key[i] == 0:
                continue
            middle = list(key)
            middle[i] -= 1
            for j in sites:
                coefficient = 4 * key[i] * (degrees[j] - middle[j])
                if coefficient:
                    out = middle.copy()
                    out[j] += 1
                    result[tuple(out)] += coefficient * value
    return result


def spin_projection(degrees, sites, defect, state):
    total = sum(degrees[i] for i in sites)
    maximum = min(total//2, total - max(degrees[i] for i in sites))
    eigenvalues = [(total-2*j)*(total-2*j+2) for j in range(maximum+1)]
    if defect > maximum:
        return {}
    target = eigenvalues[defect]
    for other in eigenvalues:
        if target == other or not state:
            continue
        out = casimir4(degrees, sites, state)
        for key, value in state.items():
            out[key] -= other * value
        state = {key: F(value, target-other) for key,value in out.items() if value}
    return state


def inner(degrees, left, right):
    return sum(F(value*right.get(key, 0), prod(comb(D,k) for D,k in zip(degrees,key)))
               for key,value in left.items())


def fuse(state, i, j):
    out = defaultdict(F)
    for key, value in state.items():
        rest = tuple(k for a,k in enumerate(key) if a not in (i,j))
        out[(key[i]+key[j],) + rest] += value
    return {key:value for key,value in out.items() if value}


def check_extraction():
    checked = 0
    for N, Q in [(3,2),(4,2),(4,3),(5,2)]:
        degrees = (Q,)*N
        sites = tuple(range(N))
        M = comb(N,2)
        n = N-2
        target = (2*Q,) + (Q,)*n
        # A real symmetric orbit sum in every test, plus coherent superpositions
        # within each weight to check off-diagonal interference.
        modes = list(combinations_with_replacement(range(Q+1), N))
        states = [{key:1 for key in set(permutations(mode))} for mode in modes]
        for weight in sorted({sum(mode) for mode in modes}):
            superposition = {}
            for j, (mode, orbit) in enumerate(zip(modes, states)):
                if sum(mode)==weight:
                    superposition.update({k:(-1)**j*(j+1) for k in orbit})
            states.append(superposition)
        for state in states:
            extracted = fuse(state, 0, 1)
            evaluated = defaultdict(F)
            disjoint = 0
            for i,j in combinations(sites,2):
                term = spin_projection(degrees,(i,j),0,state)
                for key,value in term.items():
                    evaluated[key] += value
                for k,l in combinations([s for s in sites if s not in (i,j)],2):
                    disjoint += inner(degrees,state,spin_projection(degrees,(k,l),0,term))
            h = M*inner(target,extracted,extracted)
            assert h == inner(degrees,state,evaluated)
            v = sum(inner(target,extracted,spin_projection(target,(i,j),0,extracted))
                    for i,j in combinations(range(1,n+1),2))
            assert M*v == disjoint
            shared = 0
            for i in range(1,n+1):
                assert not spin_projection(target,(0,i),1,extracted)
                for q in range(Q+1):
                    channel = spin_projection(target,(0,i),q,extracted)
                    shared += 2*(-1)**q*F(comb(Q,q),comb(2*Q,q))*inner(target,extracted,channel)
            assert inner(degrees,evaluated,evaluated) == h+M*(v+shared)
            if n>=2:
                pairs = fuse(extracted,1,2)
                fused_degrees = (2*Q,2*Q)+(Q,)*(n-2)
                for q in range(1,2*Q+1,2):
                    assert not spin_projection(fused_degrees,(0,1),q,pairs)
            checked += 1
    print("Exact extraction, physical selection and ordered-contact checks:", checked, "states")


def falling(a,k):
    return factorial(a)//factorial(a-k)


def heat_formula(Q,s,d,q,b):
    A, B, h = 2*Q, s*Q-2*d, q-d
    top = F(comb(A,h),comb(A+B-h+1,h))
    trace = sum(b**(d+j)*comb(j,h)*top*F(falling(B-h,j-h),falling(A+B-2*h,j-h))
                for j in range(h,B+1))
    return F(2*Q+1,A+B-2*h+1)*trace


def check_heat():
    count = 0
    for Q in range(1,5):
        for s in (1,2):
            degrees = (2*Q,)+(Q,)*s
            all_sites = tuple(range(s+1))
            b = F(91,97) if s==1 else F(86,93)
            # The diagonal of the product of commuting projectors gives
            # the full trace of the north seed on the joint angular block.
            for d in range(0,(Q if s==2 else 0)+1,2):
                B = s*Q-2*d
                seeds = []
                for ordinary in product(range(Q+1),repeat=s):
                    key = (0,)+ordinary
                    state = {key:F(1)}
                    if s==2:
                        state = spin_projection(degrees,(1,2),d,state)
                    seeds.append((key,state,b**sum(ordinary)))
                for defect in range(min(2*Q,B)+1):
                    q = d+defect
                    direct = sum(price*spin_projection(degrees,all_sites,q,state).get(key,0)
                                 for key,state,price in seeds)
                    direct *= F(2*Q+1,sum(degrees)-2*q+1)
                    assert direct == heat_formula(Q,s,d,q,b)
                    count += 1
    print("Exact spherical heat eigenvalues from independent Casimirs:", count)


def check():
    if sys.flags.optimize:
        raise SystemExit("Run without -O to enable exact checks")
    check_extraction()
    check_heat()


if __name__=="__main__":
    check()
