"""Exact local spectator obstruction. Run with python3 -B worksheet.py."""
from fractions import Fraction as F
from itertools import combinations, product
from collections import defaultdict

if not __debug__:
    raise RuntimeError("Enable assertions")

# x, radius, two sets of free trimer rows, Slater weights and configurations
small = (F(3,5),12,[[[22,16]],[[26,7,35,-22,-31]]],[
 (512,(-12,-2,10)),(643,(-11,-1,9)),(159,(-11,-1,11)),
 (154,(-10,4)),(154,(-8,4)),(247,(-8,6)),(39,(-8,8)),
 (78,(-9,3)),(247,(-9,5)),(49,(-7,5)),(464,(-5,5))])
large = (F(49,80),18,[
 [[147,40,-55,-472],[1588,564,471,652]],
 [[845,-79,-168,-50,-267,158,194,-100,-2516],
  [727,2114,2093,-75,2634,-1429,-2608,-1747,-824]]],[
 (552141,(-18,-6,8)),(742735,(-18,-6,10)),(1242554,(-16,-4,10)),
 (2422409,(-14,-2,10)),(639243,(-14,-2,12)),(8066,(-17,-5,7)),
 (5086552,(-17,-5,9)),(1914614,(-17,-5,11)),(449330,(-15,-3,11)),
 (4475209,(-13,-1,11)),(757123,(-8,8))])


def r(i):
    return 2 - i % 2


def numerator(i):
    return i*i + 3*r(i)**2


def energy(n, x):
    return F(n, r(n))**2 * x**((n*n-r(n)**2)//2)


def lam(p, x):
    """First three shells followed by a geometric upper bound."""
    ratio = 4*x**(18-2*p)
    assert ratio < 1
    return sum(energy(2*k+2-p, x) for k in range(3)) + energy(8-p, x)/(1-ratio)


def span(T, U):
    """Rank of the trimer incidence matrix after Gaussian rescaling."""
    J = [(m+T)//3 for m in U]
    cols = {}
    for i, j, k in combinations(J, 3):
        if i+j+k != T:
            continue
        a = {i:k-j, j:i-k, k:j-i}
        v = [F(a.get(l,0)) for l in J]
        for l, z in enumerate(v):
            if not z:
                continue
            if l not in cols:
                cols[l] = [u/z for u in v]
                break
            for m in range(len(v)):
                v[m] -= z*cols[l][m]
    assert len(cols) == len(J)-3
    return len(cols)


def trimer(x, T, U, free):
    """Complete the physical row at parity ratio t=1."""
    if T == 0:
        B = [3,6]
        J = [i for i in U if i >= 9]
    else:
        B = [-4,-1,2]
        J = [i for i in U if i not in B]
    assert len(J) == len(free)
    assert all((numerator(i)-numerator(B[0]))%12 == 0 for i in U)
    f = dict(zip(J,free))
    for p in B:
        if T == 0:
            q = 9-p
            def L(i):
                return r(i)*i*(i*i-q*q)
        else:
            j, k = [i for i in B if i != p]
            def L(i):
                return r(i)*(i-j)*(i-k)*(i+j+k)
        f[p] = -sum(F(L(i),L(p))*x**((numerator(i)-numerator(p))//12)*f[i]
                    for i in J)
    if T == 0:
        f.update({-i:-v for i,v in f.items()})
        f[0] = 0
    for m in (0,1,3):
        assert sum(i**m*r(i)*x**((numerator(i)-numerator(B[0]))//12)*f[i]
                   for i in U) == 0
    return f


def pos(B):
    """Return the smallest unpivoted Gaussian elimination pivot."""
    assert B == [list(row) for row in zip(*B)]
    piv = []
    for i, v in enumerate(B):
        piv.append(v[i])
        assert v[i] > 0
        for w in B[i+1:]:
            q = w[i]/v[i]
            for k in range(i+1,len(v)):
                w[k] -= q*v[k]
    return min(piv)


def check(d, x, R, rows, packs):
    A = defaultdict(F)
    C = [F(0)]*3   # coefficients of 1,t,t^2
    W = [F(0), F(0)]
    ranks = []
    Z = range(-R,R+1)
    for T in (0,1):
        U = [i for i in Z if (i+T)%3 == 0]
        ranks.append(span(T,U))
        for row in rows[T]:
            f = trimer(x,T,U,row)
            for i,j in product(U, repeat=2):
                y = F(f[i]*f[j],2)
                A[i,j] += y
                A[-i,-j] += y

    # Exchange on the averaged physical rows.
    for (i,j), y in A.items():
        assert (i-j)%3 == 0
        a, b = (2*i+j)//3, (i+2*j)//3
        if a*b:
            e = a*a + b*b - r(i)**2 - r(j)**2
            assert e%4 == 0 and e >= 0
            C[2-i%2-j%2] -= y*F(a*b,r(i)*r(j))*x**(e//4)

    # Match the masses exactly, then add the marker budget at zero gap.
    avail = [(1+(i>0))*A[i,i] for i in range(R+1)]
    for w, I in packs:
        p = I[0]%2
        assert w > 0 and 2 <= len(I) <= 3
        assert all(i in Z and i%2 == p for i in I)
        W[p] += w
        for i in I:
            avail[abs(i)] -= w
        for i,j in combinations(I,2):
            n = (j-i)//2
            assert n > d
            C[2-p-n%2] += w*energy(n,x)
    assert min(avail) >= 0
    for p in (0,1):
        W[p] += sum(avail[p::2])
        C[2-2*p] += W[p]*lam(p,x)

    # Positivity against arbitrary star Grams, grouped by reflection.
    def H(i,j):
        return (W[i%2] if i==j else 0) - A[2*i-j,2*j-i]
    piv = []
    for sign in (1,-1):
        I = range(int(sign==-1),R+1)
        # At the origin the even column is 2 e_0.
        piv.append(pos([[2*(H(i,j)+sign*H(i,-j)) for j in I] for i in I]))

    top = [-(-c//1) for c in C]
    assert top == ([-76,41,-30],[-6673,1610,-2626])[d-4]
    assert top[0] < 0 and 4*top[0]*top[2] > top[1]**2
    print('x',x,'diameter',d,'ranks',ranks,'star pivot floors',[v//1 for v in piv])
    print('parity mass floors',[v//1 for v in W],'quadratic upper bounds',top)


if __name__ == '__main__':
    check(4,*small)
    check(5,*large)
