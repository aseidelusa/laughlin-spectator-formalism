"""Rational checks of the finite-flux contraction, heat and high angular tails."""
from collections import defaultdict
from fractions import Fraction as F
from math import isqrt
import sys

if sys.flags.optimize:
    raise SystemExit("Run without -O to retain the certificate assertions.")


def row_norms(H, support, round_raw, grid):
    """Bounding row sums level by level for H in 2^-50 Z[sqrt(2)]."""
    rows = defaultdict(int)
    for (src,dst),(a,b) in H.items():
        if a or b:
            assert src[0]+sum(src[1]) == dst[0]+sum(dst[1])
            rows[src] += abs(round_raw(a,b)) + bool(b)
    norms = [0]*(support+1)
    for (j,p), value in rows.items():
        level = j+sum(p)
        norms[level] = max(norms[level],value)
    return [F(value,grid) for value in norms]


def graded_cost(s, norm, q):
    count = 1 if s == 1 else q//2+1
    mult = isqrt(count) + (isqrt(count)**2 < count)
    coeff = 5 if s == 1 else 4
    return sum((coeff*mult*L*L + q+1)*norm[L] for L in range(q,len(norm)))


def check_witness(D, W, H1, H2, round_raw, grid, margins):
    """Check the quantitative theorem for a witness reconstructed by verify.py."""
    threshold_half = 10**8
    threshold_full = 10**11
    r,t = F(".91"), F(".86")
    assert (D,W) in ((14,13),(12,12))
    alpha, u = ((F(".000011168"),F(".00000563")) if D==14
                else (F(".000011402"),F(".00000723")))
    for s,H in ((1,H1),(2,H2)):
        norm = row_norms(H,W+s*D,round_raw,grid)
        K = W+s*D
        price = alpha if s==1 else u
        endpoint_costs = []
        half_costs = []
        assert len(margins[s-1]) == K+1
        first_tail_odd = K+1 if K%2==0 else K+2
        if s==1:
            assert 2/(2*r)**first_tail_odd < alpha
        for q in range(K+1):
            if q==1:
                continue  # single forbidden; pair's only row is forbidden
            err = graded_cost(s,norm,q) + int(s==1)
            margin = margins[s-1][q]
            assert margin > 0
            q_full = err / margin
            assert q_full < threshold_full
            endpoint_costs.append(q_full)
            if D==14:
                minimum_heat = (r if s==1 else t)**q
                inflation = 4 if s==1 else 25
                safety = minimum_heat*price*(inflation-1)
                q_half = err/safety
                assert q_half < threshold_half
                half_costs.append(q_half)
        print("Witness",D,"body order",s,"full sufficient charge",
              -(-max(endpoint_costs)//1))
        if half_costs:
            print("Witness",D,"body order",s,"half sufficient charge",
                  -(-max(half_costs)//1))
    if D==14:
        c,eta,rho = F(".464938430"), F(".998"), F("1.001")
        intercept = 1-c-4*alpha*3/(2*(1-r))-25*u*(1+t)/(1-t)**2
        slope = 1-eta-rho*(4*alpha/(2*r)+25*u*3*(1+t)/(4*t*(1-t)))
        assert intercept==F(7658114189,14700000000) > F(1,2)
        assert slope==F(589988913,1720000000000) > 0
        print("At flux",threshold_half,"half-gap intercept",intercept,"slope",slope)

