"""Wide-cylinder scalar estimates for the three-fermion bound. No third-party packages."""
from fractions import Fraction as F
from math import comb, factorial
if not __debug__:
    raise SystemExit("Run with assertions enabled.")


def exp_lower(z):
    return sum(z**k/factorial(k) for k in range(81))


def laguerre5(z):
    return sum(comb(5,k)*(-z)**k/factorial(k) for k in range(6))


assert exp_lower(F(41,100)) > F(3,2)
assert F(41,100) < F(31415,10000)**2/24
b5 = F(7,16)
b7 = F(5,32)
shifted = [sum((-1)**(k+1)*comb(5,k)*factorial(5)//factorial(k)
               *comb(k,j)*14**(k-j) for k in range(j,6)) for j in range(6)]
assert shifted == [16904,19080,5840,760,45,1]
assert -laguerre5(F(32)) == F(1662289,15)
assert -laguerre5(F(32))/exp_lower(F(16)) < F(125,10000)
assert b5*(1+F(250,10000)/(1-1/exp_lower(F(192,9)))) < F(449,1000)
r = F(2,3)
assert b7/r**7 < 3 and F(26,80) < r*r and 9 < 25*(1-r*r)
assert 2*(b7+10/(exp_lower(F(128,10))-1)) < F(313,1000)
r = F(3,5)
assert F(26,80) < r*r
assert b7/r**2*laguerre5(-32*(1-r)**2/r)/exp_lower(32*(1-r)) < F(351,100000)
assert 1-r-F(5,32) > F(24,100)
assert 4*b5*F(351,100000)/(1-1/exp_lower(96*F(12,100)))**2 < F(64,10000)
assert F(489-449,1000)*F(489-313,1000) > F(64,10000)
assert 48/exp_lower(F(12))/(1-4/exp_lower(F(36))) < F(1,1000)
assert 1-F(489,999) > F(51,100)
print("PASS: y>=32 covers x>=2/3; Gram norm <.489 and three-particle normalized gap >=.51.")
