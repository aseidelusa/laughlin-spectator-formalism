"""Exact corroborative checks; the all-range argument is in recoupling_audit.txt."""
import argparse
from pathlib import Path
from functools import lru_cache
from math import comb
from time import perf_counter
import json
import sympy as s
from sympy.physics.wigner import wigner_6j, clebsch_gordan

def fall(x, n):
    if n > x:
        return 0
    return s.factorial(x) / s.factorial(x-n)

def rise(x, n):
    return s.rf(x, n)

def ell(d, k, q):
    den = fall(d,k)*rise(2*d+2,k)
    sm = sum((-1)**i * comb(k,i)*comb(q,i) *
             fall(d+k,i)*fall(d-q,k-i)**2*rise(3*d-q+2,i)/den
             for i in range(min(k,q)+1))
    return s.cancel((-1)**q*s.Rational(comb(d,q),comb(2*d,q))*sm)

def coherent(m,l,p,q):
    return (s.Rational(m+1,m+l-2*q+1)*comb(p,q)*
            fall(l,q)/fall(m+l-q+1,q)*
            fall(m-q,p-q)/fall(m+l-2*q,p-q))

@lru_cache(None)
def cg(j1,j2,j3,m1,m2,m3):
    return clebsch_gordan(j1,j2,j3,m1,m2,m3)

def direct_swap(d,k,q):
    b=s.Rational(d,2)
    a=b+k
    J=3*b-q
    state={}
    for ia in range(d+2*k+1):
        for ib in range(d+1):
            ic=k+q-ia-ib
            if not 0<=ic<=d:
                continue
            ma,mb,mc=a-ia,b-ib,b-ic
            val=cg(a,b,d,ma,mb,ma+mb)*cg(d,b,J,ma+mb,mc,J)
            if val:
                state[(ia,ib,ic)]=val
    norm=s.simplify(sum(x*x for x in state.values()))
    assert norm == 1, (d,k,q,norm)
    return s.simplify(sum(val*state.get((ia,ic,ib),0)
                          for (ia,ib,ic),val in state.items()))

def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--output', type=Path,
                        help='Write a new JSON result file; default: stdout only.')
    args = parser.parse_args()
    if not __debug__:
        parser.error('Run without Python optimization (-O); these checks use assertions.')
    if args.output is not None and args.output.exists():
        parser.error('--output must name a new file; archived evidence is not overwritten.')
    start=perf_counter()
    counts={}
    n=0
    for d in range(1,11):
        for k in range(d+1):
            for q in range(d+1):
                sigma=s.Rational(d,2)
                rac=(-1)**(3*d)*(2*d+1)*wigner_6j(
                    sigma,sigma+k,d,sigma,3*sigma-q,d)
                assert s.simplify(ell(d,k,q)-rac)==0,(d,k,q)
                assert abs(ell(d,k,q))<=1,(d,k,q,'norm')
                n+=1
    counts['racah_formula_all_d_1_to_10_kq_0_to_d']=n
    print('Racah checks:',n,flush=True)

    n=0
    for d in range(1,5):
        for k in range(d+1):
            for q in range(d+1):
                assert s.simplify(direct_swap(d,k,q)-ell(d,k,q))==0,(d,k,q)
                n+=1
    counts['direct_CG_swap_all_d_1_to_4_kq_0_to_d']=n
    print('Direct CG swap checks:',n,flush=True)

    n=0
    for d in range(1,9):
        for p in range(2*d+1):
            for q in range(min(p,d)+1):
                sigma=s.Rational(d,2)
                J=3*sigma-q
                M=3*sigma-p
                value=s.Rational(2*d+1,3*d-2*q+1)*cg(
                    d,sigma,J,d-p,sigma,M)**2
                assert s.simplify(coherent(2*d,d,p,q)-value)==0,(d,p,q)
                n+=1
    counts['spherical_coherent_all_d_1_to_8_p_0_to_2d_q_0_to_minpd']=n
    print('Spherical coherent checks:',n,flush=True)

    n=0
    for d in range(1,9):
        for p in range(2*d+1):
            for j in range(p+1):
                J=2*d-j
                M=2*d-p
                value=s.Rational(2*d+1,4*d-2*j+1)*cg(
                    d,d,J,d-p,d,M)**2
                assert s.simplify(coherent(2*d,2*d,p,j)-value)==0,(d,p,j)
                n+=1
    counts['delta_each_eigenvalue_all_d_1_to_8_p_0_to_2d_j_0_to_p']=n
    print('Delta coefficient checks:',n,flush=True)
    counts['elapsed_seconds']=round(perf_counter()-start,3)
    counts['sympy_version']=s.__version__
    counts['all_passed']=True
    print(json.dumps(counts,indent=2),flush=True)
    if args.output is not None:
        with args.output.open('x') as f:
            json.dump(counts,f,indent=2)
            f.write('\n')

if __name__=='__main__':
    main()
