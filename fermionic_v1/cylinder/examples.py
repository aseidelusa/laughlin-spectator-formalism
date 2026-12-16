"""Sample certified lower bounds for all finite N>=2 at rational inverse radii.
Use python3 -B examples.py or pass positive decimals/fractions as arguments.
Bounds are rounded down. Uses only the standard library.
"""
from fractions import Fraction as F
from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).resolve().parent/'checks'))
from arith import BASE, PI, rat


def fixed(q,digits=12):
    n=q.numerator*10**digits//q.denominator
    return f"{n//10**digits}.{n%10**digits:0{digits}d}"


def lower(v):
    return F(v.lo,BASE)


def values(k):
    """Return physical, projector lower bounds. A string denotes a factored value."""
    if k<=0:
        raise ValueError('The inverse radius must be positive.')
    if k<=F('0.357'):
        return (fixed(F('0.241656189313')),)*2
    if k<=F('0.3865'):
        return (fixed(F('0.24')),)*2
    # A scale-free string avoids loss of digits in the exponentially small regime.
    if k>=4:
        # x^2 <= exp(-32) < 10^(-12), by e^4 > 50.
        # The first positive summand of Lambda suffices.
        return "6.38 * kappa^3 * exp(-2*kappa^2)",fixed(F('0.99999999995'))
    K=rat(k.numerator,k.denominator)
    x=(-K**2).exp()
    xx=F(x.hi,BASE)
    project=F('0.0102')
    if xx<=F(13,32):
        project=F(1,30)
    if xx<=F(3,20):
        project=max(project,(1-42*xx**2)*(1-9*xx**4))
    project=max(project,(1+99*(1-xx**2)**200)/100)
    if k<=F('0.70'):
        # Here (1-x^2)^200 is tiny. The physical wide estimate is stronger.
        return fixed(F('0.010347')),fixed(project)
    # The discarded summands are positive.
    lam=8*(2/PI).sqrt()*K**3*sum(j*j*x**(2*j*j) for j in range(1,13))
    return fixed(lower(lam)*project),fixed(project)


if __name__=='__main__':
    assert 8*(2/PI).sqrt().lo*99999999995 > 638*BASE*10**9
    assert rat(4).exp().lo>50*BASE and 50**8>10**12
    samples=sys.argv[1:] or ['0.35','0.38','0.60','0.80','0.95','1','1.5','2','2.5','3']
    print('kappa   physical lower bound   projector lower bound')
    for s in samples:
        h,p=values(F(s))
        print(f'{s:<7} {h:<22} {p}')
