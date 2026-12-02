#!/usr/bin/env python3
"""Finite algebra checks for the physical reduction and a fresh exact budget evaluation.
No third-party dependencies. These checks supplement the all-N derivation in the text.
A variable u stores the unnormalized common position of the marked pair (b=sqrt(2)u).
"""
from collections import defaultdict
from fractions import Fraction as F
from itertools import combinations, combinations_with_replacement, permutations
from math import comb


def clean(a):
    return {k: v for k, v in a.items() if v}


def add(*polys):
    out = defaultdict(int)
    for p in polys:
        for e, v in p.items():
            out[e] += v
    return clean(out)


def mark(p, i, j):
    """Set x_i = x_j = u, move u to the last slot, and remove the pair."""
    out = defaultdict(int)
    for e, v in p.items():
        key = tuple(b for k, b in enumerate(e) if k not in (i,j)) + (e[i] + e[j],)
        out[key] += v
    return clean(out)


def project(p, i, j):
    """Literal same-coordinate average P_ij in the original physical variables."""
    out = defaultdict(int)
    for e, v in p.items():
        a = list(e)
        s = e[i] + e[j]
        for k in range(s + 1):
            a[i], a[j] = k, s-k
            out[tuple(a)] += v * F(comb(s, k), 2**s)
    return clean(out)


def single_swap(p, i):
    """Vacuum-compressed single swap at i: ai->u and u->(ai+u)/2."""
    out = defaultdict(int)
    for e, v in p.items():
        a = list(e)
        for k in range(e[-1] + 1):
            a[i], a[-1] = k, e[i] + e[-1]-k
            out[tuple(a)] += v * F(comb(e[-1], k), 2**e[-1])
    return clean(out)


def grad(p, i):
    out = {}
    for e, v in p.items():
        if e[i]:
            a = list(e)
            a[i] -= 1
            out[tuple(a)] = v * e[i]
    return out


def scale(p, v):
    return clean({k: v*w for k, w in p.items()})


def check_physical(N, degree):
    n = N-2
    count = 0
    for part in combinations_with_replacement(range(degree+1), N):
        if sum(part) != degree:
            continue
        psi = dict.fromkeys(set(permutations(part)), 1)
        f = mark(psi, n, n+1)
        lhs = mark(add(*(project(psi,i,j) for i,j in combinations(range(N),2))), n,n+1)
        rhs = add(f, *(scale(single_swap(f,i),2) for i in range(n)),
                  *(project(f,i,j) for i,j in combinations(range(n),2)))
        assert lhs == rhs, (N, degree, part, 'H after extraction')
        for i in range(n):
            jet = mark(add(scale(grad(f,i),2),scale(grad(f,n),-1)),i,n)
            assert not jet, (N, degree, part, 'triple derivative')
        for i,j in combinations(range(n),2):
            g = mark(f,i,j)   # last two variables now the tag u, spectator coincidence w
            swap = {e[:-2]+(e[-1],e[-2]):v for e,v in g.items()}
            assert g == swap, (N, degree, part, 'two double points')
        count += 1
    return count


def ledger():
    b = F(7125665,2**24) + F(2501917,2**23) + 3*F(16971,2**24)
    s1, s2 = F(37,50), F(19,20)
    terms = ((s1,F(707,2**26)), (s2,F(1,2**26)))
    B = b + sum(t*3/(2*(1-s)) for s,t in terms)
    assert B == F(633434839,872415232)
    d = F(1,10**8)
    assert F('1.000000004559') <= 1+d
    gamma = (1-B-d)/(1+d)
    assert gamma == F(93351712607753,340787203407872)
    assert F('0.273929630203') < gamma < F('0.273929630204')
    return B, gamma


if __name__ == '__main__':
    total = sum(check_physical(N,d) for N in (2,3,4) for d in range(9))
    print(f'{total} symmetric raw monomial basis cases at N=2,3,4 and L=0,...,8 agree.')
    print("B, gamma =", *(str(q) for q in ledger()))
