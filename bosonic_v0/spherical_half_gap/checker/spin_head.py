"""Direct binary spin rotations in the normalized laboratory basis.

The degree p is the number of excitations below a highest weight.
All square roots are rounded toward zero in the fixed-point grid.
"""
from functools import lru_cache
from math import comb, factorial, isqrt


@lru_cache(maxsize=253440)
def falling(n, k):
    return comb(n, k) * factorial(k) if 0 <= k <= n else 0


@lru_cache(maxsize=253440)
def choose(n, k):
    return comb(n, k) if 0 <= k <= n else 0


@lru_cache(maxsize=253440)
def coupling(m, n, h, i, j, bits=80):
    """Signed CG of |i>_m |j>_n in the k=i+j-h descendant of defect h."""
    k = i+j-h
    if not (0<=h<=min(m,n) and 0<=k<=m+n-2*h and 0<=i<=m and 0<=j<=n):
        return 0
    value = 0
    for a in range(max(0,h-j), min(h,i)+1):
        value += (-1)**a * choose(h,a) * choose(k,i-a) * falling(m-a,i-a) * falling(n-h+a,j-h+a)
    den = choose(m,i)*choose(n,j)*choose(m+n-h+1,h)*factorial(k)*falling(m+n-2*h,k)
    num = value*value * choose(m,h)*choose(n,h)
    return (-1 if value<0 else 1)*isqrt((num << (2*bits))//den)


def validate():
    for m,n in ((3,4),(4,4),(5,9),(34,82),(200000,300000)):
        for L in range(min(12,m,n)+1):
            raw = [[coupling(m,n,h,i,L-i) for i in range(L+1)] for h in range(L+1)]
            for h,row in enumerate(raw):
                for t,col in enumerate(raw):
                    v=sum(x*y for x,y in zip(row,col))
                    exact = (h==t)*(1<<160)
                    assert abs(v-exact)<=2*(L+1)*(1<<80)
    print("Binary spin rotations pass 80-bit magnitude and orthogonality checks.")


if __name__ == "__main__":
    validate()
