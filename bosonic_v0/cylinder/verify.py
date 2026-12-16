"""Optional rational replay of all numerical inequalities in the hand proof.

Python 3 standard library. No spectral solver, witness file, interval
subdivision, floating arithmetic or external library is used.
"""
from fractions import Fraction as F
from math import comb, factorial, prod
import sys

if not __debug__:
    sys.exit("Use Python without -O to enable the certificate assertions.")


def exp_lower(x, order):
    return sum(x**j / factorial(j) for j in range(order + 1))


def wide():
    def G(k):
        return F((k + 3)*prod(k - j for j in (1, 7, 8, 14, 15)), 17640)

    a = [sum((-1)**(j-i)*comb(j,i)*G(i) for i in range(j+1)) for j in range(7)]
    assert [49*x for x in a] == [-98,98,-33,-9,17,-9,2]
    p, w = 9, F(8,35)
    gamma = 1 - w - (2 + 2*sum(a))
    assert gamma == F(19,245)
    residual = [w*F(2**(1+p-q)*comb(p,q),3**(p+1))
                - sum(F(4*2**q*comb(j,q),3**(j+1))*a[j] for j in range(q,7))
                for q in range(p+1)]
    assert [14467005*r for r in residual] == [
        27281984,-19428192,6399936,1632,36864,484992,6144,16128,2016,112]
    poly = [sum((-1)**j*comb(i,j)*a[i] for i in range(j,7))/factorial(j)
            for j in range(7)]
    assert [17640*c for c in poly] == [-11520,-14400,-3240,-540,30,-9,1]
    h, e = F("13.55"), F("29.58")
    assert exp_lower(F("1.456"),7) > F(30,7)
    # Machin's identity and alternating arctangent sums suffice for pi.
    assert 16*sum((-1)**n * F(1,5)**(2*n+1)/(2*n+1) for n in range(4)) - F(4,239) > F("3.1415")
    assert 2*F("3.1415")**2 > h*F("1.456")
    assert exp_lower(h/4,11) > e
    v = [sum(poly[i]*comb(i,j)*h**(i-j) for i in range(j,7))
         for j in range(7)] + [F(0)]
    assert min(v[:7]) > 0 and v[0] < F("53.56")
    ceilings = (215,510,526,374,190,63,11)
    derivatives = (188,-238,-414,-370,-221,-83,-15)
    for j in range(7):
        assert 4*2**j*factorial(j)*v[j] < ceilings[j] < e**2
        assert 8*2**j*factorial(j)*((j+1)*v[j+1]-3*v[j]/4) < derivatives[j] < e**2
    first = 1/e + 2*F("53.56")/e**3
    tail = 3/e**4/(1-e**-5)
    coherent = 2*w/e**2/(1-e**-6)
    assert first < F(".03795") and tail < F(".000004") and coherent < F(".000523")
    assert gamma - 2*F(".03795") - F(".000004") - F(".000523") > F(".0011")
    assert F(".0011")/F("1.07") > F(".001")
    assert 2/e/(1-e**-3) < F(".07")
    assert w+coherent < F(".23") and F(".23")/F(".93") < F(1,4)
    print("PASS: angular residual, both parity sums, wide gap and overlap.")


b = F(7,30)


def occupation():
    assert 2*b**2/(1-b**6) < 3*b**2
    assert b**4/(1-b**8) < 3*b**2
    assert 1+2*b+2*b**4/(1-b**5) < F("1.48")
    assert 2+2*b**2+2*b**6/(1-b**6) < F("2.11")
    assert 4*b < 1 and 1+3*b**2 < 2
    assert 680+220+75 == 800+160+15 == 975
    assert F(".975")+F("1.48")*F(".008") < F(".99")
    assert 4*b**7/(1-b) < F(".001")/4
    assert 1+3*b**2 < F(6,5)
    assert F(".01")/(1+3*b*b)>F(".001")
    # Construct the displayed lower prices directly from the occupation table.
    weights = [{4:680,5:220,8:75}, {5:800,6:160,9:15}]
    ceiling = [F("1.48"),F("2.11")]

    def price(X):
        p = X%2
        terms = [{(abs(X)-ell)**2//4: F(c,2000)/ceiling[(p+ell)%2]}
                 for ell,c in weights[p].items()]
        return mul(add(*terms), {0:2} if p else {0:1,2:2})

    small = {
        6: mul({0:F(22,422),1:F(755,2960)}, {0:1,2:2}),
        9: {0:F(15,1480),2:F(16,211)},
        -4: mul({0:F(68,296)+F(22,422)}, {0:1,2:2}),
        5: {0:F(80,148)+F(16,211)},
        -7: {0:F(16,211),1:F(815,1480)},
        8: mul({0:F(75,2960)}, {0:1,2:2})}
    for X, lower in small.items():
        assert all(price(X).get(k,0) >= c for k,c in lower.items())
    print("PASS: rescaled contacts, coherent charges and shared Gaussian tail.")


def zero():
    def odd_a(j,k):
        m = exponent(3*j,-3*k)
        assert exponent(3*j,3*k) == m + 4*j*k
        return {m:2,m+4*j*k:-2}

    def odd_v(j):
        n = 3*j*j+j%2-4
        assert n%4 == 0
        return {n//4:F(j*(1+j%2),2)}

    def correction(j,k):
        return add(mul(odd_v(j),odd_a(1,k)),mul(odd_v(k),odd_a(1,j)),
                   mul(mul(odd_v(j),odd_v(k)),odd_a(1,1),-1))

    assert [odd_v(j) for j in (2,3,4)] == [{2:1},{6:3},{11:2}]
    assert [min(odd_a(i,4)) for i in (1,2,3)] == [13,9,7]
    assert [min(odd_a(i,j)) for i,j in ((1,1),(1,2),(1,3),(2,2),(2,3),(3,3))] == [0,2,6,2,4,4]
    assert correction(2,2) == {4:2,8:2,12:-4}
    assert correction(2,3) == {8:2,12:6,16:-6,20:-2}
    assert 2*b**4*(1+b**4) < 2*b**2
    assert 2*b**8*(1+3*b**4) < 2*b**4
    assert 2/(1-b)<3 and 2/(1-3*b**6)<3
    # Coefficients of the first two odd rows after division by x^2 and x^4.
    assert (F(22,422)+F(755,2960)*b)*(1+2*b**2)/b**2 > F("2.25")
    assert (F(15,1480)+F(16,211)*b**2)/b**4 > F("4.80")
    assert 2+2*b**2+3*b**7+15*b**11 < F("2.11")
    assert 4+30*b**8+3*b**3+33*b**13 < F("4.04")
    assert 3*b**6 < F(1,3) and 1+2*b**2+3*b**9 < 2
    assert 2+2*b**4+3*b**11 < 3
    # Tail corrections to a full row for j >= 4.
    assert F(".001")/4 + 36*b**13 < F(".003")/4
    assert F(5,4)*b**6 < F(1,8)
    print("PASS: reflection-odd rows and the remaining zero-residue tail.")


# A sparse polynomial is a dictionary from the power of x to its coefficient.
def add(*polys):
    result = {}
    for poly in polys:
        for n,c in poly.items():
            result[n] = result.get(n, F(0)) + c
    return {n:c for n,c in result.items() if c}


def mul(p,q,factor=1):
    return add(*({i+j:factor*a*c} for i,a in p.items() for j,c in q.items()))


def evaluate(poly):
    return sum(abs(c)*b**i for i,c in poly.items())


def exponent(X,Y):
    n = 5*X*X + 8*X*Y + 5*Y*Y - 9*(X%2 + Y%2)
    assert n >= 0 and n%36 == 0
    return n//36


def one():
    head = [-4,5,-7,8]
    v, A, B, S = [], [], [], []
    for X in head:
        degree = X*X - 1 + 3*(X%2 - 1)
        assert degree%12 == 0
        v.append({degree//12: F(-X*(1+X%2),2)})
        A.append({exponent(-1,X):2})
        B.append({exponent(2,X):2})
        S.append(add(v[-1],v[-1],A[-1],B[-1]))
    assert v == [{1:2},{2:-5},{4:7},{5:-4}]
    assert A == [{3:2},{2:2},{8:2},{7:2}]
    assert B == [{1:2},{6:2},{4:2},{13:2}]
    assert [exponent(head[i],head[j]) for i in range(4) for j in range(i+1,4)] == [1,15,4,2,21,3]
    # Tail bounds for every m >= 10 follow by the ratios in the paper.
    assert [[exponent(i,j) for i in (-1,2)] for j in (-10,11)] == [[16,10],[14,22]]
    assert [exponent(-10,Y) for Y in (5,8,11)] == [6,5,6]
    assert [exponent(11,Y) for Y in (-13,-10,-7,-4)] == [8,6,6,9]
    assert 5*b**8 < F(".00005") and 11*b**10 < F(".00005")/2
    assert 3*b*b < F(1,4)
    assert 2*b**16+2*b**10 < F(".000002")
    assert 2*b**14+2*b**22 < F(".000002")/2
    assert 4*b**13 < F(".000002")/8
    assert sum(map(evaluate,v))+2*F(".00005") < F(".8")
    assert sum(map(evaluate,B))+2*F(".000002") < F(".5")
    assert sum(map(evaluate,S))+2*F(".000102") < F("2.2")
    assert F(".00005")/2+F(".000002")*F(".8")+F(".000102")*F("2.2")/6 < F(".000065")
    assert 2*b**5+4*b**6/(1-b) < F(".00223")
    assert 4*b**6/(1-b) < F(".00085")
    assert F(".00223")+2*F(".000065") < F(".0024")
    assert F(".00223")+F(".000065") < F(".003")
    assert F(".00085")+F(".000065")/2 < F(".003")/2

    def reduced(i,j):
        raw = {exponent(head[i],head[j]):2} if i!=j else {}
        return add(raw,mul(v[i],B[j]),mul(B[i],v[j]),mul(S[i],S[j],F(-1,6)))

    assert reduced(0,0) == {2:2,4:-4,6:F(-2,3)}
    assert reduced(0,1) == {1:2,3:-2,5:F(8,3),7:2,9:F(-2,3)}
    assert 2*b**2-4*b**4-F(2,3)*b**6 > F(".0969")
    assert 5*b**2 < 1 and 2*b-2*b**3+F(8,3)*b**5+2*b**7 < F(".444")
    upper = {(0,2):".0016",(0,3):".006",(1,2):".111",(1,3):".0005",
             (2,3):".0255",(1,1):".032",(2,2):".00014",(3,3):".000006"}
    triple = {
        (0,2): {5:6,7:-16,9:-6,11:-2,15:6},
        (0,3): {4:6,8:2,10:-2,14:6,16:-2},
        (1,2): {2:6,6:34,10:34,14:-2},
        (1,3): {7:-32,9:8,11:-16,13:-2,15:-22,19:-2,21:6},
        (2,3): {3:6,9:40,11:-16,13:8,15:-2,17:26,21:-2},
        (1,1): {4:-32,8:-44,12:-2},
        (2,2): {8:-44,12:-32,16:-2},
        (3,3): {10:-32,12:16,14:-2,18:-32,20:-4,26:-2}}
    for (i,j), limit in upper.items():
        assert {n:3*c for n,c in reduced(i,j).items()} == triple[i,j]
        assert min(reduced(i,j)) >= 2 and evaluate(reduced(i,j)) < F(limit)
    p = F(68,296)+F(22,422)
    q = 2*b*b*p+F(".0969")-F(".0024")
    assert p > q > 0 and p+q > F(".406")
    assert F(80,148)+F(16,211)-F(".032")-F(".0024") > F(".579")
    assert F(16,211)+F(815,1480)*b-F(".00014")-F(".0024") > F(".200")
    assert F(75,2960) > F(".025") and F(75,2960)*2*b*b > F(".002406")
    C = [[4060,-4440,-16,-60],[-4440,5790,-1110,-5],
         [-16,-1110,2000,-255],[-60,-5,-255,250]]
    weights = [112,100,71,104]
    assert [sum(a*v for a,v in zip(row,weights)) for row in C] == [3344,2390,2688,675]
    print("PASS: all four weighted rows, completion and nonzero-residue tails.")


if __name__ == "__main__":
    wide()
    occupation()
    zero()
    one()
    print("All hand-proof arithmetic passed.")
