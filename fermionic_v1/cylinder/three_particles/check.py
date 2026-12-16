"""Rational checks for the inequalities in threebody.tex (Python 3)."""
from fractions import Fraction as Q
from math import factorial
if not __debug__: raise SystemExit("Enable assertions.")


def exp_lower(x):
    return sum(x**k/factorial(k) for k in range(65))


pi_lo = Q(31415, 10000)
k = Q(19, 20)
y = Q(29, 2)
assert 4*pi_lo**2/(3*k**2) > y
assert exp_lower(Q(14, 3)) > 90 > Q(3, 4)*(14**2-6*14+7)
assert 36**2 < 50**2*(1-Q(2, 3)**2)
assert 100/(exp_lower(9*y/10)-1) < Q(1, 1000)
assert Q(3, 2)*(Q(7, 16)+Q(1, 1000)) < Q(2, 3)
z = Q(109, 10)
assert pi_lo**2/k**2 > z
assert 2*(z-1)/exp_lower(z/2)/(1-5/exp_lower(3*z/2)) < Q(86, 1000)
assert 1-Q(2, 3)/Q(914, 1000) > Q(27, 100)
assert exp_lower(k**2) > Q(32, 13)
assert Q(4, 5)*(1-Q(586, 1000)-Q(5, 1000)-Q(67, 100000)) > Q(32, 100)
print("PASS: trace sign, finer-grid error, shifted fibers, endpoint and gap constants.")
