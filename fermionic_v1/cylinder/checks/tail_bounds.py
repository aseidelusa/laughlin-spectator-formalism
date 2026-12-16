"""Exact scalar enclosures in the intermediate-width trimer tail lemma."""
from fractions import Fraction as Q
from functools import lru_cache
from math import factorial, isqrt
from itertools import product

K0=Q(17,25)
K1=Q(1061,1000)
a=K0**2/4
b=5*a/9
pivots=((-3,0,6),(-4,-1,2))
def sqrt_up(x):
    x=Q(x); scale=10**10
    return Q(1+isqrt(x.numerator*scale**2//x.denominator),scale)

@lru_cache(None)
def exp_up(x):
    """Rational enclosure for exp(x), including either sign."""
    if x<0:
        return 1/sum((-x)**j/factorial(j) for j in range(130))
    assert x<131
    return sum(x**j/factorial(j) for j in range(130))+x**130/factorial(130)/(1-x/131)

def geometric_tail(first,power,slope,first_x):
    ratio=(1+Q(1,first_x))**power*exp_up(-slope*(2*first_x+1))
    assert ratio<1
    return 2*first/(1-ratio)

def pivot_error(R):
    x=R+1
    assert min(abs((p-i)*(p-j)*(p+i+j)) for P in pivots for p in P for i,j in [[q for q in P if q!=p]])>=27
    return geometric_tail(3*Q((x+12)**3,27)*exp_up(-a*(x*x-36)/3),3,a/3,x)

def hermite_tail(R):
    x=R+1
    # For each monomial the Gaussian times k^degree decreases for k>=K0.
    assert K0*K0*x*x/6>9 and K0*K0/3<Q(2,5)**2
    powers=sum(sqrt_up(factorial(m))*sum(Q(2*x,5)**(m-2*j)/(2**j*factorial(j)*factorial(m-2*j)) for j in range(m//2+1)) for m in range(10))
    return geometric_tail(powers*exp_up(-a*x*x/3),9,a/3,x)

def exchange_tail(R):
    x=R+1
    assert 1+sqrt_up(Q(22,7)/b)<9 and (1+sqrt_up(2*Q(22,7)/b))*5/(9*b)<150
    return geometric_tail((Q(9*x*x,5)+150)*exp_up(-a*x*x/5),2,a/5,x)

def pivot_norms():
    for P in pivots:
        vals=[]
        for p in P:
            i,j=(q for q in P if q!=p)
            def entry(x):
                z=x*x-p*p
                pol=Q((x-i)*(x-j)*(x+i+j),(p-i)*(p-j)*(p+i+j))
                return abs(pol)*exp_up(-z*(K0*K0 if z>=0 else K1*K1)/12)
            vals.append(sum(entry(x) for x in range(-35,36) if x%3==p%3 and x not in P)+pivot_error(35))
        assert max(vals)<6 and sum(vals)<14

def sample_norms():
    pi_low=Q(3);pi_up=Q(22,7)
    for r,cap in ((Q(19,20),2),(Q(6,7),Q(5,2))):
        # from Mehler: sqrt(3/2) r^{-9}/sqrt(pi*(1-r^2)) < cap^2
        assert Q(3,2)*K1**2*r**(-18)<cap**4*pi_low*(1-r*r)
    # sigma(X) <= (5/2) exp(-K0^2 X^2/156), sampled on each step-3 residue
    assert Q(5,2)*(1+sqrt_up(156*pi_up)/K0/3) <31

def alias_bound():
    # With g >= 5.9*l at l >= 3 the polynomial powers decrease against
    # exp(-g^2/4). At 17.7, g/sqrt(2)<13. |M_mn(h)|<=1 for the other factor.
    assert 2*Q(314,100)/K1>Q(59,10)
    maxpoly=max(sqrt_up(factorial(m)*factorial(n))*sum(Q(13**(m+n-2*j),factorial(j)*factorial(m-j)*factorial(n-j)) for j in range(min(m,n)+1)) for m,n in product(range(9),repeat=2))
    ratio=Q(4,3)**16*exp_up(-7*Q(59,10)**2/4)
    paired=2*maxpoly*exp_up(-9*Q(59,10)**2/4)/(1-ratio)
    assert paired<Q(1,10**20)
    # compressed matrices have at most 100 rows; trace of vv <=10
    assert 3*31**2*100*10*paired < Q(1,10**12)
    return Q(1,10**12)

def check():
    assert 2*K1**6<3
    pivot_norms();sample_norms()
    alias=alias_bound()
    for R,cap in ((29,Q(24,100000)),(30,Q(4,100000)),(31,Q(1,100000)),(32,Q(2,1000000)),(35,Q(2,100000000))):
        u=pivot_error(R)
        ex=exchange_tail(R)
        h=hermite_tail(R)
        # All integer x are summed once across the three residues.
        price=2*(6*(ex+320*u)+50*59*(h+2*u))+alias
        print('R',R,'certified Pauli cost <',cap,'computed ceiling in 1e-12 units',-(-10**12*price//1))
        assert price<cap
if __name__=='__main__':
    if not __debug__:raise RuntimeError('Run with assertions enabled.')
    check()
