"""Exact cross-checks for the finite-sphere section; supplementary to the audit."""
import argparse
from collections import Counter, defaultdict
from fractions import Fraction as F
from itertools import combinations, combinations_with_replacement, permutations
from math import comb, factorial
import json
from pathlib import Path
import sympy as sp
from sympy.physics.wigner import wigner_6j

parser = argparse.ArgumentParser(description=__doc__)
parser.add_argument('--output', type=Path,
                    help='Write a new JSON result file; default: stdout only.')
args = parser.parse_args()
if not __debug__:
    parser.error('Run without Python optimization (-O); these checks use assertions.')
if args.output is not None and args.output.exists():
    parser.error('--output must name a new file; archived evidence is not overwritten.')

def falling(x,k):
    value=1
    for j in range(k): value*=x-j
    return value

def rising(x,k):
    value=1
    for j in range(k): value*=x+j
    return value

def ell(d,k,q):
    return (-1)**q*F(comb(d,q),comb(2*d,q))*sum(
        (-1)**i*F(comb(k,i)*comb(q,i)*falling(d+k,i)*falling(d-q,k-i)**2*rising(3*d-q+2,i),falling(d,k)*rising(2*d+2,k))
        for i in range(min(k,q)+1)
    )

expected={
    0:(25798688300,78164795533),2:(6475662270,14710667103),
    3:(9998142,6022335),4:(5201592,9220035),
    5:(1693978668,365883741),6:(232575504,1556361237),
    7:(1081218768,33394341),8:(694340892,1083407085),
    9:(837155942,574296010),10:(794990105,757373488),
    11:(804480633,709523496),12:(803017710,717807618),
}
actual={}
for q in range(13):
    for k in (0,2,3):
        sixj=(-1)**36*25*wigner_6j(6,6+k,12,6,18-q,12)
        assert ell(12,k,q)==F(int(sp.numer(sixj)),int(sp.denom(sixj)))
    if q==1:continue
    c=2*ell(12,0,q)-F(7,24)*ell(12,2,q)
    cp=2*ell(12,0,q)-F(8,25)*ell(12,2,q)-F(1,6)*ell(12,3,q)
    a=12850149312*(c+F(1,16))
    b=40156716600*(cp+F(1,56))
    assert a.denominator==b.denominator==1
    actual[q]=(int(a),int(b))
assert actual==expected

def block(N,d,total):
    basis=[t for t in combinations_with_replacement(range(d+1),N) if sum(t)==total]
    matrix=sp.zeros(len(basis))
    for j,t in enumerate(basis):
        output=defaultdict(F)
        for x in set(permutations(t)):
            for a,b in combinations(range(N),2):
                s=x[a]+x[b]
                for r in range(max(0,s-d),min(d,s)+1):
                    y=list(x);y[a]=r;y[b]=s-r
                    output[tuple(y)]+=F(comb(d,r)*comb(d,s-r),comb(2*d,s))
        for i,u in enumerate(basis):
            v=output[u];matrix[i,j]=sp.Rational(v.numerator,v.denominator)
    return matrix

def spectrum(N,d):
    found=Counter()
    for total in range(N*d+1):
        for ev,mul in block(N,d,total).eigenvals().items():found[str(ev)]+=mul
    return dict(found)

N3=spectrum(3,4)
assert N3=={'3':13,'10/7':9,'6/7':7,'36/35':5,'0':1},N3
N2=spectrum(2,2)
assert N2=={'1':5,'0':1},N2
weights=[sum(sum(t)==h for t in combinations_with_replacement(range(5),3)) for h in range(7)]
assert weights==[1,1,2,3,4,4,5]
triple_bounds=[]
for N in range(2,7):
    d=2*(N-1)
    rho=F(0) if d<3 else F(d-2,4*(2*d-1))
    triple_bounds.append(str(1-2*(N-2)*rho))
assert triple_bounds==['1','6/7','7/11','2/5','3/19']
assert F(77,150)-F(5,56)==F(1781,4200)>F(5,12)
assert F(77,150)-F(11,56)==F(1331,4200)>F(3,10)
assert F(17,24)-F(5,16)==F(19,48)
edge={}
for d in (0,1):
    for N in range(2,6):
        exact=spectrum(N,d)
        assert exact=={str(comb(N,2)):comb(N+d,N)},(N,d,exact)
        edge[f'N={N},d={d}']=exact

edge_d2={}
for N in range(2,6):
    exact=spectrum(N,2)
    predicted={str(sp.Rational(J*(J+1)+2*N*(N-2),6)):2*J+1 for J in range(N,-1,-2)}
    assert exact==predicted,(N,exact,predicted)
    edge_d2[f'N={N},d=2']=exact

result={'status':'PASS','flux12_integer_table':actual,'flux12_six_j_comparisons':39,
        'N3_d4_full_spectrum_with_multiplicities':N3,'N2_d2_full_spectrum_with_multiplicities':N2,
        'N3_d4_weight_multiplicities':weights,'triple_bounds_N2_to_6':triple_bounds,
        'edge_d0_d1_spectra':edge,'edge_d2_spectra':edge_d2}
if args.output is not None:
    with args.output.open('x') as f:
        json.dump(result,f,indent=2)
        f.write('\n')
print(json.dumps(result,indent=2))
