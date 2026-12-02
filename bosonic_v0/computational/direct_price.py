"""Direct all-free-occupancy check of the tight q=4 even price.

Independent of the residue-moment summation in angle/angular.py. Cut at free
occupation 128, bound the omitted exponential series, and keep signed
interference separate from the tag-diagonal price.
"""
from fractions import Fraction as F
from math import factorial, isqrt
from pathlib import Path
import sys
sys.path.insert(0, str(Path(__file__).resolve().parent/'record'))
from record import read_record, heat


def exp_inverse(x):
    values = [F(x**m, factorial(m)) for m in range(193)]
    partial = sum(values)
    tail = values[-1]*F(x,193)/(1-F(x,194))
    return 1/(partial+tail), 1/partial


def interval_product(ab, cd):
    endpoints = [a*c for a in ab for c in cd]
    return min(endpoints), max(endpoints)


def direct_q4():
    octagon, secondary = read_record()
    q, M = 4, 128
    square = isqrt(10*10**80)
    invroot = F(10**40,square+1), F(10**40,square)
    book = {}
    for name, rec in [('octagon',octagon),('triangle',secondary)]:
        x, d = rec['x'],rec['d']
        a0 = rec['alpha'][0]
        a1 = rec['alpha'][1] if d==8 else [0]*d
        plus,minus = rec['theta']
        diagonal = F(0)
        coherence = F(0)
        for m in range(M+1):
            r = (q+m)%d
            weight = F(x**m,factorial(m))
            z = m-q
            diagonal += weight*(a0[r]+plus[r]+minus[r]+F(z*z,2*x)*(a1[(r-1)%d]+plus[r]+minus[r]))
            coherence += weight*2*z*(plus[r]-minus[r])
        cl,cu = interval_product((coherence,coherence),invroot)
        first = M+1
        # The squared amplitude, the dephased price, and the absolute cross term
        # are each bounded by the same coefficient times (1+m+q)^2.
        cap = max(a0)+max(a1)+max(plus)+max(minus)
        ratio = F(x, first+1)*F(first+q+2,first+q+1)**2
        assert ratio<1
        rem = cap*(1+first+q)**2*F(x**first,factorial(first))/(1-ratio)
        factor = F(rec['v']*x**q,factorial(q))
        el,eu = exp_inverse(2*x)
        for label, arm in [('complete',(diagonal+cl,diagonal+cu+rem)),
                          ('dephased',(diagonal,diagonal+rem)),
                          ('cross',(cl-rem,cu+rem))]:
            lower,upper = interval_product((el*factor,eu*factor),arm)
            book[name,label] = lower,upper
    kappa=sum(t*3/(2*(2+s)) for s,t in heat())
    rows={}
    for label in ('complete','dephased','cross'):
        pair=[sum(book[name,label][i] for name in ('octagon','triangle'))+
              (0 if label=='cross' else kappa) for i in range(2)]
        rows[label] = [v*10**18//1 if i==0 else -((-v)*10**18//1) for i,v in enumerate(pair)]
    assert rows['complete']==[1000000004558508415,1000000004558508416], rows
    return rows


if __name__=='__main__':
    print('Direct q=4 pair prices, inclusive endpoints in units 10^-18:')
    for name, pair in direct_q4().items():
        print(f'{name:10} {pair[0]} .. {pair[1]}')
